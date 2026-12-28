"""Dibuja los edificios de los capítulos (tarea 11.2, franja de playa, elegida por Bruno el 2026-12-28)
y los escribe en web/hoteles.js. No editar ese archivo a mano: cambiar este programa y correrlo.

  python -X utf8 diseno/dibujar_capitulos.py

Usa las mismas piezas que la portada (diseno/dibujar_portada.py). Cada edificio es un <symbol>
aparte, con la base en y=240 y su propio ancho, para que nunca se estire con la ventana:
  - los nueve hoteles de la portada;
  - un hotel propio por capítulo: dia, mes, otros, archivo, rust;
  - tres hoteles nuevos, solo en Miami 2026: brisa26, prisma26, jardin26;
  - edificios de fondo: seis de 2026 y tres de los 80 (banda80, losa80, curva80);
  - atlantis: el edificio real de Miami (1982), delante, en "El mes".
Dibujos de Claude. Los colores salen de las variables de web/estilos.css, "Capítulos".
"""
import json
import math
import random

from dibujar_portada import (CAPAS_TORRE, PAREDES_HOTEL, RAIZ, TORRES_HOTEL, Dibujo, Hoteles, antena, n, vidrio)

SALIDA = RAIZ / "web" / "hoteles.js"
TORRE_PROPIA = {"dia": (66, 110, 53, 209)}
PARED_PROPIA = {"dia": (0, 176), "archivo": (0, 168)}


def T(): return Dibujo(CAPAS_TORRE)

def cubos():            # cajas de vidrio corridas
    D, r = T(), random.Random(1); W = 70
    for i, x in enumerate((10, 4, 12, 6, 0, 8, 3)):
        y = 30 + i*30; vidrio(D, r, x, y, 54, 30, piso=10, mull=6.75, brillo=False, luces=.14)
        D.poli("brillo", [(x+6, y), (x+16, y), (x+8, y+30), (x, y+30), (x, y+22)]); D.r("blanco", x, y, 54, 2)
    antena(D, 36, 14, 30); return W, D.svg()
def costillas():        # costillas blancas curvas por fuera
    D, r = T(), random.Random(2); W = 66
    vidrio(D, r, 4, 26, 58, 214, piso=8, mull=5.8, luces=.12); D.r("blanco", 2, 23, 62, 3.4); D.r("cuerpo", 16, 13, 34, 10); D.r("blanco", 14, 11, 38, 2)
    for s in (1, -1):
        X = lambda v: 33 + s*v
        for k in (0, 8): D.p("exo", f"M{n(X(27-k))} 240C{n(X(27-k))} 180 {n(X(4+k*.4))} 178 {n(X(4+k*.4))} 132C{n(X(4+k*.4))} 86 {n(X(27-k))} 84 {n(X(27-k))} 26")
    return W, D.svg()
def olas():             # losas onduladas con jardineras
    D, r = T(), random.Random(3); W = 84
    vidrio(D, r, 10, 58, 62, 182, piso=11, mull=6.2, luces=.12, lineas=False)
    for i in range(17):
        y = 58 + i*11; a = 6+4*math.sin(i*.6); b = 76+4*math.sin(i*.6+1.5); D.rr("blanco", a, y, b-a, 3, 1.5)
        if i % 3 == 1:
            for k in range(3): D.c("verde2" if k % 2 else "verde1", a+8+k*5, y-1.4, 2.6)
    for k in range(6): D.c("verde1" if k % 2 else "verde2", 18+k*9, 55, 4.4)
    return W, D.svg()
def bisel():            # aguja con techo inclinado y aletas verticales
    D, r = T(), random.Random(4); W = 52
    D.p("cuerpo", "M4 240V44L48 16V240z"); D.p("sombra", "M32 240V26.2L48 16V240z")
    for x in range(9, 48, 5): D.l("mull", x, 44-(x-4)*28/44+1, x, 240)
    for y in range(52, 240, 9): D.l("linea", 4, y, 48, y)
    for _ in range(16): D.r("luz", 5.5+5*r.randrange(8), 55+9*r.randrange(19), 3, 4.5)
    D.l("blanco_t", 4, 44, 48, 16); return W, D.svg()
def jardin():           # dos volúmenes con un jardín abierto entre medio
    D, r = T(), random.Random(5); W = 72
    vidrio(D, r, 4, 42, 60, 66, piso=9, mull=6, luces=.12); vidrio(D, r, 4, 136, 60, 104, piso=9, mull=6, luces=.12)
    for x in (8, 31, 56): D.r("blanco", x, 108, 3.4, 28)
    D.r("blanco", 1, 105, 66, 3.2); D.r("blanco", 1, 134, 66, 3.4); D.r("blanco", 1, 40, 66, 2.6)
    for x, k in ((16, 6), (24, 5), (41, 7), (50, 5)): D.c("verde2", x, 131-k*.4, k); D.c("verde1", x-1.6, 129-k*.4, k*.6)
    antena(D, 48, 26, 40); return W, D.svg()
def obra():             # torre en construcción con grúa
    D, r = T(), random.Random(6); W = 78
    vidrio(D, r, 14, 110, 50, 130, piso=10, mull=6.25, luces=.05)
    for y in range(70, 111, 10): D.r("sombra", 12, y, 54, 2.2)
    for x in (15, 30, 45, 60): D.r("sombra", x, 70, 2.6, 40)
    D.r("grua", 36, 24, 1.6, 46); D.r("grua", 41, 24, 1.6, 46); D.p("grua_t", "M37 28L42 36L37 44L42 52L37 60L42 68")
    D.r("grua", 2, 28, 82, 2.4); D.poli("grua", [(37, 24), (39.4, 12), (42, 24)]); D.l("grua_t", 39.4, 13, 4, 28); D.l("grua_t", 39.4, 13, 82, 28)
    D.r("grua", 2, 30, 10, 7); D.l("grua_t", 74, 30, 74, 58); D.r("grua", 71, 58, 6, 4); D.c("aviso", 39.4, 11, 1.8); return W, D.svg()
# --- fondo de 1986: pocas torres, más bajas y macizas, con ventanas en banda
def banda80():          # oficina de piedra con esquinas escalonadas
    D, r = T(), random.Random(7); W = 74
    for x, w, y in ((4, 66, 96), (12, 50, 80), (20, 34, 66)): D.r("cuerpo", x, y, w, 240-y); D.r("blanco", x, y, w, 1.6)
    D.r("sombra", 54, 80, 8, 16); D.r("sombra", 48, 96, 22, 144)
    for y in range(104, 236, 9):
        D.r("sombra", 8, y, 58, 4)
        for x in range(9, 64, 6):
            if r.random() < .3: D.r("luz", x, y, 4.4, 4)
    antena(D, 37, 46, 66); return W, D.svg()
def losa80():           # condominio ancho con balcones corridos
    D, r = T(), random.Random(8); W = 86
    D.r("cuerpo", 4, 104, 78, 136); D.r("sombra", 60, 104, 22, 136); D.r("blanco", 4, 102, 78, 2); D.r("cuerpo", 30, 92, 24, 10); D.r("blanco", 28, 91, 28, 1.6)
    for y in range(111, 234, 11):
        D.r("sombra", 8, y, 70, 5)
        for x in range(9, 76, 7):
            if r.random() < .26: D.r("luz", x, y, 5, 5)
        D.l("linea", 4, y+7, 82, y+7)
    return W, D.svg()
def curva80():          # torre curva en tres gradas con bandas de luz
    D, r = T(), random.Random(9); W = 70
    for x, w, y in ((4, 60, 124), (4, 48, 96), (4, 36, 74)): D.p("cuerpo", f"M{x} 240V{y}h{w-14}q14 0 14 14V240z"); D.p("blanco_t", f"M{x} {y}h{w-14}q14 0 14 14")
    for y in range(84, 238, 8): D.l("linea", 4, y, 40 if y < 96 else 52 if y < 124 else 64, y)
    for _ in range(18): D.r("luz", 6+6*r.randrange(5), 102+8*r.choice([0, 1, *range(3, 16)]), 4.6, 4)
    return W, D.svg()

def atlantis():         # el Atlantis de verdad (Miami, 1982): hueco con palmera y escalera de caracol roja
    D, r = T(), random.Random(8); W = 118; rojo, azul, oro = "#ff3b4e", "#2f8bff", "#ffd319"
    for x, y, w, h in ((4, 84, 108, 34), (4, 118, 40, 38), (82, 118, 30, 38), (4, 156, 108, 84)): D.r("cuerpo", x, y, w, h)
    D.r("lejos", 44, 118, 38, 38)       # cielo del hueco
    for y in range(90, 208, 8):
        for x in range(8, 108, 8):
            if not (y+5 > 116 and y < 158 and x+6 > 42 and x < 84): D.r("luz" if r.random() < .26 else "sombra", x, y, 6, 5)
    D.r("blanco", 4, 82, 108, 2.2)
    e = f'<path fill="none" stroke="{oro}" stroke-width="2" d="M44 118h38v38h-38z"/>'
    e += f'<path fill="{rojo}" d="M28 82L52 62V82z"/><path fill="none" stroke="{azul}" stroke-width="2" d="M4 112.5H112M4 168.5H112"/>'
    e += f'<path fill="none" stroke="{rojo}" stroke-width="2.2" stroke-linecap="round" d="M73 121V154M67 152q6 4 12 0M67 145q6 4 12 0M67 138q6 4 12 0M67 131q6 4 12 0M67 124q6 4 12 0M79 152L67 145M79 145L67 138M79 138L67 131M79 131L67 124"/>'
    e += '<path fill="none" stroke="#3ddc84" stroke-width="2" stroke-linecap="round" d="M55 134q-6-3-8 3M55 134q-4-7-8-5M55 134q0-7 3-9M55 134q5-5 8-1M55 134q6 0 6 6"/><path fill="none" stroke="#c98a5a" stroke-width="1.8" d="M55 134q1 10-1 21"/>'
    e += f'<path fill="{azul}" d="M4 212h108v28H4z"/><path fill="var(--vent)" d="M10 218h34v16H10zM72 218h34v16H72zM50 217h16v23H50z"/><path fill="var(--luz)" d="M51.5 224h5.5v16h-5.5zM20 226h6v8h-6zM90 226h6v8h-6z"/><path fill="{oro}" d="M44 212h28v3H44z"/><path fill="var(--trim)" d="M4 238h108v2H4z"/>'
    return W, D.svg()+e

def torres():
    return [(f.__name__, *f()) for f in (cubos, costillas, olas, bisel, jardin, obra, banda80, losa80, curva80, atlantis)]

# --- hoteles nuevos de la fila de delante (solo Miami 2026)
def brisa26(H):         # hotel blanco con terrazas curvas, plantas y piscina en el techo
    D, r = H.D, random.Random(10); W = 134
    D.r("h2", 6, 96, 122, 144); D.r("trim", 4, 94, 126, 2.6); D.r("sombra", 6, 97, 5, 143); D.r("luz", 123, 97, 5, 143)
    for i in range(5):
        y = 102+i*22; D.r("vent", 12, y, 110, 14); D.r("reflejo", 12, y, 110, 4)
        for x in range(12, 122, 11):
            if r.random() < .28: D.r("vluz", x, y, 10, 14)
            D.r("trim", x-.5, y, 1, 13)
        x0 = -2 if i % 2 else 4; D.rr("trim", x0, y+13, 132, 4, 2); D.r("sombra", 6, y+17, 122, 2)
    D.r("h4", 34, 89, 60, 5); D.r("trim", 100, 82, 22, 2.2); D.r("trim", 103, 84, 1.6, 12); D.r("trim", 117, 84, 1.6, 12)
    D.r("acento", 6, 213, 122, 27); H.vidriera(r, 12, 218, 42, 17); H.vidriera(r, 80, 218, 42, 17); H.puerta(58, 219, 18, 19); H.marquesina(46, 211, 42); return W
def prisma26(H):        # vidrio con aletas de color y una terraza a media altura
    D, r = H.D, random.Random(11); W = 112
    D.r("vent", 4, 70, 72, 170); D.r("vent", 76, 122, 32, 118); D.r("reflejo", 4, 70, 30, 142); D.r("trim", 2, 68, 76, 3); D.r("trim", 74, 120, 36, 3)
    for f in range(9):
        for c in range(6):
            if r.random() < .3: D.r("vluz", 6+c*12, 78+f*15, 8, 9)
        D.r("trim", 4, 90+f*15 if f < 8 else 209, 72, 1)
    for x in range(14, 76, 12): D.r("franja", x, 71, 2.4, 141)
    for x in (84, 92, 100): D.r("h3", x, 123, 2.4, 89)
    for k in range(4): D.c("h1", 82+k*7, 117, 4)
    D.r("acento", 4, 212, 104, 28); D.r("trim", 4, 212, 104, 1.6); H.vidriera(r, 10, 219, 34, 16); H.vidriera(r, 72, 219, 30, 16); H.puerta(50, 219, 16, 19); return W
def jardin26(H):        # hotel de madera clara con lamas y jardín colgante
    D, r = H.D, random.Random(12); W = 146
    D.r("h5", 4, 128, 138, 112); D.r("h3", 40, 104, 74, 24); D.r("trim", 38, 102, 78, 2.6); D.r("trim", 2, 126, 142, 3); D.r("luz", 137, 129, 5, 111); D.r("sombra", 4, 129, 4, 111)
    for x in range(46, 110, 11): H.ventana(r, x, 110, 8, 12, alfeizar=False)
    for y in (137, 162, 187):
        for x in (12, 45, 78, 111): H.ventana(r, x, y, 24, 14, alfeizar=False)
        D.r("trim", 4, y+16, 138, 2.4)
        for k in range(17):
            if (k+y) % 5: D.c("h1", 10+k*8, y+16, 3.2+(k % 3)*.5)
    D.r("acento", 4, 212, 138, 28); H.vidriera(r, 12, 218, 44, 17); H.vidriera(r, 90, 218, 44, 17); H.puerta(64, 219, 18, 19); H.marquesina(52, 211, 42); return W
NUEVOS = {"brisa26": brisa26, "prisma26": prisma26, "jardin26": jardin26}


VIEJOS = {"brisa": (17, 143), "coral": (144, 241), "sol": (244, 406), "marea": (411, 517), "arcos": (526, 658), "ojos": (664, 782), "hotel": (791, 933), "mar": (943, 1043), "zigzag": (1050, 1185)}

class Propios(Hoteles):
    def dia(self):      # torre del reloj a las doce: la hora cero
        D, r = self.D, random.Random(1); W = 176
        D.r("h5", 0, 142, W, 98); D.r("h5", 20, 133, W-40, 9); D.r("h5", 40, 124, W-80, 9)
        for a, w, y in ((0, W, 142), (20, W-40, 133), (40, W-80, 124)): D.r("trim", a, y, w, 1.8)
        D.r("sombra", 0, 142, 4, 98); D.r("luz", W-5, 142, 5, 98)
        for y in (149, 170, 191):
            for x in (8, 27, 46, 116, 135, 154): self.ventana(r, x, y, 14, 12)
            self.cornisa(-3, y+15.5, 69, 2.2); self.cornisa(110, y+15.5, 69, 2.2)
        D.r("acento", 66, 74, 44, 166); D.r("acento", 71, 66, 34, 8); D.r("acento", 77, 59, 22, 7); D.r("acento", 83, 53, 10, 6)
        for a, w, y in ((66, 44, 74), (71, 34, 66), (77, 22, 59), (83, 10, 53)): D.r("trim", a, y, w, 1.5)
        D.r("sombra", 66, 74, 4, 166); self.aguja(88, 34, 53, 2.4)
        D.c("vluz", 88, 98, 17); D.c("trazo", 88, 98, 17); D.c("trazo2", 88, 98, 19.5)
        for dx, dy in ((0, -14), (14, 0), (0, 14), (-14, 0)): D.c("franja", 88+dx, 98+dy, 1.3)
        D.r("franja", 87, 85.5, 2, 13); D.r("franja", 86.2, 90, 3.6, 9); D.c("letrero", 88, 98, 2.6)
        D.rr("letrero", 68, 122, 40, 15, 2); D.rr("borde_letrero", 69.5, 123.5, 37, 12, 1.4)
        D.texto(88, 133.8, "00:00", 12, "var(--trim2)", ' letter-spacing=".6"')
        self.tubos((73, 80, 94.5, 101.5), 144, 206)
        D.r("acento", 2, 213, W-4, 25); self.vidriera(r, 8, 219, 50, 16); self.vidriera(r, 118, 219, 50, 16)
        self.puerta(79, 219, 18, 19); self.marquesina(58, 211, 60); return W

    def mes(self):      # 30 ventanas que se van apagando de arriba abajo
        D, r = self.D, random.Random(2); W = 128
        D.r("h4", 8, 74, 112, 166); D.r("h4", 20, 66, 88, 8); D.r("h4", 34, 59, 60, 7)
        for a, w, y in ((8, 112, 74), (20, 88, 66), (34, 60, 59)): D.r("trim", a, y, w, 1.8)
        D.r("sombra", 8, 74, 4, 166); D.r("luz", 116, 74, 4, 166)
        D.l("trazo", 42, 48, 42, 59); D.l("trazo", 86, 48, 86, 59)
        D.rr("letrero", 28, 24, 72, 25, 3); D.rr("borde_letrero", 29.8, 25.8, 68.4, 21.4, 2)
        D.texto(64, 43.5, "30 DÍAS", 14.5, "var(--trim2)", ' letter-spacing="1"')
        luz = [6, 5, 3, 1, 0]
        for f in range(5):
            y = 82 + f*25
            for c in range(6):
                x = 16 + c*17
                D.r("vluz" if c < luz[f] else "vent", x, y, 11, 15)
                if c >= luz[f]: D.poli("reflejo", [(x, y), (x+5.5, y), (x, y+9)])
                D.r("trim", x-.8, y+15, 12.6, 1.3)
            D.r("trim2", 8, y+19, 112, 1.2)
        D.r("h4", 0, 208, W, 14); D.r("trim", 0, 208, W, 1.6); D.r("acento", 0, 221, W, 17)
        self.toldo(6, 212, 40.5); self.toldo(81.5, 212, 40.5); self.vidriera(r, 8, 226, 38, 11); self.vidriera(r, 82, 226, 38, 11)
        self.puerta(56, 219, 16, 19); self.marquesina(50, 213, 28); return W

    def otros(self):    # dos torres frente a frente, unidas por un puente
        D, r = self.D, random.Random(3); W = 196
        for cap, x, w, top, pasos in (("h1", 0, 72, 80, ((8, 56, 72), (18, 36, 65))), ("h2", 124, 72, 118, ((8, 56, 110), (18, 36, 103)))):
            D.r(cap, x, top, w, 240-top); D.r("trim", x, top, w, 1.8)
            for a, b, y in pasos: D.r(cap, x+a, y, b, 8); D.r("trim", x+a, y, b, 1.5)
            D.r("sombra", x, top, 4, 240-top); D.r("luz", x+w-4, top, 4, 240-top)
            y = top + 10
            while y < 196:
                for c in range(4): self.ventana(r, x+7+c*15.5, y, 11, 12)
                y += 19
            D.r("acento", x+2, 213, w-4, 25); self.vidriera(r, x+7, 219, 26, 16); self.puerta(x+42, 219, 16, 19); self.marquesina(x+34, 211, 32)
        self.aguja(36, 44, 65); self.aguja(160, 84, 103)
        D.r("h3", 72, 150, 52, 24); D.r("trim", 72, 148.5, 52, 2.2); D.r("trim", 72, 173.5, 52, 2.2)
        self.vidriera(r, 75, 155, 46, 14, 7.7)
        D.l("trazo", 88, 140, 88, 148); D.l("trazo", 108, 140, 108, 148)
        D.rr("letrero", 80, 114, 36, 27, 4); D.rr("borde_letrero", 82, 116, 32, 23, 3)
        D.texto(98, 134.5, "VS", 20, "var(--trim2)")
        return W

    def archivo(self):  # fachada de cajones, algunos abiertos con papeles
        D, r = self.D, random.Random(4); W = 168
        D.r("h2", 0, 100, W, 140); D.r("h2", 14, 91, W-28, 9); D.r("trim", 14, 91, W-28, 1.6); self.cornisa(-4, 99, W+8, 3.4)
        D.r("sombra", 0, 104, 4, 136); D.r("luz", W-4, 104, 4, 136)
        for x in (38, 84, 130): D.l("trazo", x, 82, x, 91)
        D.rr("letrero", 24, 62, 120, 21, 3); D.rr("borde_letrero", 25.8, 63.8, 116.4, 17.4, 2)
        D.texto(84, 78.5, "ARCHIVO", 16, "var(--trim2)", ' letter-spacing="3"')
        abiertos = {(0, 2), (1, 0), (2, 3), (3, 1)}
        for f in range(4):
            for c in range(4):
                x, y = 9 + c*38.3, 111 + f*25
                if (f, c) in abiertos:
                    for k in range(4): D.r("vluz" if k % 2 else "reflejo", x+4+k*7, y-3-(k % 2)*2, 6, 6+(k % 2)*2)
                    D.r("acento", x-1.5, y+3, 38, 17); D.r("trim", x-1.5, y+3, 38, 1.5); D.r("sombra", x, y+20, 36, 3); dy = 3
                else:
                    D.r("vent", x, y, 35, 18); D.r("reflejo", x, y, 35, 4); dy = 0
                D.r("trim", x+10, y+5+dy, 15, 5); D.rr("trim2", x+12, y+13+dy, 11, 2.2, 1.1)
        D.r("acento", 2, 213, W-4, 25); self.vidriera(r, 8, 219, 50, 16); self.vidriera(r, 110, 219, 50, 16)
        self.puerta(74, 219, 20, 19); self.marquesina(62, 211, 44); return W

    def rust(self):     # motel de carretera con letrero alto
        D, r = self.D, random.Random(5); W = 214
        D.r("h1", 62, 156, 152, 84); D.r("trim", 56, 151, 162, 5); D.r("sombra", 62, 156, 152, 4); D.r("luz", 209, 156, 5, 84)
        for y in (163, 205):
            for x in (68, 117, 166):
                D.r("acento", x, y, 13, 29); D.r("trim", x-1.2, y-1.4, 15.4, 1.4); D.c("trim2", x+10, y+16, 1)
                self.ventana(r, x+18, y+4, 21, 15, .6)
        D.r("trim", 58, 193, 160, 4); D.r("sombra", 62, 197, 152, 3); self.baranda(62, 212, 183, 10); [D.r("trim", x, 102, 1.4, 136) for x in (20, 36.6)]
        for x in (60, 111, 160, 212): D.r("trim", x, 156, 1.8, 82)
        D.r("acento", 20, 96, 4, 142); D.r("acento", 34, 96, 4, 142)
        D.rr("letrero", -4, 70, 72, 32, 5); D.rr("borde_letrero", -1.8, 72.2, 67.6, 27.6, 3.5)
        D.texto(32, 94, "RUST", 25, "var(--trim2)", ' letter-spacing="1"')
        D.poli("trim2", [(29, 42), (32.5, 52), (43, 52.3), (34.7, 58.6), (37.6, 68.8), (29, 62.8), (20.4, 68.8), (23.3, 58.6), (15, 52.3), (25.5, 52)])
        D.rr("letrero", 4, 108, 50, 15, 2.5); D.rr("borde_letrero", 5.5, 109.5, 47, 12, 1.8); D.texto(29, 119.5, "ABIERTO", 10, "var(--trim2)")
        D.rr("poste", 14, 234, 30, 5, 2); return W


def uno(tabla, k):
    return [tabla[k]] if k in tabla else []


def simbolos():
    """Todos los edificios: (nombre, x del recuadro, ancho, dibujo)."""
    sal = []
    for k, (a, b) in VIEJOS.items():
        h = Hoteles(uno(TORRES_HOTEL, k), uno(PAREDES_HOTEL, k))
        getattr(h, k)()
        h.D.r("trim", a, 238, b - a, 2)
        h.farola(a - 8)
        sal.append((k, a - 16, b - a + 18, h.D.svg()))
    for k in ("dia", "mes", "otros", "archivo", "rust"):
        h = Propios(uno(TORRE_PROPIA, k), uno(PARED_PROPIA, k))
        w = getattr(h, k)()
        h.D.r("trim", 0, 238, w, 2)
        h.farola(-10)
        sal.append((k, -18, w + 34, h.D.svg()))
    for k, f in NUEVOS.items():
        h = Hoteles([], [])
        w = f(h)
        h.D.r("trim", 0, 238, w, 2)
        h.farola(-8)
        sal.append((k, -16, w + 20, h.D.svg()))
    for k, w, svg in torres():
        sal.append((k, -6, w + 12, svg))
    return sal


def main():
    sal = simbolos()
    svg = "".join(f'<symbol id="ho-{k}" viewBox="{n(x)} 0 {n(w)} 240" overflow="visible">{s}</symbol>' for k, x, w, s in sal)
    datos = {"svg": svg, "ancho": {k: w for k, _, w, _ in sal}}
    SALIDA.write_text("/* Generado por diseno/dibujar_capitulos.py. No editar a mano. */\nwindow.HOTELES = "
                      + json.dumps(datos, ensure_ascii=False) + ";\n", encoding="utf-8", newline="\n")
    print(f"{len(sal)} edificios en {SALIDA.relative_to(RAIZ)} ({SALIDA.stat().st_size / 1024:.0f} KB).")


if __name__ == "__main__":
    main()
