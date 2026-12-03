"""Viernes 4 dic 2026 · cierre semana de la base y constancia + panorámico semanal · estilo SOBRIO.
Carrusel 4:5 panorámico "¿Hasta cuándo te dura?" con idea nueva FECHA DE TÉRMINO (línea de tiempo
continua en el piso: si empiezas hoy, 4 dic, a 5 g al día, en qué fecha se te acaba cada creatina,
según las porciones del catálogo): Creatina USN 60 → 1 de febrero, MuscleTech Platinum 80 → 21 de febrero,
Finaflex 200 → 21 de junio ("Verano y otoño."). Cierre con la promoción real (proteína + creatina = shaker
C4 de regalo) y el llamado a envíos "Mándaselo a quien entrena contigo. Guárdalo."
Historias 9:16 (viernes combo / promoción real): "Proteína + creatina." + encuesta "¿Sin sabor o uva?".
Sin precios. Uso (desde kit/build): python3 viernes_hasta_cuando.py <carpeta_feed> <carpeta_historias>
"""
import sys, os
FEED = sys.argv[1] if len(sys.argv) > 1 else 'feed'
HIST = sys.argv[2] if len(sys.argv) > 2 else 'hist'
sys.argv = [sys.argv[0]]
import premium as P
import gen
from playwright.sync_api import sync_playwright
from PIL import Image

OR = P.OR
W, H, N = 1080, 1350, 6
TW = W * N
# piso de cada lámina: sube un escalón por lámina (escalera)
PISO = [1180] * 6
NOMBRES = ['1_hasta_cuando', '2_usn_1_febrero', '3_platinum_21_febrero', '4_finaflex_21_junio',
           '5_verano_y_otono', '6_mandaselo']


def num(i):
    return f'<div class="foot" style="left:{i * W + W - 200}px;top:74px;width:130px;text-align:right">{i + 1:02d} / 0{N}</div>'


def marca(i):
    return P.marca(i * W + 70, 64)


def escalera():
    # tramos horizontales + subidas verticales en el borde de cada lámina
    s = ''
    for i in range(N):
        x0 = 70 if i == 0 else i * W
        x1 = (i + 1) * W if i < N - 1 else TW - 70
        s += f'<div style="position:absolute;left:{x0}px;width:{x1 - x0}px;top:{PISO[i]}px;height:2px;background:{OR}"></div>'
        if i < N - 1 and PISO[i + 1] != PISO[i]:
            y0, y1 = sorted([PISO[i], PISO[i + 1]])
            s += f'<div style="position:absolute;left:{(i + 1) * W - 1}px;width:2px;top:{y0}px;height:{y1 - y0 + 2}px;background:{OR}"></div>'
    return s


def dato(i, lab, n, size, sub, foot, foot2=''):
    f2 = (f'<div class="foot" style="left:{i * W + 70}px;bottom:{1350 - PISO[i] + 62}px;color:#b9b3aa;width:560px;'
          f'letter-spacing:3px;font-size:19px">{foot2}</div>') if foot2 else ''
    return (f'<div style="position:absolute;left:{i * W + 70}px;top:230px;width:560px"><div class="lab">{lab}</div>'
            f'<div class="h" style="font-size:{size}px;margin-top:18px">{n}</div>'
            f'<div class="h o" style="font-size:104px;margin-top:6px">{sub}</div></div>'
            f'<div class="foot" style="left:{i * W + 70}px;bottom:{1350 - PISO[i] + 24}px">{foot}</div>' + f2)



def hito(x, txt, hoy=False):
    c = OR if hoy else '#e9e4dc'
    return (f'<div style="position:absolute;left:{x - 7}px;top:{PISO[0] - 6}px;width:14px;height:14px;border-radius:50%;background:{c}"></div>'
            f'<div class="foot" style="left:{x - 150}px;width:300px;text-align:center;top:{PISO[0] + 26}px;color:{c}">{txt}</div>')


def fecha(i, x, lab, dia, mes, size, foot):
    return (f'<div style="position:absolute;left:{i * W + x}px;top:210px;width:620px"><div class="lab">{lab}</div>'
            f'<div class="h" style="font-size:96px;margin-top:22px;color:#cfcac2">Hasta el</div>'
            f'<div class="h" style="font-size:{size}px;margin-top:-6px">{dia}</div>'
            f'<div class="h o" style="font-size:104px;margin-top:0">{mes}</div></div>'
            f'<div class="foot" style="left:{i * W + x}px;bottom:{1350 - PISO[i] + 24}px">{foot}</div>')


def lienzo():
    glows = ['rgba(242,106,27,.10)', 'rgba(242,106,27,.10)', 'rgba(60,110,170,.11)', 'rgba(242,106,27,.12)',
             'rgba(242,160,60,.10)', 'rgba(242,106,27,.12)']
    b = ''.join(f'<div style="position:absolute;left:{i * W}px;top:0;width:{W}px;height:{H}px;'
                f'background:radial-gradient(ellipse 60% 45% at 60% 55%,{g},transparent 70%)"></div>'
                for i, g in enumerate(glows))
    b += escalera()
    # 1 portada: la creatina USN asoma desde el borde derecho
    b += (marca(0) + num(0)
          + '<div style="position:absolute;left:70px;top:190px"><div class="lab">Creatina · 5 g al día</div>'
            '<div class="h" style="font-size:175px;margin-top:44px">Empiezas hoy.</div>'
            '<div class="h o" style="font-size:175px">¿Hasta cuándo?</div></div>'
          + f'<div class="foot" style="left:70px;bottom:{1350 - PISO[0] + 24}px">Si partes este viernes · Desliza</div>'
          + hito(130, 'Hoy · 4 dic', True))
    # 2 Creatina USN 300 g
    b += marca(1) + num(1) + P.heroe('p_usn_crea.png', W + 40, PISO[1], 480)
    b += fecha(1, 440, 'Creatina USN · 300 g', '1', 'de febrero.', 330, '60 porciones · 5 g al día')
    b += hito(W + 950, '1 feb')
    # 3 MuscleTech Platinum 400 g
    b += marca(2) + num(2) + P.heroe('p_mt_sin.png', 2 * W + 800, PISO[2], 620)
    b += fecha(2, 70, 'MuscleTech Platinum · 400 g', '21', 'de febrero.', 330, '80 porciones · micronizada')
    b += hito(2 * W + 520, '21 feb')
    # 4 Finaflex 1 kg: queda partido entre la lámina 4 y la 5
    b += marca(3) + num(3) + P.heroe('p_finaflex.png', 4 * W, PISO[3], 780)
    b += fecha(3, 70, 'Creatina Finaflex · 1 kg', '21', 'de junio.', 420, '200 porciones · 5 g al día')
    # 5 verano y otoño
    b += (marca(4) + num(4)
          + f'<div style="position:absolute;left:{4 * W + 400}px;top:250px;width:620px"><div class="lab">Un solo envase</div>'
            '<div class="h" style="font-size:190px;margin-top:30px">Verano.</div>'
            '<div class="h o" style="font-size:190px">Y otoño.</div></div>'
          + f'<div class="foot" style="left:{4 * W + 400}px;bottom:{1350 - PISO[4] + 24}px">Todos los días</div>'
          + hito(4 * W + 900, '21 jun'))
    # 6 cierre: promo real + llamado a envíos
    x = 5 * W
    b += (marca(5) + num(5)
          + P.heroe('p_whey.png', x + 330, PISO[5], 500) + P.heroe('p_mt_sin.png', x + 620, PISO[5], 400)
          + P.heroe('p_shaker.png', x + 850, PISO[5], 380)
          + f'<div style="position:absolute;left:{x}px;width:{W}px;top:170px;text-align:center"><div class="lab">Proteína + creatina · Shaker de regalo</div>'
            '<div class="h" style="font-size:120px;margin-top:22px">Mándaselo a quien</div>'
            '<div class="h o" style="font-size:120px">entrena contigo.</div></div>'
          + f'<div style="position:absolute;left:{x}px;width:{W}px;bottom:90px;text-align:center;font-weight:600;font-size:26px;'
            'letter-spacing:6px;text-transform:uppercase">Guárdalo <span class="o">·</span> Pídelo por DM</div>')
    return P.page(TW, H, b, 'rgba(0,0,0,0)')


def render_panorama(html, out):
    os.makedirs(out, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={'width': TW, 'height': H})
        pg.set_content(gen.sin_emoji(html), wait_until='load'); pg.wait_for_selector('body[data-ok]'); pg.wait_for_timeout(300)
        full = os.path.join(out, '_full.png'); pg.screenshot(path=full); br.close()
    im = Image.open(full).convert('RGB')
    for i, n in enumerate(NOMBRES):
        im.crop((i * W, 0, (i + 1) * W, H)).save(os.path.join(out, n + '.jpg'), quality=90); print(n)
    im.resize((TW // 4, H // 4)).save(os.path.join(out, '_panorama.jpg'), quality=85)
    os.remove(full)


SW, SH = P.SW, P.SH


SW, SH = P.SW, P.SH


def h_combo():
    b = (P.marca(70, 150) + '<div class="foot" style="right:70px;top:161px">Viernes</div>'
         + '<div style="position:absolute;left:70px;top:300px"><div class="lab">Promoción real</div>'
           '<div class="h" style="font-size:210px;line-height:.9;margin-top:20px">Proteína</div>'
           f'<div class="h" style="font-size:210px;line-height:.9;color:{OR}">+ creatina.</div>'
           '<div style="margin-top:34px;font-weight:600;font-size:40px;letter-spacing:3px;text-transform:uppercase;color:#cfcac2">'
           'El shaker va de regalo.</div></div>'
         + P.heroe('p_whey.png', 260, 1430, 580) + P.heroe('p_mt_sin.png', 590, 1430, 450)
         + P.heroe('p_shaker.png', 860, 1430, 440)
         + '<div class="foot" style="left:0;right:0;text-align:center;bottom:300px;color:#d8d3cb">Pídelo por DM</div>'
         + '<div class="foot" style="left:0;right:0;text-align:center;bottom:262px">Delivery Caldera $1.500 <span class="o">·</span> Copiapó <span class="o">·</span> Todo Chile</div>')
    return P.page(SW, SH, b, 'rgba(150,80,30,.14)')


def h_encuesta():
    # espacio libre ~720–1060 para el sticker de encuesta
    b = (P.marca(70, 150)
         + '<div style="position:absolute;left:0;right:0;top:330px;text-align:center"><div class="lab">Creatina MuscleTech Platinum</div>'
           '<div class="h" style="font-size:170px;margin-top:26px">¿Sin sabor</div><div class="h o" style="font-size:170px">o uva?</div></div>'
         + P.heroe('p_mt_sin.png', 360, 1480, 380) + P.heroe('p_mt_uva.png', 720, 1480, 380)
         + '<div class="foot" style="left:0;right:0;text-align:center;bottom:262px">Las dos · 5 g por porción · Pídela por DM</div>')
    return P.page(SW, SH, b, 'rgba(242,106,27,.07)')


if __name__ == '__main__':
    render_panorama(lienzo(), FEED)
    P.render([('1_proteina_mas_creatina', h_combo()), ('2_sin_sabor_o_uva', h_encuesta())], HIST, SW, SH)
