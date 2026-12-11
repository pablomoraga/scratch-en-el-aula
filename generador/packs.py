# -*- coding: utf-8 -*-
"""Packs de recursos para el alumnado (objetos, fondos y sonidos) de las Efemérides.

Cada efeméride tiene dos packs con los mismos objetos y sonidos del taller (mismos nombres, así sirve
la misma guía de programación) más sonidos extra, con distinto aspecto, para que en clase haya versiones variadas:
  · Pack A: los colores originales del taller.
  · Pack B: otra paleta de colores, otro ambiente en el fondo y otros sonidos.

Para cambiar un pack basta con tocar el diccionario PACKS de este archivo.
"""
import colorsys, re, copy
import assets
from sb import Project, Sprite

# ------------------------------------------------------------------ sonidos propios de los packs
# (frecuencia inicial, frecuencia final, duración en s, tipo: sin / sq / noise)
SONIDOS = {
    'campanilla':  [(1568, 1568, .12, 'sin'), (2093, 2093, .4, 'sin')],
    'cascabeles':  [(0, 0, .05, 'noise'), (2637, 2637, .08, 'sin'), (0, 0, .05, 'noise'), (2349, 2349, .2, 'sin')],
    'villancico':  [(659, 659, .2, 'sin'), (659, 659, .2, 'sin'), (659, 659, .4, 'sin'),
                    (659, 659, .2, 'sin'), (659, 659, .2, 'sin'), (659, 659, .4, 'sin'),
                    (659, 659, .2, 'sin'), (784, 784, .2, 'sin'), (523, 523, .3, 'sin'), (587, 587, .1, 'sin'), (659, 659, .6, 'sin')],
    'fanfarria':   [(392, 392, .12, 'sq'), (523, 523, .12, 'sq'), (659, 659, .12, 'sq'), (784, 784, .5, 'sq')],
    'atrapar':     [(500, 1200, .12, 'sin')],
    'zas':         [(1400, 300, .15, 'sq')],
    'nieve':       [(0, 0, .5, 'noise')],
    'brillo':      [(2000, 3200, .25, 'sin')],
    'risa':        [(700, 500, .1, 'sq'), (650, 450, .1, 'sq'), (600, 400, .1, 'sq'), (550, 350, .2, 'sq')],
    'uuuh':        [(330, 220, 1.0, 'sin')],
    'aleteo':      [(0, 0, .06, 'noise'), (0, 0, .06, 'noise'), (0, 0, .06, 'noise')],
    'pagina':      [(0, 0, .18, 'noise')],
    'ola':         [(0, 0, 1.2, 'noise')],
    'tambor':      [(120, 60, .25, 'sin'), (0, 0, .08, 'noise')],
}
for k, v in SONIDOS.items():
    assets.SOUNDS.setdefault(k, v)

# ------------------------------------------------------------------ definición de los packs
# hue: giro de tono (grados) por objeto; luz: multiplica la luminosidad; fondo: transformación del fondo
PACKS = {
    'efemeride-navidad': dict(
        nombre='Navidad',
        A=dict(titulo='Pueblo nevado',
               sonidos={'Regalo': ['campanilla', 'atrapar'], 'Saco': ['pop'], 'Arbol': ['villancico'], 'Copo': ['nieve']}),
        B=dict(titulo='Noche cerrada',
               hue={'Regalo': 160, 'Saco': 140, 'Arbol': 25, 'Copo': 0},
               fondo='noche',
               sonidos={'Regalo': ['cascabeles', 'brillo'], 'Saco': ['zas'], 'Arbol': ['fanfarria'], 'Copo': ['nieve']})),
    'efemeride-halloween': dict(
        nombre='Halloween',
        A=dict(titulo='Casa encantada',
               sonidos={'Calabaza': ['risa'], 'Fantasma': ['uuuh'], 'Murcielago': ['aleteo']}),
        B=dict(titulo='Casa de luna turquesa',
               hue={'Calabaza': 250, 'Murcielago': 120, 'Fantasma': 0}, fondo=('gira', 140),
               sonidos={'Calabaza': ['fanfarria'], 'Fantasma': ['zas'], 'Murcielago': ['brillo']})),
    'efemeride-paz': dict(
        nombre='Día de la Paz',
        A=dict(titulo='Cielo de día',
               sonidos={'Paloma': ['aleteo'], 'Corazon': ['brillo'], 'Robit': ['ding']}),
        B=dict(titulo='Atardecer',
               hue={'Robit': 180, 'Corazon': 300}, fondo='atardecer',
               sonidos={'Paloma': ['aleteo'], 'Corazon': ['campanilla'], 'Robit': ['fanfarria']})),
    'efemeride-carnaval': dict(
        nombre='Carnaval',
        A=dict(titulo='Teatro rojo',
               sonidos={'Robit': ['fanfarria', 'tambor'], 'Gorro': ['risa']}),
        B=dict(titulo='Teatro de colores',
               hue={'Robit': 180, 'Gorro': 150, 'Gafas': 90, 'Antifaz': 200}, fondo=('gira', 120),
               sonidos={'Robit': ['cascabeles', 'tambor'], 'Gorro': ['zas']})),
    'efemeride-andalucia': dict(
        nombre='Día de Andalucía',
        A=dict(titulo='Robit clásico',
               sonidos={'Robit': ['campanilla']}),
        B=dict(titulo='Robit turquesa',
               hue={'Robit': 180},
               sonidos={'Robit': ['fanfarria', 'brillo']})),
    'efemeride-libro': dict(
        nombre='Día del Libro',
        A=dict(titulo='Aventura de día',
               sonidos={'Libro': ['pagina'], 'Robit': ['campanilla']}),
        B=dict(titulo='Aventura al atardecer',
               hue={'Libro': 120, 'Robit': 180}, fondo='atardecer',
               sonidos={'Libro': ['pagina', 'brillo'], 'Robit': ['fanfarria']})),
    'efemeride-medio-ambiente': dict(
        nombre='Día del Medio Ambiente',
        A=dict(titulo='Mañana en el parque',
               sonidos={'Robit': ['fanfarria']}),
        B=dict(titulo='Tarde en el parque',
               hue={'Robit': 180}, fondo='atardecer',   # contenedores y residuos no cambian: su color tiene significado
               sonidos={'Robit': ['cascabeles', 'brillo']})),
    'efemeride-verano': dict(
        nombre='Fin de curso',
        A=dict(titulo='Playa a mediodía',
               sonidos={'Tabla': ['ola'], 'Concha': ['brillo'], 'Robit': ['fanfarria']}),
        B=dict(titulo='Playa al atardecer',
               hue={'Tabla': 120, 'Robit': 180, 'Medusa': 60, 'Concha': 200}, fondo='atardecer',
               sonidos={'Tabla': ['ola'], 'Concha': ['campanilla'], 'Robit': ['zas']})),
}

# ------------------------------------------------------------------ transformaciones de color
_HEX = re.compile(r'#([0-9a-fA-F]{6})\b')

def _hls(h):
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return colorsys.rgb_to_hls(r, g, b)

def _hex(r, g, b):
    return '#%02x%02x%02x' % tuple(max(0, min(255, round(x * 255))) for x in (r, g, b))

def gira(svg, grados=0, luz=1.0):
    """Gira el tono de los colores con saturación (el negro, el blanco y los grises no cambian)."""
    def f(m):
        h, l, s = _hls(m.group(1))
        if s > .15 and l > .06 and l < .96:
            h = (h + grados / 360) % 1
        l = max(0, min(1, l * luz))
        return _hex(*colorsys.hls_to_rgb(h, l, s))
    return _HEX.sub(f, svg)

def noche(svg):
    """Versión nocturna de un fondo: más oscuro y azulado; las luces amarillas siguen encendidas."""
    def f(m):
        h, l, s = _hls(m.group(1))
        if s > .5 and l > .45 and (h < .2 or h > .95):        # luces cálidas: se quedan
            return '#' + m.group(1)
        r, g, b = colorsys.hls_to_rgb(h, l * .55, s)
        r, g, b = r * .7 + .11 * .3, g * .7 + .16 * .3, b * .7 + .36 * .3
        return _hex(r, g, b)
    return _HEX.sub(f, svg)

def atardecer(svg):
    """Versión de atardecer: tonos más cálidos."""
    def f(m):
        h, l, s = _hls(m.group(1))
        r, g, b = colorsys.hls_to_rgb(h, l * .85, s)
        r, g, b = r * .62 + .99 * .38, g * .62 + .52 * .38, b * .62 + .30 * .38
        return _hex(r, g, b)
    return _HEX.sub(f, svg)

FONDOS = {'noche': noche, 'atardecer': atardecer}

def _variante(nombre, nuevo, fn, tabla):
    """Registra en la tabla de imágenes una copia transformada del disfraz o fondo."""
    if nuevo in tabla: return nuevo
    orig = tabla[nombre]
    d = copy.deepcopy(orig)
    d['data'] = fn(orig['data'])
    tabla[nuevo] = d
    return nuevo

# ------------------------------------------------------------------ construir los proyectos de cada pack
def proyecto_pack(base, letra, spec):
    """Proyecto sin programas con los objetos, fondos y sonidos del pack."""
    p = spec[letra]
    sufijo = '' if letra == 'A' else '_' + letra.lower()
    sprites = []
    for s in base.sprites:
        cos = list(s.costumes)
        if letra != 'A':
            g, luz = p.get('hue', {}).get(s.name, 0), p.get('luz', {}).get(s.name, 1)
            if g or luz != 1:
                cos = [_variante(c, c + sufijo, lambda x, g=g, luz=luz: gira(x, g, luz), assets.COSTUMES) for c in cos]
        snd = list(dict.fromkeys(list(s.sounds) + p.get('sonidos', {}).get(s.name, [])))
        sprites.append(Sprite(s.name, cos, [], x=s.x, y=s.y, size=s.size, direction=s.direction, visible=True,
                              sounds=snd, rotation=s.rotation))
    fondos = list(base.backdrops)
    if letra != 'A' and p.get('fondo'):
        f = p['fondo']
        if isinstance(f, tuple):                       # ('gira', grados)
            fn, etiqueta = (lambda x, g=f[1]: gira(x, g)), 'color'
        else:
            fn, etiqueta = FONDOS[f], f
        fondos = [_variante(b, b + '_' + etiqueta, fn, assets.BACKDROPS) for b in fondos]
    return Project(fondos, sprites, stage_sounds=list(base.stage_sounds))


# ------------------------------------------------------------------ web: recuadro de descarga y archivos
def carpeta(slug): return slug.replace('efemeride-', '')

def caja(slug):
    """Recuadro con los dos packs para la página del taller."""
    if slug not in PACKS: return ''
    n, P = carpeta(slug), PACKS[slug]
    def fila(L):
        base = '{{RES}}efemerides/%s/%s-pack-%s' % (n, n, L.lower())
        return ('<tr><td><b>Pack %s</b> · %s</td><td><a class="btn-dl" href="%s.zip" download>⬇ Pack completo (.zip)</a> '
                '<a class="btn-dl btn-dl2" href="%s.sb3" download>⬇ Solo la plantilla (.sb3)</a></td></tr>' % (L, P[L]['titulo'], base, base))
    return ('<div class="caja caja-reto"><p class="caja-t">🎒 Material para el alumnado</p>'
            '<p>Dos packs con los mismos objetos (y los mismos nombres, así vale la misma guía) pero distinto aspecto, fondo y sonidos. '
            'Repártelos por parejas o por mesas y habrá versiones distintas en clase.</p>'
            '<table class="tabla">' + fila('A') + fila('B') + '</table>'
            '<p class="dl-hint">La <b>plantilla</b> es un proyecto vacío con todo cargado: se abre en Scratch con <b>Archivo › Cargar desde tu ordenador</b> '
            'y se puede subir tal cual a Classroom. El <b>pack completo</b> trae además cada objeto (.sprite3), los fondos y los sonidos sueltos.</p></div>')

LEEME = """{titulo} · Pack {L}: {sub}
Scratch en el aula · https://pablomoraga.github.io/scratch-en-el-aula/

Qué hay aquí:
  {n}-pack-{l}.sb3  Plantilla: proyecto vacío con todos los objetos, fondos y sonidos.
                     En Scratch: Archivo > Cargar desde tu ordenador.
  objetos/           Cada objeto por separado (.sprite3). En Scratch: botón del gato > Subir objeto.
  fondos/            Los fondos. En Scratch: botón del escenario > Subir fondo.
  sonidos/           Los sonidos (.wav). En la pestaña Sonidos > Subir sonido.

Licencia CC BY-NC-ND 4.0 · Pablo Moraga. Se puede compartir sin modificar, sin fines comerciales y citando al autor.
"""

def construir(base_dir, projects, A, write_sprite3):
    """Escribe en base_dir/efemerides/<nombre>/ las plantillas y los zip de cada pack."""
    import os, zipfile, io
    hechos = []
    for slug, spec in PACKS.items():
        n = carpeta(slug)
        d = os.path.join(base_dir, 'efemerides', n)
        os.makedirs(d, exist_ok=True)
        for L in 'AB':
            l = L.lower()
            p = proyecto_pack(projects[slug], L, spec)
            sb3 = os.path.join(d, '%s-pack-%s.sb3' % (n, l))
            p.to_sb3(sb3, A)
            raiz = '%s-pack-%s/' % (n, l)
            with zipfile.ZipFile(os.path.join(d, '%s-pack-%s.zip' % (n, l)), 'w', zipfile.ZIP_DEFLATED) as z:
                z.write(sb3, raiz + os.path.basename(sb3))
                z.writestr(raiz + 'LEEME.txt', LEEME.format(titulo=spec['nombre'], L=L, l=l, n=n, sub=spec[L]['titulo']))
                for s in p.sprites:
                    tmp = '/tmp/_obj.sprite3'
                    write_sprite3(tmp, s.name, s.costumes, s.sounds, A)
                    z.write(tmp, raiz + 'objetos/%s.sprite3' % s.name.lower())
                for b in p.backdrops:
                    data, ext, _, _ = A.image(b)
                    z.writestr(raiz + 'fondos/%s.%s' % (b, ext), data)
                for snd in sorted({x for s in p.sprites for x in s.sounds} | set(p.stage_sounds)):
                    z.writestr(raiz + 'sonidos/%s.wav' % snd, A.wav(snd)[0])
            hechos.append(sb3)
    return hechos

def tabla_todas():
    """Tabla con los packs de todas las efemérides (para Para saber más)."""
    filas = ''
    for slug, spec in PACKS.items():
        n = carpeta(slug)
        enl = ' '.join('<a class="btn-dl%s" href="{{RES}}efemerides/%s/%s-pack-%s.%s" download>⬇ %s</a>' % (
                   '' if ext == 'zip' else ' btn-dl2', n, n, L.lower(), ext, ('Pack %s' % L) if ext == 'zip' else ('Plantilla %s' % L))
                   for L in 'AB' for ext in ('zip', 'sb3'))
        filas += '<tr><td><b>%s</b><br><small>A: %s · B: %s</small></td><td>%s</td></tr>' % (spec['nombre'], spec['A']['titulo'], spec['B']['titulo'], enl)
    return '<table class="tabla"><thead><tr><th>Efeméride</th><th>Descargas</th></tr></thead><tbody>' + filas + '</tbody></table>'
