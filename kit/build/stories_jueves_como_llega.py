"""Jueves 3 dic 2026 · historias "Detrás de la tienda" (estilo SOBRIO), acompañan el reel de cambio de foco "¿Qué tomas todos los días?".
1 "Tú eliges cómo llega." Multivitamínico USN en foco con el Omega 3 desenfocado atrás (mismo lenguaje del reel):
  delivery en Caldera $1.500 · retiro · Copiapó · todo Chile por pagar (Starken, Chilexpress, Blue Express).
2 Encuesta "¿Desde dónde entrenas?" (Caldera / Copiapó) con Omega 3 en foco y Multivitamínico desenfocado;
  espacio libre ~700–1080 px para el sticker.
Sin precios de productos, sin numeración, sin emojis.
Uso (desde kit/build): python3 stories_jueves_como_llega.py <hist_dir>
"""
import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'hist'
sys.argv = [sys.argv[0]]
import premium as P

OR = P.OR
SW, SH = 1080, 1920


def borroso(img, cx, by, alto, blur=14, br=.5):
    return f'<div style="position:absolute;inset:0;filter:blur({blur}px) brightness({br})">{P.heroe(img, cx, by, alto)}</div>'


def h_como_llega():
    b = (P.marca(70, 150) + '<div class="foot" style="right:70px;top:161px">Detrás de la tienda</div>'
         + '<div style="position:absolute;left:70px;top:300px"><div class="lab">Pídelo por DM</div>'
           '<div class="h" style="font-size:170px;line-height:.9;margin-top:20px">Tú eliges</div>'
           f'<div class="h" style="font-size:170px;line-height:.9;color:{OR}">cómo llega.</div></div>'
         + borroso('p_omega.png', 790, 1270, 380)
         + P.heroe('p_multi.png', 400, 1470, 620)
         + '<div class="foot" style="left:0;right:0;text-align:center;bottom:340px;color:#d8d3cb">'
           'Delivery en Caldera $1.500 <span class="o">·</span> Retiro <span class="o">·</span> Copiapó</div>'
         + '<div class="foot" style="left:0;right:0;text-align:center;bottom:300px">'
           'Todo Chile por pagar <span class="o">·</span> Starken, Chilexpress o Blue Express</div>')
    return P.page(SW, SH, b, 'rgba(60,110,170,.14)')


def h_encuesta():
    b = (P.marca(70, 150) + '<div class="foot" style="right:70px;top:161px">Detrás de la tienda</div>'
         + '<div style="position:absolute;left:0;right:0;top:300px;text-align:center"><div class="lab">Para la próxima entrega</div>'
           '<div class="h" style="font-size:190px;line-height:.92;margin-top:22px">¿Desde dónde</div>'
           f'<div class="h" style="font-size:190px;line-height:.92;color:{OR}">entrenas?</div></div>'
         + borroso('p_multi.png', 330, 1500, 420)
         + P.heroe('p_omega.png', 720, 1570, 460)
         + '<div class="foot" style="left:0;right:0;text-align:center;bottom:262px">Caldera <span class="o">·</span> Copiapó <span class="o">·</span> Todo Chile</div>')
    return P.page(SW, SH, b, 'rgba(242,106,27,.10)')


if __name__ == '__main__':
    P.render([('1_tu_eliges_como_llega', h_como_llega()), ('2_desde_donde_entrenas', h_encuesta())], OUT, SW, SH)
