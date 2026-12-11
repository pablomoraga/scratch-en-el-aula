# -*- coding: utf-8 -*-
"""Pixel art de los Proyectos de Medio (objetos, fondos y rótulos)."""
import math
from pixart import Canvas
from pixel import PAL, text_rows, svg as _svg
import sprites8 as S8, backdrops8 as B8

PAL.update({'1': '#3b7d2e', '2': '#e8f4ff', '3': '#c9a227', '4': '#d7263d', '5': '#6b3fa0', '6': '#f2c6a0', '7': '#c98b5b',
            '8': '#7f8c99', '9': '#f6e7b4'})

def done(c, shade=True):
    if shade: c.shade()
    c.outline()
    return c.rows()

# ------------------------------------------------------------------ agua y tiempo
def gota():
    c = Canvas(11, 14).circle(5, 9, 4.4, 'B').poly([(5, 0.5), (9, 7), (1, 7)], 'B')
    c.shade(); c.put(3, 7, ['W', 'W']); return done(c, False)

def vapor():
    c = Canvas(16, 12)
    for cx, cy, r in [(4, 7, 3.4), (8, 5, 4), (12, 7, 3.4), (8, 8, 3.5)]: c.circle(cx, cy, r, '2')
    c.put(5, 4, ['WW']); return done(c, False)

def nube():
    c = Canvas(26, 15)
    for cx, cy, r in [(6, 9, 5), (12, 6, 6), (19, 8, 5.5), (13, 10, 5)]: c.circle(cx, cy, r, 'w')
    c.shade(); c.put(8, 3, ['WWW']); return done(c, False)

def lluvia():
    c = Canvas(26, 22)
    for cx, cy, r in [(6, 7, 5), (12, 5, 5.5), (19, 7, 5), (13, 8, 4.5)]: c.circle(cx, cy, r, 'S')
    c.shade()
    for x, y in [(6, 15), (12, 17), (18, 15), (9, 19), (15, 20)]: c.rect(x, y, x, y + 1, 'B')
    return done(c, False)

def nieve():
    c = Canvas(26, 22)
    for cx, cy, r in [(6, 7, 5), (12, 5, 5.5), (19, 7, 5), (13, 8, 4.5)]: c.circle(cx, cy, r, 'w')
    c.shade()
    for x, y in [(6, 15), (12, 17), (18, 15), (9, 20), (16, 20)]: c.put(x - 1, y - 1, ['.W.', 'WWW', '.W.'])
    return done(c, False)

def arbol_estacion(cual):
    c = Canvas(22, 26)
    c.rect(9, 15, 12, 25, 'N')
    copa = {'primavera': 'G', 'verano': '1', 'otono': 'O', 'invierno': None}[cual]
    if copa:
        for cx, cy, r in [(11, 8, 7.5), (6, 11, 5), (16, 11, 5)]: c.circle(cx, cy, r, copa)
    else:
        for x0, y0, x1, y1 in [(10, 15, 4, 6), (11, 15, 11, 3), (12, 15, 18, 6), (11, 9, 7, 4), (11, 9, 15, 4)]: c.line(x0, y0, x1, y1, 'N')
    c.shade()
    if cual == 'primavera':
        for x, y in [(6, 7), (12, 4), (16, 9), (9, 12), (14, 13), (7, 11)]: c.px(x, y, 'P')
    if cual == 'otono':
        for x, y in [(3, 23), (17, 24), (6, 25)]: c.px(x, y, 'O')
    if cual == 'invierno':
        c.rect(3, 2, 18, 2, '.')
    return done(c, False)

def termometro():
    c = Canvas(9, 26).rect(2, 0, 6, 20, 'W').circle(4, 21.5, 3.8, 'R')
    c.rect(4, 6, 4, 19, 'R')
    for y in range(3, 19, 3): c.px(6, y, 'k')
    return done(c, False)

def hielo():
    c = Canvas(16, 16).poly([(2, 5), (9, 2), (15, 5), (15, 13), (8, 15.5), (1, 13)], 'L')
    c.shade(); c.put(4, 5, ['WW', 'W.']); c.line(8, 8, 8, 15, 'C'); return done(c, False)

def vaso_agua():
    c = Canvas(14, 18).poly([(1, 1), (13, 1), (11.5, 17), (2.5, 17)], 'z')
    c.poly([(1.8, 7), (12.2, 7), (11.5, 17), (2.5, 17)], 'B')
    c.shade('B'); c.put(3, 9, ['W', 'W']); return done(c, False)

# ------------------------------------------------------------------ animales
def oso_polar():
    c = Canvas(24, 15).ellipse(12, 8, 9, 5.5, 'W').circle(20, 6, 3.5, 'W')
    for x in (6, 10, 14, 17): c.rect(x, 12, x + 1, 14, 'W')
    c.circle(19, 3, 1.2, 'W'); c.shade(); c.px(21, 5, 'K'); c.px(23, 7, 'K'); return done(c, False)

def pinguino():
    c = Canvas(12, 18).ellipse(6, 10, 5, 7, 'K').ellipse(6, 11, 3.2, 5.5, 'W').circle(6, 4, 3.5, 'K')
    c.put(4, 3, ['W.W']); c.put(5, 5, ['YY']); c.put(3, 17, ['YY..YY']); return done(c, False)

def buho():
    c = Canvas(14, 17).ellipse(7, 10, 6, 6.5, 'N').circle(7, 5, 5, 'N')
    c.shade()
    c.put(2, 0, ['N........N'.replace('.', '.')]); c.circle(4.5, 5, 2, 'W'); c.circle(9.5, 5, 2, 'W')
    c.px(4, 5, 'K'); c.px(9, 5, 'K'); c.put(6, 7, ['YY']); c.put(4, 10, ['9.9.9', '.9.9.']); return done(c, False)

def ardilla():
    c = Canvas(18, 16).ellipse(13.5, 7, 4, 6.5, 'O').ellipse(7, 10, 5, 4.5, 'O').circle(4, 5, 3.4, 'O')
    c.shade('O'); c.put(3, 1, ['O']); c.px(3, 4, 'K'); c.put(5, 12, ['NN']); c.px(1, 6, 'K'); return done(c, False)

def conejo():
    c = Canvas(16, 16).ellipse(9, 11, 6, 4.5, 'w').circle(4.5, 8, 3.5, 'w')
    c.rect(3, 0, 4, 5, 'w'); c.rect(6, 1, 7, 5, 'w'); c.shade()
    c.px(3, 7, 'K'); c.px(1, 9, 'P'); c.circle(15, 10, 1.3, 'W'); return done(c, False)

def zorro():
    c = Canvas(24, 15).ellipse(11, 9, 7, 4, 'O').poly([(17, 8), (23.5, 3), (23, 11)], 'O').circle(5, 6, 3.6, 'O')
    c.poly([(2, 3.5), (3, 0), (5, 3)], 'O'); c.poly([(5.5, 3), (7, 0), (8, 3.5)], 'O')
    for x in (7, 9, 13, 15): c.rect(x, 12, x, 14, 'n')
    c.shade('O'); c.put(21, 4, ['WW', 'W.']); c.px(4, 5, 'K'); c.put(0, 7, ['K']); c.put(2, 8, ['WW']); return done(c, False)

def planta():
    c = Canvas(16, 16)
    for x0, x1, top in [(3, 5, 4), (7, 9, 1), (11, 13, 5), (5, 7, 7), (9, 11, 6)]:
        c.poly([(x0, 15), (x1, 15), ((x0 + x1) / 2, top)], 'G')
    c.shade(); return done(c, False)

def seta():
    c = Canvas(14, 14).ellipse(7, 5.5, 6.5, 4.5, 'R').rect(5, 8, 9, 13, 'W')
    c.rect(0, 8, 13, 13, '.'); c.ellipse(7, 5.5, 6.5, 4.5, 'R'); c.rect(1, 8, 12, 8, '.'); c.rect(5, 8, 9, 13, 'F')
    c.shade(); c.put(4, 3, ['W..W']); c.put(7, 5, ['W']); return done(c, False)

# ------------------------------------------------------------------ alimentos
def zanahoria():
    c = Canvas(10, 18).poly([(1.5, 5), (8.5, 5), (5, 17.5)], 'O'); c.put(3, 0, ['G.G', '.GG', 'GG.', '.G.'])
    c.shade('O'); c.put(3, 8, ['oo']); c.put(5, 11, ['oo']); return done(c, False)

def brocoli():
    c = Canvas(14, 16).rect(6, 9, 8, 15, 'V')
    for cx, cy, r in [(4, 6, 3.4), (10, 6, 3.4), (7, 4, 3.6), (7, 8, 3)]: c.circle(cx, cy, r, 'g')
    c.shade(); return done(c, False)

def donut():
    c = Canvas(16, 16).circle(8, 8, 7, 'i').circle(8, 7.5, 6, 'P').circle(8, 8, 2.2, '.')
    c.shade('i')
    for x, y in [(4, 5), (10, 4), (12, 8), (5, 10), (8, 11)]: c.px(x, y, 'Y' if (x + y) % 2 else 'C')
    return done(c, False)

def refresco():
    c = Canvas(10, 17).rect(1, 2, 8, 16, 'R').rect(2, 0, 7, 1, 'S'); c.rect(1, 7, 8, 10, 'W')
    c.shade('R'); c.put(3, 8, ['RRRR']); return done(c, False)

def caramelo():
    c = Canvas(18, 9).circle(9, 4.5, 3.8, 'M').poly([(5, 4.5), (0.5, 0.5), (0.5, 8.5)], 'P').poly([(13, 4.5), (17.5, 0.5), (17.5, 8.5)], 'P')
    c.shade(); c.put(7, 2, ['W', 'W']); return done(c, False)

def huevo():
    c = Canvas(11, 13).ellipse(5.5, 7, 4.6, 5.6, 'F'); c.shade(); c.put(3, 4, ['W', 'W']); return done(c, False)

def plato():
    c = Canvas(30, 9).ellipse(15, 4, 14.4, 3.8, 'W').ellipse(15, 3.6, 10, 2.4, 'z'); return done(c, False)

# ------------------------------------------------------------------ energía
def bombilla(on):
    c = Canvas(12, 18).circle(6, 6, 5.4, 'Y' if on else 'z').rect(4, 11, 7, 16, 'S')
    c.shade()
    if on: c.put(3, 3, ['HH', 'H.'])
    c.rect(4, 13, 7, 13, 's'); c.rect(4, 15, 7, 15, 's'); return done(c, False)

def tele(on):
    c = Canvas(22, 18).rect(0, 0, 21, 14, 'k').rect(2, 2, 19, 12, 'B' if on else 'K')
    c.rect(9, 15, 12, 15, 'k'); c.rect(6, 16, 15, 17, 'k')
    if on: c.put(4, 4, ['LLLL', 'LL..']); c.put(12, 8, ['GGGG', 'GGGGGG'])
    return done(c, False)

def radiador(on):
    c = Canvas(20, 16)
    for x in range(1, 19, 3): c.rect(x, 2, x + 1, 13, 'R' if on else 's')
    c.rect(0, 12, 19, 13, 'S'); c.rect(0, 2, 19, 3, 'S')
    if on:
        for x in (3, 9, 15): c.put(x, 0, ['P.', '.P'])
    return done(c, False)

def tierra():
    c = Canvas(16, 16).circle(8, 8, 7.2, 'B')
    c.shape(lambda x, y: (x - 8) ** 2 + (y - 8) ** 2 <= 7.2 ** 2 and ((x - 5) ** 2 / 9 + (y - 6) ** 2 / 6 < 1 or (x - 11) ** 2 / 5 + (y - 11) ** 2 / 9 < 1), 'G')
    c.shade(); c.put(4, 3, ['WW']); return done(c, False)

def hoja_barca():
    c = Canvas(20, 9).poly([(0.5, 4.5), (8, 0.5), (19.5, 4.5), (8, 8.5)], 'G'); c.line(1, 4, 19, 4, 'g'); c.shade(); return done(c, False)

def barca():
    c = Canvas(20, 16).poly([(0.5, 10), (19.5, 10), (16, 15.5), (4, 15.5)], 'N').rect(9, 1, 9, 10, 'n')
    c.poly([(10, 1), (17, 8.5), (10, 8.5)], 'W'); c.shade('N'); return done(c, False)

# ------------------------------------------------------------------ tarjetas con texto (se dibujan a 2 px)
COLORES_TARJETA = {'G': 'g', 'B': 'b', 'O': 'o', 'M': 'm', 'R': 'r', 'Y': 'y'}
def tarjeta(txt, col='B'):
    lineas = txt.split('|')
    filas = [text_rows(l, fg='W', shadow=COLORES_TARJETA[col]) for l in lineas]
    w = max(len(f[0]) for f in filas) + 8
    h = sum(len(f) for f in filas) + 2 * (len(filas) - 1) + 8
    c = Canvas(w, h).rect(0, 0, w - 1, h - 1, col)
    y = 4
    for f in filas:
        c.put((w - len(f[0])) // 2, y, f); y += len(f) + 2
    c.outline(); return c.rows()

OFICIOS = [('PESCADOR', 1), ('AGRICULTORA', 1), ('GANADERO', 1), ('APICULTORA', 1),
           ('CARPINTERO', 2), ('ALFARERA', 2), ('CONSTRUCTOR', 2), ('COSTURERA', 2),
           ('MEDICA', 3), ('MAESTRO', 3), ('CAMARERA', 3), ('CONDUCTOR', 3)]
COL_SECTOR = {1: 'G', 2: 'O', 3: 'B'}

ETAPAS = ['PREHISTORIA', 'EDAD|ANTIGUA', 'EDAD|MEDIA', 'EDAD|MODERNA', 'EDAD|CONTEMPORANEA']

SPRITES = {
    'gota': gota(), 'vapor': vapor(), 'nube_gris': nube(), 'lluvia': lluvia(), 'nieve_nube': nieve(),
    'arbol_primavera': arbol_estacion('primavera'), 'arbol_verano': arbol_estacion('verano'),
    'arbol_otono': arbol_estacion('otono'), 'arbol_invierno': arbol_estacion('invierno'),
    'termometro': termometro(), 'hielo': hielo(), 'vaso_agua': vaso_agua(),
    'oso_polar': oso_polar(), 'pinguino': pinguino(), 'buho': buho(), 'ardilla': ardilla(),
    'conejo': conejo(), 'zorro': zorro(), 'planta': planta(), 'seta': seta(),
    'zanahoria': zanahoria(), 'brocoli': brocoli(), 'donut': donut(), 'refresco': refresco(), 'caramelo': caramelo(),
    'huevo': huevo(), 'plato': plato(),
    'bombilla_on': bombilla(True), 'bombilla_off': bombilla(False), 'tele_on': tele(True), 'tele_off': tele(False),
    'radiador_on': radiador(True), 'radiador_off': radiador(False),
    'tierra': tierra(), 'hoja_barca': hoja_barca(), 'barca': barca(),
}
for nombre, sec in OFICIOS:
    SPRITES['oficio_' + nombre.lower()] = tarjeta(nombre, COL_SECTOR[sec])
PX = {k: 2 for k in SPRITES if k.startswith('oficio_')}
PX.update({'tierra': 3})

# ------------------------------------------------------------------ fondos (120 x 90)
W, H = 120, 90

def ciclo_agua():
    c = Canvas(W, H)
    B8.bands(c, ['A', 'A', 'a'], 0, 60)
    c.poly([(60, 60), (95, 18), (120, 40), (120, 60)], 'S'); c.poly([(88, 27), (95, 18), (102, 26), (98, 29), (92, 28)], 'W')
    c.poly([(40, 60), (70, 35), (100, 60)], 'e'); c.rect(0, 60, W - 1, H - 1, 'E')
    c.rect(0, 62, 44, H - 1, 'D'); c.rect(0, 62, 44, 63, 'a')
    for x in range(2, 44, 6): c.rect(x, 66 + (x % 4), x + 2, 66 + (x % 4), 'L')
    pts = [(98, 40), (92, 50), (84, 58), (74, 64), (62, 68), (50, 70), (44, 71)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for t in range(0, 11):
            x = x0 + (x1 - x0) * t / 10; y = y0 + (y1 - y0) * t / 10
            c.rect(int(x) - 1, int(y), int(x) + 1, int(y) + 1, 'D')
    B8.cloud(c, 4, 6)
    return c.rows()

def habitats():
    c = Canvas(W, H)
    c.rect(0, 0, 39, H - 1, 'D'); c.rect(0, 0, 39, 8, 'A')
    for y in range(14, H, 12): c.rect(4 + (y % 7), y, 10 + (y % 7), y, 'L')
    c.rect(40, 0, 79, H - 1, 'A'); c.rect(40, 62, 79, H - 1, 'E')
    for x in (46, 60, 72):
        c.rect(x, 40, x + 2, 64, 't'); c.circle(x + 1, 36, 7, 'e'); c.circle(x + 1, 33, 4.5, 'E')
    c.rect(80, 0, W - 1, H - 1, 'z'); c.rect(80, 62, W - 1, H - 1, 'W')
    c.poly([(84, 62), (96, 40), (108, 62)], 'x'); c.poly([(100, 62), (112, 46), (120, 58), (120, 62)], 'W')
    for x in (39, 40, 79, 80): c.rect(x, 0, x, H - 1, 'K')
    return c.rows()

def sectores():
    c = Canvas(W, H).rect(0, 0, W - 1, H - 1, 'z')
    c.rect(0, 62, 39, H - 1, 'G'); c.rect(40, 62, 79, H - 1, 'O'); c.rect(80, 62, W - 1, H - 1, 'B')
    for x in (39, 40, 79, 80): c.rect(x, 62, x, H - 1, 'K')
    c.rect(0, 62, W - 1, 62, 'K')
    return c.rows()

def laboratorio():
    c = Canvas(W, H).rect(0, 0, W - 1, H - 1, 'x')
    for y in range(0, 64, 8):
        for x in range((y // 8) % 2 * 4, W, 8): c.rect(x, y, x + 3, y + 3, 'z')
    c.rect(0, 64, W - 1, 66, 'i'); c.rect(0, 67, W - 1, H - 1, 't')
    return c.rows()

def casa():
    c = Canvas(W, H).rect(0, 0, W - 1, H - 1, 'A')
    c.poly([(4, 22), (60, 2), (116, 22)], 'J'); c.rect(8, 22, 111, 85, 'F')
    c.rect(8, 53, 111, 54, 'u'); c.rect(59, 22, 60, 85, 'u')
    c.rect(0, 86, W - 1, H - 1, 'E')
    for x0, y0 in [(10, 24), (62, 24), (10, 55), (62, 55)]:
        c.rect(x0, y0 + 24, x0 + 47, y0 + 29, 'f')
    c.rect(20, 30, 30, 38, 'a'); c.rect(80, 62, 90, 70, 'a')
    return c.rows()

def rio():
    c = Canvas(W, H).rect(0, 0, W - 1, H - 1, 'A')
    c.poly([(60, 40), (100, 4), (120, 14), (120, 40)], 'S'); c.poly([(94, 10), (100, 4), (106, 9), (100, 12)], 'W')
    c.rect(0, 40, W - 1, H - 1, 'E'); c.poly([(30, 40), (60, 22), (95, 40)], 'e')
    c.rect(0, 74, W - 1, H - 1, 'D'); c.rect(0, 74, W - 1, 75, 'a')
    pts = [(100, 14), (96, 24), (88, 32), (84, 42), (72, 50), (58, 54), (40, 60), (26, 66), (14, 72), (8, 76)]
    for i, ((x0, y0), (x1, y1)) in enumerate(zip(pts, pts[1:])):
        wdt = 1 + i // 3
        for t in range(0, 13):
            x = x0 + (x1 - x0) * t / 12; y = y0 + (y1 - y0) * t / 12
            c.rect(int(x) - wdt, int(y), int(x) + wdt, int(y) + 1, 'D')
    return c.rows()

def cuerpo():
    c = Canvas(W, H).rect(0, 0, W - 1, H - 1, 'x')
    c.circle(60, 14, 10, '6'); c.rect(56, 23, 64, 28, '6')
    c.poly([(40, 30), (80, 30), (78, 88), (42, 88)], '6'); c.rect(42, 28, 78, 32, '6')
    c.rect(30, 32, 38, 70, '6'); c.rect(82, 32, 90, 70, '6')
    c.rect(54, 17, 66, 19, '4')                         # boca
    c.rect(59, 20, 61, 42, 'P')                         # esófago
    c.ellipse(66, 46, 7, 5, 'R')                        # estómago
    for y in range(56, 78, 4): c.rect(50, y, 70, y + 2, 'P')   # intestino delgado
    c.rect(46, 52, 48, 82, 'i'); c.rect(46, 52, 74, 54, 'i'); c.rect(72, 52, 74, 82, 'i')   # intestino grueso
    c.put(55, 12, ['K....K'])
    return c.rows()

def linea_tiempo():
    c = Canvas(W, H).rect(0, 0, W - 1, H - 1, 'F')
    cols = ['N', 'Y', 'M', 'B', 'G']
    for i, col in enumerate(cols):
        c.rect(i * 24, 50, i * 24 + 23, 62, col)
        c.rect(i * 24, 50, i * 24, 62, 'K')
    c.rect(0, 49, W - 1, 49, 'K'); c.rect(0, 63, W - 1, 63, 'K')
    return c.rows()

BACKS = {'ciclo_agua': ciclo_agua(), 'habitats': habitats(), 'sectores': sectores(), 'laboratorio': laboratorio(),
         'casa': casa(), 'rio': rio(), 'cuerpo': cuerpo(), 'linea_tiempo': linea_tiempo()}

# rótulos en píxeles pequeños (2 px) que se dibujan encima de los fondos: (x, y en px de Scratch, texto, color)
ROTULOS = {
    'habitats': [(36, 330, 'MAR', 'W'), (204, 330, 'BOSQUE', 'W'), (372, 330, 'POLO', 'b')],
    'sectores': [(20, 300, 'PRIMARIO', 'W'), (172, 300, 'SECUNDARIO', 'W'), (342, 300, 'TERCIARIO', 'W'),
                 (64, 326, 'TECLA 1', 'K'), (216, 326, 'TECLA 2', 'K'), (376, 326, 'TECLA 3', 'K')],
    'rio': [(332, 4, 'NACIMIENTO', 'K'), (330, 96, 'CURSO ALTO', 'K'), (180, 176, 'CURSO MEDIO', 'K'),
            (40, 230, 'CURSO BAJO', 'K'), (6, 326, 'DESEMBOCADURA', 'W')],
    'cuerpo': [(268, 64, 'BOCA', 'K'), (268, 120, 'ESOFAGO', 'K'), (330, 178, 'ESTOMAGO', 'K'),
               (296, 270, 'INTESTINO|DELGADO', 'K'), (8, 270, 'INTESTINO|GRUESO', 'K')],
    'linea_tiempo': [(i * 96 + 48, 270, ['PREHIST.', 'ANTIGUA', 'MEDIA', 'MODERNA', 'CONTEMP.'][i], 'K') for i in range(5)] +
                    [(i * 96 + 44, 210, str(i + 1), 'W') for i in range(5)] +
                    [(8, 300, '-3000', 'K'), (88, 300, '476', 'K'), (184, 300, '1492', 'K'), (280, 300, '1789', 'K'), (380, 300, 'HOY', 'K')],
}

def rotulos_svg(nombre):
    out = []
    for x, y, txt, col in ROTULOS.get(nombre, []):
        yy = y
        for linea in txt.split('|'):
            filas = text_rows(linea, fg=col, shadow='.')
            ancho = len(filas[0]) * 2
            x0 = x - ancho // 2 if nombre == 'linea_tiempo' else x
            for j, f in enumerate(filas):
                for i, ch in enumerate(f):
                    if ch in PAL:
                        out.append('<rect x="%d" y="%d" width="2" height="2" fill="%s"/>' % (x0 + i * 2, yy + j * 2, PAL[ch]))
            yy += 18
    return ''.join(out)

S8.SPRITES.update(SPRITES)
S8.PX.update(PX)
B8.BACKS.update(BACKS)
