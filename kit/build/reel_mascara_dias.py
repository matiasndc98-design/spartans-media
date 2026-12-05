"""Reel 9:16 (15 s, estilo SOBRIO) · sábado 5 dic 2026, cierre de la semana de la base y constancia: "¿El fin de semana también?"
Tipo nuevo: MÁSCARA DE TEXTO / ZOOM A TRAVÉS DE LA PALABRA (tendencia 2026 "text mask transition": el producto se ve
solo a través de las letras de una palabra gigante —el día de la semana— y la cámara entra por la palabra hasta revelar
la escena completa). Una palabra por escena: SÁBADO → DOMINGO → LUNES → MARTES.
Gancho completo desde el cuadro 0. Un solo dato del envase por escena. Cierre con los 4 + DM + envíos.
Sin precios, sin numeración, sin chistes. Sonido original: solo efectos (sonido.py), la música la pone el dueño.
Uso (desde kit/build): python3 reel_mascara_dias.py <salida.mp4>
"""
import sys
sys.argv = [sys.argv[0], sys.argv[1] if len(sys.argv) > 1 else 'out.mp4']
import reel as R
import premium as P

STEP = 2.5
R.DUR = STEP * 6  # 15 s
OR = P.OR

# palabra, imagen, alto, titular (2 líneas), dato, brillo
ESC = [
    ('SÁBADO', 'p_finaflex.png', 760, ('5 g.', 'También hoy.'), 'Creatina Finaflex 1 kg · 200 porciones', 'rgba(242,106,27,.12)'),
    ('DOMINGO', 'p_whey.png', 780, ('Un scoop.', 'También hoy.'), 'Whey USN 5 lb · 22 g de proteína', 'rgba(150,80,40,.14)'),
    ('LUNES', 'p_multi.png', 740, ('Dos', 'tabletas.'), 'Multivitamínico USN · 30 porciones', 'rgba(60,110,170,.14)'),
    ('MARTES', 'p_omega.png', 700, ('Una', 'cápsula.'), 'Omega 3 USN · 1000 mg · 90 cápsulas blandas', 'rgba(242,170,40,.12)'),
]


def scene_css():
    return P.CSS + f"""
body{{width:{R.W}px;height:{R.H}px;overflow:hidden}}
.sc{{position:absolute;inset:0;opacity:0}}
@keyframes win{{0%,100%{{opacity:1}}}}
@keyframes on{{0%,100%{{opacity:1}}}}
@keyframes zm{{0%,30%{{transform:scale(1);opacity:1}}62%{{transform:scale(7);opacity:.9}}75%,100%{{transform:scale(11);opacity:0}}}}
@keyframes push{{0%{{transform:scale(1.18)}}100%{{transform:scale(1)}}}}
@keyframes up{{0%{{transform:translateY(26px);opacity:0}}100%{{transform:translateY(0);opacity:1}}}}
@keyframes flash{{0%,100%{{opacity:0}}}}
@keyframes inL{{0%,100%{{opacity:0}}}}
.cam{{position:absolute;inset:0;transform-origin:540px 1150px}}
.mask{{position:absolute;inset:0;transform-origin:540px 1150px}}
.tit{{position:absolute;left:70px;right:70px;top:300px}}
.pie{{position:absolute;top:1615px;left:0;right:0;text-align:center;font-weight:600;font-size:26px;letter-spacing:4px;text-transform:uppercase;color:#d8d3cc}}
"""


def fondo(glow):
    return P.page(R.W, R.H, '', glow).split('<body>')[1].split('<div class="grain">')[0]


def mascara(palabra, t, id_):
    """Capa negra con la palabra calada (se ve la escena a través de las letras) que entra hacia la cámara."""
    return f'''<div class="mask" style="animation:zm 1.4s cubic-bezier(.6,0,.4,1) {t}s both">
<svg width="1080" height="1920" style="position:absolute;inset:0"><defs><mask id="{id_}">
<rect width="1080" height="1920" fill="#fff"/>
<text x="540" y="1340" text-anchor="middle" font-family="Bebas" font-size="560" textLength="960" lengthAdjust="spacingAndGlyphs" fill="#000">{palabra}</text>
</mask></defs><rect width="1080" height="1920" fill="#060504" mask="url(#{id_})"/>
<text x="540" y="1340" text-anchor="middle" font-family="Bebas" font-size="560" textLength="960" lengthAdjust="spacingAndGlyphs" fill="none" stroke="{OR}" stroke-width="2" stroke-opacity=".7">{palabra}</text></svg>
<div class="lab" style="position:absolute;left:0;right:0;top:640px;text-align:center;color:#d8d3cc">Lo básico</div></div>'''


def body():
    b = ''
    # Gancho legible desde el cuadro 0: fila de los 4 en penumbra, titular quieto
    fila = ''.join(P.heroe(img, cx, 1520, alto) for img, cx, alto in
                   [('p_finaflex.png', 205, 400), ('p_whey.png', 435, 430), ('p_multi.png', 660, 380), ('p_omega.png', 875, 360)])
    b += f'''<div class="sc" style="animation:win {STEP}s linear 0s forwards">{fondo('rgba(242,106,27,.06)')}
<div style="position:absolute;inset:0;filter:brightness(.45)">{fila}</div>
<div class="tit"><div class="lab" style="color:#d8d3cc">Lo básico</div>
 <div class="h" style="font-size:200px;margin-top:22px">¿El fin</div>
 <div class="h" style="font-size:200px">de semana</div>
 <div class="h o" style="font-size:200px">también?</div></div></div>'''
    for i, (pal, img, alto, (s1, s2), dato, glow) in enumerate(ESC):
        t = STEP * (i + 1)
        tt = t + 1.0  # títulos tras el zoom
        b += f'''<div class="sc" style="animation:on {STEP}s linear {t}s forwards">
<div class="cam" style="animation:push 2.5s cubic-bezier(.2,.7,.3,1) {t}s both">{fondo(glow)}{P.heroe(img, 540, 1560, alto)}</div>
{mascara(pal, t, f'm{i}')}
<div style="position:absolute;animation:flash .1s linear {t + .55}s both"></div>
<div class="tit"><div class="lab" style="animation:up .4s ease-out {tt}s both">{pal.capitalize()}</div>
 <div class="h" style="font-size:180px;margin-top:22px;animation:up .45s ease-out {tt + .05}s both">{s1}</div>
 <div class="h o" style="font-size:180px;animation:up .45s ease-out {tt + .15}s both">{s2}</div></div>
<div class="pie" style="animation:up .45s ease-out {tt + .25}s both">{dato}</div></div>'''
    t = STEP * 5
    fila2 = ''.join(P.heroe(img, cx, 1500, alto) for img, cx, alto in
                    [('p_finaflex.png', 205, 430), ('p_whey.png', 435, 470), ('p_multi.png', 660, 410), ('p_omega.png', 875, 390)])
    b += f'''<div class="sc" style="animation:on {STEP}s linear {t}s forwards">{fondo('rgba(242,106,27,.12)')}
<div class="cam" style="animation:push 2.5s cubic-bezier(.2,.7,.3,1) {t}s both">{fila2}</div>
<div style="position:absolute;animation:inL .1s linear {t + .2}s both"></div>
<div class="tit" style="text-align:center"><div class="lab" style="color:#d8d3cc">Lunes a domingo</div>
 <div class="h" style="font-size:200px;margin-top:22px;animation:up .45s ease-out {t + .25}s both">Todos</div>
 <div class="h o" style="font-size:200px;animation:up .45s ease-out {t + .4}s both">los días.</div></div>
<div style="position:absolute;left:0;right:0;top:1610px;text-align:center;font-weight:600;font-size:28px;letter-spacing:6px;text-transform:uppercase">
 Pídelo por DM <span class="o">·</span> Delivery en Caldera $1.500</div>
<div style="position:absolute;left:0;right:0;top:1660px;text-align:center;font-weight:500;font-size:25px;letter-spacing:3px;text-transform:uppercase;color:#a9a39b">
 Mándaselo a quien entrena contigo <span class="o">·</span> Guárdalo</div></div>'''
    b += P.marca(70, 175) + '<div class="foot" style="right:70px;top:186px">Lo básico</div>'
    return b + '<div class="grain"></div>'


R.scene_css = scene_css
R.body = body
if __name__ == '__main__':
    R.main()
