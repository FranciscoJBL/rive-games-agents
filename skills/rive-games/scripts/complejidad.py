"""Calcula la complejidad de un juego y comprueba sus mínimos inclusivos."""

import argparse
import re
import sys
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction
from math import prod
from typing import NamedTuple


class Eje(NamedTuple):
    nombre: str
    base: int
    referencia: int
    unidad: str
    pasos_por_unidad: int

    def unidad_para(self, singular):
        if not singular:
            return self.unidad
        return {"acciones": "acción", "detalles visuales": "detalle visual"}.get(
            self.unidad, self.unidad.replace("unidades", "unidad")
        )


EJES = {
    "acciones": Eje("Acciones", 5, 5, "acciones", 1),
    "duracion": Eje("Duración", 2, 249, "s activos", 0),
    "graficos": Eje("Gráficos", 8, 108, "detalles visuales", 1),
    "mundo": Eje("Mundo", 2, 2, "unidades de mundo", 16),
    "personalizacion": Eje("Personalización", 1, 1, "unidades de personalización", 1),
    "historia": Eje("Historia", 1, 1, "unidades de historia", 2),
    "ia": Eje("IA", 5, 5, "unidades de IA", 1),
}
COMUNES = tuple(k for k in EJES if k != "ia")


def numero(texto):
    """Lee únicamente literales no negativos y conserva todos sus dígitos."""
    if re.fullmatch(r"[+]?[0-9]+/[0-9]+", texto):
        p, q = (int(Decimal(parte)) for parte in texto.split("/"))
        if q:
            return Fraction(p, q)
    elif re.fullmatch(r"[+]?(?:[0-9]+(?:[.,][0-9]*)?|[.,][0-9]+)", texto):
        return Fraction(Decimal(texto.replace(",", ".")))
    raise argparse.ArgumentTypeError(
        "se requiere un entero, decimal o fracción p/q no negativos con q > 0"
    )


def mostrar(valor):
    """Mantén la fracción exacta si cuatro decimales no bastan."""
    unidades, resto = divmod(valor.numerator * 10000, valor.denominator)
    entero, decimales = divmod(unidades, 10000)
    decimal = f"{Decimal(entero)}.{decimales:04d}"
    if not resto:
        return decimal.rstrip("0").rstrip(".")
    exacto = f"{Decimal(valor.numerator)}/{Decimal(valor.denominator)}"
    return f"{decimal}… ({exacto})" if unidades else exacto


def a_decimal(valor):
    return Decimal(valor.numerator) / Decimal(valor.denominator)


def potencia(razon, base):
    """Devuelve k si la razón es exactamente base**k, con k entero no negativo."""
    if razon.denominator != 1:
        return None
    n, k = razon.numerator, 0
    while n > 1 and n % base == 0:
        n //= base
        k += 1
    return k if n == 1 else None


class Puntos(NamedTuple):
    """Parte racional + log2(binaria) + 10 log10(decimal)."""
    fijo: Fraction
    binaria: Fraction = Fraction(1)
    decimal: Fraction = Fraction(1)

    def reducir(self):
        b, d = potencia(self.binaria, 2), potencia(self.decimal, 10)
        return Puntos(self.fijo + (b or 0) + 10 * (d or 0),
                      self.binaria if b is None else Fraction(1),
                      self.decimal if d is None else Fraction(1))

    def cota_log(self, precision, superior):
        """Acota los logaritmos con operaciones dirigidas y ln redondeado al más cercano."""
        with localcontext() as ctx:
            ctx.prec = precision
            ctx.rounding = ROUND_CEILING if superior else ROUND_FLOOR
            total = Decimal(0)
            for razon, base, peso in ((self.binaria, 2, 1), (self.decimal, 10, 10)):
                if razon == 1:
                    continue
                delta = razon - 1
                if delta < Fraction(1, 10 ** (precision // 2)):
                    # Evita cancelar cantidades diminutas. x/(1+x) ≤ ln(1+x) ≤ x.
                    ln = a_decimal(delta if superior else delta / razon)
                else:
                    ln = a_decimal(razon).ln()
                    ln = ln.next_plus() if superior else ln.next_minus()
                divisor = Decimal(base).ln()
                divisor = divisor.next_minus() if superior else divisor.next_plus()
                total += peso * ln / divisor
            return total

    def comparar(self, minimo):
        """Compara con un racional sin usar el valor redondeado de la pantalla."""
        diferencia = minimo - self.fijo
        if self.binaria == self.decimal == 1:
            return (diferencia < 0) - (diferencia > 0)
        if diferencia <= 0:
            return 1
        precision = 32
        while True:
            if self.cota_log(precision, False) > diferencia:
                return 1
            if self.cota_log(precision, True) < diferencia:
                return -1
            precision *= 2

    def texto(self, divisor=1):
        if self.binaria == self.decimal == 1:
            return mostrar(self.fijo / divisor)
        valor = (a_decimal(self.fijo) + self.cota_log(32, False)) / divisor
        return f"≈ {valor:.14g}"


def puntuar(eje, cantidad):
    razon = cantidad / eje.referencia
    if razon <= 1:
        return Puntos(Fraction(0), binaria=(1 + razon) ** eje.base).reducir()
    return Puntos(Fraction(eje.base), decimal=razon).reducir()


# v2.1. La nave y el muelle del ejemplo de gestión fijan la profundidad de los dos focos jugables.
# El faro fija la de la referencia secundaria. Las comparaciones son exactas.
REFERENCIAS_DETALLE = (7, 7, 4)


def graficos_revisados(inventario, detalles, acabado):
    eje = EJES["graficos"]
    relacion = min(Fraction(n, ref) for n, ref in zip(detalles, REFERENCIAS_DETALLE))
    equivalente = eje.referencia * relacion
    aspectos = sorted(acabado)
    calidad = min(aspectos[1], aspectos[0] + 1)
    cantidad = puntuar(eje, min(inventario, equivalente))
    valor = Puntos(calidad) if cantidad.comparar(calidad) > 0 else cantidad
    return valor, puntuar(eje, inventario), puntuar(eje, equivalente), calidad


def sumar(valores):
    # Agrupar antes de evaluar detecta igualdades como log10(2) + log10(5) = 1.
    return Puntos(sum(p.fijo for p in valores), prod(p.binaria for p in valores),
                  prod(p.decimal for p in valores)).reducir()


def condicion_ia(eje, minimo=None):
    if eje != EJES["ia"]:
        return ""
    if minimo is None:
        return ". Si N es el mínimo entero, exige T ≥ N y D ≥ piso(N/2)"
    return f". Exige T ≥ {minimo} y D ≥ {minimo // 2}"


def objetivo(eje, puntos):
    """Invierte la escala e indica el primer múltiplo válido para cantidades discretas."""
    b, r, paso = eje.base, eje.referencia, eje.pasos_por_unidad
    if puntos == 0:
        return f"0 {eje.unidad}" + condicion_ia(eje, 0)
    bajo = puntos < b
    exponente = puntos / b if bajo else (puntos - b) / 10
    if exponente.denominator == 1:
        k = exponente.numerator
        exacto = str(r * 10**k) if k <= 20 else f"{r} × 10^{Decimal(k)}"
        return f"{exacto} {eje.unidad_para(r == 1 and k == 0)}" + condicion_ia(eje, r * 10**k if k <= 20 else None)

    fraccion = f"{Decimal(exponente.numerator)}/{Decimal(exponente.denominator)}"
    formula = f"{r} × (2^({fraccion}) − 1)" if bajo else f"{r} × 10^({fraccion})"
    if exponente > 1000:
        # Evita materializar cifras gigantes. La expresión sigue siendo exacta.
        if paso:
            formula = f"techo({paso} × {formula}) / {paso}"
        return f"{formula} {eje.unidad}" + condicion_ia(eje)
    with localcontext() as ctx:
        ctx.prec = 48
        x = a_decimal(exponente) * Decimal(2 if bajo else 10).ln()
        if bajo:
            cantidad = r * (x if x < Decimal("1e-24") else x.exp() - 1)
        else:
            cantidad = r * x.exp()
        umbral = f"{formula} {eje.unidad} (≈ {cantidad:.14g})"
        if not paso:
            return umbral
        if cantidad.adjusted() > 30:
            return f"{umbral}. Mínimo discreto = techo({paso} × {formula}) / {paso}" + condicion_ia(eje)
        # La aproximación solo localiza al candidato. Comprueba ambos lados del salto.
        n = int(cantidad * paso)
        while puntuar(eje, Fraction(n, paso)).comparar(puntos) < 0:
            n += 1
        while n and puntuar(eje, Fraction(n - 1, paso)).comparar(puntos) >= 0:
            n -= 1
        if eje.nombre == "Mundo":
            n = max(n, paso)  # Los elementos del mundo requieren al menos una zona.
        minimo = Fraction(n, paso)
        return f"{umbral}. Mínimo discreto = {mostrar(minimo)} {eje.unidad_para(minimo == 1)}" + condicion_ia(eje, n)


def main_historico():
    parser = argparse.ArgumentParser(
        description=__doc__ + " Usa seis valores comunes. En v3.0 añade --ia T D en medidas, "
                    "--puntos-ia N en puntos o --sin-ia cuando no corresponda. "
                    "Sin esa declaración se reproduce la escala histórica de seis ejes. "
                    "Se admiten enteros, decimales con punto o coma y fracciones p/q no negativos. "
                    "≈ indica aproximación y … truncamiento a cuatro decimales.",
        epilog="Ejemplos\n%(prog)s --medidas 5 249 108 2 1 0 --detalle 7 7 4 --acabado 8 8 8 8 8 --sin-ia --min-general 3\n"
               "%(prog)s --medidas 10 249 136 5 3 2 --detalle 9 9 6 --acabado 9 9 9 9 8 --ia 5 2 --min-ia 5\n"
               "%(prog)s --objetivo ia 8",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        allow_abbrev=False, add_help=False,
    )
    parser.add_argument("-h", "--help", action="help", help="mostrar esta ayuda")
    parser.add_argument("--detalle", type=numero, nargs=3, metavar=("PRINCIPAL","CONTRAPARTE","ENTORNO"),
                        help="v2.1, detalles propios de tres muestras fijadas antes de la revisión")
    parser.add_argument("--acabado", type=numero, nargs=5, metavar=("FORMA","MATERIAL","ESPACIO","MOVIMIENTO","LECTURA"),
                        help="v2.1, cinco niveles enteros de acabado auditados contra las referencias")
    parser.add_argument("--historico-v2", action="store_true",
                        help="reproducir mediciones anteriores al criterio de detalle y acabado")
    ia = parser.add_mutually_exclusive_group()
    ia.add_argument("--ia", type=numero, nargs=2, metavar=("T", "D"),
                    help="familias de decisión acreditadas y subconjunto adaptativo, solo con --medidas")
    ia.add_argument("--puntos-ia", type=numero, metavar="N", help="nota exacta de IA ya acreditada, solo en puntos")
    ia.add_argument("--sin-ia", action="store_true", help="sin autonomía prevista, presente ni solicitada")
    for eje in COMUNES:
        parser.add_argument(eje, type=numero, nargs="?")
    modo = parser.add_mutually_exclusive_group()
    modo.add_argument("--medidas", action="store_true",
                      help="convertir acciones, segundos, detalles visuales, mundo (pasos de 1/16, "
                           "0 o ≥ 1), personalización e historia (pasos de 1/2) a puntos")
    modo.add_argument("--segundos", action="store_true", help="convertir solo la segunda posición desde segundos")
    modo.add_argument("--objetivo", nargs=2, metavar=("EJE", "PUNTOS"),
                       help="calcular la cantidad mínima para un eje, sin otros argumentos")
    for clave in ("general", *EJES, "segundos"):
        parser.add_argument("--min-" + clave, type=numero, action="append", metavar="N",
                            help="mínimo en segundos activos" if clave == "segundos" else "mínimo en puntos")
    args = vars(parser.parse_intermixed_args())
    detalle, acabado, historico = (args[k] for k in ("detalle", "acabado", "historico_v2"))
    if (detalle or acabado or historico) and not args["medidas"]:
        parser.error("la revisión gráfica se aplica en modo --medidas")
    if historico and (detalle or acabado):
        parser.error("la reproducción histórica no admite la revisión gráfica de v2.1")
    minimos = {k[4:]: max(v) for k, v in args.items() if k.startswith("min_") and v}
    entradas = {eje: args[eje] for eje in COMUNES}
    ia_medida = args["ia"]
    ia_puntos = args["puntos_ia"]
    tiene_ia = ia_medida is not None or ia_puntos is not None
    declara_ia = tiene_ia or args["sin_ia"]
    if (historico or args["objetivo"]) and declara_ia:
        parser.error("no combines datos de IA ni --sin-ia con --historico-v2 o --objetivo")
    if "ia" in minimos and not tiene_ia:
        parser.error("un mínimo de IA exige un valor evaluado, incluso si es cero")
    if args["objetivo"]:
        clave, texto = args["objetivo"]
        if clave not in EJES or minimos or any(v is not None for v in entradas.values()):
            parser.error("usa --objetivo EJE PUNTOS por separado con uno de los siete ejes")
        try:
            puntos = numero(texto)
        except argparse.ArgumentTypeError as error:
            parser.error(str(error))
        eje = EJES[clave]
        unidad = "punto" if puntos == 1 else "puntos"
        print(f"{eje.nombre} ≥ {mostrar(puntos)} {unidad} requiere ≥ {objetivo(eje, puntos)}.")
        if clave == "graficos":
            print("v2.1 · Además del inventario, mínimos de detalle y acabado:")
            for rol, ref in zip(("Principal", "Contraparte", "Entorno"), REFERENCIAS_DETALLE):
                print(f"  {rol}: {objetivo(eje._replace(referencia=ref), puntos)}")
            nivel = -(-puntos.numerator // puntos.denominator)
            print(f"  Acabado: al menos 4 aspectos ≥ {nivel} y el restante ≥ {max(0,nivel-1)}.")
        if clave == "ia":
            print("T cuenta familias de decisión verificadas. D cuenta las que además se adaptan a un segundo factor independiente.")
        return 0
    if None in entradas.values():
        parser.error("se requieren los seis valores o --objetivo EJE PUNTOS")
    if ia_medida is not None:
        if not args["medidas"]:
            parser.error("--ia T D exige --medidas. Para puntuaciones exactas usa --puntos-ia N")
        t, d = ia_medida
        if t.denominator != 1 or d.denominator != 1 or d > t:
            parser.error("IA exige enteros con 0 ≤ D ≤ T")
        entradas["ia"] = min(t, 1 + 2 * d)
    if ia_puntos is not None:
        if args["medidas"]:
            parser.error("--medidas requiere los recuentos --ia T D o --sin-ia")
        entradas["ia"] = ia_puntos
    if args["medidas"]:
        if not historico and (not detalle or not acabado):
            parser.error("v2.1 requiere --detalle A B C y --acabado F M E A L. Para datos históricos usa --historico-v2.")
        if not historico and any(n.denominator != 1 for n in detalle + acabado):
            parser.error("los detalles y las evaluaciones de acabado deben ser enteros")
        if not historico and sum(detalle) > entradas["graficos"]:
            parser.error("los detalles de las tres muestras deben estar deduplicados dentro del inventario")
        for clave, cantidad in entradas.items():
            paso = EJES[clave].pasos_por_unidad
            if paso and (cantidad * paso).denominator != 1:
                parser.error(f"{clave} requiere múltiplos de {mostrar(Fraction(1, paso))}")
        if 0 < entradas["mundo"] < 1:
            parser.error("mundo requiere 0 o al menos una zona")

    puntos = {k: puntuar(EJES[k], q) if args["medidas"] or (args["segundos"] and k == "duracion")
              else Puntos(q) for k, q in entradas.items()}
    if detalle:
        puntos["graficos"], alcance, profundidad, calidad = graficos_revisados(entradas["graficos"], detalle, acabado)
        print(f"Gráficos v2.1 · Inventario {alcance.texto()} | Detalle {profundidad.texto()} | Acabado {mostrar(calidad)}")
    total = sumar(puntos.values())
    if ia_medida is not None:
        print(f"IA v3.0 · T {mostrar(t)} | D {mostrar(d)} | Cantidad efectiva {mostrar(entradas['ia'])}")
    if args["sin_ia"]:
        print("IA v3.0 · No aplica. Media de seis ejes.")
    elif tiene_ia:
        print("v3.0 · Media de siete ejes.")
    else:
        print("Histórico · Seis ejes sin evaluación de IA. Para entregas v3.0 declara IA o --sin-ia.")
    print(" | ".join(f"{EJES[k].nombre} {p.texto()}" for k, p in puntos.items()))
    print(f"Suma {total.texto()} | General {total.texto(len(puntos))}")

    segundos = minimos.pop("segundos", None)
    incumple = False
    for clave, limite in minimos.items():
        if clave == "duracion":
            unidad = "punto" if limite == 1 else "puntos"
            print(f"Duración mínima de {mostrar(limite)} {unidad} equivale a {objetivo(EJES[clave], limite)}.")
        if clave == "general":
            resultado = total.comparar(limite * len(puntos))
        else:
            resultado = puntos[clave].comparar(limite)
        if resultado < 0:
            nombre = EJES[clave].nombre if clave in EJES else "General"
            print(f"{nombre} por debajo del mínimo de {mostrar(limite)}.")
            incumple = True
    if minimos:
        print("No cumple todos los mínimos de puntuación indicados." if incumple
              else "Cumple los mínimos de puntuación indicados.")
    if segundos is not None:
        if args["medidas"] or args["segundos"]:
            cumple = entradas["duracion"] >= segundos
        else:
            cumple = puntuar(EJES["duracion"], segundos).comparar(entradas["duracion"]) <= 0
        print(("Cumple" if cumple else "No cumple") + f" el mínimo de {mostrar(segundos)} s activos.")
        incumple |= not cumple
    return int(incumple)


# v4. Las medidas acreditadas se separan del inventario técnico y del tiempo bruto.
V4 = dict(EJES)
V4["graficos"] = Eje("Gráficos", 5, 1, "veces la referencia visual", 0)
V4["mundo"] = Eje("Mundo", 2, 2, "unidades de mundo", 4)
V4["personalizacion"] = Eje("Personalización", 1, 1, "familias elegibles", 1)
FOCOS = (9, 3, 2)
ASPECTOS = ("Dirección", "Acabado", "Lectura", "Movimiento")


def entero(texto):
    n = numero(texto)
    if n.denominator != 1:
        raise argparse.ArgumentTypeError("se necesita un recuento entero")
    return n.numerator


def banda(texto):
    n = numero(texto)
    if n == 0 or (potencia(n, 2) is not None or potencia(1/n, 2) is not None):
        return n
    raise argparse.ArgumentTypeError("la banda debe ser 0 o una potencia de 2, por ejemplo 1/2, 1, 2, 4")


def meta_v4(clave, texto):
    s = numero(texto)
    if clave == "modos":
        print(f"Modos ≥ {max(1, -(-s.numerator // s.denominator))} distintos. Fuera de la media.")
        return
    if clave not in V4:
        raise argparse.ArgumentTypeError("elige un eje o modos")
    eje = V4[clave]
    print(f"{eje.nombre} ≥ {mostrar(s)} puntos requiere {objetivo(eje, s)}.")
    if clave == "graficos":
        for rol, ref in zip(("Inventario", "Foco", "Contraparte", "Entorno"), (57, *FOCOS)):
            print(f"  {rol} ≥ {objetivo(eje._replace(referencia=ref, pasos_por_unidad=1, unidad='unidades'), s)}")
        if s and s <= 1000:
            nivel = Fraction(1)
            while puntuar(eje, nivel).comparar(s) < 0:
                nivel *= 2
            while puntuar(eje, nivel / 2).comparar(s) >= 0:
                nivel /= 2
            print(f"  Cada aspecto de arte requiere una banda ≥ {mostrar(nivel)}.")
        elif s:
            print("  Cada aspecto requiere la primera potencia de dos que alcance la razón indicada.")
    if clave == "duracion":
        print("Solo cuentan segundos con progresión. Comprueba por separado el tiempo físico solicitado.")


def brecha(valor, limite, divisor=1):
    """Solo para presentar una diferencia positiva que ya se comprobó sin redondear."""
    fijo = limite * divisor - valor.fijo
    if valor.binaria == valor.decimal == 1:
        return mostrar(fijo / divisor)
    precision = 32
    while True:
        with localcontext() as ctx:
            ctx.prec = precision
            minimo = a_decimal(fijo) - valor.cota_log(precision, True)
            maximo = a_decimal(fijo) - valor.cota_log(precision, False)
            if minimo > 0 and maximo - minimo < minimo * Decimal("1e-12"):
                return f"≈ {minimo/divisor:.12g}"
        precision *= 2


def evaluar_v4(a, parser):
    if a.modos < 1:
        parser.error("un juego requiere al menos un modo")
    z, n = a.mundo
    if not z and n:
        parser.error("los lugares interactivos requieren un espacio jugable")
    if sum(a.detalle) > a.inventario:
        parser.error("los detalles deben estar deduplicados dentro del inventario")
    incompatibles = []
    if a.min_historia and a.historia == "na":
        incompatibles.append("historia")
    if a.min_ia and a.sin_ia:
        incompatibles.append("ia")
    if incompatibles:
        parser.error("no se pueden omitir ejes exigidos (" + ", ".join(incompatibles)
                     + "). Si se comprobó la ausencia usa cero. Si faltan pruebas deja la media pendiente.")
    razon = min(Fraction(a.inventario, 57), *(Fraction(x, r) for x, r in zip(a.detalle, FOCOS)), *a.arte)
    medidas = {"acciones": Fraction(a.acciones), "graficos": razon,
               "mundo": Fraction(z) + Fraction(n, 4), "personalizacion": Fraction(a.personalizacion)}
    omitidos = {}
    tiempo = a.tiempo
    if a.duracion == "repetitiva":
        omitidos["duracion"] = "bucle repetitivo"
    else:
        medidas["duracion"] = numero(a.duracion)
        if tiempo is None:
            tiempo = medidas["duracion"]
        if medidas["duracion"] > tiempo:
            parser.error("la duración acreditada supera el tiempo activo")
    if a.historia == "na":
        omitidos["historia"] = "sin trama aplicable"
    else:
        medidas["historia"] = numero(a.historia)
        if (2 * medidas["historia"]).denominator != 1:
            parser.error("historia requiere unidades o medias unidades")
    if a.sin_ia:
        omitidos["ia"] = "sin autonomía aplicable"
    else:
        t, d = a.ia
        if d > t:
            parser.error("D no puede superar a T")
        medidas["ia"] = Fraction(min(t, 1 + 2*d))
    notas = {k: puntuar(e, medidas[k]) for k, e in V4.items() if k in medidas}
    suma = sumar(notas.values())
    divisor = len(notas)
    limites = {k[4:]: max(v) for k, v in vars(a).items() if k.startswith("min_") and v}
    problemas = []
    print(f"v4.0 · Modos {a.modos} (fuera de la media) · Tiempo activo " +
          ("sin medir" if tiempo is None else mostrar(tiempo) + " s"))
    print("Arte · " + " | ".join(f"{k} ×{mostrar(x)}" for k, x in zip(ASPECTOS, a.arte)))
    for k, e in V4.items():
        if k in notas:
            extra = f", T={t}, D={d}" if k == "ia" else ""
            print(f"{e.nombre} {notas[k].texto()} (q={mostrar(medidas[k])}{extra})")
        else:
            print(f"{e.nombre} N/A ({omitidos[k]})")
    print(f"Suma {suma.texto()} | Divisor {divisor} | General {suma.texto(divisor)}")
    for k, limite in limites.items():
        denominador = 1
        if k == "general":
            valor, denominador = suma, divisor
        elif k == "modos":
            valor = Puntos(Fraction(a.modos))
        elif k == "segundos":
            if tiempo is None:
                print(f"segundos ≥ {mostrar(limite)} · pendiente de medir")
                continue
            valor = Puntos(tiempo)
        elif k not in notas:
            print(f"{k} ≥ {mostrar(limite)} · NO cumple (sin progresión acreditable)")
            problemas.append(k)
            continue
        else:
            valor = notas[k]
        cumple = valor.comparar(limite * denominador) >= 0
        estado = "cumple"
        if not cumple:
            problemas.append(k)
            estado = "NO cumple · brecha " + brecha(valor, limite, denominador)
        print(f"{k} ≥ {mostrar(limite)} · {estado}")
    print(f"Evidencia {a.evidencia} · Rendimiento {a.rendimiento}")
    from aceptacion import revisar
    try:
        cierre = revisar(a, medidas, tiempo, limites)
    except (ValueError, OSError) as exc:
        parser.error(f"revisión inválida. {exc}")
    if problemas or a.rendimiento == "fallo" or cierre == "fallo":
        print("No aceptado.")
        return 1
    if a.evidencia == "provisional" or a.rendimiento == "pendiente" or tiempo is None or cierre != "cumple":
        print("Evaluación provisional. Aceptación pendiente.")
        return 3
    print("Mínimos y controles de cierre satisfechos según los datos e informes declarados.")
    return 0


def main_v4(argv):
    p = argparse.ArgumentParser(description="Rive v4.0 · Solo decisiones y efectos acreditados en juego. "
        "Se aceptan decimales y fracciones. Los modos se informan fuera de la media.", allow_abbrev=False)
    p.add_argument("--modos", type=entero, required=True, help="número de modos, al menos uno")
    p.add_argument("--acciones", type=entero, required=True)
    p.add_argument("--duracion", required=True, help="segundos con progresión o 'repetitiva'")
    p.add_argument("--tiempo", type=numero, help="segundos activos totales, incluso si se repite el bucle")
    p.add_argument("--inventario", type=entero, required=True, help="alcance visual deduplicado")
    p.add_argument("--detalle", type=entero, required=True, nargs=3, metavar=("FOCO","CONTRAPARTE","ENTORNO"))
    p.add_argument("--arte", type=banda, required=True, nargs=4, metavar=("DIRECCION","ACABADO","LECTURA","MOVIMIENTO"),
                   help="bandas comparadas con referencia, p. ej. 1 2 1 1")
    p.add_argument("--mundo", type=entero, required=True, nargs=2, metavar=("ESPACIOS","SITIOS"))
    p.add_argument("--personalizacion", type=entero, required=True, help="familias con efecto descubrible")
    p.add_argument("--historia", required=True, help="hitos acreditados, medios pasos o 'na'")
    grupo = p.add_mutually_exclusive_group(required=True)
    grupo.add_argument("--ia", type=entero, nargs=2, metavar=("T","D"))
    grupo.add_argument("--sin-ia", action="store_true")
    p.add_argument("--evidencia", choices=["provisional","contrastada"], default="provisional")
    p.add_argument("--rendimiento", choices=["pendiente","cumple","fallo"], default="pendiente")
    p.add_argument("--version-juego", metavar="ID", help="identificación de la versión y configuración evaluadas")
    revision = p.add_mutually_exclusive_group()
    revision.add_argument("--preparar-revision", metavar="ARCHIVO", help="crear un acta JSON pendiente sin sobrescribir otra")
    revision.add_argument("--revision", metavar="ARCHIVO", help="comprobar el acta de la versión, sus presupuestos y tres dictámenes")
    for k in ("general", *V4, "modos", "segundos"):
        p.add_argument("--min-"+k, type=entero if k == "modos" else numero, action="append", metavar="N")
    try:
        return evaluar_v4(p.parse_args(argv), p)
    except argparse.ArgumentTypeError as exc:
        p.error(str(exc))


def main():
    argv = sys.argv[1:]
    if argv[:1] == ["v4"]:
        argv = argv[1:]
    elif "--objetivo" not in argv and argv and argv[0] not in ("--help","-h") and "--modos" not in argv:
        print("Cálculo histórico v2/v3. No acredita entregas v4. Para la evaluación actual usa v4 --help.")
        return main_historico()
    if argv[:1] == ["--objetivo"]:
        if len(argv) != 3:
            print("Usa --objetivo EJE PUNTOS por separado.", file=sys.stderr)
            return 2
        try:
            meta_v4(*argv[1:])
        except argparse.ArgumentTypeError as exc:
            print(str(exc), file=sys.stderr)
            return 2
        return 0
    return main_v4(argv or ["--help"])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    raise SystemExit(main())
