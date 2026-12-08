"""Historias 9:16 (estilo SOBRIO) · martes 8 dic 2026, "Pregunta espartana" de la semana de la creatina.
1: "¿La creatina retiene líquido?" (encuesta Sí / No en el espacio libre ~800–1100; la respuesta no está a la vista).
2: "Sí. Dentro del músculo." (agua intramuscular, normal, no es grasa) + caja de preguntas en el espacio libre ~800–1100.
Sin precios, sin numeración.
Uso (desde kit/build): python3 stories_pregunta_liquido.py <carpeta>
"""
import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'hist'
sys.argv = [sys.argv[0]]
import premium as P

SW, SH = 1080, 1920
NOTA = 'Si tienes una enfermedad o tomas medicamentos, consulta a tu médico.'


def nota():
    return (f'<div style="position:absolute;left:90px;right:90px;bottom:262px;text-align:center;font-size:24px;'
            f'line-height:1.45;color:#9b958d;letter-spacing:1px">{NOTA}</div>')


def h_pregunta():
    b = (P.marca(70, 150)
         + '<div style="position:absolute;left:0;right:0;top:320px;text-align:center"><div class="lab">Pregunta espartana</div>'
           '<div class="h" style="font-size:180px;margin-top:26px">¿La creatina</div><div class="h o" style="font-size:180px">retiene líquido?</div>'
           '<div style="font-size:40px;color:#c9c4bc;margin-top:26px;font-weight:500">Vota. La respuesta, en la siguiente.</div></div>'
         + P.heroe('p_usn_crea.png', 370, 1560, 400) + P.heroe('p_finaflex.png', 720, 1560, 470))
    return P.page(SW, SH, b, 'rgba(60,110,170,.12)')


def h_respuesta():
    b = (P.marca(70, 150)
         + '<div style="position:absolute;left:0;right:0;top:320px;text-align:center"><div class="lab">La respuesta</div>'
           '<div class="h" style="font-size:180px;margin-top:22px">Sí. Dentro</div><div class="h o" style="font-size:180px">del músculo.</div>'
           '<div style="font-size:40px;color:#c9c4bc;margin-top:26px;font-weight:500;padding:0 90px">Es agua que entra al músculo. Es normal y no es grasa.</div>'
           '<div class="lab" style="margin-top:34px">¿Otra duda? Déjala aquí</div></div>'
         + P.heroe('p_mt_sin.png', 540, 1560, 470)
         + nota())
    return P.page(SW, SH, b, 'rgba(242,106,27,.12)')


if __name__ == '__main__':
    P.render([('1_retiene_liquido', h_pregunta()), ('2_dentro_del_musculo', h_respuesta())], OUT, SW, SH)
