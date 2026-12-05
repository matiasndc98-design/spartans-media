"""Sábado 5 dic 2026 · historias (estilo SOBRIO), acompañan el reel de máscara de texto "¿El fin de semana también?".
1 "Sábado. Sin pausa." Finaflex 1 kg visto a través de la palabra SÁBADO calada (mismo lenguaje del reel) + 5 g al día, DM.
2 "Esto o esto": encuesta "¿Chocolate o Cocoa Pebbles?" Whey USN chocolate vs Dymatize ISO 100 Cocoa Pebbles;
  espacio libre ~700–1050 px para el sticker.
Sin precios de productos, sin numeración, sin emojis.
Uso (desde kit/build): python3 stories_sabado_mascara.py <hist_dir>
"""
import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'hist'
sys.argv = [sys.argv[0]]
import premium as P

OR = P.OR
SW, SH = 1080, 1920


def h_sabado():
    pal = 'SÁBADO'
    capa = f'''<svg width="1080" height="1920" style="position:absolute;inset:0"><defs><mask id="m">
<rect width="1080" height="1920" fill="#fff"/>
<text x="540" y="1420" text-anchor="middle" font-family="Bebas" font-size="560" textLength="960" lengthAdjust="spacingAndGlyphs" fill="#000">{pal}</text>
</mask></defs><rect width="1080" height="1920" fill="#060504" fill-opacity=".86" mask="url(#m)"/>
<text x="540" y="1420" text-anchor="middle" font-family="Bebas" font-size="560" textLength="960" lengthAdjust="spacingAndGlyphs" fill="none" stroke="{OR}" stroke-width="2" stroke-opacity=".7">{pal}</text></svg>'''
    b = (P.heroe('p_finaflex.png', 540, 1640, 820) + capa
         + P.marca(70, 150) + '<div class="foot" style="right:70px;top:161px">Lo básico</div>'
         + '<div style="position:absolute;left:70px;top:300px"><div class="lab">Fin de semana</div>'
           '<div class="h" style="font-size:190px;line-height:.9;margin-top:20px">Sábado.</div>'
           f'<div class="h" style="font-size:190px;line-height:.9;color:{OR}">Sin pausa.</div>'
           '<div style="font-weight:500;font-size:34px;color:#cfc9c1;margin-top:28px;letter-spacing:1px">5 g de creatina. Todos los días.</div></div>'
         + '<div class="foot" style="left:0;right:0;text-align:center;bottom:290px;color:#d8d3cb">'
           'Creatina Finaflex 1 kg <span class="o">·</span> 200 porciones <span class="o">·</span> Pídelo por DM</div>')
    return P.page(SW, SH, b, 'rgba(242,106,27,.14)')


def h_encuesta():
    b = (P.marca(70, 150) + '<div class="foot" style="right:70px;top:161px">Esto o esto</div>'
         + '<div style="position:absolute;left:0;right:0;top:300px;text-align:center"><div class="lab">Para el batido del sábado</div>'
           '<div class="h" style="font-size:160px;line-height:.92;margin-top:22px">¿Chocolate</div>'
           f'<div class="h" style="font-size:160px;line-height:.92;color:{OR}">o Cocoa Pebbles?</div></div>'
         + P.heroe('p_whey.png', 300, 1600, 500)
         + P.heroe('p_iso100.png', 780, 1600, 500)
         + '<div class="foot" style="left:70px;width:460px;text-align:center;bottom:250px;color:#d8d3cb">Whey USN<br><span style="color:#8d8880">Chocolate · 22 g</span></div>'
         + '<div class="foot" style="right:70px;width:460px;text-align:center;bottom:250px;color:#d8d3cb">ISO 100<br><span style="color:#8d8880">Cocoa Pebbles · 25 g</span></div>')
    return P.page(SW, SH, b, 'rgba(150,80,40,.14)')


if __name__ == '__main__':
    P.render([('1_sabado_sin_pausa', h_sabado()), ('2_chocolate_o_cocoa_pebbles', h_encuesta())], OUT, SW, SH)
