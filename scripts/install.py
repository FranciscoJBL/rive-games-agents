"""Instala juntas las skills validadas, sin modificar las que ya existen."""

import argparse
import os
import sys
from pathlib import Path

from validate import NAMES, check_parents, inspect_path, validate


def install(destination, dry_run):
    # Los bytes revisados son los mismos que se escriben, sin volver a abrir el origen.
    bundle = validate()
    root = Path(os.path.abspath(destination.expanduser()))
    check_parents(root)
    conflicts = []
    for name in sorted(NAMES):
        try:
            inspect_path(root / name)
        except FileNotFoundError:
            continue
        conflicts.append(name)
    if conflicts:
        raise ValueError(f"Ya hay entradas en {root} con estos nombres ({', '.join(conflicts)}).")
    print(f"{len(NAMES)} skills y {len(bundle)} archivos en {root}")
    print(", ".join(sorted(NAMES)))
    if dry_run:
        print("Simulación completada sin escribir en el destino.")
        return

    root.mkdir(parents=True, exist_ok=True)
    folders = {parent for key in bundle for parent in Path(key).parents if parent != Path(".")}
    for folder in sorted(folders, key=lambda p: len(p.parts)):
        (root / folder).mkdir()
    for key, content in bundle.items():
        with (root / key).open("xb") as output:
            output.write(content)
    print("Instalación completada.")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--dest", type=Path, default=Path.home() / ".agents" / "skills",
                        help="carpeta que contendrá las skills (predeterminada ~/.agents/skills)")
    parser.add_argument("--dry-run", action="store_true", help="validar y mostrar el plan sin instalar")
    args = parser.parse_args()
    try:
        install(args.dest, args.dry_run)
    except (OSError, ValueError) as error:
        sys.exit(f"No se completó la instalación. {error}")
