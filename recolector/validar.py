"""Comprobaciones antes de guardar una medición (regla "datos por programa").

Si algo no cuadra, se lanza Invalida y el recolector se detiene SIN escribir nada en datos/.
GitHub marca la ejecución como fallida y avisa por correo.
"""
import re
from datetime import datetime, timedelta, timezone

ISO = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
TAMANO_MAX_LINEA = 300_000        # bytes; una medición normal pesa unos pocos KB
VERSION = 1


class Invalida(Exception):
    pass


def exigir(condicion, mensaje):
    if not condicion:
        raise Invalida(mensaje)


def es_entero(x, minimo=0):
    return isinstance(x, int) and not isinstance(x, bool) and x >= minimo


def es_iso(x):
    if not isinstance(x, str) or not ISO.match(x):
        return False
    try:
        datetime.strptime(x, "%Y-%m-%dT%H:%M:%SZ")
        return True
    except ValueError:
        return False


def a_fecha(x):
    return datetime.strptime(x, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


def _twitch(r):
    exigir(es_entero(r.get("espectadores")), "Twitch: espectadores no es un número válido")
    exigir(es_entero(r.get("transmisiones")), "Twitch: transmisiones no es un número válido")
    exigir(isinstance(r.get("completo"), bool), "Twitch: falta 'completo'")
    exigir("espectadores_forma_antigua" not in r or (es_entero(r["espectadores_forma_antigua"])
           and r["espectadores_forma_antigua"] <= r["espectadores"]), "Twitch: espectadores_forma_antigua inválido")   # 9.13
    canales = r.get("canales")
    exigir(isinstance(canales, list) and len(canales) <= 20, "Twitch: lista de canales inválida")
    exigir(r["transmisiones"] >= len(canales), "Twitch: hay más canales que transmisiones")
    for c in canales:
        exigir(isinstance(c.get("login"), str) and c["login"], "Twitch: canal sin nombre")
        exigir(es_entero(c.get("espectadores")), "Twitch: espectadores de un canal inválidos")
        exigir("foto" not in c or (isinstance(c["foto"], str) and c["foto"].startswith("https://static-cdn.jtvnw.net/")),
               "Twitch: foto de perfil con dirección inesperada")
    exigir(sum(c["espectadores"] for c in canales) <= r["espectadores"], "Twitch: los canales suman más que el total")


def _kick(r):
    exigir(es_entero(r.get("categoria"), 1), "Kick: categoría inválida")
    exigir(es_entero(r.get("espectadores")), "Kick: espectadores no es un número válido")
    exigir(es_entero(r.get("transmisiones")), "Kick: transmisiones no es un número válido")
    exigir(isinstance(r.get("completo"), bool), "Kick: falta 'completo'")
    exigir("espectadores_forma_antigua" not in r or (es_entero(r["espectadores_forma_antigua"])
           and r["espectadores_forma_antigua"] <= r["espectadores"]), "Kick: espectadores_forma_antigua inválido")   # 9.13
    canales = r.get("canales")
    exigir(isinstance(canales, list) and len(canales) <= 10, "Kick: lista de canales inválida")
    exigir(r["transmisiones"] >= len(canales), "Kick: hay más canales que transmisiones")
    for c in canales:
        exigir(isinstance(c.get("canal"), str) and c["canal"], "Kick: canal sin nombre")
        exigir(es_entero(c.get("espectadores")), "Kick: espectadores de un canal inválidos")
        exigir(isinstance(c.get("idioma"), str), "Kick: idioma inválido")
        exigir("foto" not in c or (isinstance(c["foto"], str) and c["foto"].startswith("https://files.kick.com/")),
               "Kick: foto de perfil con dirección inesperada")
    exigir(sum(c["espectadores"] for c in canales) <= r["espectadores"], "Kick: los canales suman más que el total")


def _youtube(r):
    exigir(es_entero(r.get("unidades"), 1), "YouTube: faltan las unidades gastadas")
    videos = r.get("videos")
    exigir(isinstance(videos, list) and 0 < len(videos) <= 50, "YouTube: lista de videos inválida")
    ids = [v.get("id") for v in videos]
    exigir(all(isinstance(i, str) and len(i) == 11 for i in ids), "YouTube: id de video inválido")
    exigir(len(set(ids)) == len(ids), "YouTube: videos repetidos")
    for v in videos:
        for campo in ("visitas", "me_gusta", "comentarios"):
            exigir(v.get(campo) is None or es_entero(v[campo]), f"YouTube: '{campo}' inválido")
        exigir(isinstance(v.get("titulo"), str), "YouTube: video sin título")
        # Videos y Shorts (15 nov): campos nuevos; las mediciones anteriores no los tienen.
        if "short" in v:
            exigir(isinstance(v["short"], bool) and v.get("short_por") in ("url", "forma", "duracion"), "YouTube: marca de Short inválida")
            exigir(v.get("duracion") is None or es_entero(v["duracion"]), "YouTube: duración inválida")
            exigir(isinstance(v.get("temas"), list) and all(isinstance(t, str) for t in v["temas"]), "YouTube: temas inválidos")


def _youtube_es(r):
    _youtube(r)
    exigir(r.get("idioma") == "es", "YouTube en español: idioma inesperado")
    exigir(isinstance(r.get("busco"), bool), "YouTube en español: falta 'busco'")
    exigir(r["unidades"] == (101 if r["busco"] else 1), "YouTube en español: unidades inesperadas")
    for v in r["videos"]:
        exigir(v.get("idioma") is None or isinstance(v["idioma"], str), "YouTube en español: idioma de video inválido")


def _youtube_largos(r):
    _youtube(r)
    exigir(r.get("duracion") == "4-20 min", "YouTube largos: duración de búsqueda inesperada")
    exigir(isinstance(r.get("busco"), bool), "YouTube largos: falta 'busco'")
    exigir(r["unidades"] == (101 if r["busco"] else 1), "YouTube largos: unidades inesperadas")


def _trends(r):
    puntos = r.get("puntos")
    # Hasta el 16 nov se guardaban 24 puntos; desde entonces, la serie de 7 días (~169).
    exigir(isinstance(puntos, list) and 0 < len(puntos) <= 200, "Trends: lista de puntos inválida")
    for p in puntos:
        exigir(es_iso(p.get("t")), "Trends: hora inválida")
        exigir(es_entero(p.get("interes")) and p["interes"] <= 100, "Trends: interés fuera de 0-100")
    horas = [p["t"] for p in puntos]
    exigir(horas == sorted(horas) and len(set(horas)) == len(horas), "Trends: horas desordenadas o repetidas")


def _noticias(r):
    exigir(es_entero(r.get("en_fuente"), 1), "Noticias: 'en_fuente' inválido")
    nuevas = r.get("nuevas")
    exigir(isinstance(nuevas, list) and len(nuevas) <= r["en_fuente"], "Noticias: lista inválida")
    for n in nuevas:
        exigir(isinstance(n.get("titulo"), str) and n["titulo"], "Noticias: titular vacío")
        exigir(isinstance(n.get("url"), str) and n["url"].startswith("http"), "Noticias: enlace inválido")
        exigir(n.get("t") is None or es_iso(n["t"]), "Noticias: fecha inválida")


def _twitch_ranking(r):
    exigir(es_entero(r.get("leidas"), 1), "Ranking de Twitch: 'leidas' inválido")
    for campo in ("puesto_gta6", "puesto_gta5"):
        exigir(r.get(campo) is None or (es_entero(r[campo], 1) and r[campo] <= r["leidas"]),
               f"Ranking de Twitch: '{campo}' inválido")
    top = r.get("top")
    exigir(isinstance(top, list) and 0 < len(top) <= 10, "Ranking de Twitch: lista 'top' inválida")
    exigir([g.get("puesto") for g in top] == list(range(1, len(top) + 1)), "Ranking de Twitch: puestos desordenados")
    for g in top:
        exigir(isinstance(g.get("id"), str) and g["id"].isdigit(), "Ranking de Twitch: id de categoría inválido")
        exigir(isinstance(g.get("nombre"), str), "Ranking de Twitch: categoría sin nombre")
    comparadas = r.get("comparadas")
    exigir(isinstance(comparadas, list) and 0 < len(comparadas) <= 7, "Ranking de Twitch: lista 'comparadas' inválida")
    ids = [c.get("id") for c in comparadas]
    exigir(len(set(ids)) == len(ids), "Ranking de Twitch: categorías repetidas")
    for c in comparadas:
        exigir(isinstance(c.get("id"), str) and c["id"].isdigit(), "Ranking de Twitch: id inválido en 'comparadas'")
        exigir(c.get("puesto") is None or es_entero(c["puesto"], 1), "Ranking de Twitch: puesto inválido en 'comparadas'")
        exigir(es_entero(c.get("espectadores_top100")), "Ranking de Twitch: espectadores inválidos")
        exigir(es_entero(c.get("transmisiones_top100")) and c["transmisiones_top100"] <= 100,
               "Ranking de Twitch: transmisiones inválidas")


def _youtube_tendencias(r):
    exigir(es_entero(r.get("unidades"), 1), "Tendencias de YouTube: faltan las unidades gastadas")
    regiones = r.get("regiones")
    exigir(isinstance(regiones, dict) and regiones, "Tendencias de YouTube: faltan las regiones")
    for region, d in regiones.items():
        exigir(isinstance(region, str) and len(region) == 2, "Tendencias de YouTube: región inválida")
        exigir(es_entero(d.get("en_lista"), 1) and d["en_lista"] <= 50, f"Tendencias de YouTube ({region}): 'en_lista' inválido")
        exigir(isinstance(d.get("gta"), list), f"Tendencias de YouTube ({region}): 'gta' no es una lista")
        for v in [d.get("primero")] + d["gta"]:
            exigir(isinstance(v, dict) and isinstance(v.get("id"), str) and len(v["id"]) == 11,
                   f"Tendencias de YouTube ({region}): id inválido")
            exigir(es_entero(v.get("puesto"), 1) and v["puesto"] <= d["en_lista"], f"Tendencias de YouTube ({region}): puesto inválido")
            exigir(isinstance(v.get("titulo"), str), f"Tendencias de YouTube ({region}): video sin título")
            exigir(v.get("visitas") is None or es_entero(v["visitas"]), f"Tendencias de YouTube ({region}): visitas inválidas")
    ro = r.get("rockstar")
    exigir(isinstance(ro, dict) and isinstance(ro.get("id"), str) and ro["id"].startswith("UC"),
           "Tendencias de YouTube: canal de Rockstar inválido")
    for campo in ("suscriptores", "visitas", "videos"):
        exigir(ro.get(campo) is None or es_entero(ro[campo]), f"Tendencias de YouTube: '{campo}' de Rockstar inválido")


def _youtube_trailers(r):
    exigir(r.get("unidades") == 1, "Tráilers de YouTube: unidades inesperadas")
    videos = r.get("videos")
    exigir(isinstance(videos, list) and 0 < len(videos) <= r.get("pedidos", 0), "Tráilers de YouTube: lista inválida")
    ids = [v.get("id") for v in videos]
    exigir(len(set(ids)) == len(ids), "Tráilers de YouTube: videos repetidos")
    for v in videos:
        exigir(isinstance(v.get("id"), str) and len(v["id"]) == 11, "Tráilers de YouTube: id inválido")
        exigir(isinstance(v.get("titulo"), str) and v["titulo"], "Tráilers de YouTube: video sin título")
        exigir(v.get("publicado") is None or es_iso(v["publicado"]), "Tráilers de YouTube: fecha inválida")
        for campo in ("visitas", "me_gusta", "comentarios"):
            exigir(v.get(campo) is None or es_entero(v[campo]), f"Tráilers de YouTube: '{campo}' inválido")

def _kick_ranking(r):
    for campo in ("directos", "paginas", "categorias"):
        exigir(es_entero(r.get(campo), 1), f"Ranking de Kick: '{campo}' inválido")
    exigir(isinstance(r.get("completo"), bool), "Ranking de Kick: falta 'completo'")
    for campo in ("puesto_gta6", "puesto_gta5"):
        exigir(r.get(campo) is None or (es_entero(r[campo], 1) and r[campo] <= r["categorias"]),
               f"Ranking de Kick: '{campo}' inválido")
    comparadas = r.get("comparadas")
    exigir(isinstance(comparadas, list) and 0 < len(comparadas) <= 7, "Ranking de Kick: lista 'comparadas' inválida")
    ids = [c.get("id") for c in comparadas]
    exigir(len(set(ids)) == len(ids), "Ranking de Kick: categorías repetidas")
    for c in comparadas:
        exigir(es_entero(c.get("id"), 1), "Ranking de Kick: id de categoría inválido")
        exigir(isinstance(c.get("nombre"), str), "Ranking de Kick: categoría sin nombre")
        exigir(es_entero(c.get("puesto"), 1) and c["puesto"] <= r["categorias"], "Ranking de Kick: puesto inválido")
        exigir(es_entero(c.get("espectadores")), "Ranking de Kick: espectadores inválidos")
        exigir(es_entero(c.get("directos"), 1) and c["directos"] <= r["directos"], "Ranking de Kick: directos inválidos")
    puestos = [c["puesto"] for c in comparadas]
    exigir(puestos[:5] == sorted(puestos[:5]), "Ranking de Kick: puestos desordenados")


def _servidor(r):
    exigir(isinstance(r.get("ok"), bool), "Servidores: falta 'ok'")


CHEQUEOS = {
    "twitch": _twitch,
    "kick": _kick,
    "youtube": _youtube,
    "youtube_es": _youtube_es,
    "youtube_largos": _youtube_largos,
    "trends": _trends,
    "noticias": _noticias,
    "twitch_ranking": _twitch_ranking,
    "kick_ranking": _kick_ranking,
    "youtube_tendencias": _youtube_tendencias,
    "youtube_trailers": _youtube_trailers,
    "playstation": _servidor,
    "xbox": _servidor,
}


def medicion(m, linea, ahora, fuentes, secretos, ultima_t):
    """Comprueba la medición completa y la línea de texto que se va a guardar."""
    exigir(m.get("v") == VERSION, "versión de formato inesperada")
    exigir(es_iso(m.get("t")), "la hora de la medición no tiene formato UTC")
    t = a_fecha(m["t"])
    exigir(abs(t - ahora) < timedelta(minutes=10), "la hora de la medición no es la de ahora")
    exigir(ultima_t is None or m["t"] > ultima_t, "ya hay una medición igual o más nueva en el archivo")
    exigir("ejemplo" not in m, "una medición real no puede llevar la marca de ejemplo")
    exigir("\n" not in linea and "\r" not in linea, "la línea tiene saltos de línea")
    exigir(len(linea.encode("utf-8")) <= TAMANO_MAX_LINEA, "la medición pesa demasiado")
    for s in secretos:
        exigir(not s or s not in linea, "la medición contiene una clave: no se guarda")   # nunca se muestra cuál
    for nombre in fuentes:
        exigir(isinstance(m.get(nombre), dict), f"falta la fuente '{nombre}'")
        r = m[nombre]
        if "error" in r:
            exigir(isinstance(r["error"], str) and r["error"], f"{nombre}: error sin mensaje")
            exigir(set(r) <= {"error", "original"}, f"{nombre}: un hueco no puede traer datos")
        else:
            CHEQUEOS[nombre](r)
