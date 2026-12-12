"""Domingo 13 dic 2026 · historias "Resumen y llamado al DM" (estilo SOBRIO), abre la semana de la proteína (3ª vuelta).
Idea nueva: CUENTA REGRESIVA DE FIN DE AÑO (tendencia de diciembre "last month of the year / finish strong":
el número de días que quedan del año gigante y calado detrás del envase; dato de calendario real, sin urgencia de venta).
1 "Quedan 19 días. Termina fuerte." ISO 100 Hydrolyzed 5 lb · 25 g por porción · 71 porciones, DM.
2 Encuesta "¿Entrenas hasta el 31?" (Hasta el 31 / Paro en las fiestas) con Nitro Tech + Whey USN;
  espacio libre ~680–1060 px para el sticker.
Sin precios, sin numeración, sin emojis.
Uso (desde kit/build): python3 stories_domingo_regresiva.py <hist_dir>
"""
import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'hist'
sys.argv = [sys.argv[0]]
import premium as P

OR = P.OR
SW, SH = 1080, 1920


def numero(n, top, size=900, op=.09):
    return (f'<div class="h" style="position:absolute;left:0;right:0;top:{top}px;text-align:center;'
            f'font-size:{size}px;line-height:.8;color:transparent;-webkit-text-stroke:3px rgba(242,106,27,{op*3});'
            f'background:linear-gradient(180deg,rgba(255,255,255,{op}),rgba(255,255,255,0) 85%);'
            f'-webkit-background-clip:text;background-clip:text">{n}</div>')


def h_quedan():
    b = (numero(19, 560) + P.heroe('p_iso100.png', 540, 1560, 760)
         + P.marca(70, 150) + '<div class="foot" style="right:70px;top:161px">Domingo 13 dic</div>'
         + '<div style="position:absolute;left:70px;top:300px"><div class="lab">Semana de proteína</div>'
           '<div class="h" style="font-size:180px;line-height:.9;margin-top:20px">Quedan 19 días.</div>'
           f'<div class="h" style="font-size:180px;line-height:.9;color:{OR}">Termina fuerte.</div></div>'
         + '<div class="foot" style="left:0;right:0;text-align:center;bottom:290px;color:#d8d3cb">'
           'ISO 100 <span class="o">·</span> 25 g de proteína <span class="o">·</span> 71 porciones <span class="o">·</span> Pídelo por DM</div>')
    return P.page(SW, SH, b, 'rgba(242,106,27,.12)')


def h_encuesta():
    b = (numero(31, 660, 460, .06)
         + P.heroe('p_nitro.png', 330, 1600, 470) + P.heroe('p_whey.png', 760, 1600, 520)
         + P.marca(70, 150) + '<div class="foot" style="right:70px;top:161px">Diciembre</div>'
         + '<div style="position:absolute;left:0;right:0;top:300px;text-align:center"><div class="lab">Fiestas incluidas</div>'
           '<div class="h" style="font-size:170px;line-height:.92;margin-top:22px">¿Entrenas</div>'
           f'<div class="h" style="font-size:170px;line-height:.92;color:{OR}">hasta el 31?</div></div>'
         + '<div class="foot" style="left:0;right:0;text-align:center;bottom:270px;color:#d8d3cb">'
           'Nitro Tech <span class="o">·</span> Whey USN <span class="o">·</span> Pídelo por DM <span class="o">·</span> Delivery en Caldera $1.500</div>')
    return P.page(SW, SH, b, 'rgba(242,130,60,.10)')


if __name__ == '__main__':
    P.render([('1_quedan_19_dias', h_quedan()), ('2_hasta_el_31', h_encuesta())], OUT, SW, SH)
