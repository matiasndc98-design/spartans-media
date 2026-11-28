"""Historias 9:16 (estilo SOBRIO) · domingo 29 nov 2026: resumen y llamado al DM, abre la semana de la base (2ª vuelta).
Idea nueva: RESUMEN DEL MES CON DATO REAL (tendencia "recap / top post del mes" de marcas grandes: se vuelve a
mostrar lo que más funcionó para que lo vean quienes no lo vieron). El carrusel "Cuatro creatinas" (lun 9 nov) fue
el de mayor alcance de noviembre (dato de Metricool). Sin precios, sin numeración.
1: "Lo más visto de noviembre." fila de las 4 creatinas + "De 60 a 200 días".
2: "Diciembre. Lo básico." Multivitamínico + Omega 3 USN; espacio libre ~700–1050 para la caja de preguntas.
Uso (desde kit/build): python3 stories_domingo_mes.py <carpeta>
"""
import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'hist'
sys.argv = [sys.argv[0]]
import premium as P

SW, SH = 1080, 1920


def h_mes():
    prods = [('p_usn_crea.png', 190, 420, '60'), ('p_mt_sin.png', 425, 470, '80'),
             ('p_mt_uva.png', 650, 470, '60'), ('p_finaflex.png', 890, 520, '200')]
    row = ''.join(P.heroe(img, x, 1420, hh) for img, x, hh, _ in prods)
    nums = ''.join(f'<div style="position:absolute;top:1450px;left:{x-110}px;width:220px;text-align:center">'
                   f'<div style="font-family:Bebas;font-size:{90 if d=="200" else 70}px;line-height:1;color:{"#F26A1B" if d=="200" else "#f4f1ec"}">{d}</div>'
                   '<div class="lab" style="font-size:18px;margin-top:4px;color:#8d8880">días</div></div>'
                   for _, x, _, d in prods)
    b = (P.marca(70, 280)
         + '<div style="position:absolute;left:70px;top:380px"><div class="lab">Lo más visto de noviembre</div>'
           '<div class="h" style="font-size:180px;margin-top:20px">Cuatro</div><div class="h o" style="font-size:180px">creatinas.</div>'
           '<div style="font-weight:500;font-size:34px;color:#c9c4bd;margin-top:18px;letter-spacing:1px">5 g al día. Cuánto te dura cada una.</div></div>'
         + row + '<div style="position:absolute;left:0;right:0;top:1425px;height:200px;background:linear-gradient(transparent,#060504 30%,#060504 75%,transparent)"></div>' + nums
         + '<div class="foot" style="left:0;right:0;bottom:290px;text-align:center;color:#c9c4bd">Está en el feed · Guárdalo</div>')
    return P.page(SW, SH, b, 'rgba(242,106,27,.08)')


def h_base():
    b = (P.marca(70, 280)
         + '<div style="position:absolute;left:70px;top:380px"><div class="lab">Esta semana</div>'
           '<div class="h" style="font-size:170px;margin-top:20px">Diciembre.</div><div class="h o" style="font-size:170px">Lo básico.</div></div>'
         + P.heroe('p_multi.png', 330, 1620, 470) + P.heroe('p_omega.png', 760, 1620, 500)
         + '<div style="position:absolute;left:0;right:0;top:1625px;height:110px;background:linear-gradient(transparent,#060504 30%,#060504 75%,transparent)"></div>'
         + '<div style="position:absolute;left:0;right:0;top:1650px;text-align:center" class="foot">'
           'Multivitamínico 30 días <span class="o">·</span> Omega 3 90 días <span class="o">·</span> Pídelo por DM</div>')
    return P.page(SW, SH, b, 'rgba(60,110,170,.12)')


if __name__ == '__main__':
    P.render([('1_lo_mas_visto_de_noviembre', h_mes()), ('2_diciembre_lo_basico', h_base())], OUT, SW, SH)
