"""Tarea 4.3 (entrevista con Bruno, 2026-12-03): ordena las mediciones de datos/ en una tabla.

Uso:  python recolector/analizar.py

Solo LEE datos/ y escribe analisis/tabla_horas.csv (y, a partir de ella, analisis/INFORME.md con
recolector/informe.py): una fila por medición y una columna por
dato, como una hoja de Excel (Bruno eligió CSV para abrirla en Excel o Google Sheets). Cada hora
se rehace entera con la medición nueva, así que no se edita a mano.

Las líneas de datos/ no tienen todas la misma forma: hay fuentes que empezaron después (Kick el
16 nov), una que se dejó de medir (Reddit, hasta el 17 nov) y mediciones que fallaron. Por eso
cada fuente tiene una columna "_estado" que dice por qué falta un número:
  ok               se midió
  hueco            se intentó y falló
  aun no se media  la fuente todavía no existía en el recolector
  ya no se mide    la fuente se dejó de medir
  no tocaba        entre su primera y su última medición, esa vez no se midió
Los números van vacíos cuando no hay dato (Excel los salta en los gráficos).

Separador ";" y números enteros sin puntos de miles: así Excel en español la abre en columnas.
Horas: t_utc es la hora de la medición en UTC; hora_santiago y dia_santiago, la misma en Chile
(el lanzamiento fue a las 00:00 de Santiago y los días del análisis se cortan a esa hora).
"""
import csv
from collections import defaultdict
import io
import sys
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import informe
from generar_web import DATOS, RAIZ, hora_de_medicion, horas_trends, kick_desde_ranking, leer_mediciones

SALIDA = RAIZ / "analisis" / "tabla_horas.csv"
SANTIAGO = ZoneInfo("America/Santiago")

COLUMNAS = [
    "t_utc", "hora_santiago", "dia_santiago",
    "twitch_estado", "twitch_espectadores", "twitch_transmisiones", "twitch_completo", "twitch_forma_antigua",
    "kick_estado", "kick_espectadores", "kick_transmisiones", "kick_completo", "kick_forma_antigua",
    "kick_espectadores_completo",
    "twitch_ranking_estado", "twitch_puesto_gta6", "twitch_puesto_gta5",
    "kick_ranking_estado", "kick_puesto_gta6", "kick_puesto_gta5",
    "trends_estado", "trends_hora_utc", "trends_interes", "trends_encadenado",
    "noticias_estado", "noticias_nuevas",
    "trailers_estado", "trailers_visitas_total", "trailers_medidos",
    "reddit_estado", "reddit_nuevas",
]
# Fuente en datos/ -> prefijo de sus columnas
FUENTES = {"twitch": "twitch", "kick": "kick", "twitch_ranking": "twitch_ranking", "kick_ranking": "kick_ranking",
           "trends": "trends", "noticias": "noticias", "youtube_trailers": "trailers", "reddit": "reddit"}


def si_no(x):
    return "si" if x else "no"


def estados(medidas):
    """Para cada medición y fuente: ok, hueco, aun no se media, ya no se mide o no tocaba."""
    primera, ultima = {}, {}
    for i, m in enumerate(medidas):
        for f in FUENTES:
            if f in m:
                primera.setdefault(f, i)
                ultima[f] = i
    fin = len(medidas) - 1
    salida = []
    for i, m in enumerate(medidas):
        e = {}
        for f in FUENTES:
            r = m.get(f)
            if isinstance(r, dict):
                e[f] = "hueco" if "error" in r else "ok"
            elif f not in primera or i < primera[f]:
                e[f] = "aun no se media"
            elif i > ultima[f] and ultima[f] < fin:
                e[f] = "ya no se mide"
            else:
                e[f] = "no tocaba"
        salida.append(e)
    return salida


TRENDS_MINIMO_COMUN = 6   # horas en común que hacen falta para enlazar una medición con las anteriores


def trends_encadenado(medidas):
    """Google Trends en UNA sola escala (Bruno eligió encadenar, 2026-12-03). Cada medición viene
    de 0 a 100, donde 100 es lo más alto de SU ventana (24 h hasta el 16 nov; 7 días después), así
    que un 100 de hoy no es un 100 del lanzamiento. Las mediciones seguidas comparten casi todas sus
    horas: con esas horas en común se calcula cuánto vale la escala de cada medición en la de las
    anteriores (suma de las anteriores / suma de la nueva) y se pasa todo a la primera. Cada hora
    queda con el promedio de todas las mediciones que la traen y, al final, la más alta = 100.
    Es una ESTIMACIÓN. Comprobada el 3 dic contra la serie diaria de 3 meses de la 6.1 (una sola
    consulta, una sola escala): del 10 al 20 nov difiere 0 a 2 puntos, salvo el 18 nov (71 contra
    79). Después del 21 nov no hay con qué compararla.
    Devuelve ({hora: interés 0-100}, mediciones que no se pudieron enlazar)."""
    suma, n = defaultdict(float), defaultdict(int)
    sueltas = 0
    for m in medidas:
        tr = m.get("trends")
        if not isinstance(tr, dict) or "error" in tr:
            continue
        pts = {p["t"]: p["interes"] for p in tr.get("puntos", [])
               if not p.get("parcial") and isinstance(p.get("interes"), int)}
        if not pts:
            continue
        if n:
            comun = [h for h in pts if n[h]]
            antes, ahora = sum(suma[h] / n[h] for h in comun), sum(pts[h] for h in comun)
            if len(comun) < TRENDS_MINIMO_COMUN or ahora == 0:
                sueltas += 1
                continue
            factor = antes / ahora
        else:
            factor = 1.0
        for h, v in pts.items():
            suma[h] += v * factor
            n[h] += 1
    serie = {h: suma[h] / n[h] for h in suma if n[h]}
    if not serie:
        return {}, sueltas
    alto = max(serie.values()) or 1
    return {h: 100 * v / alto for h, v in serie.items()}, sueltas


def fila(m, est, trends, cadena):
    t = datetime.strptime(m["t"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    loc = t.astimezone(SANTIAGO)
    f = {c: "" for c in COLUMNAS}
    f.update(t_utc=m["t"], hora_santiago=loc.strftime("%Y-%m-%d %H:%M"), dia_santiago=loc.strftime("%Y-%m-%d"))
    for fuente, pre in FUENTES.items():
        f[pre + "_estado"] = est[fuente]
    ok = lambda fuente: est[fuente] == "ok"
    if ok("twitch"):
        tw = m["twitch"]
        # Antes de la 9.13 (3 dic) la cifra medida ERA la de la forma antigua (tope de 60 páginas).
        f.update(twitch_espectadores=tw["espectadores"], twitch_transmisiones=tw["transmisiones"],
                 twitch_completo=si_no(tw["completo"]),
                 twitch_forma_antigua=tw.get("espectadores_forma_antigua", tw["espectadores"]))
    if ok("kick"):
        kk = m["kick"]
        completa = kick_desde_ranking(kk, m.get("kick_ranking"))
        f.update(kick_espectadores=kk["espectadores"], kick_transmisiones=kk["transmisiones"],
                 kick_completo=si_no(kk["completo"]),
                 kick_forma_antigua=kk.get("espectadores_forma_antigua", kk["espectadores"]),
                 # La mejor cifra completa: la medida si leyó todo; si no, la del ranking de esa
                 # misma medición (como la página). Vacía si no hay ninguna completa.
                 kick_espectadores_completo=(completa["espectadores"] if completa
                                             else kk["espectadores"] if kk["completo"] else ""))
    if ok("twitch_ranking"):
        rk = m["twitch_ranking"]
        f.update(twitch_puesto_gta6=rk.get("puesto_gta6") or "", twitch_puesto_gta5=rk.get("puesto_gta5") or "")
    if ok("kick_ranking"):
        kr = m["kick_ranking"]
        f.update(kick_puesto_gta6=kr.get("puesto_gta6") or "", kick_puesto_gta5=kr.get("puesto_gta5") or "")
    # Trends: el interés de la última hora completa, tomado de la medición más nueva que la trae
    # (igual que la página). Así una hora que falló se tapa con la medición siguiente.
    hora = hora_de_medicion(m["t"])
    f["trends_hora_utc"] = hora
    if hora in trends:
        f["trends_interes"] = trends[hora]
        if f["trends_estado"] == "hueco":
            f["trends_estado"] = "hueco (tapado por otra medicion)"
    if hora in cadena:
        f["trends_encadenado"] = round(cadena[hora])   # entero: Excel en español no confunde el punto decimal
    if ok("noticias"):
        f["noticias_nuevas"] = len(m["noticias"].get("nuevas") or [])
    if ok("youtube_trailers"):
        con = [v["visitas"] for v in m["youtube_trailers"]["videos"] if isinstance(v.get("visitas"), int)]
        # Cuántos tráilers suman el total: si cambia (4 -> 7 el 17 nov), el total salta sin que nadie
        # haya visto nada; el informe no cuenta ese día como visitas ganadas.
        f.update(trailers_visitas_total=sum(con), trailers_medidos=len(con))
    if ok("reddit"):
        f["reddit_nuevas"] = m["reddit"].get("nuevas", "")
    return f


def tabla(medidas):
    trends = horas_trends(medidas)
    cadena, _ = trends_encadenado(medidas)
    return [fila(m, e, trends, cadena) for m, e in zip(medidas, estados(medidas))]


def a_csv(filas):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=COLUMNAS, delimiter=";", lineterminator="\n")
    w.writeheader()
    w.writerows(filas)
    return buf.getvalue()


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    medidas = leer_mediciones(DATOS)
    if not medidas:
        sys.exit("No hay mediciones en datos/.")
    filas = tabla(medidas)
    SALIDA.parent.mkdir(exist_ok=True)
    # utf-8-sig: con la marca BOM, Excel reconoce los acentos.
    SALIDA.write_text(a_csv(filas), encoding="utf-8-sig", newline="")
    print(f"{SALIDA.relative_to(RAIZ).as_posix()} listo: {len(filas)} filas, {len(COLUMNAS)} columnas "
          f"(de {medidas[0]['t']} a {medidas[-1]['t']} UTC).")
    # El informe lee solo la tabla recién escrita (no datos/).
    ruta = informe.escribir(informe.leer_tabla(SALIDA))
    print(f"{ruta.relative_to(RAIZ).as_posix()} listo.")


if __name__ == "__main__":
    main()
