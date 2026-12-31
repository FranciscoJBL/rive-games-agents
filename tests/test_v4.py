"""Casos sintéticos de la rúbrica v4 y el contrato de revisión."""

import json
import subprocess
import sys
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path


CALCULATOR = Path(__file__).resolve().parents[1] / "skills/rive-games/scripts/complejidad.py"
PROFILE = (
    "--modos 1 --acciones 5 --duracion 249 --inventario 57 --detalle 9 3 2 "
    "--arte 1 1 1 1 --mundo 1 4 --personalizacion 1 --historia 1 --ia 5 2"
)


class RubricTests(unittest.TestCase):
    def calculate(self, expected, options="", profile=PROFILE):
        args = [sys.executable, "-B", CALCULATOR, "v4", *profile.split(), *options.split()]
        proc = subprocess.run(args, capture_output=True, encoding="utf-8", timeout=30,
                              cwd=getattr(self, "review_dir", None))
        self.assertEqual(proc.returncode, expected, proc.stdout + proc.stderr)
        return proc.stdout + proc.stderr

    def test_inclusive_thresholds_are_exact_and_modes_are_separate(self):
        output = self.calculate(3, "--min-general 3 --min-ia 5 --min-modos 1")
        self.assertIn("Suma 21 | Divisor 7 | General 3", output)
        self.calculate(1, "--min-general 3.0000000000000001")
        self.calculate(1, "--min-modos 2 --min-modos 1")
        self.calculate(1, "--min-ia 5", PROFILE.replace("--ia 5 2", "--ia 5 1"))

    def test_omitted_axes_and_physical_time(self):
        profile = PROFILE.replace("--duracion 249", "--duracion repetitiva --tiempo 249")
        profile = profile.replace("--historia 1 --ia 5 2", "--historia na --sin-ia")
        output = self.calculate(3, "--min-segundos 249", profile)
        self.assertIn("Suma 13 | Divisor 4 | General 3.25", output)
        self.calculate(2, "--min-ia 1", profile)
        self.calculate(1, "--min-segundos 250", profile)
        self.calculate(2, "--tiempo 248")

    def test_review_requires_matching_version_independence_and_budgets(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.review_dir = Path(tmp)
            path = self.review_dir / "acta.json"
            common = "--version-juego prueba --evidencia contrastada --rendimiento cumple "
            prepare = common + "--preparar-revision acta.json"
            check = common + "--revision acta.json"
            self.calculate(3, prepare)
            self.calculate(2, prepare)
            self.calculate(3, check)
            data = json.loads(path.read_text("utf-8"))
            data["autores"] = ["equipo"]
            self.assertTrue(all(v is None for v in data["sesion"].values()))
            data["sesion"].update(objetivo_s=1200, observado_s=1200, comparable=True,
                                  procesos_residuales=0, cierre_asistido=False)
            for budget in data["presupuestos"].values():
                budget.update(maximo=10, medido=10)
            for role in ("cumplimiento", "motor", "contraste"):
                review = data[role]
                review["agente"] = role
                for key in review:
                    if review[key] == "pendiente":
                        review[key] = "cumple"
                report = self.review_dir / review["informe"]
                report.write_text(f"Versión prueba\nAgente {role}\nCaso sintético de {role}.\n", "utf-8")
            path.write_text(json.dumps(data), "utf-8")
            self.calculate(0, check)
            for field, value, expected in (
                ("sesion.observado_s", 1199.9999, 3),
                ("sesion.comparable", False, 3),
                ("sesion.procesos_residuales", 1, 1),
                ("sesion.cierre_asistido", True, 1),
                ("sesion.objetivo_s", 0, 2),
                ("sesion.procesos_residuales", False, 2),
                ("sesion.comparable", "sí", 2),
                ("cumplimiento.primera_partida", "pendiente", 3),
                ("contraste.estabilidad", "fallo", 1),
                ("contraste.cierre_y_recuperacion", "pendiente", 3),
                ("presupuestos.crecimiento_mib", {"maximo": 0, "medido": 0}, 0),
                ("presupuestos.crecimiento_mib", {"maximo": 8, "medido": 8.001}, 1),
                ("presupuestos.crecimiento_mib", {"maximo": 100, "medido": 50}, 2),
                ("presupuestos.salida_ms", {"maximo": 2000, "medido": 2001}, 1),
                ("presupuestos.salida_ms", {"maximo": 2000, "medido": 0}, 2),
            ):
                with self.subTest(field=field, value=value):
                    case = deepcopy(data)
                    section, name = field.split(".")
                    case[section][name] = value
                    path.write_text(json.dumps(case), "utf-8")
                    self.calculate(expected, check)
            for field in ("sesion", "presupuestos.crecimiento_mib", "presupuestos.salida_ms",
                          "cumplimiento.primera_partida", "contraste.estabilidad"):
                with self.subTest(omitted=field):
                    case = deepcopy(data)
                    if "." in field:
                        section, name = field.split(".")
                        del case[section][name]
                    else:
                        del case[field]
                    path.write_text(json.dumps(case), "utf-8")
                    self.calculate(3, check)
            case = deepcopy(data)
            case["sesion"].update(observado_s=None, procesos_residuales=2)
            path.write_text(json.dumps(case), "utf-8")
            self.calculate(1, check)
            path.write_text(json.dumps(data), "utf-8")
            self.calculate(3, check.replace("prueba", "otra"))
            data["autores"] = ["contraste"]
            path.write_text(json.dumps(data), "utf-8")
            self.calculate(3, check)
            data["autores"] = ["equipo"]
            data["presupuestos"]["cuadro_p95_ms"]["medido"] = 11
            path.write_text(json.dumps(data), "utf-8")
            self.calculate(1, check)
            data["motor"]["informe"] = "../fuera.md"
            path.write_text(json.dumps(data), "utf-8")
            self.calculate(2, check)


if __name__ == "__main__":
    unittest.main()
