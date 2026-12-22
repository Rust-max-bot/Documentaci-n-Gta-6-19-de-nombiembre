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
import json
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
        dias[d] = {"max": max(valores[d]), "min": min(valores[d]), "prom": sum(valores[d]) / len(valores[d]),
                   "total": sum(valores[d]), "ultimo": valores[d][-1],
                   "horas_falta": falta, "fuera": falta > DIA_HORAS_FALTA_MAX}
    return dias


def ganancia_diaria(dias, cuantos):
    """Para un contador que solo crece (visitas de los tráilers): cuánto subió cada día, como el
    último valor del día menos el último del día anterior. El día queda fuera si falta el día
    anterior, si alguno de los dos quedó fuera o si cambió cuántos videos suman el total
    (cuantos: la serie diaria del número de videos)."""
    salida = {}
    for d, x in dias.items():
        antes = dias.get(d - timedelta(days=1))
        if antes is None:
            continue
        n_hoy, n_antes = cuantos.get(d), cuantos.get(d - timedelta(days=1))
        motivo = None
        if x["fuera"] or antes["fuera"]:
            motivo = "faltan horas ese día o el anterior"
        elif not n_hoy or not n_antes or n_hoy["min"] != n_hoy["max"] or n_hoy["min"] != n_antes["max"]:
            motivo = "cambió cuántos videos se miden"
        salida[d] = {"ganancia": x["ultimo"] - antes["ultimo"], "horas_falta": x["horas_falta"],
                     "fuera": motivo is not None, "motivo": motivo}
    return salida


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
    n = (r["mitad"] - r["pico"]).days if r["mitad"] else 0
    mitad = f"{fecha(r['mitad'])} ({n} {'día' if n == 1 else 'días'})" if r["mitad"] else "todavía no"
    if r["estable"] is None:
        estable = "todavía no"
    elif r["estable_seguro"]:
        estable = f"{fecha(r['estable'])} (~{fmt(r['estable_nivel'])})"
    else:
        estable = f"parece desde {fecha(r['estable'])} (~{fmt(r['estable_nivel'])}), falta confirmar"
    return [pico, mitad, estable]


DOS_MEDIDAS = (("max", "Máximo del día"), ("prom", "Promedio del día"))


def configuracion_videos():
    """Con qué filtro y marcas de qué fecha se sacó "el de Rust" (regla de Bruno, 2026-11-18)."""
    try:
        f = json.loads((RAIZ / "recolector" / "filtro_videos.json").read_text(encoding="utf-8"))
        m = json.loads((RAIZ / "recolector" / "marcas_videos.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        return f"no se pudo leer la configuración ({e})"
    fechas = []
    def buscar(x):
        if isinstance(x, dict):
            if isinstance(x.get("fecha"), str):
                fechas.append(x["fecha"])
            for v in x.values():
                buscar(v)
        elif isinstance(x, list):
            for v in x:
                buscar(v)
    buscar(m)
    palabras = ", ".join(f.get("excluir_palabras", [])) or "ninguna"
    return (f"filtro modo \"{f.get('modo')}\", palabras excluidas: {palabras}; marcas de Rust "
            f"({len(m.get('videos', {}))} videos marcados), la más nueva del {max(fechas) if fechas else '—'}")


def seccion(titulo, dias, fmt, avisos, fuente, claves=DOS_MEDIDAS, etiqueta="máx"):
    """claves: las series diarias que se comparan lado a lado. La barra usa la última (con dos
    medidas, el promedio) y, si hay dos, la primera va escrita al lado."""
    textos = [texto_medidas(medidas(dias, c), fmt) for c, _ in claves]
    lineas = [f"## {titulo}", "", f"Columna de la tabla: `{fuente}`.", "",
              "| Medida | " + " | ".join(n for _, n in claves) + " |", "|---" * (len(claves) + 1) + "|"]
    for i, nombre in enumerate(("Día más fuerte", "Cayó a la mitad", "Se estabilizó")):
        lineas.append(f"| {nombre} | " + " | ".join(t[i] for t in textos) + " |")
    bar, nombre_bar = claves[-1]
    extra = claves[0][0] if len(claves) > 1 else None
    lineas += ["", f"{nombre_bar} (barra)" + (f" y {claves[0][1][0].lower() + claves[0][1][1:]}" if extra else "") + ":", "", "```"]
    tope = max((x[bar] for x in dias.values() if not x["fuera"]), default=0) or 1
    for d, x in dias.items():
        if x["fuera"]:
            lineas.append(f"{fecha(d):>6}  fuera: " + (x.get("motivo") or f"{x['horas_falta']} horas sin dato"))
            continue
        barra = "█" * max(1, round(BARRA * max(x[bar], 0) / tope)) if x[bar] > 0 else ""
        marca = f"  ⚠ faltan {x['horas_falta']} h" if x["horas_falta"] else ""
        lanz = "  ← lanzamiento" if d == LANZAMIENTO else ""
        al_lado = f"  {etiqueta} {fmt(x[extra])}" if extra else ""
        lineas.append(f"{fecha(d):>6}  {barra:<{BARRA}} {fmt(x[bar]):>11}{al_lado}{marca}{lanz}")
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
        # Sin la hora en que se generó: cambiaba en cada turno y dejaba un commit sin datos nuevos
        # cada hora, incluso con la medición terminada (Bruno, 2026-12-22).
        f"**Configuración:** datos hasta {filas[-1]['t_utc'] if filas else '—'} (UTC) · "
        f"días cortados a medianoche de Santiago (el de hoy, "
        f"en curso, no cuenta) · día fuera si le faltan más de {DIA_HORAS_FALTA_MAX} horas · estable = "
        f"{ESTABLE_DIAS} días seguidos dentro de ±{round(ESTABLE_MARGEN * 100)} % de su promedio.",
        "",
        "**Cómo leerlo:** *día más fuerte* es el día de valor más alto; *cayó a la mitad*, el primer "
        "día después con la mitad o menos; *se estabilizó*, desde qué día dejó de bajar.",
        "",
    ]
    for titulo, col, hora_col, fmt, avisos in fuentes:
        lineas += seccion(titulo, por_dia(puntos(filas, col, hora_col), hoy), fmt, avisos, col)
    # Noticias: "nuevas" son los titulares nuevos desde la medición anterior, así que lo que vale
    # es la suma del día (el máximo o el promedio por medición dependen de cada cuánto se medía).
    lineas += seccion("Noticias: titulares nuevos de \"GTA 6\" en Google Noticias",
                      por_dia(puntos(filas, "noticias_nuevas"), hoy), miles, [
                          "Una sola medida: el total de titulares nuevos del día.",
                          "Google Noticias entrega hasta 100 titulares por consulta: en las horas muy movidas "
                          "el total del día se queda corto (es un mínimo).",
                      ], "noticias_nuevas", claves=(("total", "Total del día"),))
    # Tráilers: las visitas solo suben; lo que mide el interés es cuánto subieron cada día.
    lineas += seccion("Tráilers oficiales de Rockstar: visitas ganadas por día",
                      ganancia_diaria(por_dia(puntos(filas, "trailers_visitas_total"), hoy),
                                      por_dia(puntos(filas, "trailers_medidos"), hoy)), miles, [
                          "Una sola medida: las visitas que sumaron ese día los tráilers oficiales medidos "
                          "(último valor del día menos el del día anterior).",
                          "El 17 nov se pasó de 4 a 7 tráilers medidos: ese día queda fuera, porque el "
                          "total saltó por los 3 nuevos y no por visitas ganadas.",
                      ], "trailers_visitas_total", claves=(("ganancia", "Visitas ganadas en el día"),))
    # YouTube de búsqueda: visitas ganadas por día, con todos los videos y con "el de Rust".
    todos = por_dia(puntos(filas, "youtube_ganadas_todos"), hoy)
    rust = por_dia(puntos(filas, "youtube_ganadas_rust"), hoy)
    yt = {d: dict(x, todos=x["total"], rust=rust[d]["total"] if d in rust else 0) for d, x in todos.items()}
    lineas += seccion("YouTube: visitas ganadas por día de los videos de GTA 6 que sigue el recolector", yt, miles, [
        "Suma de lo que subió cada video entre una medición y la siguiente (solo videos medidos en las "
        "dos). Es un **mínimo**: solo los videos que encuentran las búsquedas (hasta 50 por búsqueda: "
        "general, largos y en español), no todo YouTube. Si un video viral entra o sale de la lista, "
        "la cifra se mueve aunque el interés no cambie.",
        "*Todos* = todos los videos seguidos; *el de Rust* = solo los que muestra la página. Si las "
        "dos difieren mucho, eso también es un dato.",
        "Configuración de \"el de Rust\": " + configuracion_videos() + ".",
    ], "youtube_ganadas_todos / youtube_ganadas_rust",
        claves=(("todos", "Todos los videos"), ("rust", "El de Rust")), etiqueta="todos")
    # Segunda etapa (Bruno, 2026-12-03): GTA 6 contra lo que se ve todos los días. Si la proporción
    # deja de bajar, GTA 6 se asentó como un juego grande más aunque sus cifras sean menores.
    veces = lambda v: f"{v / 100:.1f}×".replace(".", ",")
    lineas += ["# Segunda etapa: GTA 6 contra lo que se ve todos los días", "",
               "Cuántas veces GTA 6 tiene el público de **Just Chatting** (la categoría más grande y "
               "estable) y de **GTA V**. Si la proporción deja de bajar, GTA 6 se asentó como un juego "
               "grande más, aunque sus cifras sean menores que en el lanzamiento.", ""]
    for nombre, pre, nota in (
        ("Twitch", "twitch", "Twitch: con los 100 directos más vistos de cada categoría (la API no da el "
         "total de las demás); es la misma aproximación para las tres, así que la proporción es justa."),
        ("Kick", "kick", "Kick: con la cifra completa de cada categoría (el ranking lee todos los directos "
         "de Kick); las mediciones en que el ranking quedó incompleto no cuentan."),
    ):
        jc = por_dia(puntos(filas, f"{pre}_gta6_pct_just_chatting"), hoy)
        g5 = por_dia(puntos(filas, f"{pre}_gta6_pct_gta5"), hoy)
        puesto = por_dia(puntos(filas, f"{pre}_puesto_gta6"), hoy)
        dias = {d: dict(x, vs_jc=x["prom"], vs_gta5=g5[d]["prom"] if d in g5 else 0) for d, x in jc.items()}
        puestos = " · ".join(f"{fecha(d)} {x['prom']:.1f}".replace(".", ",")
                             for d, x in puesto.items() if not x["fuera"])
        lineas += seccion(f"{nombre}: GTA 6 frente a Just Chatting y GTA V (promedio del día)", dias, veces, [
            nota,
            "Puesto medio de GTA 6 entre todas las categorías, por día: " + (puestos or "sin datos") + ".",
        ], f"{pre}_gta6_pct_just_chatting / {pre}_gta6_pct_gta5",
            claves=(("vs_gta5", "Veces GTA V"), ("vs_jc", "Veces Just Chatting")), etiqueta="GTA V")
    lineas += ["## Pendiente", "",
               "- Llevar los resultados a la página (con opciones de diseño antes).",
               "- Google Trends da errores 429 seguidos desde el 3 dic: si siguen, sus días saldrán con ⚠.", ""]
    SALIDA.write_text("\n".join(lineas), encoding="utf-8")
    return SALIDA


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ruta = escribir(leer_tabla())
    print(f"{ruta.relative_to(RAIZ).as_posix()} listo.")


if __name__ == "__main__":
    main()
