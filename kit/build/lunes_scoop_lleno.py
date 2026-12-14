"""Lunes 14 dic 2026 · abre la semana de la proteína (3ª vuelta) · estilo SOBRIO · panorámico con número en la portada.
Carrusel 4:5 panorámico continuo "Proteína por scoop." con idea nueva NÚMERO QUE SE LLENA (overlay de etiqueta:
cada número de gramos está calado en contorno y se rellena de naranjo hasta la proporción que representa sobre 30 g,
como un vaso que se llena; data-as-design sin gráficos). Datos del catálogo: Whey USN 22 g, ISO 100 25 g (71 porciones),
Nitro Tech 30 g + 3 g de creatina. Cierre con la promoción real (proteína + creatina = shaker C4) y el llamado a envíos.
Historias 9:16: "Lunes. Un scoop." Whey USN con 22 lleno + encuesta "¿Cuándo va tu scoop?". Sin precios.
Uso (desde kit/build): python3 lunes_scoop_lleno.py <carpeta_feed> <carpeta_historias>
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
PISO = 1180
NOMBRES = ['1_proteina_por_scoop', '2_whey_usn_22', '3_iso100_25', '4_nitro_tech_30', '5_elige_tu_numero', '6_mandaselo']


def num(i):
    return f'<div class="foot" style="left:{i * W + W - 200}px;top:74px;width:130px;text-align:right">{i + 1:02d} / 0{N}</div>'


def marca(i):
    return P.marca(i * W + 70, 64)


def lleno(x, y, txt, size, pct):
    """Número calado en contorno que se rellena de naranjo desde abajo hasta pct (0–1) de la altura de la cifra."""
    cap = size * 0.72  # alto de la cifra en Bebas
    top_pad = size * 0.015
    hbox = size * 0.86
    filled_h = top_pad + cap - cap * pct  # desde arriba de la caja hasta donde empieza el relleno
    base = (f'font-family:Bebas;font-size:{size}px;line-height:.86;white-space:nowrap;letter-spacing:2px;')
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;height:{hbox}px">'
            f'<div style="{base}color:transparent;-webkit-text-stroke:2px #5a524a">{txt}</div>'
            f'<div style="position:absolute;left:0;top:0;width:100%;height:{hbox}px;'
            f'clip-path:inset({filled_h:.0f}px 0 0 0)"><div style="{base}color:{OR}">{txt}</div></div></div>')


def piso():
    return f'<div style="position:absolute;left:70px;width:{TW - 140}px;top:{PISO}px;height:2px;background:{OR};opacity:.85"></div>'


def ficha(i, x, lab, sub, foot, n, pct, size=470):
    return (lleno(i * W + x - 8, 250, n, size, pct)
            + f'<div style="position:absolute;left:{i * W + x}px;top:180px" class="lab">{lab}</div>'
            + f'<div class="h" style="position:absolute;left:{i * W + x}px;top:{250 + size * .86 + 10}px;font-size:84px">{sub}</div>'
            + f'<div class="foot" style="left:{i * W + x}px;bottom:{1350 - PISO + 24}px">{foot}</div>')


def lienzo():
    glows = ['rgba(242,106,27,.10)', 'rgba(120,70,40,.14)', 'rgba(60,110,170,.12)', 'rgba(242,106,27,.12)',
             'rgba(242,140,50,.10)', 'rgba(242,106,27,.12)']
    b = ''.join(f'<div style="position:absolute;left:{i * W}px;top:0;width:{W}px;height:{H}px;'
                f'background:radial-gradient(ellipse 60% 45% at 60% 55%,{g},transparent 70%)"></div>'
                for i, g in enumerate(glows))
    b += piso()
    # 1 portada: la comparación numérica (para guardar)
    b += (marca(0) + num(0)
          + '<div style="position:absolute;left:70px;top:190px"><div class="lab">Gramos de proteína por scoop</div>'
            '<div class="h" style="font-size:150px;margin-top:40px">Proteína</div>'
            '<div class="h" style="font-size:150px">por scoop.</div></div>'
          + lleno(62, 660, '22', 260, 22 / 30) + lleno(320, 660, '25', 260, 25 / 30) + lleno(578, 660, '30', 260, 1)
          + '<div class="foot" style="left:70px;top:910px;color:#b9b3aa">Whey USN</div>'
          + '<div class="foot" style="left:328px;top:910px;color:#b9b3aa">ISO 100</div>'
          + '<div class="foot" style="left:586px;top:910px;color:#b9b3aa">Nitro Tech</div>'
          + f'<div class="foot" style="left:70px;bottom:{1350 - PISO + 24}px">Guárdalo · Desliza</div>'
          + P.heroe('p_whey.png', W - 10, PISO, 560))
    # 2 Whey USN 22 g (el envase entra desde la portada)
    b += marca(1) + num(1) + ficha(1, 440, 'Whey USN · 5 lb · chocolate', 'El clásico.', '22 g de proteína por scoop', '22', 22 / 30)
    # 3 ISO 100 25 g
    b += marca(2) + num(2) + P.heroe('p_iso100.png', 2 * W + 800, PISO, 640)
    b += ficha(2, 70, 'Dymatize ISO 100 · 5 lb', '100% isolate.', '25 g por scoop · 71 porciones', '25', 25 / 30)
    # 4 Nitro Tech 30 g (queda partido entre la lámina 4 y la 5)
    b += marca(3) + num(3) + P.heroe('p_nitro.png', 4 * W - 40, PISO, 700)
    b += ficha(3, 70, 'MuscleTech Nitro Tech · 4 lb', '+ 3 g de creatina.', '30 g de proteína por scoop · vainilla', '30', 1)
    # 5 elige tu número
    b += (marca(4) + num(4)
          + f'<div style="position:absolute;left:{4 * W + 420}px;top:250px;width:600px"><div class="lab">Un scoop al día</div>'
            '<div class="h" style="font-size:180px;margin-top:30px">Elige tu</div>'
            '<div class="h o" style="font-size:180px">número.</div>'
            '<div style="margin-top:36px;font-weight:600;font-size:30px;letter-spacing:3px;text-transform:uppercase;color:#b9b3aa">'
            'La comida primero. El scoop completa.</div></div>'
          + f'<div class="foot" style="left:{4 * W + 420}px;bottom:{1350 - PISO + 24}px">22 · 25 · 30 g</div>')
    # 6 cierre: promo real + llamado a envíos
    x = 5 * W
    b += (marca(5) + num(5)
          + P.heroe('p_iso100.png', x + 330, PISO, 520) + P.heroe('p_usn_crea.png', x + 620, PISO, 380)
          + P.heroe('p_shaker.png', x + 840, PISO, 380)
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
    im.resize((TW // 4, H // 4)).save(os.path.join(OUTP, '_panorama.jpg'), quality=85)
    os.remove(full)


OUTP = os.environ.get('PANO', '/tmp')
SW, SH = P.SW, P.SH


def h_lunes():
    b = (P.marca(70, 150) + '<div class="foot" style="right:70px;top:161px">Lunes</div>'
         + '<div style="position:absolute;left:70px;top:300px"><div class="lab">Semana de proteína</div>'
           '<div class="h" style="font-size:200px;margin-top:24px">Un scoop.</div>'
           f'<div class="h o" style="font-size:200px">Desde hoy.</div></div>'
         + lleno(90, 760, '22', 560, 22 / 30)
         + P.heroe('p_whey.png', 760, 1500, 700)
         + '<div class="foot" style="left:70px;bottom:300px;color:#d8d3cb">Whey USN · 22 g por scoop</div>'
         + '<div class="foot" style="left:70px;bottom:262px">Pídelo por DM <span class="o">·</span> Delivery Caldera $1.500</div>')
    return P.page(SW, SH, b, 'rgba(150,80,30,.14)')


def h_encuesta():
    # espacio libre ~720–1060 para el sticker de encuesta
    b = (P.marca(70, 150)
         + '<div style="position:absolute;left:0;right:0;top:330px;text-align:center"><div class="lab">Tu proteína del día</div>'
           '<div class="h" style="font-size:170px;margin-top:26px">¿Cuándo va</div><div class="h o" style="font-size:170px">tu scoop?</div></div>'
         + P.heroe('p_iso100.png', 380, 1480, 400) + P.heroe('p_nitro.png', 700, 1480, 400)
         + '<div class="foot" style="left:0;right:0;text-align:center;bottom:262px">Sirve a la hora que te acomode · Pídelo por DM</div>')
    return P.page(SW, SH, b, 'rgba(242,106,27,.07)')


if __name__ == '__main__':
    render_panorama(lienzo(), FEED)
    P.render([('1_un_scoop_desde_hoy', h_lunes()), ('2_cuando_va_tu_scoop', h_encuesta())], HIST, SW, SH)
