"""Excel para analizar con contexto (pedido de Bruno, 2026-12-22).

Uso:  python recolector/excel.py      (necesita openpyxl; se corre a mano en el PC)

Lee analisis/tabla_horas.csv, los titulares guardados en datos/ (solo lectura) y web/eventos.js,
y escribe analisis/analisis_gta6.xlsx. Las cifras por día salen con las mismas reglas que
analisis/INFORME.md (recolector/informe.py). Los textos de las hojas "Léeme" y "Contexto" los
escribió Claude a partir de lo anotado en el repositorio.
"""
import json
import re
from collections import defaultdict
from datetime import date, datetime, timezone
from pathlib import Path

from openpyxl import Workbook
from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from informe import RAIZ, SANTIAGO, a_santiago, ganancia_diaria, leer_tabla, por_dia, puntos

SALIDA = RAIZ / "analisis" / "analisis_gta6.xlsx"

# (día, hora de Santiago, qué pasó, tipo, de dónde sale)
HITOS = [
    (date(2026, 11, 12), "16:23", "Empieza la medición", "medición", "primera fila de la tabla"),
    (date(2026, 11, 13), "15:07", "Empieza a medirse Reddit", "medición", "tabla, columna reddit_estado"),
    (date(2026, 11, 16), "01:07", "Empieza a medirse Kick", "medición", "tabla, columna kick_estado"),
    (date(2026, 11, 17), "15:07", "Reddit bloquea su RSS; a las 18:37 se deja de medir", "medición", "tabla y PLAN.md"),
    (date(2026, 11, 17), "22:07", "Los tráilers medidos pasan de 4 a 7 (el total salta)", "medición", "tabla, columna trailers_medidos"),
    (date(2026, 11, 18), "08:00", "GTA 6 sale en Nueva Zelanda", "lanzamiento", "web/app.js"),
    (date(2026, 11, 19), "00:00", "GTA 6 sale en Chile", "lanzamiento", "web/app.js"),
    (date(2026, 11, 19), "02:00", "GTA 6 sale en Miami", "lanzamiento", "web/app.js"),
    (date(2026, 12, 3), "", "Twitch y Kick pasan a contar todos los directos (antes, un mínimo)", "medición", "PLAN.md, tarea 9.13"),
    (date(2026, 12, 3), "11:07", "Google Trends empieza a fallar seguido (error 429)", "medición", "ESTADO_ACTUAL.md"),
    (date(2026, 12, 18), "", "Estreno de Avengers: Doomsday", "fuera del juego", "PLAN.md"),
    (date(2026, 12, 19), "", "Último día de medición", "medición", "recolector/interruptor.json"),
]

COLUMNAS = {
    "t_utc": "Hora de la medición (UTC)",
    "hora_santiago": "Hora de la medición en Santiago",
    "dia_santiago": "Día en Santiago",
    "_estado": "ok, hueco (falló), aun no se media, ya no se mide o no tocaba",
    "twitch_espectadores": "Personas viendo GTA 6 en Twitch en ese momento",
    "twitch_completo": "si = se leyeron todos los directos",
    "twitch_forma_antigua": "La cifra que habría dado el método anterior al 3 dic",
    "kick_espectadores": "Kick, tal como se midió (a veces cortado)",
    "kick_espectadores_completo": "Kick corregido: USAR ESTA para comparar",
    "trends_interes": "Google Trends 0 a 100, escala propia de cada medición (no comparar entre días)",
    "trends_encadenado": "Trends en una sola escala (ESTIMACIÓN): usar esta para comparar",
    "noticias_nuevas": "Titulares nuevos desde la medición anterior (mínimo: Google entrega hasta 100)",
    "trailers_visitas_total": "Visitas sumadas de los tráilers oficiales medidos",
    "youtube_ganadas_todos": "Visitas ganadas desde la medición anterior, todos los videos seguidos",
    "youtube_ganadas_rust": "Lo mismo, solo los videos que muestra la página (filtro de Rust)",
    "pct": "Las columnas *_pct_* van en porcentaje: 250 = 2,5 veces",
}

NEGRITA = Font(bold=True)
CABECERA = PatternFill("solid", fgColor="1F1B4B")


def cabecera(hoja, nombres, anchos=None):
    hoja.append(nombres)
    for i, c in enumerate(hoja[1], 1):
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = CABECERA
        c.alignment = Alignment(wrap_text=True, vertical="top")
        hoja.column_dimensions[get_column_letter(i)].width = (anchos or {}).get(i, 16)
    hoja.freeze_panes = "B2"


def texto(celda, valor):
    """Escribe texto de fuera sin que Excel lo tome como fórmula."""
    celda.value = ILLEGAL_CHARACTERS_RE.sub("", str(valor))
    celda.data_type = "s"


def valor(v):
    """De texto del CSV a número o fecha, para que Excel pueda ordenar y sumar."""
    if v == "":
        return None
    if re.fullmatch(r"-?\d+", v):
        return int(v)
    if re.fullmatch(r"-?\d+\.\d+", v):
        return float(v)
    if re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", v):
        return datetime.strptime(v, "%Y-%m-%dT%H:%M:%SZ")
    if re.fullmatch(r"\d{4}-\d\d-\d\d \d\d:\d\d", v):
        return datetime.strptime(v, "%Y-%m-%d %H:%M")
    if re.fullmatch(r"\d{4}-\d\d-\d\d", v):
        return date.fromisoformat(v)
    return v


def eventos_web():
    t = (RAIZ / "web" / "eventos.js").read_text(encoding="utf-8")
    t = "\n".join(l for l in t.splitlines() if l.lstrip().startswith("{ hora:"))
    return [(date.fromisoformat(d), h, x, "anotado a mano", "web/eventos.js")
            for d, h, x in re.findall(r'hora:\s*"(\S+) (\S+)",\s*texto:\s*"([^"]*)"', t)]


def titulares():
    """[(hora de Santiago, medio, título, enlace)] de todo datos/, sin repetidos por enlace."""
    vistos, salida = set(), []
    for archivo in sorted((RAIZ / "datos").glob("*.jsonl")):
        for linea in archivo.read_text(encoding="utf-8").splitlines():
            m = json.loads(linea)
            for n in (m.get("noticias") or {}).get("nuevas") or []:
                if n.get("url") in vistos:
                    continue
                vistos.add(n.get("url"))
                salida.append((a_santiago(m["t"]).replace(tzinfo=None), n.get("medio", ""),
                               n.get("titulo", ""), n.get("url", "")))
    return salida


def resumen_diario(filas, hoy):
    """(nombres de columna, {día: [valores]}). Vacío = día sin suficientes horas medidas."""
    def serie(col, clave, hora="t_utc", escala=1):
        return {d: x[clave] / escala for d, x in por_dia(puntos(filas, col, hora), hoy).items() if not x["fuera"]}

    def faltan(col, hora="t_utc"):
        return {d: x["horas_falta"] for d, x in por_dia(puntos(filas, col, hora), hoy).items()}

    trailers = ganancia_diaria(por_dia(puntos(filas, "trailers_visitas_total"), hoy),
                               por_dia(puntos(filas, "trailers_medidos"), hoy))
    columnas = [
        ("Twitch máximo", serie("twitch_espectadores", "max")),
        ("Twitch promedio", serie("twitch_espectadores", "prom")),
        ("Twitch horas sin dato", faltan("twitch_espectadores")),
        ("Kick máximo", serie("kick_espectadores_completo", "max")),
        ("Kick promedio", serie("kick_espectadores_completo", "prom")),
        ("Kick horas sin dato", faltan("kick_espectadores_completo")),
        ("Trends máximo (estimado)", serie("trends_encadenado", "max", "trends_hora_utc")),
        ("Trends promedio (estimado)", serie("trends_encadenado", "prom", "trends_hora_utc")),
        ("Trends horas sin dato", faltan("trends_encadenado", "trends_hora_utc")),
        ("Titulares nuevos", serie("noticias_nuevas", "total")),
        ("Visitas ganadas tráilers", {d: x["ganancia"] for d, x in trailers.items() if not x["fuera"]}),
        ("YouTube ganadas (todos)", serie("youtube_ganadas_todos", "total")),
        ("YouTube ganadas (Rust)", serie("youtube_ganadas_rust", "total")),
        ("Twitch: veces Just Chatting", serie("twitch_gta6_pct_just_chatting", "prom", escala=100)),
        ("Twitch: veces GTA V", serie("twitch_gta6_pct_gta5", "prom", escala=100)),
        ("Kick: veces Just Chatting", serie("kick_gta6_pct_just_chatting", "prom", escala=100)),
        ("Kick: veces GTA V", serie("kick_gta6_pct_gta5", "prom", escala=100)),
    ]
    dias = sorted(set().union(*(s for _, s in columnas)))
    return [n for n, _ in columnas], {d: [s.get(d) for _, s in columnas] for d in dias}


def grafico(clase, titulo, hoja, columnas, ultima):
    g = clase()
    g.title, g.width, g.height = titulo, 30, 9
    for c in columnas:
        g.add_data(Reference(hoja, min_col=c, min_row=1, max_row=ultima), titles_from_data=True)
    g.set_categories(Reference(hoja, min_col=2, min_row=2, max_row=ultima))
    g.x_axis.delete = g.y_axis.delete = False   # openpyxl 3.1 los oculta si no se dice
    g.y_axis.number_format = "#,##0"
    g.x_axis.tickLblSkip = 1   # todos los días, para que no se pierda ninguna marca
    g.legend.position = "b"
    if clase is BarChart:
        g.varyColors, g.legend = False, None
    else:
        for s in g.series:
            s.smooth = False   # la línea suavizada inventaba bajadas bajo cero
    return g


def main():
    filas = leer_tabla()
    hoy = datetime.now(timezone.utc).astimezone(SANTIAGO).date()
    nombres, diario = resumen_diario(filas, hoy)
    hitos = sorted(HITOS + eventos_web(), key=lambda h: (h[0], h[1]))
    noticias = titulares()
    por_fecha = defaultdict(list)
    for h in hitos:
        por_fecha[h[0]].append(h[2])
    # Número de cada día con un lanzamiento o un estreno, para marcarlo en los gráficos.
    marcas = {}
    for h in hitos:
        if h[3] in ("lanzamiento", "fuera del juego") and h[0] not in marcas:
            marcas[h[0]] = len(marcas) + 1

    libro = Workbook()
    leeme = libro.active
    leeme.title = "Léeme"
    leeme.column_dimensions["A"].width, leeme.column_dimensions["B"].width = 30, 100
    leeme.append(["Recuerdo del lanzamiento de GTA 6: datos para analizar"])
    leeme["A1"].font = Font(bold=True, size=14)
    for a, b in [
        ("Datos", f"{len(filas)} mediciones, del {filas[0]['dia_santiago']} al {filas[-1]['dia_santiago']}"),
        ("Por hora", "Una fila por medición (la tabla completa)"),
        ("Por día", "Máximo, promedio o total del día. Celda vacía = faltan más de 4 horas o no se medía"),
        ("Contexto", "Qué pasó cada día. Para sumar algo tuyo, añade una fila ahí"),
        ("Titulares", f"{len(noticias)} titulares guardados de Google Noticias, para buscar qué se decía un día"),
        ("Ojo", "Antes del 3 dic las cifras de Twitch son un mínimo. Google Trends en una sola escala es una estimación."),
        ("Ojo", "El Excel se rehace con recolector/excel.py: lo que anotes a mano se pierde si se rehace encima."),
        ("", ""),
        ("Columna", "Qué significa"),
        *COLUMNAS.items(),
    ]:
        leeme.append([a, b])
        leeme.cell(leeme.max_row, 1).font = NEGRITA if a in ("Columna", "Ojo") else Font()
        leeme.cell(leeme.max_row, 2).alignment = Alignment(wrap_text=True, vertical="top")

    horas = libro.create_sheet("Por hora")
    claves = list(filas[0])
    cabecera(horas, claves, {1: 20, 2: 18})
    for f in filas:
        horas.append([valor(f[c]) for c in claves])
    horas.auto_filter.ref = horas.dimensions

    dias = libro.create_sheet("Por día")
    cabecera(dias, ["Día", "Marca"] + nombres + ["Qué pasó"], {1: 12, 2: 12, len(nombres) + 3: 90})
    for d, vals in diario.items():
        marca = f"{d.day}/{d.month}" + (f" ({marcas[d]})" if d in marcas else "")
        dias.append([d, marca] + vals + ["; ".join(por_fecha[d])])
        for c, v in zip(dias[dias.max_row][2:], vals):
            c.number_format = "0.0" if "veces" in nombres[c.column - 3] else "#,##0"
    dias.auto_filter.ref = dias.dimensions
    ultima = dias.max_row

    contexto = libro.create_sheet("Contexto")
    cabecera(contexto, ["Día", "Hora (Santiago)", "Qué pasó", "Tipo", "De dónde sale"], {1: 12, 3: 90, 4: 18, 5: 34})
    for d, h, que, tipo, fuente in hitos:
        contexto.append([d, h, que, tipo, fuente])

    hoja_t = libro.create_sheet("Titulares")
    cabecera(hoja_t, ["Visto por primera vez (Santiago)", "Medio", "Título", "Enlace"], {1: 22, 2: 24, 3: 120, 4: 40})
    for i, (t, medio, titulo, url) in enumerate(noticias, 2):
        hoja_t.cell(i, 1, t).number_format = "yyyy-mm-dd hh:mm"
        texto(hoja_t.cell(i, 2), medio)
        texto(hoja_t.cell(i, 3), titulo)
        texto(hoja_t.cell(i, 4), url)
    hoja_t.auto_filter.ref = hoja_t.dimensions

    gr = libro.create_sheet("Gráficos")
    gr["A1"] = "Marcas en el eje: " + " · ".join(
        f"({n}) " + " / ".join(por_fecha[d]) for d, n in marcas.items())
    gr["A1"].font = NEGRITA
    col = {n: i + 3 for i, n in enumerate(nombres)}
    for i, (clase, titulo, series) in enumerate([
        (LineChart, "Espectadores, promedio del día", ["Twitch promedio", "Kick promedio"]),
        (LineChart, "Google Trends, promedio del día (estimado)", ["Trends promedio (estimado)"]),
        (BarChart, "Titulares nuevos por día", ["Titulares nuevos"]),
        (LineChart, "YouTube: visitas ganadas por día", ["YouTube ganadas (todos)", "YouTube ganadas (Rust)"]),
        (LineChart, "GTA 6 frente a Just Chatting (veces)", ["Twitch: veces Just Chatting", "Kick: veces Just Chatting"]),
    ]):
        gr.add_chart(grafico(clase, titulo, dias, [col[s] for s in series], ultima), f"A{3 + i * 19}")

    libro.active = 0
    libro.save(SALIDA)
    print(f"{SALIDA.relative_to(RAIZ)} listo: {len(filas)} mediciones, {ultima - 1} días, "
          f"{len(hitos)} hitos, {len(noticias)} titulares.")


if __name__ == "__main__":
    main()
