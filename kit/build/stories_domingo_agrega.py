"""Historias 9:16 (estilo SOBRIO) · domingo 6 dic 2026: resumen y llamado al DM, abre la semana de la creatina (3ª vuelta).
Idea nueva: STICKER "AGREGA LA TUYA" (Add Yours, tendencia de historias de marcas para contenido de la comunidad:
la gente responde con su propia foto y la cadena se comparte sola). Sin precios, sin numeración.
1: "Esta semana. Creatina." Creatina USN 300 g (5 g · 60 porciones) + DM.
2: "¿Entrenaste hoy?" espacio libre ~700–1080 para el sticker "Agrega la tuya"; shaker C4 + Platinum uva abajo.
Uso (desde kit/build): python3 stories_domingo_agrega.py <carpeta>
"""
import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'hist'
sys.argv = [sys.argv[0]]
import premium as P

SW, SH = 1080, 1920


def h_semana():
    b = (P.marca(70, 280)
         + '<div style="position:absolute;left:70px;top:380px"><div class="lab">Esta semana</div>'
           '<div class="h" style="font-size:190px;margin-top:20px">Semana de</div><div class="h o" style="font-size:190px">creatina.</div>'
           '<div style="font-weight:500;font-size:36px;color:#c9c4bd;margin-top:18px;letter-spacing:1px">5 g. Todos los días. También el domingo.</div></div>'
         + P.heroe('p_usn_crea.png', 540, 1600, 720)
         + '<div style="position:absolute;left:0;right:0;top:1605px;height:110px;background:linear-gradient(transparent,#060504 30%,#060504 75%,transparent)"></div>'
         + '<div style="position:absolute;left:0;right:0;top:1630px;text-align:center" class="foot">'
           'Creatina USN 300 g <span class="o">·</span> 60 porciones <span class="o">·</span> Pídela por DM</div>')
    return P.page(SW, SH, b, 'rgba(242,106,27,.10)')


def h_agrega():
    b = (P.marca(70, 280)
         + '<div style="position:absolute;left:70px;top:380px"><div class="lab">Domingo</div>'
           '<div class="h" style="font-size:170px;margin-top:20px">¿Entrenaste</div><div class="h o" style="font-size:170px">hoy?</div>'
           '<div style="font-weight:500;font-size:34px;color:#c9c4bd;margin-top:18px;letter-spacing:1px">Sube la tuya en el sticker.</div></div>'
         + P.heroe('p_shaker.png', 360, 1620, 430) + P.heroe('p_mt_uva.png', 720, 1620, 470)
         + '<div style="position:absolute;left:0;right:0;top:1625px;height:110px;background:linear-gradient(transparent,#060504 30%,#060504 75%,transparent)"></div>'
         + '<div style="position:absolute;left:0;right:0;top:1650px;text-align:center" class="foot">'
           'Semana de creatina <span class="o">·</span> Pídela por DM</div>')
    return P.page(SW, SH, b, 'rgba(60,110,170,.12)')


if __name__ == '__main__':
    P.render([('1_semana_de_creatina', h_semana()), ('2_entrenaste_hoy_agrega_la_tuya', h_agrega())], OUT, SW, SH)
