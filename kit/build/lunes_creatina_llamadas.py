"""Lunes 7 dic 2026 · abre la semana de la creatina (3ª vuelta) · estilo SOBRIO.
Carrusel 4:5 "Creatina. Lo justo." con idea nueva LÍNEAS DE LLAMADA / FICHA TÉCNICA (tendencia de fotos de producto
anotadas, estilo ficha de marca grande: un punto naranjo sobre el envase y una línea fina que lleva a UN solo dato).
Una idea por lámina, solo afirmaciones respaldadas (3–5 g al día, todos los días, a cualquier hora, carga opcional)
y datos del catálogo: Creatina USN 300 g (60 porciones) · MuscleTech Platinum 400 g (80) · Platinum uva 392 g (60) ·
Finaflex 1 kg (200). Cierre: promoción real (proteína + creatina, shaker C4 de regalo) + "Mándaselo a quien entrena
contigo. Guárdalo." Historias 9:16: "Lunes. 5 g." + encuesta "¿Con agua o en el batido?" (espacio libre ~720–1100).
Sin precios. Uso (desde kit/build): python3 lunes_creatina_llamadas.py <carpeta_feed> <carpeta_historias>
"""
import sys
FEED = sys.argv[1] if len(sys.argv) > 1 else 'feed'
HIST = sys.argv[2] if len(sys.argv) > 2 else 'hist'
sys.argv = [sys.argv[0]]
import premium as P

W, H, N = 1080, 1350, 6
SW, SH = P.SW, P.SH
OR = P.OR


def num(i):
    return f'<div class="foot" style="right:70px;top:74px">{i:02d} / 0{N}</div>'


def llamada(x0, x1, y, dato, sub, w, h):
    """Punto naranjo con anillo sobre el envase (x1,y) y línea fina hacia la izquierda hasta x0, con el dato encima."""
    svg = (f'<svg style="position:absolute;left:0;top:0" width="{w}" height="{h}">'
           f'<line x1="{x0}" y1="{y}" x2="{x1 - 16}" y2="{y}" stroke="{OR}" stroke-width="2"/>'
           f'<circle cx="{x1}" cy="{y}" r="16" fill="none" stroke="{OR}" stroke-width="2" opacity=".55"/>'
           f'<circle cx="{x1}" cy="{y}" r="7" fill="{OR}"/>'
           f'<circle cx="{x0}" cy="{y}" r="3" fill="{OR}"/></svg>')
    txt = (f'<div style="position:absolute;left:{x0}px;top:{y - 96}px">'
           f'<div class="h" style="font-size:64px">{dato}</div></div>'
           f'<div style="position:absolute;left:{x0}px;top:{y + 20}px;font-weight:600;font-size:22px;letter-spacing:5px;'
           f'text-transform:uppercase;color:#9a958e">{sub}</div>')
    return svg + txt


def lamina(i, img, prod_h, lab, t1, t2, apoyo, dato, sub, px, py, cx=800, glow='rgba(242,106,27,.10)'):
    b = (P.marca(70, 64) + num(i) + P.heroe(img, cx, 1215, prod_h)
         + f'<div style="position:absolute;left:70px;top:210px;width:600px"><div class="lab">{lab}</div>'
           f'<div class="h" style="font-size:170px;margin-top:22px">{t1}</div>'
           f'<div class="h o" style="font-size:170px">{t2}</div>'
           f'<div style="font-weight:500;font-size:32px;color:#c9c4bd;line-height:1.3;margin-top:26px">{apoyo}</div></div>'
         + llamada(70, px, py, dato, sub, W, H))
    return P.page(W, H, b, glow)


def l1():
    b = (P.marca(70, 64) + num(1)
         + P.heroe('p_usn_crea.png', 215, 1215, 390) + P.heroe('p_mt_sin.png', 445, 1215, 370)
         + P.heroe('p_mt_uva.png', 670, 1215, 400) + P.heroe('p_finaflex.png', 885, 1215, 450)
         + '<div style="position:absolute;left:70px;top:230px"><div class="lab">Semana de la creatina</div>'
           '<div class="h" style="font-size:220px;margin-top:24px">Creatina.</div>'
           '<div class="h o" style="font-size:220px">Lo justo.</div></div>'
         + '<div class="foot" style="left:70px;bottom:62px">Guárdalo · Desliza</div>'
           '<div class="rule" style="position:absolute;left:390px;bottom:74px;width:120px"></div>')
    return P.page(W, H, b, 'rgba(242,106,27,.12)')


def l6():
    b = (P.marca(70, 64) + num(6)
         + P.heroe('p_usn_crea.png', 330, 1090, 400) + P.heroe('p_shaker.png', 545, 1090, 430)
         + P.heroe('p_whey.png', 775, 1090, 450)
         + '<div style="position:absolute;left:0;right:0;top:200px;text-align:center"><div class="lab">Lo básico</div>'
           '<div class="h" style="font-size:150px;margin-top:18px">Todos los días.</div>'
           '<div style="font-weight:500;font-size:32px;color:#c9c4bd;margin-top:22px">Proteína + creatina: el shaker C4 va de regalo.</div></div>'
         + '<div style="position:absolute;left:0;right:0;bottom:130px;text-align:center;font-weight:600;font-size:26px;'
           'letter-spacing:5px;text-transform:uppercase">Mándaselo a quien entrena contigo <span class="o">·</span> Guárdalo</div>'
         + '<div class="foot" style="left:0;right:0;bottom:66px;text-align:center;font-size:18px;letter-spacing:3px">'
           'Pídelo por DM · Delivery Caldera $1.500 · Con enfermedad o medicamentos, consulta a tu médico</div>')
    return P.page(W, H, b, 'rgba(242,106,27,.10)')


def h_lunes():
    b = (P.marca(70, 280) + P.heroe('p_mt_sin.png', 760, 1600, 620)
         + '<div style="position:absolute;left:70px;top:420px"><div class="lab">Lunes</div>'
           '<div class="h" style="font-size:230px;margin-top:20px">5 g.</div>'
           '<div class="h o" style="font-size:150px">Desde hoy.</div></div>'
         + llamada(70, 690, 1330, 'Micronizada', '80 porciones · Sin sabor', SW, SH)
         + '<div class="foot" style="left:70px;bottom:280px;color:#f4f1ec">Pídelo por DM</div>')
    return P.page(SW, SH, b, 'rgba(242,106,27,.12)')


def h_encuesta():
    # espacio libre ~720–1100 para el sticker de encuesta
    b = (P.marca(70, 280)
         + '<div style="position:absolute;left:0;right:0;top:380px;text-align:center"><div class="lab">5 g de creatina</div>'
           '<div class="h" style="font-size:140px;margin-top:22px">¿Con agua o</div><div class="h o" style="font-size:140px">en el batido?</div></div>'
         + P.heroe('p_finaflex.png', 330, 1600, 400) + P.heroe('p_shaker.png', 545, 1600, 420)
         + P.heroe('p_whey.png', 770, 1600, 430)
         + '<div class="foot" style="left:0;right:0;text-align:center;bottom:270px;color:#c9c4bd">Agua o batido · Vota</div>')
    return P.page(SW, SH, b, 'rgba(242,106,27,.10)')


if __name__ == '__main__':
    P.render([
        ('1_creatina_lo_justo', l1()),
        ('2_5g_al_dia', lamina(2, 'p_usn_crea.png', 740, 'Creatina USN 300 g', '5 g.', 'Al día.',
                               'De 3 a 5 g basta.<br>Más no es mejor.', '5 g por porción', '60 porciones', 700, 900)),
        ('3_todos_los_dias', lamina(3, 'p_mt_sin.png', 720, 'MuscleTech Platinum 400 g', 'Todos', 'los días.',
                                    'También los días<br>que no entrenas.', '80 porciones', 'Micronizada · Sin sabor', 720, 930)),
        ('4_cualquier_hora', lamina(4, 'p_mt_uva.png', 650, 'MuscleTech Platinum uva', 'A cualquier', 'hora.',
                                    'Antes o después de entrenar.<br>Lo que importa es no fallar.', 'Sabor uva', '60 porciones · 5 g', 790, 1010, cx=860)),
        ('5_carga_opcional', lamina(5, 'p_finaflex.png', 760, 'Finaflex 1 kg', 'Carga:', 'opcional.',
                                    'Puedes partir directo<br>con 5 g al día.', '200 porciones', 'NSF Contents Certified', 720, 930)),
        ('6_todos_los_dias', l6()),
    ], FEED, W, H)
    P.render([('1_lunes_5_gramos', h_lunes()), ('2_agua_o_batido', h_encuesta())], HIST, SW, SH)
