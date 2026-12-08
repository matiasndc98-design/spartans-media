"""Miércoles 9 dic 2026 · producto de la semana (creatina, 3ª vuelta, estilo SOBRIO).
Idea nueva: LUZ DE GEL DE DOS COLORES (tendencia de fotografía de producto: set oscuro iluminado con gelatinas
de color a cada lado; aquí un gel morado del lado izquierdo, el color del sabor, y un contraluz naranjo Spartans
a la derecha; el resto, negro).
Feed (4:5): MuscleTech Platinum 392 g uva Grape Freeze "Creatina. Sabor uva." · 5 g al día · 60 porciones.
Historias 9:16: 1 "Creatina. Con sabor." · 2 encuesta "¿Antes o después?" (espacio libre ~720–1080).
Sin precios, sin numeración. Uso (desde kit/build): python3 miercoles_uva_gel.py <feed_dir> <hist_dir>
"""
import sys
FEED_OUT = sys.argv[1] if len(sys.argv) > 1 else 'feed'
HIST_OUT = sys.argv[2] if len(sys.argv) > 2 else 'hist'
sys.argv = [sys.argv[0]]
import premium as P

OR = P.OR
MOR = '#8a4dff'
IMG = 'p_mt_uva.png'


def set_gel(floor_y, cx, spread=520):
    return (
        '<div style="position:absolute;inset:0;background:#060504"></div>'
        # gel morado (izquierda)
        f'<div style="position:absolute;inset:0;background:radial-gradient(ellipse 38% 46% at {cx - spread}px {floor_y - 420}px,'
        'rgba(130,70,255,.55),rgba(90,40,200,.18) 45%,transparent 75%)"></div>'
        # contraluz naranjo (derecha)
        f'<div style="position:absolute;inset:0;background:radial-gradient(ellipse 30% 40% at {cx + spread}px {floor_y - 380}px,'
        'rgba(242,106,27,.45),rgba(242,106,27,.12) 45%,transparent 75%)"></div>'
        # piso: charcos de los dos colores
        f'<div style="position:absolute;left:0;right:0;top:{floor_y}px;bottom:0;'
        f'background:radial-gradient(ellipse 30% 40% at {cx - 180}px 0,rgba(110,60,230,.30),transparent 70%),'
        f'radial-gradient(ellipse 30% 40% at {cx + 180}px 0,rgba(242,106,27,.22),transparent 70%),'
        'linear-gradient(#120e14,#060504 70%)"></div>'
        f'<div style="position:absolute;left:0;right:0;top:{floor_y}px;height:2px;background:rgba(255,255,255,.05)"></div>'
    )


def producto(cx, base_y, height):
    src = P.I(IMG)
    pos = f'left:{cx}px;top:{base_y}px;height:{height}px;transform:translate(-50%,-100%);'
    prod = (f'<img src="{src}" style="position:absolute;{pos}'
            'filter:contrast(1.08) brightness(.86) drop-shadow(0 30px 34px rgba(0,0,0,.8))">')
    gel_izq = (f'<img src="{src}" style="position:absolute;{pos}mix-blend-mode:screen;opacity:.85;'
               'filter:grayscale(1) sepia(1) saturate(6) hue-rotate(215deg) brightness(.95);'
               '-webkit-mask-image:linear-gradient(90deg,#000 0%,transparent 42%)">')
    gel_der = (f'<img src="{src}" style="position:absolute;{pos}mix-blend-mode:screen;opacity:.85;'
               'filter:grayscale(1) sepia(1) saturate(5) hue-rotate(-18deg) brightness(.85);'
               '-webkit-mask-image:linear-gradient(270deg,#000 0%,transparent 30%)">')
    refl = (f'<img src="{src}" style="position:absolute;left:{cx}px;top:{base_y}px;height:{height}px;'
            'transform:translate(-50%,0) scaleY(-1);opacity:.13;'
            '-webkit-mask-image:linear-gradient(to bottom,rgba(0,0,0,.9),transparent 36%)">')
    return prod + gel_izq + gel_der + refl


def feed():
    W, H = 1080, 1350
    b = (set_gel(1130, 650, 380)
         + producto(650, 1130, 640)
         + P.marca(70, 64) + '<div class="foot" style="right:70px;top:74px">Producto de la semana</div>'
         + '<div style="position:absolute;left:70px;top:150px"><div class="h" style="font-size:150px;line-height:.9">Creatina.</div>'
           f'<div class="h" style="font-size:150px;line-height:.9;color:{OR}">Sabor uva.</div></div>'
         + '<div style="position:absolute;left:70px;right:70px;bottom:70px;display:flex;justify-content:space-between;align-items:flex-end">'
           '<div><div class="lab" style="color:#d8d3cb">MuscleTech Platinum · 392 g · Grape Freeze</div>'
           '<div style="font-size:34px;color:#c9c4bc;margin-top:10px;font-weight:500">5 g al día. 60 porciones.</div></div>'
           f'<div style="width:90px;height:2px;background:{OR};margin-bottom:18px"></div></div>')
    return P.page(W, H, b, 'rgba(0,0,0,0)')


def h_gel():
    SW, SH = 1080, 1920
    b = (set_gel(1600, 560, 420)
         + producto(560, 1600, 860)
         + P.marca(70, 150)
         + '<div style="position:absolute;left:70px;top:290px"><div class="lab">Producto de la semana</div>'
           '<div class="h" style="font-size:170px;line-height:.9;margin-top:20px">Creatina.</div>'
           f'<div class="h" style="font-size:170px;line-height:.9;color:{OR}">Con sabor.</div></div>'
         + '<div class="foot" style="left:0;right:0;text-align:center;bottom:262px">Platinum 392 g · Uva · 60 porciones · Pídela por DM</div>')
    return P.page(SW, SH, b, 'rgba(0,0,0,0)')


def h_encuesta():
    SW, SH = 1080, 1920
    b = (set_gel(1580, 840, 300)
         + producto(840, 1580, 520)
         + P.marca(70, 150)
         + '<div style="position:absolute;left:0;right:0;top:300px;text-align:center"><div class="lab">Creatina · 5 g</div>'
           '<div class="h" style="font-size:180px;line-height:.92;margin-top:22px">¿Antes o</div>'
           f'<div class="h" style="font-size:180px;line-height:.92;color:{OR}">después?</div></div>'
         + '<div class="foot" style="left:0;right:0;text-align:center;bottom:262px">Sirve a cualquier hora · Pídela por DM</div>')
    return P.page(SW, SH, b, 'rgba(0,0,0,0)')


if __name__ == '__main__':
    P.render([('1_platinum_uva_sabor_uva', feed())], FEED_OUT, 1080, 1350)
    P.render([('1_creatina_con_sabor', h_gel()), ('2_antes_o_despues', h_encuesta())], HIST_OUT, 1080, 1920)
