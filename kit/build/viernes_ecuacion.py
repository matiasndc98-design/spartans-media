"""Viernes 11 dic 2026 · historias "Combo / promoción real" (estilo SOBRIO), cierre semana de la creatina (3ª vuelta).
Idea nueva: ECUACIÓN VISUAL (product math: proteína + creatina = shaker, con signos finos en naranjo, sin cajas).
1 "La suma de diciembre." Nitro Tech + Creatina USN = shaker C4 de regalo (promoción real). DM, delivery Caldera $1.500.
2 Encuesta "¿Con qué proteína sumas?" (Nitro Tech / ISO 100), espacio libre ~700–1030 px para el sticker.
Sin precios de productos, sin numeración, sin emojis.
Uso (desde kit/build): python3 viernes_ecuacion.py <hist_dir>
"""
import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'hist'
sys.argv = [sys.argv[0]]
import premium as P

OR = P.OR
SW, SH = 1080, 1920


def signo(t, cx, cy, size=150):
    return (f'<div class="h" style="position:absolute;left:{cx}px;top:{cy}px;transform:translate(-50%,-50%);'
            f'font-size:{size}px;line-height:1;color:{OR};text-shadow:0 0 30px rgba(242,106,27,.5)">{t}</div>')


def h_suma():
    b = (P.marca(70, 150) + '<div class="foot" style="right:70px;top:161px">Promoción real</div>'
         + '<div style="position:absolute;left:70px;top:300px"><div class="lab">Diciembre</div>'
           '<div class="h" style="font-size:170px;line-height:.9;margin-top:20px">La suma</div>'
           f'<div class="h" style="font-size:170px;line-height:.9;color:{OR}">de diciembre.</div></div>'
         + P.heroe('p_nitro.png', 200, 1330, 430)
         + signo('+', 390, 1150)
         + P.heroe('p_usn_crea.png', 560, 1330, 300)
         + signo('=', 735, 1150)
         + P.heroe('p_shaker.png', 905, 1330, 360)
         + '<div class="foot" style="left:0;right:0;text-align:center;top:1440px;color:#d8d3cb">'
           'Proteína <span class="o">+</span> creatina <span class="o">=</span> shaker C4 de regalo</div>'
         + '<div class="foot" style="left:0;right:0;text-align:center;bottom:380px">'
           'Nitro Tech 4 lb <span class="o">·</span> Creatina USN 300 g</div>'
         + '<div class="foot" style="left:0;right:0;text-align:center;bottom:330px">'
           'Pídelo por DM <span class="o">·</span> Delivery en Caldera $1.500</div>'
         + '<div class="foot" style="left:0;right:0;text-align:center;bottom:290px">'
           'Copiapó <span class="o">·</span> Envíos a todo Chile</div>')
    return P.page(SW, SH, b, 'rgba(242,106,27,.12)')


def h_encuesta():
    b = (P.marca(70, 150) + '<div class="foot" style="right:70px;top:161px">Promoción real</div>'
         + '<div style="position:absolute;left:0;right:0;top:300px;text-align:center"><div class="lab">Proteína + creatina</div>'
           '<div class="h" style="font-size:170px;line-height:.92;margin-top:22px">¿Con qué</div>'
           f'<div class="h" style="font-size:170px;line-height:.92;color:{OR}">proteína sumas?</div></div>'
         + P.heroe('p_nitro.png', 300, 1540, 430)
         + signo('/', 540, 1350, 200)
         + P.heroe('p_iso100.png', 780, 1540, 490)
         + '<div class="foot" style="left:0;right:0;text-align:center;bottom:290px">'
           'Nitro Tech 30 g <span class="o">·</span> ISO 100 25 g por porción</div>')
    return P.page(SW, SH, b, 'rgba(242,106,27,.10)')


if __name__ == '__main__':
    P.render([('1_la_suma_de_diciembre', h_suma()), ('2_con_que_proteina_sumas', h_encuesta())], OUT, SW, SH)
