"""Lunes 30 nov 2026 · abre la semana de la base y constancia (2ª vuelta) · estilo SOBRIO.
Carrusel 4:5 "Un día. Lo básico." con idea nueva LA LUZ DEL DÍA QUE AVANZA (formato "un día en la vida / day in
my stack": cada lámina es una hora del día y la luz del set cambia de amanecer frío a noche; al deslizar pasa el día).
Hora gigante calada al fondo (formato 12 h). Datos solo del envase/catálogo:
Multivitamínico USN 2 tabletas por porción (30 porciones) · Omega 3 USN 1000 mg (90 cápsulas) ·
Creatina Finaflex 5 g (200 porciones, a cualquier hora) · Whey USN 22 g por scoop.
Cierre: promoción real (proteína + creatina, shaker C4 de regalo) + "Mándaselo a quien entrena contigo. Guárdalo."
Historias 9:16: "Lunes. Desde hoy." + encuesta "¿Todos los días?" (espacio libre ~720–1080).
Sin precios. Uso (desde kit/build): python3 lunes_un_dia.py <carpeta_feed> <carpeta_historias>
"""
import sys
FEED = sys.argv[1] if len(sys.argv) > 1 else 'feed'
HIST = sys.argv[2] if len(sys.argv) > 2 else 'hist'
sys.argv = [sys.argv[0]]
import premium as P

W, H, N = 1080, 1350, 6
SW, SH = P.SW, P.SH

# (luz del set, tinte de ambiente) por hora: amanecer frío -> mediodía blanco -> tarde naranja -> noche
LUZ = {
    'am': ('rgba(90,140,220,.22)', 'linear-gradient(200deg,rgba(70,110,180,.20),transparent 55%)'),
    'md': ('rgba(240,235,220,.16)', 'linear-gradient(180deg,rgba(255,250,235,.10),transparent 50%)'),
    'pm': ('rgba(242,106,27,.24)', 'linear-gradient(160deg,rgba(242,106,27,.20),transparent 55%)'),
    'nt': ('rgba(60,70,140,.14)', 'linear-gradient(180deg,rgba(10,10,30,.55),transparent 70%)'),
}


def num(i):
    return f'<div class="foot" style="right:70px;top:74px">{i:02d} / 0{N}</div>'


def tinte(k):
    return f'<div style="position:absolute;inset:0;background:{LUZ[k][1]}"></div>'


def hora(t, top=120, size=430):
    """Hora gigante calada (solo contorno) al fondo."""
    return (f'<div class="h" style="position:absolute;left:52px;top:{top}px;font-size:{size}px;color:transparent;'
            f'-webkit-text-stroke:2px rgba(244,241,236,.20);white-space:nowrap">{t}</div>')


def lamina(i, k, t, img, prod_h, titular, naranja, lab, dato, cx=790):
    b = (tinte(k) + hora(t) + P.heroe(img, cx, 1200, prod_h) + P.marca(70, 64) + num(i)
         + f'<div style="position:absolute;left:70px;top:640px;width:560px"><div class="lab">{lab}</div>'
           f'<div class="h" style="font-size:150px;margin-top:22px">{titular}</div>'
           f'<div class="h o" style="font-size:150px">{naranja}</div>'
           f'<div class="rule" style="margin:34px 0 22px"></div>'
           f'<div style="font-weight:500;font-size:32px;color:#c9c4bd;line-height:1.3">{dato}</div></div>')
    return P.page(W, H, b, LUZ[k][0])


def l1():
    b = (tinte('am') + hora('7 AM', 110, 470) + P.marca(70, 64) + num(1)
         + P.heroe('p_multi.png', 300, 1210, 330) + P.heroe('p_omega.png', 470, 1210, 370)
         + P.heroe('p_finaflex.png', 670, 1210, 400) + P.heroe('p_whey.png', 900, 1210, 400)
         + '<div style="position:absolute;left:70px;top:330px"><div class="lab">Semana de la base</div>'
           '<div class="h" style="font-size:210px;margin-top:24px">Un día.</div>'
           '<div class="h o" style="font-size:210px">Lo básico.</div></div>'
         + '<div class="foot" style="left:70px;bottom:62px">Guárdalo · Desliza</div>'
           '<div class="rule" style="position:absolute;left:400px;bottom:74px;width:120px"></div>')
    return P.page(W, H, b, LUZ['am'][0])


def l6():
    b = (tinte('nt') + hora('11 PM', 110, 430) + P.marca(70, 64) + num(6)
         + P.heroe('p_finaflex.png', 330, 1080, 420) + P.heroe('p_shaker.png', 545, 1080, 400)
         + P.heroe('p_whey.png', 770, 1080, 440)
         + '<div style="position:absolute;left:0;right:0;top:250px;text-align:center"><div class="lab">Y mañana</div>'
           '<div class="h" style="font-size:150px;margin-top:18px">De nuevo.</div>'
           '<div style="font-weight:500;font-size:32px;color:#c9c4bd;margin-top:22px">Proteína + creatina: el shaker C4 va de regalo.</div></div>'
         + '<div style="position:absolute;left:0;right:0;bottom:122px;text-align:center;font-weight:600;font-size:26px;'
           'letter-spacing:5px;text-transform:uppercase">Mándaselo a quien entrena contigo <span class="o">·</span> Guárdalo</div>'
         + '<div class="foot" style="left:0;right:0;bottom:70px;text-align:center;font-size:19px">'
           'Pídelo por DM · Delivery Caldera $1.500 · Horas de ejemplo</div>')
    return P.page(W, H, b, LUZ['nt'][0])


def h_lunes():
    b = (tinte('am') + '<div class="h" style="position:absolute;left:52px;top:300px;font-size:470px;color:transparent;'
         '-webkit-text-stroke:2px rgba(244,241,236,.20)">7 AM</div>' + P.marca(70, 280)
         + P.heroe('p_multi.png', 780, 1580, 640)
         + '<div style="position:absolute;left:70px;top:880px;width:520px"><div class="lab">Lunes</div>'
           '<div class="h" style="font-size:190px;margin-top:20px">Desde</div><div class="h o" style="font-size:190px">hoy.</div>'
           '<div class="rule" style="margin:30px 0 22px"></div>'
           '<div style="font-weight:500;font-size:34px;color:#c9c4bd;line-height:1.3">Multivitamínico USN.<br>2 tabletas al día · 30 porciones.</div></div>'
         + '<div class="foot" style="left:70px;bottom:290px;color:#f4f1ec">Pídelo por DM</div>')
    return P.page(SW, SH, b, LUZ['am'][0])


def h_encuesta():
    # espacio libre ~720–1080 para el sticker de encuesta
    b = (tinte('md') + P.marca(70, 280)
         + '<div style="position:absolute;left:0;right:0;top:380px;text-align:center"><div class="lab">Lo básico</div>'
           '<div class="h" style="font-size:150px;margin-top:22px">¿Todos los</div><div class="h o" style="font-size:150px">días?</div></div>'
         + P.heroe('p_multi.png', 400, 1560, 360) + P.heroe('p_omega.png', 680, 1560, 400)
         + '<div class="foot" style="left:0;right:0;text-align:center;bottom:280px;color:#c9c4bd">Siempre o se me olvida · Vota</div>')
    return P.page(SW, SH, b, LUZ['md'][0])


if __name__ == '__main__':
    P.render([
        ('1_un_dia_lo_basico', l1()),
        ('2_8am_dos_tabletas', lamina(2, 'am', '8 AM', 'p_multi.png', 660, 'Dos', 'tabletas.',
                                      'Multivitamínico USN', 'Con una comida.<br>30 porciones.')),
        ('3_1pm_una_capsula', lamina(3, 'md', '1 PM', 'p_omega.png', 720, 'Una', 'cápsula.',
                                     'Omega 3 USN · 1000 mg', 'Con el almuerzo.<br>90 cápsulas.')),
        ('4_6pm_5_gramos', lamina(4, 'pm', '6 PM', 'p_finaflex.png', 700, '5 g.', 'Al día.',
                                  'Creatina Finaflex 1 kg', 'A la hora que te acomode.<br>200 porciones.')),
        ('5_8pm_un_scoop', lamina(5, 'pm', '8 PM', 'p_whey.png', 640, 'Un', 'scoop.',
                                  'Whey USN Premium Whey+', '22 g de proteína.<br>Cuando te acomode.', cx=800)),
        ('6_manana_de_nuevo', l6()),
    ], FEED, W, H)
    P.render([('1_lunes_desde_hoy', h_lunes()), ('2_todos_los_dias', h_encuesta())], HIST, SW, SH)
