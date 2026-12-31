"""Controles estructurales del cierre de Rive. La calidad de la prueba la revisan los agentes."""
import json
from pathlib import Path
from fractions import Fraction
from unicodedata import normalize

ROLES = {
    "cumplimiento": ("requisitos", "experiencia", "primera_partida"),
    "motor": ("diseno", "eficiencia"),
    "contraste": ("medicion", "regresiones", "estabilidad", "cierre_y_recuperacion"),
}
ESTADOS = {"cumple", "fallo", "pendiente"}
PRESUPUESTOS = ("cuadro_p95_ms", "memoria_pico_mib", "crecimiento_mib", "salida_ms")
SESION = ("objetivo_s", "observado_s", "comparable", "procesos_residuales", "cierre_asistido")


def perfil(a, medidas, tiempo, limites):
    """Conserva recuentos crudos. Dos perfiles con la misma media pueden ser distintos."""
    return {
        "rubrica": "4.0", "modos": a.modos, "tiempo": str(tiempo) if tiempo is not None else None,
        "medidas": {k: str(v) for k, v in medidas.items()},
        "inventario": a.inventario, "detalle": a.detalle, "arte": list(map(str, a.arte)),
        "mundo": a.mundo, "ia": a.ia,
        "minimos": {k: str(v) for k, v in limites.items()},
    }


def plantilla(version, datos):
    doc = {"version": version, "perfil": datos, "autores": [], "sesion": dict.fromkeys(SESION),
           "presupuestos": {k: {"maximo": None, "medido": None} for k in PRESUPUESTOS}}
    for rol, criterios in ROLES.items():
        doc[rol] = {"agente": "", "version": version, "informe": rol+".md",
                    **{k: "pendiente" for k in criterios}}
    return doc


def unicos(pares):
    resultado = {}
    for k, v in pares:
        if k in resultado:
            raise ValueError(f"campo duplicado en la revisión ({k})")
        resultado[k] = v
    return resultado


def texto(v):
    if not isinstance(v, str):
        raise ValueError("identificadores y rutas deben ser texto")
    return v.strip()


def identidad(v):
    return normalize("NFC", texto(v).casefold())


def comprobar_sesion(sesion, fallos, pendientes):
    """Los datos ausentes no anulan un fallo observado en la misma entrega."""
    if not isinstance(sesion, dict):
        raise ValueError("sesion debe ser un objeto")
    tiempos = {}
    for k in SESION:
        v = sesion.get(k)
        if v is None:
            pendientes.append(f"falta sesion.{k}")
        elif k in ("objetivo_s", "observado_s"):
            try:
                segundos = Fraction(str(v))
            except (ValueError, ZeroDivisionError, OverflowError):
                raise ValueError(f"segundos inválidos en sesion.{k}") from None
            if segundos < 0 or (k == "objetivo_s" and segundos == 0):
                raise ValueError(f"duración fuera de rango en sesion.{k}")
            tiempos[k] = segundos
        elif k == "procesos_residuales":
            if type(v) is not int or v < 0:
                raise ValueError("procesos_residuales debe ser un entero no negativo")
            if v:
                fallos.append(f"quedan {v} procesos propios tras el cierre")
        elif type(v) is not bool:
            raise ValueError(f"se esperaba un booleano en sesion.{k}")
        elif k == "comparable" and not v:
            pendientes.append("la sesión carece de tramos comparables")
        elif k == "cierre_asistido" and v:
            fallos.append("el cierre ordinario necesitó intervención")
    if len(tiempos) == 2 and tiempos["observado_s"] < tiempos["objetivo_s"]:
        pendientes.append("sesión más corta que la prevista")


def comprobar(doc, version, datos, ruta):
    if not isinstance(doc, dict):
        raise ValueError("se esperaba un objeto JSON")
    fallos, pendientes = [], []
    if doc.get("version") != version or doc.get("perfil") != datos:
        print("Revisión pendiente · versión, medidas o mínimos distintos. Reabrir la revisión y contrastar los riesgos anteriores.")
        return "pendiente"
    autores = doc.get("autores", [])
    if not isinstance(autores, list):
        raise ValueError("autores debe ser una lista de identificadores")
    ids = {identidad(a) for a in autores}
    if not ids or "" in ids:
        pendientes.append("faltan autores de lo evaluado")
    revisores, informes = set(), set()
    for rol, criterios in ROLES.items():
        fila = doc.get(rol, {})
        if not isinstance(fila, dict):
            raise ValueError(f"dictamen inválido de {rol}")
        agente = identidad(fila.get("agente", ""))
        vigente = fila.get("version") == version
        if not agente or not vigente:
            pendientes.append(f"{rol} sin responsable o sin versión vigente")
        if agente and (agente in revisores or (rol != "motor" and agente in ids)):
            pendientes.append(f"falta independencia en {rol}")
        revisores.add(agente)
        nombre = texto(fila.get("informe", ""))
        rel = Path(nombre)
        if rel.anchor or ".." in rel.parts or ":" in nombre:
            raise ValueError("usa informes locales relativos dentro del directorio de revisión")
        informe = (ruta.parent / rel).resolve()
        if not informe.is_relative_to(ruta.parent) or informe == ruta:
            raise ValueError("el informe debe estar dentro de la carpeta de revisión y ser distinto del acta")
        if not informe.is_file() or informe.suffix.lower() not in (".md", ".txt") or informe.stat().st_size > 2_000_000:
            pendientes.append(f"falta informe breve de {rol}")
        else:
            lineas = [ln.strip() for ln in informe.read_text("utf-8-sig").splitlines() if ln.strip()]
            if (len(lineas) < 2 or lineas[0] != f"Versión {version}"
                    or identidad(lineas[1]) != f"agente {agente}"):
                pendientes.append(f"identificación del informe no coincide en {rol}")
            contenido = " ".join(" ".join(lineas[2:]).split()).casefold()
            if not contenido or contenido in informes:
                pendientes.append(f"informe vacío o repetido en {rol}")
            informes.add(contenido)
        for k in criterios:
            estado = fila.get(k, "pendiente")
            if not isinstance(estado, str) or estado not in ESTADOS:
                raise ValueError(f"estado desconocido en {rol}.{k}")
            if vigente and estado != "cumple":
                (fallos if estado == "fallo" else pendientes).append(f"{rol}.{k}")

    # Límites superiores por equipo y escena acordados antes de implementar.
    costes = doc.get("presupuestos", {})
    if not isinstance(costes, dict):
        raise ValueError("presupuestos debe ser un objeto")
    comprobar_sesion(doc.get("sesion", {}), fallos, pendientes)
    mediciones = {}
    for nombre in PRESUPUESTOS:
        if nombre not in costes:
            pendientes.append(f"falta presupuesto medido de {nombre}")
    for nombre, par in costes.items():
        if not isinstance(par, dict) or not nombre.strip():
            raise ValueError("presupuesto inválido")
        if par.get("maximo") is None or par.get("medido") is None:
            pendientes.append(f"{nombre} sin límite o medición")
            continue
        try:
            limite, valor = (Fraction(str(par[k])) for k in ("maximo", "medido"))
        except (ValueError, ZeroDivisionError, OverflowError):
            raise ValueError(f"medición inválida en {nombre}") from None
        if (limite < 0 or (limite == 0 and nombre != "crecimiento_mib") or valor < 0
                or (valor == 0 and nombre in ("cuadro_p95_ms", "memoria_pico_mib", "salida_ms"))):
            raise ValueError(f"rango de medición inválido en {nombre}")
        mediciones[nombre] = valor
        if valor > limite:
            fallos.append(f"{nombre} {par['medido']} > {par['maximo']}")
    if ("memoria_pico_mib" in mediciones
            and mediciones.get("crecimiento_mib", 0) > mediciones["memoria_pico_mib"]):
        raise ValueError("el crecimiento de memoria no puede superar el pico de la misma serie")
    if fallos:
        print("Revisión fallida · " + " | ".join(fallos))
    if pendientes:
        print("Revisión pendiente · " + " | ".join(pendientes))
    if not fallos and not pendientes:
        print("Cierre documentado para la versión indicada. La herramienta no autentica autores ni valida el contenido de sus informes.")
    return "fallo" if fallos else "pendiente" if pendientes else "cumple"


def revisar(a, medidas, tiempo, limites):
    if not (a.revision or a.preparar_revision):
        print("Sin revisión de cumplimiento, motor y contraste independiente.")
        return "pendiente"
    version = texto(a.version_juego or "")
    if not version:
        raise ValueError("indica --version-juego con la identificación exacta de la entrega")
    datos = perfil(a, medidas, tiempo, limites)
    if a.preparar_revision:
        doc = plantilla(version, datos)
        with Path(a.preparar_revision).open("x", encoding="utf8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print("Plantilla creada sin dictámenes aprobados.")
        return "pendiente"
    ruta = Path(a.revision).resolve()
    if not ruta.is_file():
        print("Revisión pendiente · falta el acta de esta entrega.")
        return "pendiente"
    doc = json.loads(ruta.read_text("utf-8-sig"), object_pairs_hook=unicos, parse_float=str)
    return comprobar(doc, version, datos, ruta)
