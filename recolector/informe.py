"""Tarea 4.3: informe "¿Cuánto duró el interés?" (entrevista con Bruno, 2026-12-03).

Uso:  python recolector/informe.py      (o python recolector/analizar.py, que rehace la tabla y esto)

Lee SOLO analisis/tabla_horas.csv (nunca datos/ ni la página) y escribe analisis/INFORME.md.
Reglas acordadas con Bruno:
- Cada día (cortado a medianoche de Santiago) se resume de dos formas: máximo y promedio.
- Días con huecos: se usan y se marcan con ⚠; con más de DIA_HORAS_FALTA_MAX horas sin dato,
  quedan fuera. El día en curso no cuenta (está a medias).
- Día más fuerte: el de valor más alto. Mitad: primer día después en que el valor cae a la
  mitad del día más fuerte o menos.
- Estabilidad: desde el día X, ESTABLE_DIAS días seguidos dentro de ±ESTABLE_MARGEN de su propio
  promedio. Si no hay días suficientes pero los que hay cumplen: "parece desde X, falta confirmar".
"""
import csv
import sys
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

RAIZ = Path(__file__).resolve().parent.parent
TABLA = RAIZ / "analisis" / "tabla_horas.csv"
SALIDA = RAIZ / "analisis" / "INFORME.md"
SANTIAGO = ZoneInfo("America/Santiago")
LANZAMIENTO = date(2026, 11, 19)   # 00:00 de Santiago
DIA_HORAS_FALTA_MAX = 4            # más horas sin dato que esto: el día queda fuera
ESTABLE_DIAS = 7
ESTABLE_MARGEN = 0.15
ESTABLE_MIN_PROVISORIO = 3         # días mínimos para decir "parece estabilizarse"
BARRA = 24                         # largo de la barra más larga


def leer_tabla(ruta=TABLA):
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def a_santiago(t_utc):
    return datetime.strptime(t_utc, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).astimezone(SANTIAGO)


def puntos(filas, columna, hora_col="t_utc"):
    """[(hora de Santiago, valor)] de una columna, sin vacíos. Si hora_col se repite (Trends: la
    misma hora en dos mediciones), se queda una sola vez."""
    vistos, salida = set(), []
    for f in filas:
        v, t = f.get(columna, ""), f.get(hora_col, "")
        if v == "" or not t or t in vistos:
            continue
        vistos.add(t)
        salida.append((a_santiago(t), float(v)))
    return salida


def por_dia(pts, hoy):
    """{día: {"max", "prom", "horas_falta", "fuera"}} con días de Santiago. Una hora cuenta como
    medida si tiene al menos un dato. El día de hoy (en curso) no se incluye."""
    valores, horas = defaultdict(list), defaultdict(set)
    for t, v in pts:
        valores[t.date()].append(v)
        horas[t.date()].add(t.hour)
    dias = {}
    for d in sorted(valores):
        if d >= hoy:
            continue
        falta = 24 - len(horas[d])
        dias[d] = {"max": max(valores[d]), "prom": sum(valores[d]) / len(valores[d]),
                   "horas_falta": falta, "fuera": falta > DIA_HORAS_FALTA_MAX}
    return dias


def medidas(dias, clave):
    """Día más fuerte, mitad y estabilidad de una serie diaria ("max" o "prom")."""
    buenos = {d: x[clave] for d, x in dias.items() if not x["fuera"]}
    if not buenos:
        return None
    pico = max(buenos, key=buenos.get)
    r = {"pico": pico, "valor": buenos[pico], "mitad": None, "estable": None, "estable_seguro": False}
    for d in sorted(buenos):
        if d > pico and buenos[d] <= buenos[pico] / 2:
            r["mitad"] = d
            break
    despues = sorted(d for d in buenos if d > pico)
    for i, x in enumerate(despues):
        tramo = []
        for j in range(ESTABLE_DIAS):
            d = x + timedelta(days=j)
            if d not in buenos:
                break
            tramo.append(buenos[d])
        completo = len(tramo) == ESTABLE_DIAS
        hasta_el_final = x + timedelta(days=len(tramo) - 1) == despues[-1]
        if not completo and not (hasta_el_final and len(tramo) >= ESTABLE_MIN_PROVISORIO):
            continue
        prom = sum(tramo) / len(tramo)
        if prom and all(abs(v - prom) <= ESTABLE_MARGEN * prom for v in tramo):
            r.update(estable=x, estable_seguro=completo, estable_nivel=prom)
            break
    return r


def miles(v):
    return f"{round(v):,}".replace(",", ".")


def fecha(d):
    meses = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
    return f"{d.day} {meses[d.month - 1]}"


def texto_medidas(r, fmt):
    if not r:
        return ["sin días completos", "—", "—"]
    pico = f"{fecha(r['pico'])} ({fmt(r['valor'])})"
    mitad = f"{fecha(r['mitad'])} ({(r['mitad'] - r['pico']).days} días)" if r["mitad"] else "todavía no"
    if r["estable"] is None:
        estable = "todavía no"
    elif r["estable_seguro"]:
        estable = f"{fecha(r['estable'])} (~{fmt(r['estable_nivel'])})"
    else:
        estable = f"parece desde {fecha(r['estable'])} (~{fmt(r['estable_nivel'])}), falta confirmar"
    return [pico, mitad, estable]


def seccion(titulo, dias, fmt, avisos, fuente):
    rm, rp = medidas(dias, "max"), medidas(dias, "prom")
    lineas = [f"## {titulo}", "", f"Columna de la tabla: `{fuente}`.", "",
              "| Medida | Máximo del día | Promedio del día |", "|---|---|---|"]
    for nombre, a, b in zip(("Día más fuerte", "Cayó a la mitad", "Se estabilizó"),
                            texto_medidas(rm, fmt), texto_medidas(rp, fmt)):
        lineas.append(f"| {nombre} | {a} | {b} |")
    lineas += ["", "Promedio de cada día (barra) y máximo del día:", "", "```"]
    tope = max((x["prom"] for x in dias.values() if not x["fuera"]), default=0) or 1
    for d, x in dias.items():
        if x["fuera"]:
            lineas.append(f"{fecha(d):>6}  fuera: {x['horas_falta']} horas sin dato")
            continue
        barra = "█" * max(1, round(BARRA * x["prom"] / tope))
        marca = f"  ⚠ faltan {x['horas_falta']} h" if x["horas_falta"] else ""
        lanz = "  ← lanzamiento" if d == LANZAMIENTO else ""
        lineas.append(f"{fecha(d):>6}  {barra:<{BARRA}} {fmt(x['prom']):>9}  máx {fmt(x['max'])}{marca}{lanz}")
    lineas += ["```", ""]
    lineas += [f"- {a}" for a in avisos]
    return lineas + [""]


def escribir(filas, ahora=None):
    ahora = ahora or datetime.now(timezone.utc)
    hoy = ahora.astimezone(SANTIAGO).date()
    redondo = lambda v: str(round(v))
    fuentes = [
        ("Twitch: espectadores de GTA 6", "twitch_espectadores", "t_utc", miles, [
            "Hasta el 3 dic (9.13) se leía solo parte de los directos: esas cifras son un mínimo (un 6 % "
            "menos en una comparación con twitch.tv; el 3 dic, un 2,5 %). Desde el 3 dic se cuentan todos.",
        ]),
        ("Google Trends: interés por \"GTA 6\" (estimación en una sola escala)", "trends_encadenado",
         "trends_hora_utc", redondo, [
            "**Estimación:** cada medición de Trends viene en su propia escala; se pasaron todas a una "
            "sola encadenándolas (100 = la hora más alta). Comprobada contra la serie diaria de Google "
            "hasta el 20 nov (difiere 0 a 2 puntos; 18 nov: 71 contra 79). Después no hay referencia.",
            "La hora de cada valor es la hora que mide Google, no la de la medición.",
        ]),
        ("Kick: espectadores de GTA 6", "kick_espectadores_completo", "t_utc", miles, [
            "Desde el 16 nov. Si una medición quedó cortada (5.000 directos), se usa el conteo completo "
            "del ranking de Kick de esa misma medición; si no había, la hora queda sin dato.",
        ]),
    ]
    lineas = [
        "# ¿Cuánto duró el interés por GTA 6?",
        "",
        "> Informe automático (tarea 4.3). Se rehace con cada medición: **no editar a mano.** "
        "Sale solo de `analisis/tabla_horas.csv`, que sale de `datos/` sin tocarlo.",
        "",
        f"**Configuración:** datos hasta {filas[-1]['t_utc'] if filas else '—'} (UTC) · generado el "
        f"{ahora.strftime('%Y-%m-%d %H:%M')} UTC · días cortados a medianoche de Santiago (el de hoy, "
        f"en curso, no cuenta) · día fuera si le faltan más de {DIA_HORAS_FALTA_MAX} horas · estable = "
        f"{ESTABLE_DIAS} días seguidos dentro de ±{round(ESTABLE_MARGEN * 100)} % de su promedio.",
        "",
        "**Cómo leerlo:** *día más fuerte* es el día de valor más alto; *cayó a la mitad*, el primer "
        "día después con la mitad o menos; *se estabilizó*, desde qué día dejó de bajar.",
        "",
    ]
    for titulo, col, hora_col, fmt, avisos in fuentes:
        lineas += seccion(titulo, por_dia(puntos(filas, col, hora_col), hoy), fmt, avisos, col)
    lineas += ["## Pendiente", "",
               "- Noticias, tráilers y YouTube de búsqueda (todos los videos y \"el de Rust\").",
               "- Comparación con otros juegos (segunda etapa).", ""]
    SALIDA.write_text("\n".join(lineas), encoding="utf-8")
    return SALIDA


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ruta = escribir(leer_tabla())
    print(f"{ruta.relative_to(RAIZ).as_posix()} listo.")


if __name__ == "__main__":
    main()
