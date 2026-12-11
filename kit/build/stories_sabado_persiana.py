"""Sábado 12 dic 2026 · historias (estilo SOBRIO), cierre de la semana de la creatina (3ª vuelta).
Idea nueva: LUZ DE PERSIANA (franjas diagonales de luz cálida y sombra que cruzan el set y el envase,
como sol de tarde entrando por una persiana).
1 "Sábado. Sin apuro." Whey USN 5 lb chocolate · 22 g por scoop, DM.
2 "Esto o esto": encuesta "¿60 o 200 días?" Creatina USN 300 g vs Finaflex 1 kg (5 g al día);
  espacio libre ~640–1000 px para el sticker.
Sin precios, sin numeración, sin emojis.
Uso (desde kit/build): python3 stories_sabado_persiana.py <hist_dir>
"""
import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'hist'
sys.argv = [sys.argv[0]]
import premium as P

OR = P.OR
SW, SH = 1080, 1920


def persiana(op_luz=.16, op_sombra=.5, ang=-28, paso=150, luz=60):
    """Franjas: luz cálida 'aditiva' (screen) + sombra entre franjas (multiply)."""
    franjas = (f'repeating-linear-gradient({ang}deg,rgba(255,170,90,{op_luz}) 0 {luz}px,'
               f'rgba(255,170,90,0) {luz+14}px {paso}px)')
    sombra = (f'repeating-linear-gradient({ang}deg,rgba(0,0,0,0) 0 {luz}px,'
              f'rgba(0,0,0,{op_sombra}) {luz+24}px {paso-10}px,rgba(0,0,0,0) {paso}px)')
    # se desvanece hacia los bordes para que el texto quede limpio
    m = 'radial-gradient(ellipse 70% 45% at 62% 62%,#000 40%,transparent 85%)'
    return (f'<div style="position:absolute;inset:0;background:{sombra};mix-blend-mode:multiply;'
            f'-webkit-mask-image:{m}"></div>'
            f'<div style="position:absolute;inset:0;background:{franjas};mix-blend-mode:screen;'
            f'-webkit-mask-image:{m}"></div>')


def h_sabado():
    b = (P.heroe('p_whey.png', 600, 1540, 820) + persiana()
         + P.marca(70, 150) + '<div class="foot" style="right:70px;top:161px">Fin de semana</div>'
         + '<div style="position:absolute;left:70px;top:300px"><div class="lab">Después de entrenar</div>'
           '<div class="h" style="font-size:190px;line-height:.9;margin-top:20px">Sábado.</div>'
           f'<div class="h" style="font-size:190px;line-height:.9;color:{OR}">Sin apuro.</div></div>'
         + '<div class="foot" style="left:0;right:0;text-align:center;bottom:290px;color:#d8d3cb">'
           'Whey USN 5 lb chocolate <span class="o">·</span> 22 g por scoop <span class="o">·</span> Pídelo por DM</div>')
    return P.page(SW, SH, b, 'rgba(242,130,60,.16)')


def h_encuesta():
    b = (P.heroe('p_usn_crea.png', 290, 1590, 400)
         + P.heroe('p_finaflex.png', 770, 1590, 560)
         + persiana(op_luz=.13, op_sombra=.45)
         + P.marca(70, 150) + '<div class="foot" style="right:70px;top:161px">Esto o esto</div>'
         + '<div style="position:absolute;left:0;right:0;top:290px;text-align:center"><div class="lab">5 g de creatina al día</div>'
           '<div class="h" style="font-size:170px;line-height:.92;margin-top:22px">¿60 días</div>'
           f'<div class="h" style="font-size:170px;line-height:.92;color:{OR}">o 200 días?</div></div>'
         + '<div class="foot" style="left:40px;width:500px;text-align:center;bottom:250px;color:#d8d3cb">Creatina USN<br><span style="color:#8d8880">300 g · 60 porciones</span></div>'
         + '<div class="foot" style="right:40px;width:500px;text-align:center;bottom:250px;color:#d8d3cb">Finaflex<br><span style="color:#8d8880">1 kg · 200 porciones</span></div>')
    return P.page(SW, SH, b, 'rgba(242,130,60,.12)')


if __name__ == '__main__':
    P.render([('1_sabado_sin_apuro', h_sabado()), ('2_60_o_200_dias', h_encuesta())], OUT, SW, SH)
