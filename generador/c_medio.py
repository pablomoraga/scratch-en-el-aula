# -*- coding: utf-8 -*-
"""Proyectos de Conocimiento del Medio (3.º a 5.º de Primaria): repaso del tema + proyecto de Scratch."""
from common import *
import medio8   # registra los dibujos de estos proyectos
from c_experto import GROUPS

SEC = 'medio'
G_AGUA, G_VIDA, G_MATERIA, G_SOCIEDAD = 'Agua, tiempo y paisaje', 'Seres vivos y salud', 'Materia y energía', 'Sociedad, historia y universo'
GROUPS.extend([
    ('m-agua', G_AGUA, 'El ciclo del agua, las estaciones y el viaje de un río.', None),
    ('m-vida', G_VIDA, 'Animales y hábitats, cadenas alimentarias, el aparato digestivo y la alimentación saludable.', None),
    ('m-materia', G_MATERIA, 'Los estados de la materia y el ahorro de energía en casa.', None),
    ('m-sociedad', G_SOCIEDAD, 'Los sectores económicos, las etapas de la Historia y el Sistema Solar.', None),
])

def repaso(curso, explicacion, vocab, preguntas):
    """Bloque «Repasamos» previo al proyecto."""
    voc = '<table class="tabla"><tbody>%s</tbody></table>' % ''.join('<tr><td><b>%s</b></td><td>%s</td></tr>' % (a, b) for a, b in vocab)
    preg = ''.join('<details class="ayuda"><summary>❓ %s</summary><p>%s</p></details>' % (q, r) for q, r in preguntas)
    return ('<div class="repaso"><h3>Repasamos <small>· %s</small></h3>%s<h4>Palabras clave</h4>%s<h4>Comprueba lo que sabes</h4>%s</div>'
            % (curso, P(*explicacion), voc, preg))

n = [0]
def M(group, *a, **k):
    n[0] += 1
    reto(SEC, 'M%02d' % n[0], 'medio-%02d' % n[0], *a, group=group, **k)

def rob(x, y, s=60, scripts=(), snd=('ding', 'error', 'victoria')):
    return Sprite('Robit', ['robit1', 'robit2', 'robit3'], list(scripts), x=x, y=y, size=s, sounds=list(snd))

def bien(txt='¡Correcto!'): return [chv('puntos', 1), play('ding'), say(txt, 1)]

# ====================================================================== 1. Ciclo del agua
M(G_AGUA, 'El viaje de una gota: el ciclo del agua', 1, '30 min', ['secuencia', 'disfraces', 'deslizar'],
  'Animar el viaje de una gota de agua: se evapora con el calor del sol, forma una nube, cae en forma de lluvia y vuelve al mar por el río.',
  ['La gota empieza en el mar. Al pulsar <b>espacio</b> cambia al disfraz <i>vapor</i> y sube despacio (evaporación).',
   'Arriba cambia al disfraz <i>nube</i> y se hace más grande (condensación).',
   'La nube se desliza hasta la montaña y cambia a <i>lluvia</i> (precipitación).',
   'Vuelve a ser gota y baja por el río hasta el mar, deslizándose de un punto a otro.',
   'Cada vez que termina una vuelta, suma 1 a la variable <i>vueltas</i>.'],
  ['Para que suba despacio usa <i>deslizar en … segs a x: y:</i>.', 'Haz que la gota diga el nombre de cada fase en el momento en que ocurre.',
   'Para el río, une varios bloques de deslizar siguiendo el cauce azul del fondo.'],
  Project(['ciclo_agua'], [
      Sprite('Sol', ['sol'], [[flag(), forever(turn(2))]], x=-190, y=140),
      Sprite('Gota', ['gota', 'vapor', 'nube_gris', 'lluvia'], [
          [flag(), setv('vueltas', 0), costume('gota'), setsize(100), gotoxy(-150, -110), say('Soy una gota del mar. Pulsa espacio para empezar mi viaje', 3)],
          [key('space'), costume('gota'), setsize(100), gotoxy(-150, -110), say('El sol calienta el agua del mar...', 2),
           costume('vapor'), say('¡Evaporación! Me convierto en vapor y subo', 1), glide(3, -60, 110),
           costume('nube_gris'), setsize(130), say('Me enfrío y me junto con otras gotas: ¡condensación!', 2.5),
           glide(3, 140, 115), costume('lluvia'), say('¡Precipitación! Caigo en forma de lluvia', 2),
           costume('gota'), setsize(100), glide(1, 152, 20), say('Bajo por el río...', 1),
           glide(1, 112, -16), glide(1, 56, -76), glide(1, -40, -100), glide(1, -150, -110),
           chv('vueltas', 1), play('ding'), say('¡He vuelto al mar! El ciclo vuelve a empezar', 2)]], sounds=['ding'])],
      variables=['vueltas'], shown=['vueltas']),
  ['Añade la nieve: si la nube está sobre la montaña, que caiga nieve y luego se derrita (fusión).',
   'Que el sol diga «¡Qué calor!» cuando la gota empieza a evaporarse (usa mensajes).',
   'Dibuja con el lápiz el camino que recorre la gota.'],
  previo=repaso('3.º de Primaria', [
      'El agua del planeta está siempre en movimiento y pasa por distintos estados. A este recorrido sin fin lo llamamos <b>ciclo del agua</b>.',
      'El sol calienta el agua de mares, ríos y lagos, que se <b>evapora</b> y sube como vapor. Arriba hace frío: el vapor se <b>condensa</b> en gotitas que forman las nubes. '
      'Cuando las gotas pesan demasiado, caen como lluvia, nieve o granizo (<b>precipitación</b>). El agua corre por ríos o se filtra bajo tierra y vuelve al mar.'],
      [('Evaporación', 'El agua líquida se convierte en vapor por el calor.'), ('Condensación', 'El vapor se enfría y se vuelve gotitas de agua: así se forman las nubes.'),
       ('Precipitación', 'El agua cae de las nubes: lluvia, nieve o granizo.'), ('Escorrentía', 'El agua de lluvia que corre por la superficie hasta los ríos y el mar.')],
      [('¿Qué hace que el agua del mar se evapore?', 'El calor del sol.'),
       ('¿Cómo se llama el paso de vapor a gotitas de agua?', 'Condensación. Así se forman las nubes.'),
       ('Nombra tres formas de precipitación.', 'Lluvia, nieve y granizo.')]))

# ====================================================================== 2. Animales y hábitats
M(G_VIDA, 'Cada animal a su hábitat', 2, '35 min', ['listas', 'sensores', 'condicionales'],
  'Un juego en el que hay que arrastrar cada animal al lugar donde vive: el mar, el bosque o el polo.',
  ['Crea la lista <i>hábitat</i> con el lugar de cada disfraz, en el mismo orden: mar, mar, bosque, bosque, polo, polo.',
   'Al recibir <i>nuevo</i>, el animal elige un disfraz al azar y aparece arriba. Hazlo arrastrable con <i>fijar modo de arrastre</i>.',
   'Espera a que lo cojan y lo suelten. Según su posición x, la variable <i>zona</i> vale mar (izquierda), bosque (centro) o polo (derecha).',
   'Si la zona coincide con el elemento de la lista que toca a su disfraz, suma un acierto.',
   'Tras 6 animales, di cuántos aciertos hay.'],
  ['El número de disfraz te sirve para buscar en la lista: <i>elemento (número de disfraz) de hábitat</i>.',
   'Los límites entre zonas están en x = -80 y x = 80.'],
  Project(['habitats'], [
      Sprite('Animal', ['pez', 'medusa', 'buho', 'ardilla', 'pinguino', 'oso_polar'], [
          [flag(), setv('aciertos', 0), setv('ronda', 0), lclear('hábitat')] + [ladd(h, 'hábitat') for h in ['mar', 'mar', 'bosque', 'bosque', 'polo', 'polo']] +
          [dragmode('draggable'), send('nuevo')],
          [recv('nuevo'), costume(rnd(1, 6)), gotoxy(0, 130), say('¿Dónde vivo? Arrástrame a mi hábitat'),
           until(and_(mousedown(), touching('_mouse_'))), until(not_(mousedown())), say(''),
           setv('zona', 'bosque'), if_(lt(xpos(), -80), setv('zona', 'mar')), if_(gt(xpos(), 80), setv('zona', 'polo')),
           ifelse(eq(v('zona'), litem(costnum(), 'hábitat')),
                  [chv('aciertos', 1), play('ding'), say(join('¡Sí! Vivo en el ', v('zona')), 2)],
                  [play('error'), say(join('No... yo vivo en el ', litem(costnum(), 'hábitat')), 2)]),
           chv('ronda', 1),
           ifelse(lt(v('ronda'), 6), [send('nuevo')], [say(join('¡Fin! Aciertos: ', join(v('aciertos'), ' de 6')), 4)])]],
          sounds=['ding', 'error'])],
      variables=['aciertos', 'ronda', 'zona'], lists=['hábitat'], shown=['aciertos']),
  ['Añade más animales (dibújalos tú) y un cuarto hábitat, por ejemplo el desierto.',
   'Cuando acierte, que el animal diga una adaptación: «Tengo mucha grasa para no pasar frío».',
   'Clasifica en vertebrados e invertebrados en lugar de por hábitat.'],
  previo=repaso('3.º de Primaria', [
      'Los seres vivos nacen, se alimentan, se relacionan, se reproducen y mueren. Cada animal vive en un <b>hábitat</b>: el lugar que le da alimento, refugio y las condiciones que necesita.',
      'Los animales tienen <b>adaptaciones</b>, características que les ayudan a sobrevivir en su hábitat: el oso polar tiene pelo espeso y grasa contra el frío, '
      'los peces respiran por branquias y tienen aletas, el búho ve de noche para cazar.'],
      [('Hábitat', 'Lugar donde vive un ser vivo.'), ('Adaptación', 'Característica que ayuda a un ser vivo a sobrevivir en su hábitat.'),
       ('Vertebrado', 'Animal con esqueleto interno y columna vertebral (peces, anfibios, reptiles, aves y mamíferos).'),
       ('Invertebrado', 'Animal sin columna vertebral, como la medusa, el caracol o los insectos.')],
      [('¿Qué adaptación ayuda al oso polar a vivir en el frío?', 'Su pelo espeso y una gruesa capa de grasa.'),
       ('¿La medusa es vertebrada o invertebrada?', 'Invertebrada: no tiene esqueleto.'),
       ('¿Qué le ofrece el hábitat a un animal?', 'Alimento, agua, refugio y un lugar para tener crías.')]))

# ====================================================================== 3. Oficios y sectores
OFI = medio8.OFICIOS
M(G_SOCIEDAD, 'Oficios y sectores económicos', 2, '30 min', ['listas', 'eventos', 'variables'],
  'Un juego de clasificar: aparece un oficio y hay que decir, con las teclas 1, 2 y 3, si es del sector primario, secundario o terciario.',
  ['Crea la lista <i>sector</i> con el número de sector de cada disfraz (1, 2 o 3), en el mismo orden que los disfraces.',
   'Al recibir <i>nueva</i>, la tarjeta elige un disfraz al azar.',
   'Las teclas 1, 2 y 3 guardan el número en la variable <i>elegido</i> y envían <i>comprobar</i>.',
   'Al recibir <i>comprobar</i>, compara <i>elegido</i> con el sector de ese disfraz, suma puntos y pasa a la siguiente.',
   'Después de 10 tarjetas, di la puntuación y detén el juego.'],
  ['<i>elemento (número de disfraz) de sector</i> te dice la respuesta correcta.',
   'Con un solo programa de <i>comprobar</i> no tienes que repetir el código en cada tecla.'],
  Project(['sectores'], [
      Sprite('Tarjeta', ['oficio_' + o.lower() for o, _ in OFI], [
          [flag(), setv('puntos', 0), setv('preguntas', 0), lclear('sector')] + [ladd(s, 'sector') for _, s in OFI] + [send('nueva')],
          [recv('nueva'), costume(rnd(1, len(OFI))), gotoxy(0, 60), setsize(150), say('¿En qué sector trabajo? Pulsa 1, 2 o 3')],
          [key('1'), setv('elegido', 1), send('comprobar')], [key('2'), setv('elegido', 2), send('comprobar')], [key('3'), setv('elegido', 3), send('comprobar')],
          [recv('comprobar'),
           ifelse(eq(v('elegido'), litem(costnum(), 'sector')), bien(),
                  [play('error'), say(join('No: es del sector ', litem(costnum(), 'sector')), 1.5)]),
           chv('preguntas', 1),
           ifelse(lt(v('preguntas'), 10), [send('nueva')], [say(join('¡Fin! Has acertado ', join(v('puntos'), ' de 10')), 4), stop()])]],
          sounds=['ding', 'error'])],
      variables=['puntos', 'preguntas', 'elegido'], lists=['sector'], shown=['puntos']),
  ['Dibuja tarjetas nuevas con oficios de tu localidad.',
   'Que al acertar la tarjeta explique por qué: «Transformo la madera en muebles».',
   'Pon un tiempo límite de 5 segundos por tarjeta con el cronómetro.'],
  previo=repaso('3.º de Primaria', [
      'Las personas trabajan para obtener lo que necesitan. Los trabajos se agrupan en tres <b>sectores económicos</b>.',
      'El <b>sector primario</b> obtiene recursos de la naturaleza (agricultura, ganadería, pesca, minería, apicultura). '
      'El <b>secundario</b> transforma esas materias primas en productos (fábricas, construcción, artesanía). '
      'El <b>terciario</b> ofrece servicios a las personas (sanidad, educación, comercio, transporte, hostelería).'],
      [('Materia prima', 'Recurso natural que se usa para fabricar algo: madera, lana, trigo, barro…'),
       ('Sector primario', 'Obtiene recursos de la naturaleza.'), ('Sector secundario', 'Transforma las materias primas en productos.'),
       ('Sector terciario', 'Presta servicios a las personas.')],
      [('Una alfarera hace cántaros con barro. ¿De qué sector es?', 'Del secundario: transforma el barro (materia prima) en un producto.'),
       ('¿Y el conductor de autobús?', 'Del terciario: ofrece un servicio, el transporte.'),
       ('¿Qué sector consigue la lana de las ovejas?', 'El primario (ganadería).')]))

# ====================================================================== 4. Estaciones y tiempo atmosférico
EST = [('primavera', 1, 3, 12, 22), ('verano', 1, 1, 25, 38), ('otoño', 2, 3, 10, 20), ('invierno', 3, 4, -2, 10)]
M(G_AGUA, 'Las estaciones y el tiempo atmosférico', 2, '35 min', ['listas', 'aleatorio', 'mensajes'],
  'Un árbol que cambia con cada estación y un pequeño parte meteorológico: tiempo y temperatura propios de cada época del año.',
  ['El árbol tiene 4 disfraces, uno por estación. Guarda el nombre de las estaciones en una lista.',
   'Con la flecha derecha avanza la estación (después del invierno vuelve la primavera) y envía <i>cambio</i>.',
   'El objeto <i>Tiempo</i> elige un disfraz al azar entre los que encajan con esa estación (sol, nubes, lluvia o nieve).',
   'El termómetro pone una temperatura al azar dentro de un rango razonable para la estación y la dice.'],
  ['Para volver a 1 después de 4: <i>si estación = 4 entonces dar a estación el valor 1, si no sumar 1</i>.',
   'Un número aleatorio entre dos valores es perfecto para la temperatura.'],
  Project(['campo'], [
      Sprite('Arbol', ['arbol_primavera', 'arbol_verano', 'arbol_otono', 'arbol_invierno'], [
          [flag(), lclear('estaciones')] + [ladd(e_[0], 'estaciones') for e_ in EST] + [setv('estación', 1), send('cambio')],
          [key('right arrow'), ifelse(eq(v('estación'), 4), [setv('estación', 1)], [chv('estación', 1)]), send('cambio')],
          [recv('cambio'), costume(v('estación')), say(join('Es ', litem(v('estación'), 'estaciones')), 2)]], x=-110, y=-40, size=200),
      Sprite('Tiempo', ['sol', 'nube_gris', 'lluvia', 'nieve_nube'], [
          [recv('cambio')] + [if_(eq(v('estación'), i + 1), costume(rnd(a, b))) for i, (_, a, b, _, _) in enumerate(EST)]], x=110, y=110, size=150),
      Sprite('Termometro', ['termometro'], [
          [recv('cambio')] + [if_(eq(v('estación'), i + 1), setv('temperatura', rnd(lo, hi))) for i, (_, _, _, lo, hi) in enumerate(EST)] +
          [say(join(v('temperatura'), ' °C'), 2)]], x=180, y=-60, size=150)],
      variables=['estación', 'temperatura'], lists=['estaciones'], shown=['temperatura']),
  ['Añade la flecha izquierda para volver a la estación anterior.',
   'Haz que caigan hojas en otoño y copos en invierno con clones.',
   'Pide al usuario una temperatura y que el programa diga si encaja con la estación.'],
  previo=repaso('3.º de Primaria', [
      'El <b>tiempo atmosférico</b> es el estado de la atmósfera en un lugar y un momento: si hace sol, llueve, hace viento, frío o calor. '
      'Se mide con instrumentos: el termómetro (temperatura), el pluviómetro (lluvia) y la veleta y el anemómetro (viento).',
      'A lo largo del año hay cuatro <b>estaciones</b>: primavera, verano, otoño e invierno. Se deben a que la Tierra gira alrededor del Sol con su eje inclinado. '
      'En cada estación cambian la temperatura, las horas de luz y los seres vivos: los árboles de hoja caduca pierden sus hojas en otoño.'],
      [('Tiempo atmosférico', 'Cómo está la atmósfera en un lugar y momento concretos.'), ('Clima', 'El tiempo que suele hacer en un lugar a lo largo de muchos años.'),
       ('Termómetro', 'Instrumento que mide la temperatura en grados (°C).'), ('Hoja caduca', 'Hoja que se cae en otoño y vuelve a salir en primavera.')],
      [('¿Qué diferencia hay entre tiempo y clima?', 'El tiempo es lo que pasa hoy; el clima es lo habitual durante muchos años.'),
       ('¿Con qué instrumento medimos la lluvia?', 'Con el pluviómetro.'),
       ('¿En qué estación pierden las hojas los árboles de hoja caduca?', 'En otoño.')]))

# ====================================================================== 5. Viaje por un río
M(G_AGUA, 'Viaje por un río', 2, '35 min', ['deslizar', 'mensajes', 'preguntar'],
  'Una barca de hoja recorre el río desde el nacimiento hasta la desembocadura explicando cada tramo. Al llegar, Robit hace tres preguntas.',
  ['La barca empieza en el nacimiento (arriba a la derecha) y se desliza tramo a tramo por el cauce.',
   'En cada tramo dice cómo es el río: curso alto, curso medio, curso bajo y desembocadura.',
   'Al llegar al mar envía el mensaje <i>preguntas</i>.',
   'Robit pregunta, comprueba cada respuesta y lleva la cuenta de los puntos.'],
  ['Mira el fondo: cada rótulo indica dónde empieza cada tramo.', 'Acepta la respuesta con o sin tilde usando el bloque <i>o</i>.'],
  Project(['rio'], [
      Sprite('Barca', ['hoja_barca'], [
          [flag(), gotoxy(160, 124), setsize(70), say('Nacimiento: el río nace en la montaña, de un manantial o del deshielo', 3),
           glide(2, 112, 52), say('Curso alto: mucha pendiente; el agua baja rápida y erosiona el terreno', 3.5),
           glide(2, 48, -20), say('Curso medio: menos pendiente; el río transporta materiales y hace curvas llamadas meandros', 3.5),
           glide(2, -80, -60), say('Curso bajo: terreno llano; el agua va lenta y deposita los sedimentos', 3.5),
           glide(2, -208, -124), say('Desembocadura: ¡el río llega al mar!', 2.5), send('preguntas')]]),
      rob(180, -40, 55, [
          [flag(), setv('puntos', 0)],
          [recv('preguntas'), ask('¿En qué curso baja el agua más rápido: alto, medio o bajo?'),
           ifelse(eq(answer(), 'alto'), bien(), [play('error'), say('En el curso alto', 1.5)]),
           ask('¿Cómo se llama el lugar donde el río llega al mar?'),
           ifelse(eq(answer(), 'desembocadura'), bien(), [play('error'), say('Desembocadura', 1.5)]),
           ask('¿Cómo se llaman las curvas que hace el río en el curso medio?'),
           ifelse(or_(eq(answer(), 'meandros'), eq(answer(), 'meandro')), bien(), [play('error'), say('Meandros', 1.5)]),
           say(join('¡Tienes ', join(v('puntos'), ' de 3 puntos!')), 3)]])],
      variables=['puntos'], shown=['puntos']),
  ['Añade un afluente: un segundo río que se une al principal.', 'Pon un pueblo junto al río y explica para qué usamos el agua del río.',
   'Que la barca vaya más rápido en el curso alto y más despacio en el bajo (cambia los segundos de cada deslizamiento).'],
  previo=repaso('4.º de Primaria', [
      'Un <b>río</b> es una corriente de agua que fluye de forma continua desde su nacimiento hasta su desembocadura, en el mar, en un lago o en otro río.',
      'En el <b>curso alto</b> hay mucha pendiente y el agua corre con fuerza y erosiona. En el <b>curso medio</b> la pendiente es menor, el río transporta materiales y forma meandros. '
      'En el <b>curso bajo</b> el terreno es llano, el agua va despacio y deposita sedimentos. Los ríos que desembocan en otro río se llaman <b>afluentes</b>.'],
      [('Nacimiento', 'Lugar donde comienza un río.'), ('Desembocadura', 'Lugar donde el río termina.'),
       ('Caudal', 'Cantidad de agua que lleva un río.'), ('Afluente', 'Río que desemboca en otro río.'), ('Cuenca', 'Territorio cuyas aguas van a parar a un mismo río.')],
      [('¿En qué curso se depositan más sedimentos?', 'En el curso bajo, porque el agua va más lenta.'),
       ('¿Qué es un afluente?', 'Un río que desemboca en otro río.'),
       ('Nombra un río andaluz y dónde desemboca.', 'Por ejemplo, el Guadalquivir desemboca en el océano Atlántico, en Sanlúcar de Barrameda.')]))

# ====================================================================== 6. Cadena alimentaria
CAD = [('Planta', 'planta', -170, 'Soy productora: fabrico mi propio alimento con la luz del sol.'),
       ('Conejo', 'conejo', -60, 'Soy consumidor primario (herbívoro): me alimento de plantas.'),
       ('Zorro', 'zorro', 60, 'Soy consumidor secundario (carnívoro): me alimento de otros animales.'),
       ('Seta', 'seta', 170, 'Soy descomponedora: transformo los restos de los seres vivos en abono para el suelo.')]
M(G_VIDA, 'La cadena alimentaria', 2, '30 min', ['eventos', 'variables', 'condicionales'],
  'Hay que hacer clic en los seres vivos en el orden de la cadena alimentaria. Si se acierta, cada uno explica su papel.',
  ['La variable <i>paso</i> empieza en 1 y dice a quién le toca.',
   'Cada ser vivo, al hacer clic, comprueba si <i>paso</i> es su número: si lo es, explica qué es, suma 1 a paso y suena un acierto.',
   'Si no le toca, dice «Todavía no me toca».', 'El último (la seta) envía <i>completa</i> y Robit explica la cadena entera.'],
  ['Todos los objetos usan el mismo programa; solo cambian el número y el texto.', 'Prueba a hacer clic en el orden equivocado para comprobar que avisa.'],
  Project(['campo'], [
      Sprite(nom, [dis], [[clicked(), ifelse(eq(v('paso'), i + 1), [chv('paso', 1), play('ding'), say(txt, 3)] + ([send('completa')] if i == 3 else []),
                                              [play('error'), say('Todavía no me toca...', 1)])]],
             x=x, y=-90, size=160, sounds=['ding', 'error']) for i, (nom, dis, x, txt) in enumerate(CAD)] + [
      rob(0, 90, 60, [[flag(), setv('paso', 1), say('Haz clic en los seres vivos en orden: empieza por el que fabrica su propio alimento', 4)],
                      [recv('completa'), play('victoria'), say('¡Cadena completa! Planta → conejo → zorro. Y la seta devuelve los restos al suelo.', 5)]])],
      variables=['paso']),
  ['Dibuja con el lápiz una flecha entre cada pareja cuando se acierte.', 'Crea una segunda cadena del mar: algas → pez pequeño → pez grande.',
   'Simula qué pasa si desaparecen los conejos: ¿qué le ocurre al zorro?'],
  previo=repaso('5.º de Primaria', [
      'Un <b>ecosistema</b> está formado por los seres vivos, el lugar donde viven y las relaciones entre ellos. Una de las relaciones más importantes es la alimentación.',
      'Las <b>cadenas alimentarias</b> (o tróficas) muestran quién se come a quién. Empiezan con los <b>productores</b> (plantas y algas, que fabrican su alimento), '
      'siguen con los <b>consumidores</b> (herbívoros, carnívoros y omnívoros) y se cierran con los <b>descomponedores</b> (hongos y bacterias), que convierten los restos en sales minerales para el suelo. '
      'Si desaparece un eslabón, todo el ecosistema se desequilibra.'],
      [('Productor', 'Ser vivo que fabrica su propio alimento (plantas, algas).'), ('Consumidor primario', 'Herbívoro: se alimenta de productores.'),
       ('Consumidor secundario', 'Carnívoro que se alimenta de herbívoros.'), ('Descomponedor', 'Hongos y bacterias que transforman los restos en sales minerales.')],
      [('¿Por qué las plantas son productoras?', 'Porque fabrican su alimento mediante la fotosíntesis, con la luz del sol.'),
       ('¿Qué papel tienen las setas en el ecosistema?', 'Son descomponedoras: reciclan los restos y devuelven nutrientes al suelo.'),
       ('¿Qué pasaría con los zorros si desaparecieran los conejos?', 'Tendrían menos alimento y su población disminuiría.')]))

# ====================================================================== 7. Aparato digestivo
M(G_VIDA, 'El viaje del alimento: el aparato digestivo', 2, '35 min', ['deslizar', 'secuencia', 'preguntar'],
  'Una manzana recorre el aparato digestivo y explica qué pasa en cada órgano. Después, Robit comprueba lo aprendido.',
  ['La manzana empieza en la boca. Usa <i>deslizar</i> para llevarla al esófago, al estómago, al intestino delgado y al intestino grueso.',
   'En cada órgano, la manzana dice qué ocurre allí.', 'Al terminar se esconde y envía <i>preguntas</i>.',
   'Robit hace dos preguntas y dice la puntuación.'],
  ['Los rótulos del fondo te indican dónde está cada órgano.', 'Para recorrer el intestino grueso necesitas tres deslizamientos: sube, cruza y baja.'],
  Project(['cuerpo'], [
      Sprite('Alimento', ['manzana'], [
          [flag(), show(), setsize(45), gotoxy(0, 108), say('BOCA: los dientes trituran el alimento y la saliva lo ablanda', 3),
           glide(2, 0, 12), say('ESÓFAGO: un tubo que lleva el alimento hasta el estómago', 3),
           glide(1, 24, -4), say('ESTÓMAGO: los jugos gástricos lo convierten en una papilla', 3),
           glide(2, 0, -84), say('INTESTINO DELGADO: los nutrientes pasan a la sangre', 3.5),
           glide(1, 52, -130), glide(1, 52, -32), glide(1.5, -52, -32), glide(1, -52, -140),
           say('INTESTINO GRUESO: se absorbe el agua y se forman las heces, que se expulsan por el ano', 4),
           hide(), send('preguntas')]]),
      rob(190, -60, 50, [
          [flag(), setv('puntos', 0)],
          [recv('preguntas'), ask('¿En qué órgano pasan los nutrientes a la sangre?'),
           ifelse(or_(eq(answer(), 'intestino delgado'), eq(answer(), 'delgado')), bien(), [play('error'), say('En el intestino delgado', 1.5)]),
           ask('¿Qué tubo une la boca con el estómago?'),
           ifelse(or_(eq(answer(), 'esófago'), eq(answer(), 'esofago')), bien(), [play('error'), say('El esófago', 1.5)]),
           say(join('¡Tienes ', join(v('puntos'), ' de 2 puntos!')), 3)]])],
      variables=['puntos'], shown=['puntos']),
  ['Añade el hígado y el páncreas: dibújalos y explica qué jugos fabrican.', 'Haz otro proyecto con el aparato respiratorio: el viaje del aire.',
   'Usa la extensión Texto a voz para que la manzana hable en voz alta.'],
  previo=repaso('5.º de Primaria', [
      'La <b>nutrición</b> es la función vital que proporciona al cuerpo la energía y los materiales que necesita. En ella trabajan los aparatos digestivo, respiratorio, circulatorio y excretor.',
      'En el <b>aparato digestivo</b> el alimento se transforma en nutrientes. Empieza en la <b>boca</b> (masticación y saliva), pasa por la <b>faringe</b> y el <b>esófago</b> hasta el <b>estómago</b> '
      '(jugos gástricos). En el <b>intestino delgado</b> los nutrientes pasan a la sangre, ayudados por los jugos del hígado y el páncreas. En el <b>intestino grueso</b> se absorbe el agua y se forman las heces.'],
      [('Digestión', 'Transformación de los alimentos en nutrientes.'), ('Nutriente', 'Sustancia de los alimentos que el cuerpo aprovecha.'),
       ('Absorción', 'Paso de los nutrientes del intestino a la sangre.'), ('Jugos digestivos', 'Líquidos que ayudan a deshacer los alimentos: saliva, jugo gástrico, bilis, jugo pancreático.')],
      [('¿Dónde empieza la digestión?', 'En la boca, con la masticación y la saliva.'),
       ('¿Qué órganos ayudan al intestino delgado con sus jugos?', 'El hígado (bilis) y el páncreas.'),
       ('¿Qué se absorbe en el intestino grueso?', 'Sobre todo agua.')]))

# ====================================================================== 8. Plato saludable
ALI = [('manzana', 'sí'), ('zanahoria', 'sí'), ('brocoli', 'sí'), ('pez', 'sí'), ('huevo', 'sí'),
       ('donut', 'no'), ('refresco', 'no'), ('caramelo', 'no')]
M(G_VIDA, 'Atrapa un plato saludable', 2, '35 min', ['clones', 'listas', 'variables'],
  'Caen alimentos del cielo: hay que atrapar con el plato los saludables y esquivar los que conviene tomar solo de vez en cuando.',
  ['El plato sigue al ratón en la parte de abajo.', 'El alimento original se esconde y crea un clon cada segundo.',
   'Cada clon elige un disfraz al azar, aparece arriba y cae. La lista <i>sano</i> dice si cada disfraz es saludable (sí) o no.',
   'Si toca el plato: saludable suma un punto; si no lo es, resta una vida.', 'Con 0 vidas, el juego termina.'],
  ['Escribe la lista <i>sano</i> en el mismo orden que los disfraces.', 'No olvides borrar el clon cuando toque el plato o llegue al suelo.'],
  Project(['cielo'], [
      Sprite('Plato', ['plato'], [[flag(), gotoxy(0, -150), forever(setx(mx()), if_(lt(v('vidas'), 1), [say(join('¡Fin! Puntos: ', v('puntos')), 3), stop()]))]]),
      Sprite('Alimento', [a for a, _ in ALI], [
          [flag(), hide(), setv('puntos', 0), setv('vidas', 3), lclear('sano')] + [ladd(s, 'sano') for _, s in ALI] + [forever(clone(), wait(1.2))],
          [as_clone(), costume(rnd(1, len(ALI))), gotoxy(rnd(-220, 220), 170), show(),
           rep_until(lt(ypos(), -170), chy(-4),
                     if_(touching('Plato'), [ifelse(eq(litem(costnum(), 'sano'), 'sí'), [chv('puntos', 1), play('ding')], [chv('vidas', -1), play('error')]), delclone()])),
           delclone()]], sounds=['ding', 'error'])],
      variables=['puntos', 'vidas'], lists=['sano'], shown=['puntos', 'vidas']),
  ['Que cada alimento atrapado diga a qué grupo pertenece (frutas, verduras, proteínas…).', 'Aumenta la velocidad de caída según suben los puntos.',
   'Añade agua: el plato gana una vida si la atrapa.'],
  previo=repaso('4.º de Primaria', [
      'Para crecer sanos necesitamos una <b>alimentación variada y equilibrada</b>, beber agua, hacer ejercicio, descansar y cuidar la higiene.',
      'Cada día conviene tomar frutas, verduras, cereales, legumbres y alimentos con proteínas (huevos, pescado, carne). Los dulces, los refrescos y la bollería tienen mucho azúcar '
      'y grasas: no están prohibidos, pero hay que tomarlos <b>solo de vez en cuando</b>. La higiene (lavarse las manos y los dientes) previene enfermedades.'],
      [('Dieta equilibrada', 'La que incluye alimentos de todos los grupos en la cantidad adecuada.'), ('Proteínas', 'Nutrientes que sirven para crecer y reparar el cuerpo.'),
       ('Hábito saludable', 'Costumbre que ayuda a cuidar la salud: dormir bien, hacer ejercicio, comer fruta…'), ('Prevención', 'Lo que hacemos para evitar enfermedades.')],
      [('¿Por qué el refresco no conviene tomarlo a menudo?', 'Porque tiene mucho azúcar.'),
       ('Di tres hábitos saludables.', 'Por ejemplo: comer fruta y verdura, hacer deporte y dormir lo suficiente.'),
       ('¿Qué alimentos nos dan proteínas?', 'El huevo, el pescado, la carne y las legumbres.')]))

# ====================================================================== 9. Estados de la materia
M(G_MATERIA, 'Hielo, agua y vapor: los estados de la materia', 2, '35 min', ['condicionales', 'variables', 'operadores'],
  'Un laboratorio virtual: con las flechas subimos o bajamos la temperatura y el agua cambia de estado. El programa dice el nombre de cada cambio.',
  ['La variable <i>temperatura</i> empieza en 20. Las flechas arriba y abajo la cambian de 10 en 10.',
   'Un bucle calcula el <i>estado</i>: sólido si la temperatura es menor que 1, gaseoso si es mayor que 99 y líquido en el resto.',
   'Antes de calcularlo, guarda el estado en <i>anterior</i>. Si el estado cambia, el agua cambia de disfraz y dice el nombre del cambio.'],
  ['Los cambios son: fusión (sólido → líquido), solidificación (líquido → sólido), evaporación (líquido → gas) y condensación (gas → líquido).',
   'Usa <i>y</i> para comprobar a la vez el estado anterior y el nuevo.'],
  Project(['laboratorio'], [
      Sprite('Termometro', ['termometro'], [], x=-170, y=-10, size=200),
      Sprite('Agua', ['hielo', 'vaso_agua', 'vapor'], [
          [flag(), setv('temperatura', 20), setv('estado', 'líquido'), costume('vaso_agua'),
           say('Usa las flechas arriba y abajo para cambiar la temperatura', 3),
           forever(setv('anterior', v('estado')),
                   ifelse(lt(v('temperatura'), 1), [setv('estado', 'sólido')],
                          [ifelse(gt(v('temperatura'), 99), [setv('estado', 'gaseoso')], [setv('estado', 'líquido')])]),
                   if_(and_(eq(v('anterior'), 'líquido'), eq(v('estado'), 'sólido')), [costume('hielo'), say('¡Solidificación! El agua se congela', 2)]),
                   if_(and_(eq(v('anterior'), 'sólido'), eq(v('estado'), 'líquido')), [costume('vaso_agua'), say('¡Fusión! El hielo se derrite', 2)]),
                   if_(and_(eq(v('anterior'), 'líquido'), eq(v('estado'), 'gaseoso')), [costume('vapor'), say('¡Evaporación! El agua hierve', 2)]),
                   if_(and_(eq(v('anterior'), 'gaseoso'), eq(v('estado'), 'líquido')), [costume('vaso_agua'), say('¡Condensación! El vapor vuelve a ser agua', 2)]))],
          [key('up arrow'), chv('temperatura', 10)], [key('down arrow'), chv('temperatura', -10)]], x=40, y=-40, size=220)],
      variables=['temperatura', 'estado', 'anterior'], shown=['temperatura', 'estado']),
  ['Que el termómetro se vea más rojo cuanto más calor haga (efecto brillo o color).', 'Añade burbujas con clones cuando el agua hierva.',
   'Investiga a qué temperatura funde el chocolate y adapta el proyecto.'],
  previo=repaso('4.º de Primaria', [
      'La <b>materia</b> es todo lo que tiene masa y ocupa un lugar. Se presenta en tres estados: <b>sólido</b> (forma y volumen fijos), <b>líquido</b> (volumen fijo, toma la forma del recipiente) '
      'y <b>gaseoso</b> (ni forma ni volumen fijos).',
      'Al dar o quitar calor, la materia <b>cambia de estado</b>. El agua se congela a 0 °C y hierve a 100 °C (al nivel del mar). '
      'Los cambios se llaman fusión, solidificación, evaporación (o vaporización) y condensación.'],
      [('Fusión', 'Paso de sólido a líquido.'), ('Solidificación', 'Paso de líquido a sólido.'),
       ('Evaporación', 'Paso de líquido a gas.'), ('Condensación', 'Paso de gas a líquido.'), ('Masa y volumen', 'La cantidad de materia y el espacio que ocupa.')],
      [('¿Qué cambio de estado ocurre cuando un helado se derrite?', 'La fusión.'),
       ('¿Por qué se empaña el espejo del baño después de una ducha caliente?', 'Porque el vapor de agua se condensa al tocar el espejo frío.'),
       ('¿A qué temperatura hierve el agua?', 'A 100 °C, al nivel del mar.')]))

# ====================================================================== 10. Casa que ahorra energía
APAR = [('Lampara', 'bombilla', -104, 60), ('Tele', 'tele', 104, 4), ('Radiador', 'radiador', -104, -120), ('Bombilla', 'bombilla', 104, -70)]
M(G_MATERIA, 'Una casa que ahorra energía', 2, '35 min', ['eventos', 'aleatorio', 'cronómetro'],
  'Los aparatos de la casa se encienden solos sin que nadie los use. Hay que apagarlos con un clic antes de que se gaste demasiada energía.',
  ['Cada aparato tiene dos disfraces: encendido y apagado.', 'Cada aparato espera un tiempo al azar y se enciende solo; con un clic se apaga.',
   'Mientras está encendido suma energía gastada cada medio segundo.',
   'Robit pone el cronómetro a cero, espera 40 segundos y dice si la casa ha ahorrado o no.'],
  ['El número de disfraz te dice si está encendido (1) o apagado (2).', 'Para terminar el juego, usa <i>detener todos</i> después del mensaje final.'],
  Project(['casa'], [
      Sprite(nom, [dis + '_on', dis + '_off'], [
          [flag(), costume(dis + '_off'), forever(wait(rnd(2, 6)), costume(dis + '_on'))],
          [flag(), forever(if_(eq(costnum(), 1), [chv('energía', 1)]), wait(0.5))],
          [clicked(), costume(dis + '_off'), play('pop')]], x=x, y=y, size=130, sounds=['pop']) for nom, dis, x, y in APAR] + [
      rob(210, -150, 40, [[flag(), setv('energía', 0), rtimer(), say('¡Apaga lo que no se use! Tienes 40 segundos', 3), until(gt(timer(), 40)),
                           ifelse(lt(v('energía'), 50), [play('victoria'), say('¡Casa ahorradora! Has cuidado el planeta', 3)],
                                  [play('error'), say('Se ha gastado mucha energía... ¡Inténtalo otra vez!', 3)]), stop()]])],
      variables=['energía'], shown=['energía']),
  ['Añade una ventana: si es de día, la lámpara no hace falta.', 'Cuenta cuántos aparatos has apagado.',
   'Que cada aparato, al apagarlo, diga un consejo de ahorro.'],
  previo=repaso('4.º de Primaria', [
      'La <b>energía</b> es la capacidad de producir cambios: mover, calentar, iluminar… Puede venir de <b>fuentes renovables</b>, que no se agotan (sol, viento, agua), '
      'o <b>no renovables</b>, que se acaban y contaminan más (petróleo, carbón, gas natural).',
      'Las <b>máquinas</b> nos ayudan a hacer trabajos con menos esfuerzo. Las simples tienen pocas piezas (palanca, polea, rampa, rueda); las compuestas combinan muchas (bicicleta, lavadora). '
      'Ahorrar energía es fácil: apagar luces y aparatos que no se usan, aprovechar la luz del día y no dejar las pantallas en espera.'],
      [('Energía renovable', 'La que viene de fuentes que no se agotan: solar, eólica, hidráulica.'), ('Energía no renovable', 'La que se acaba: petróleo, carbón, gas.'),
       ('Máquina simple', 'Máquina con muy pocas piezas: palanca, polea, rueda, plano inclinado.'), ('Ahorro energético', 'Usar solo la energía necesaria.')],
      [('¿La energía del viento es renovable?', 'Sí: el viento no se agota. Se aprovecha con aerogeneradores.'),
       ('Pon un ejemplo de máquina simple y otro de máquina compuesta.', 'Simple: unas tijeras (palanca). Compuesta: una bicicleta.'),
       ('Di dos formas de ahorrar energía en casa.', 'Apagar la luz al salir de una habitación y no dejar la tele en espera.')]))

# ====================================================================== 11. Sistema Solar
M(G_SOCIEDAD, 'La Tierra y la Luna: rotación y traslación', 3, '40 min', ['bucles', 'operadores', 'variables'],
  'Simular el movimiento de la Tierra alrededor del Sol (traslación), su giro sobre sí misma (rotación) y la Luna girando alrededor de la Tierra.',
  ['La Tierra suma 1 a su <i>ángulo</i> en cada vuelta del bucle y se coloca en x = 130 × cos(ángulo), y = 130 × sin(ángulo): así dibuja un círculo.',
   'Además gira sobre sí misma en cada paso (rotación). Guarda su posición en las variables <i>tierra x</i> y <i>tierra y</i>.',
   'Cuando el ángulo llega a 360 ha pasado un año: suma 1 a <i>años</i> y vuelve a 0.',
   'La Luna hace lo mismo alrededor de la Tierra, más cerca y 12 veces más deprisa.'],
  ['<i>cos</i> y <i>sen</i> están en el bloque de operadores <i>(abs) de ()</i>: elige la operación en el menú.',
   'Un radio de 130 para la Tierra y de 35 para la Luna funciona bien en el escenario.'],
  Project(['espacio'], [
      Sprite('Sol', ['sol'], [[flag(), gotoxy(0, 0), forever(turn(1))]], size=150),
      Sprite('Tierra', ['tierra'], [[flag(), setv('ángulo', 0), setv('años', 0),
                                    forever(chv('ángulo', 1),
                                            if_(eq(v('ángulo'), 360), [setv('ángulo', 0), chv('años', 1)]),
                                            setv('tierra x', mul(130, mathop('cos', v('ángulo')))), setv('tierra y', mul(130, mathop('sin', v('ángulo')))),
                                            gotoxy(v('tierra x'), v('tierra y')), turn(15))]], size=100),
      Sprite('Luna', ['luna'], [[flag(), setv('ángulo luna', 0),
                                forever(chv('ángulo luna', 12),
                                        gotoxy(add(v('tierra x'), mul(35, mathop('cos', v('ángulo luna')))), add(v('tierra y'), mul(35, mathop('sin', v('ángulo luna'))))))]], size=40)],
      variables=['ángulo', 'años', 'tierra x', 'tierra y', 'ángulo luna'], shown=['años']),
  ['Añade Marte, más lejos del Sol y más lento (tarda casi dos años en dar la vuelta).', 'Pon una tecla para pausar y reanudar.',
   'Cambia el disfraz de la Luna según su posición para mostrar las fases.'],
  previo=repaso('5.º de Primaria', [
      'El <b>Sistema Solar</b> está formado por el Sol, ocho planetas (Mercurio, Venus, Tierra, Marte, Júpiter, Saturno, Urano y Neptuno), sus satélites y otros cuerpos como asteroides y cometas.',
      'La Tierra tiene dos movimientos. La <b>rotación</b>: gira sobre sí misma en un día (24 horas), y por eso hay día y noche. La <b>traslación</b>: da una vuelta alrededor del Sol en un año '
      '(unos 365 días); junto con la inclinación de su eje, provoca las estaciones. La <b>Luna</b> gira alrededor de la Tierra en unos 28 días y, según cómo la ilumina el Sol, la vemos en distintas fases.'],
      [('Rotación', 'Giro de la Tierra sobre sí misma. Dura un día.'), ('Traslación', 'Vuelta de la Tierra alrededor del Sol. Dura un año.'),
       ('Satélite', 'Cuerpo que gira alrededor de un planeta, como la Luna.'), ('Fases lunares', 'Luna nueva, cuarto creciente, luna llena y cuarto menguante.')],
      [('¿Qué movimiento produce el día y la noche?', 'La rotación de la Tierra.'),
       ('¿Cuánto tarda la Tierra en dar la vuelta al Sol?', 'Un año, unos 365 días.'),
       ('¿Cuál es el planeta más grande del Sistema Solar?', 'Júpiter.')]))

# ====================================================================== 12. Línea del tiempo
HECHOS = [('Se pintan bisontes en las cuevas, como en Altamira', 1), ('Se domestican animales y nace la agricultura', 1),
          ('Se construyen las pirámides de Egipto', 2), ('Los romanos construyen acueductos y calzadas', 2),
          ('Castillos, caballeros y catedrales', 3), ('En Al-Ándalus se construye la Alhambra de Granada', 3),
          ('Colón llega a América', 4), ('Cervantes escribe el Quijote', 4),
          ('Primeros trenes de vapor y fábricas', 5), ('Se aprueba la Constitución española', 5)]
M(G_SOCIEDAD, 'La línea del tiempo de la Historia', 2, '35 min', ['listas', 'sensores', 'mensajes'],
  'Robit dice un hecho histórico y hay que hacer clic en la etapa de la línea del tiempo en la que ocurrió.',
  ['Crea dos listas: <i>hechos</i> con las frases y <i>etapa</i> con el número de etapa de cada hecho (1 a 5).',
   'Al recibir <i>siguiente</i>, Robit dice el hecho que toca.',
   'El escenario, al hacer clic sobre la franja de colores, calcula la etapa según la x del ratón y envía <i>respuesta</i>.',
   'Robit compara la etapa elegida con la correcta, suma puntos y pasa al siguiente hecho. Al terminar, dice la puntuación.'],
  ['Cada etapa ocupa 96 píxeles de ancho: la 1 va de x = -240 a -144, la 2 hasta -48, y así.',
   'Calcula la etapa empezando por 5 y bajando con varios <i>si</i>: si x &lt; 144, es la 4; si x &lt; 48, la 3…'],
  Project(['linea_tiempo'], [
      rob(0, 110, 55, [
          [flag(), setv('puntos', 0), setv('n', 0), lclear('hechos'), lclear('etapa')] +
          [b for h, et in HECHOS for b in (ladd(h, 'hechos'), ladd(et, 'etapa'))] + [send('siguiente')],
          [recv('siguiente'), chv('n', 1),
           ifelse(gt(v('n'), llen('hechos')), [play('victoria'), say(join('¡Fin! Aciertos: ', join(v('puntos'), join(' de ', llen('hechos')))), 4)],
                  [say(litem(v('n'), 'hechos'))])],
          [recv('respuesta'), if_(not_(gt(v('n'), llen('hechos'))),
              [ifelse(eq(v('elegida'), litem(v('n'), 'etapa')), bien(), [play('error'), say(join('Era la etapa ', litem(v('n'), 'etapa')), 1.5)]),
               send('siguiente')])]])],
      stage_scripts=[[stageclicked(), if_(and_(lt(my(), -20), gt(my(), -70)),
                      [setv('elegida', 5), if_(lt(mx(), 144), setv('elegida', 4)), if_(lt(mx(), 48), setv('elegida', 3)),
                       if_(lt(mx(), -48), setv('elegida', 2)), if_(lt(mx(), -144), setv('elegida', 1)), send('respuesta')])]],
      variables=['puntos', 'n', 'elegida'], lists=['hechos', 'etapa'], shown=['puntos']),
  ['Añade hechos de la historia de tu localidad.', 'Al acertar, que Robit diga el año aproximado del hecho.',
   'Desordena los hechos para que no salgan siempre igual.'],
  previo=repaso('5.º de Primaria', [
      'La <b>Historia</b> estudia el pasado de la humanidad. Para ordenarla la dividimos en etapas separadas por grandes acontecimientos.',
      '<b>Prehistoria</b>: hasta la invención de la escritura (hacia el 3000 a. C.); Paleolítico y Neolítico. <b>Edad Antigua</b>: hasta la caída del Imperio romano de Occidente (476). '
      '<b>Edad Media</b>: hasta la llegada de Colón a América (1492). <b>Edad Moderna</b>: hasta la Revolución francesa (1789). <b>Edad Contemporánea</b>: hasta hoy. '
      'Las <b>fuentes históricas</b> (restos, documentos, edificios, fotografías) nos permiten conocer el pasado.'],
      [('Etapa histórica', 'Periodo largo de la Historia con características propias.'), ('a. C. / d. C.', 'Antes de Cristo / después de Cristo: la forma de contar los años.'),
       ('Siglo', 'Periodo de 100 años. Se escribe en números romanos: siglo XXI.'), ('Fuente histórica', 'Cualquier resto o documento que nos informa del pasado.')],
      [('¿Qué acontecimiento marca el final de la Prehistoria?', 'La invención de la escritura.'),
       ('¿En qué etapa vivimos?', 'En la Edad Contemporánea.'),
       ('¿En qué siglo estamos?', 'En el siglo XXI.')]))
