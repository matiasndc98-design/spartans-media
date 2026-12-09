"""Jueves 10 dic 2026 · historias "Detrás de la tienda" (estilo SOBRIO), semana de la creatina (3ª vuelta).
Idea nueva: GUÍA DE REGALO DE DICIEMBRE (gift guide, formato fuerte de fin de año) con una CINTA DE LUZ:
dos haces finos naranjos se cruzan detrás del producto como la cinta de un regalo, sin envoltorio ni promesas.
1 "Regalo para quien entrena." Finaflex 1 kg (200 porciones) con la cinta de luz; DM, delivery Caldera $1.500,
  Copiapó, envíos a todo Chile.
2 Encuesta "¿Para regalar o para ti?" (Regalo / Para mí) con MuscleTech Platinum 400 g + shaker C4;
  espacio libre ~700–1000 px para el sticker.
Sin precios de productos, sin numeración, sin emojis.
Uso (desde kit/build): python3 stories_jueves_regalo.py <hist_dir>
"""
import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'hist'
sys.argv = [sys.argv[0]]
import premium as P

OR = P.OR
SW, SH = 1080, 1920


def cinta(cx, cy, w_h=560, h_v=900):
    """Cruz de luz: haz vertical y horizontal finos con brillo, centrados en (cx, cy)."""
    v = (f'<div style="position:absolute;left:{cx - 2}px;top:{cy - h_v // 2}px;width:4px;height:{h_v}px;'
         f'background:linear-gradient(180deg,transparent,{OR} 30%,{OR} 70%,transparent);'
         f'box-shadow:0 0 24px 6px rgba(242,106,27,.45);opacity:.85"></div>')
    h = (f'<div style="position:absolute;left:{cx - w_h // 2}px;top:{cy - 2}px;width:{w_h}px;height:4px;'
         f'background:linear-gradient(90deg,transparent,{OR} 30%,{OR} 70%,transparent);'
         f'box-shadow:0 0 24px 6px rgba(242,106,27,.45);opacity:.85"></div>')
    nudo = (f'<div style="position:absolute;left:{cx - 60}px;top:{cy - 60}px;width:120px;height:120px;border-radius:50%;'
            f'background:radial-gradient(circle,rgba(255,180,120,.9),rgba(242,106,27,.35) 35%,transparent 70%)"></div>')
    return v + h + nudo


def h_regalo():
    b = (P.marca(70, 150) + '<div class="foot" style="right:70px;top:161px">Detrás de la tienda</div>'
         + '<div style="position:absolute;left:70px;top:300px"><div class="lab">Diciembre</div>'
           '<div class="h" style="font-size:170px;line-height:.9;margin-top:20px">Regalo para</div>'
           f'<div class="h" style="font-size:170px;line-height:.9;color:{OR}">quien entrena.</div></div>'
         + cinta(540, 1150, 900, 1000)
         + P.heroe('p_finaflex.png', 540, 1450, 600)
         + '<div class="foot" style="left:0;right:0;text-align:center;bottom:380px;color:#d8d3cb">'
           'Creatina Finaflex 1 kg <span class="o">·</span> 200 porciones</div>'
         + '<div class="foot" style="left:0;right:0;text-align:center;bottom:336px">'
           'Pídelo por DM <span class="o">·</span> Delivery en Caldera $1.500</div>'
         + '<div class="foot" style="left:0;right:0;text-align:center;bottom:296px">'
           'Copiapó <span class="o">·</span> Envíos a todo Chile</div>')
    return P.page(SW, SH, b, 'rgba(242,106,27,.12)')


def h_encuesta():
    b = (P.marca(70, 150) + '<div class="foot" style="right:70px;top:161px">Detrás de la tienda</div>'
         + '<div style="position:absolute;left:0;right:0;top:300px;text-align:center"><div class="lab">Este diciembre</div>'
           '<div class="h" style="font-size:180px;line-height:.92;margin-top:22px">¿Para regalar</div>'
           f'<div class="h" style="font-size:180px;line-height:.92;color:{OR}">o para ti?</div></div>'
         + P.heroe('p_shaker.png', 330, 1600, 380)
         + cinta(700, 1360, 640, 700)
         + P.heroe('p_mt_sin.png', 700, 1620, 480)
         + '<div class="foot" style="left:0;right:0;text-align:center;bottom:262px">'
           'Proteína + creatina <span class="o">·</span> shaker C4 de regalo</div>')
    return P.page(SW, SH, b, 'rgba(242,106,27,.10)')


if __name__ == '__main__':
    P.render([('1_regalo_para_quien_entrena', h_regalo()), ('2_para_regalar_o_para_ti', h_encuesta())], OUT, SW, SH)
