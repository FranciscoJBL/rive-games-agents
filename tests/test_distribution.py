"""Pruebas locales del paquete. Ninguna instalación usa el perfil de usuario."""

import re
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

from scripts.validate import NAMES, SOURCE, inspect_path, validate


INSTALLER = SOURCE.parent / "scripts" / "install.py"


class DistributionTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name).resolve()
        self.dest = self.tmp / "proyecto local" / ".agents" / "skills"

    def install(self, *args, expected=0):
        proc = subprocess.run(
            [sys.executable, "-B", INSTALLER, "--dest", self.dest, *args],
            cwd=self.tmp, capture_output=True, encoding="utf-8", timeout=30,
        )
        self.assertEqual(proc.returncode, expected, proc.stdout + proc.stderr)
        return proc

    def fixture(self):
        root = self.tmp / "skills"
        for name, data in validate().items():
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        return root

    def test_dry_run_then_install_exact_bundle(self):
        self.install("--dry-run")
        self.assertFalse(self.dest.parent.exists())
        self.install()
        self.assertEqual({p.name for p in self.dest.iterdir()}, NAMES)
        self.assertEqual(validate(self.dest), validate())

    def test_conflict_prevents_partial_install_and_preserves_custom_skill(self):
        custom = self.dest / "rive-ux" / "SKILL.md"
        custom.parent.mkdir(parents=True)
        custom.write_bytes(b"local")
        self.install("--dry-run", expected=1)
        self.install(expected=1)
        self.assertEqual(custom.read_bytes(), b"local")
        self.assertEqual(list(self.dest.iterdir()), [custom.parent])

    def test_unrelated_skills_remain_untouched(self):
        custom = self.dest / "otra-skill" / "SKILL.md"
        custom.parent.mkdir(parents=True)
        custom.write_bytes(b"local")
        self.install()
        self.assertEqual(custom.read_bytes(), b"local")
        self.assertEqual(len(list(self.dest.iterdir())), len(NAMES) + 1)

    def test_cross_links_nested_notes_and_cache(self):
        root = self.fixture()
        note = root / "rive-ai/references/pruebas/exterior.md"
        note.parent.mkdir(parents=True)
        note.write_text("[Motor](../../../rive-engine/SKILL.md)", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "sin enlazar"):
            validate(root)
        with (root / "rive-ai/SKILL.md").open("a", encoding="utf-8") as skill:
            skill.write("\n[Prueba](references/pruebas/exterior.md)\n")
        cache = root / "rive-games/scripts/__pycache__"
        cache.mkdir()
        (cache / "local.pyc").write_bytes(b"cache")
        self.assertEqual(len(validate(root)), len(validate()) + 1)
        for link in ("../../../rive-engine/skill.md", "../../../../archivo.md", "C:/privado.md"):
            with self.subTest(link=link), self.assertRaises(ValueError):
                note.write_text(f"[Motor]({link})", encoding="utf-8")
                validate(root)

    def test_rejects_wrong_metadata_unknown_roles_and_extra_files(self):
        root = self.fixture()
        skill = root / "rive-ui/SKILL.md"
        original = skill.read_text("utf-8")
        for bad in (re.sub(r"(?m)^name: .*", "name: rive-ux", original),
                    re.sub(r"(?m)^description: .*", "description: null", original),
                    original.replace("description:", "descrip:"), original + " $rive-desconocida"):
            skill.write_text(bad, encoding="utf-8")
            with self.assertRaises(ValueError):
                validate(root)
        skill.write_text(original, encoding="utf-8")
        (root / "rive-games/scripts/extra.py").write_bytes(b"pass")
        with self.assertRaisesRegex(ValueError, "lista de distribución"):
            validate(root)

    def test_rejects_linked_sources_and_destination_ancestors(self):
        real = self.tmp / "real"
        real.mkdir()
        alias = self.tmp / "alias"
        try:
            alias.symlink_to(real, target_is_directory=True)
        except (OSError, NotImplementedError) as error:
            self.skipTest(f"El equipo no permite crear enlaces. {error}")
        self.dest = alias / "skills"
        self.install(expected=1)
        self.assertFalse((real / "skills").exists())
        root = self.fixture()
        (root / "rive-ui/references/alias").symlink_to(real, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, "Enlace"):
            validate(root)

    def test_windows_reparse_points_are_rejected_on_every_platform(self):
        entry = Mock()
        entry.lstat.return_value = SimpleNamespace(st_mode=stat.S_IFDIR, st_file_attributes=0x400)
        with self.assertRaisesRegex(ValueError, "reanálisis"):
            inspect_path(entry)


if __name__ == "__main__":
    unittest.main()
