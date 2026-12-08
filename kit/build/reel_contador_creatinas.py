"""Reel 9:16 (15 s, estilo SOBRIO) · martes 8 dic 2026, semana de la creatina (3ª vuelta): "¿Cuál te dura más?"
Tipo nuevo: RANKING CON CONTADOR / ODÓMETRO (tendencia de "ranking reels" de suplementos + data-as-design: un número
gigante que rueda como cuentakilómetros hasta los días que dura cada envase a 5 g al día, ordenado de menos a más).
Gancho completo desde el cuadro 0. Un solo dato por escena (días = porciones del catálogo a una porción al día).
Sin precios, sin numeración, sin chistes. Sonido original: solo efectos (sonido.py), la música la pone el dueño.
Uso (desde kit/build): python3 reel_contador_creatinas.py <salida.mp4>
"""
import sys
sys.argv = [sys.argv[0], sys.argv[1] if len(sys.argv) > 1 else 'out.mp4']
import reel as R
import premium as P

STEP = 2.5
R.DUR = STEP * 6  # 15 s
OR = P.OR
LH = 400  # alto de cada dígito del contador

# días (= porciones a 5 g al día), imagen, alto, nombre, dato, brillo
ESC = [
    (60, 'p_usn_crea.png', 600, 'Creatina USN 300 g', '60 porciones de 5 g', 'rgba(60,110,170,.13)'),
    (60, 'p_mt_uva.png', 620, 'MuscleTech Platinum uva 392 g', '60 porciones de 5 g', 'rgba(140,60,170,.14)'),
    (80, 'p_mt_sin.png', 640, 'MuscleTech Platinum 400 g', '80 porciones de 5 g', 'rgba(200,200,210,.10)'),
    (200, 'p_finaflex.png', 700, 'Creatina Finaflex 1 kg', '200 porciones de 5 g', 'rgba(242,106,27,.14)'),
]


def scene_css():
    return P.CSS + f"""
body{{width:{R.W}px;height:{R.H}px;overflow:hidden}}
.sc{{position:absolute;inset:0;opacity:0}}
@keyframes win{{0%,100%{{opacity:1}}}}
@keyframes on{{0%,100%{{opacity:1}}}}
@keyframes push{{0%{{transform:scale(1.08)}}100%{{transform:scale(1)}}}}
@keyframes up{{0%{{transform:translateY(26px);opacity:0}}100%{{transform:translateY(0);opacity:1}}}}
@keyframes flash{{0%,100%{{opacity:0}}}}
@keyframes tick{{0%,100%{{opacity:0}}}}
@keyframes linea{{0%{{width:0}}100%{{width:var(--w)}}}}
.cam{{position:absolute;inset:0;transform-origin:540px 1500px}}
.odo{{position:absolute;left:62px;top:470px;display:flex;align-items:flex-start;height:{LH}px;overflow:hidden}}
.col{{display:flex;flex-direction:column}}
.col span{{display:block;height:{LH}px;font-family:Bebas;font-size:{int(LH * 1.12)}px;line-height:{LH}px;text-align:center;width:{int(LH * .5)}px}}
.dias{{font-family:Bebas;font-size:120px;line-height:1;color:{OR};margin-left:22px;align-self:flex-end;margin-bottom:22px}}
.pie{{position:absolute;left:70px;top:900px;font-weight:600;font-size:30px;letter-spacing:5px;text-transform:uppercase;color:#d8d3cc}}
"""


def fondo(glow):
    return P.page(R.W, R.H, '', glow).split('<body>')[1].split('<div class="grain">')[0]


def odometro(n, t, i):
    """Columnas de dígitos que ruedan hasta n (cuentakilómetros), la de la derecha da más vueltas."""
    ds = str(n)
    cols = ''
    for k, d in enumerate(ds):
        vueltas = len(ds) - 1 - k + 1  # unidades: 2 vueltas, decenas: 1 ...
        if n < 100 and k == 0:
            vueltas = 1
        pasos = vueltas * 10 + int(d)
        nums = ''.join(f'<span>{j % 10}</span>' for j in range(pasos + 1))
        dur = 1.15 + .12 * (len(ds) - k)
        cols += (f'<style>@keyframes r{i}{k}{{0%{{transform:translateY(0)}}100%{{transform:translateY(-{pasos * LH}px)}}}}</style>'
                 f'<div class="col" style="animation:r{i}{k} {dur:.2f}s cubic-bezier(.15,.6,.2,1) {t + .25}s both">{nums}</div>')
    # clics del contador (sonido): más seguidos al principio
    clics = ''.join(f'<i style="animation:tick .05s linear {t + .25 + s:.2f}s both"></i>' for s in (0, .12, .26, .42, .62, .9, 1.25))
    return f'<div class="odo">{cols}<div class="dias">días</div></div>{clics}'


def body():
    b = ''
    fila = ''.join(P.heroe(img, cx, 1500, alto) for img, cx, alto in
                   [('p_usn_crea.png', 200, 330), ('p_mt_uva.png', 425, 360), ('p_mt_sin.png', 655, 370), ('p_finaflex.png', 880, 420)])
    # Gancho legible desde el cuadro 0
    b += f'''<div class="sc" style="animation:win {STEP}s linear 0s forwards">{fondo('rgba(242,106,27,.07)')}
<div style="position:absolute;inset:0;filter:brightness(.5)">{fila}</div>
<div style="position:absolute;left:70px;right:70px;top:330px"><div class="lab" style="color:#d8d3cc">Creatina · 5 g al día</div>
 <div class="h" style="font-size:210px;margin-top:22px">¿Cuál</div>
 <div class="h" style="font-size:210px">te dura</div>
 <div class="h o" style="font-size:210px">más?</div></div></div>'''
    for i, (n, img, alto, nombre, dato, glow) in enumerate(ESC):
        t = STEP * (i + 1)
        w = 300 + int(640 * n / 200)
        b += f'''<div class="sc" style="animation:on {STEP}s linear {t}s forwards">{fondo(glow)}
<div class="cam" style="animation:push 2.5s cubic-bezier(.2,.7,.3,1) {t}s both">{P.heroe(img, 700, 1580, alto)}</div>
<div style="position:absolute;animation:flash .1s linear {t}s both"></div>
<div class="lab" style="position:absolute;left:70px;top:330px;color:#d8d3cc">{nombre}</div>
<div style="position:absolute;left:70px;top:395px;height:2px;background:{OR};--w:{w - 70}px;animation:linea 1.4s cubic-bezier(.15,.6,.2,1) {t + .25}s both"></div>
{odometro(n, t, i)}
<div class="pie" style="animation:up .45s ease-out {t + .9}s both">{dato}</div></div>'''
    t = STEP * 5
    fila2 = ''
    for (n, img, alto, *_), cx, h in zip(ESC, [200, 425, 655, 880], [340, 370, 380, 440]):
        fila2 += P.heroe(img, cx, 1430, h)
        fila2 += (f'<div class="h" style="position:absolute;left:{cx - 110}px;width:220px;top:1455px;text-align:center;'
                  f'font-size:78px;{"color:" + OR if n == 200 else ""}">{n}</div>')
    b += f'''<div class="sc" style="animation:on {STEP}s linear {t}s forwards">{fondo('rgba(242,106,27,.12)')}
<div class="cam" style="animation:push 2.5s cubic-bezier(.2,.7,.3,1) {t}s both">{fila2}</div>
<div style="position:absolute;animation:flash .1s linear {t}s both"></div>
<div style="position:absolute;left:0;right:0;top:330px;text-align:center"><div class="lab" style="color:#d8d3cc">Días a 5 g al día</div>
 <div class="h" style="font-size:190px;margin-top:22px;animation:up .45s ease-out {t + .2}s both">Elige cuánto</div>
 <div class="h o" style="font-size:190px;animation:up .45s ease-out {t + .35}s both">te dura.</div></div>
<div style="position:absolute;left:0;right:0;top:1580px;text-align:center;font-weight:600;font-size:28px;letter-spacing:6px;text-transform:uppercase">
 Pídelo por DM <span class="o">·</span> Delivery en Caldera $1.500</div>
<div style="position:absolute;left:0;right:0;top:1630px;text-align:center;font-weight:500;font-size:25px;letter-spacing:3px;text-transform:uppercase;color:#a9a39b">
 Mándaselo a quien entrena contigo <span class="o">·</span> Guárdalo</div></div>'''
    b += P.marca(70, 175) + '<div class="foot" style="right:70px;top:186px">Creatina</div>'
    return b + '<div class="grain"></div>'


R.scene_css = scene_css
R.body = body
if __name__ == '__main__':
    R.main()
