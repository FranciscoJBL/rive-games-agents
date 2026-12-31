"""Comprueba la distribución local de skills sin ejecutar sus scripts."""

import json
import re
import stat
import sys
from pathlib import Path, PurePosixPath
from posixpath import normpath
from urllib.parse import unquote, urlsplit


SOURCE = Path(__file__).absolute().parents[1] / "skills"
NAMES = {
    "rive-3d", "rive-ai", "rive-atmosphere", "rive-compliance", "rive-copy",
    "rive-engine", "rive-gameplay", "rive-games", "rive-onboarding",
    "rive-runtime", "rive-ui", "rive-ux",
}
REQUIRED = {f"{name}/{file}" for name in NAMES for file in ("SKILL.md", "agents/openai.yaml")}
REQUIRED.update({"rive-games/scripts/aceptacion.py", "rive-games/scripts/complejidad.py"})
NOTE = re.compile(r"references/(?:[a-z0-9][a-z0-9_-]*/)*[a-z0-9][a-z0-9_-]*\.md")


def inspect_path(path):
    """lstat también identifica las uniones y otros puntos de reanálisis de Windows."""
    info = path.lstat()
    reparse = getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
    if stat.S_ISLNK(info.st_mode) or reparse:
        raise ValueError(f"Enlace o punto de reanálisis prohibido en {path}")
    return info.st_mode


def check_parents(path):
    for entry in (*reversed(path.parents), path):
        try:
            mode = inspect_path(entry)
        except FileNotFoundError:
            break
        if not stat.S_ISDIR(mode):
            raise ValueError(f"Se esperaba una carpeta en {entry}")


def files(root, folder):
    for entry in sorted(folder.iterdir()):
        mode = inspect_path(entry)
        if entry.name in {"__pycache__", ".DS_Store", "Thumbs.db"}:
            continue
        rel = entry.relative_to(root)
        name, *parts = rel.parts
        key = rel.as_posix()
        if name in NAMES:
            allowed_dir = (
                not parts or parts == ["agents"] or parts[0] == "references"
                or (name == "rive-games" and parts == ["scripts"])
            )
            if stat.S_ISDIR(mode) and allowed_dir:
                yield from files(root, entry)
                continue
            if stat.S_ISREG(mode) and (key in REQUIRED or NOTE.fullmatch("/".join(parts))):
                yield key, entry.read_bytes()
                continue
        raise ValueError(f"Entrada fuera de la lista de distribución en {key}")


def check_header(key, text):
    # Este repositorio usa solo dos campos de texto de una línea, sin YAML anidado.
    lines = text.splitlines()
    if len(lines) < 5 or lines[0] != "---" or lines[3] != "---" or not any(s.strip() for s in lines[4:]):
        raise ValueError(f"Cabecera o instrucciones ausentes en {key}")
    fields = {}
    for line in lines[1:3]:
        field, sep, value = line.partition(": ")
        value = value.strip()
        if not sep or not value:
            raise ValueError(f"Campo de cabecera inválido en {key}")
        if value.startswith('"'):
            value = json.loads(value)
        elif (not value[0].isalpha() or value.endswith(":") or ": " in value or " #" in value
              or value.lower() in {"true", "false", "null", "yes", "no", "on", "off"}):
            raise ValueError(f"Usa comillas dobles para este campo en {key}")
        fields[field] = value
    if fields.get("name") != key.split("/")[0]:
        raise ValueError(f"El nombre no coincide con la carpeta de {key}")
    description = fields.get("description", "")
    if not 1 <= len(description.strip()) <= 1024 or "<" in description or ">" in description:
        raise ValueError(f"Descripción inválida en {key}")


def links(key, text):
    for match in re.finditer(r"\]\(([^)]+)\)", text):
        destination = match[1].strip()
        parsed = urlsplit(destination)
        if parsed.scheme in {"https", "http", "mailto"}:
            continue
        if not parsed.path and destination.startswith("#"):
            continue
        path = unquote(parsed.path)
        if parsed.scheme or parsed.netloc or path.startswith("/") or "\\" in path:
            raise ValueError(f"Ruta no portátil en {key} → {destination}")
        yield normpath(str(PurePosixPath(key).parent / path))


def validate(root=SOURCE):
    root = root.absolute()
    check_parents(root)
    bundle = dict(files(root, root))
    missing = REQUIRED - bundle.keys()
    if missing:
        raise ValueError("Faltan archivos requeridos en " + ", ".join(sorted(missing)))
    reachable = set(REQUIRED)
    pending = list(sorted(REQUIRED))
    while pending:
        key = pending.pop()
        text = bundle[key].decode("utf-8")
        if not text.strip():
            raise ValueError(f"Archivo vacío en {key}")
        if key.endswith("/SKILL.md"):
            check_header(key, text)
        if key.endswith(".yaml"):
            name = key.split("/")[0]
            if not re.search(rf"(?m)^  default_prompt: .*\${name}(?![\w-])", text):
                raise ValueError(f"El prompt no invoca su skill en {key}")
        unknown = set(re.findall(r"\$(rive-[a-z0-9-]+)", text)) - NAMES
        if unknown:
            raise ValueError(f"Skill desconocida en {key} → {sorted(unknown)}")
        if key.endswith(".md"):
            for target in links(key, text):
                if target not in bundle:
                    raise ValueError(f"Enlace local roto en {key} → {target}")
                if target not in reachable:
                    pending.append(target)
                    reachable.add(target)
    extra = bundle.keys() - reachable
    if extra:
        raise ValueError("Notas sin enlazar en " + ", ".join(sorted(extra)))
    return bundle


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        result = validate()
    except (ValueError, OSError) as error:
        sys.exit(f"Error de validación. {error}")
    print(f"Distribución válida con {len(NAMES)} skills y {len(result)} archivos.")
