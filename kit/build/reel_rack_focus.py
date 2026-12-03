"""Reel 9:16 (15 s, estilo SOBRIO) · jueves 3 dic 2026, semana de la base y constancia: "¿Qué tomas todos los días?"
Tipo nuevo: CAMBIO DE FOCO / RACK FOCUS (b-roll cinematográfico de producto 2026: un solo set con los 4 envases a
distinta profundidad; la cámara no corta, solo mueve el foco de adelante hacia atrás, un envase cada 2,5 s).
Gancho completo desde el cuadro 0 (todo desenfocado detrás del titular). Un solo dato del envase por escena.
Cierre: todo en foco + DM + "Mándaselo a quien entrena contigo · Guárdalo". Sin precios, sin numeración, sin chistes.
Sonido original: solo efectos (sonido.py), la música la pone el dueño.
Uso (desde kit/build): python3 reel_rack_focus.py <salida.mp4>
"""
import sys
sys.argv = [sys.argv[0], sys.argv[1] if len(sys.argv) > 1 else 'out.mp4']
import reel as R
import premium as P

STEP = 2.5
R.DUR = STEP * 6  # 15 s

# Set fijo en profundidad (de atrás hacia adelante para el orden de dibujo): img, cx, base_y, alto, profundidad
SET = [
    ('p_iso100.png', 770, 1070, 280, 3),
    ('p_usn_crea.png', 310, 1090, 290, 2),
    ('p_omega.png', 790, 1540, 450, 1),
    ('p_multi.png', 300, 1580, 540, 0),
]
# Escenas de foco (profundidad en foco, titular, etiqueta, dato)
FOCO = [
    (0, ('Dos', 'tabletas.'), 'Cada día', 'Multivitamínico USN · 30 porciones'),
    (1, ('1000', 'mg.'), 'Cada día', 'Omega 3 USN · 90 cápsulas blandas'),
    (2, ('5', 'g.'), 'Cada día', 'Creatina USN 300 g · 60 porciones'),
    (3, ('25', 'g.'), 'Cada día', 'Dymatize ISO 100 · 25 g por scoop · 71 porciones'),
]


def scene_css():
    return P.CSS + f"""
body{{width:{R.W}px;height:{R.H}px;overflow:hidden}}
.sc{{position:absolute;inset:0;opacity:0}}
@keyframes rk{{0%{{opacity:0}}18%,100%{{opacity:1}}}}
@keyframes win{{0%,100%{{opacity:1}}}}
@keyframes dolly{{0%{{transform:scale(1)}}100%{{transform:scale(1.07)}}}}
@keyframes up{{0%{{transform:translateY(26px);opacity:0}}100%{{transform:translateY(0);opacity:1}}}}
.set{{position:absolute;inset:0;transform-origin:540px 1250px;animation:dolly {R.DUR}s linear 0s both}}
.tit{{position:absolute;left:0;right:0;top:300px;text-align:center}}
.pie{{position:absolute;top:1610px;left:0;right:0;text-align:center;font-weight:600;font-size:26px;letter-spacing:4px;text-transform:uppercase;color:#d8d3cc}}
.ret{{position:absolute;width:46px;height:46px;border:2px solid {P.OR};opacity:.0}}
"""


def fondo(glow):
    return P.page(R.W, R.H, '', glow).split('<body>')[1].split('<div class="grain">')[0]


def set_html(foco):
    """Todo el set; foco = profundidad nítida (None = todo desenfocado, 'all' = todo nítido)."""
    out = ''
    for img, cx, by, alto, d in SET:
        if foco == 'all':
            blur, br = 0, 1
        elif foco is None:
            blur, br = 9 + d * 2, .55
        else:
            dist = abs(d - foco)
            blur, br = (0, 1) if dist == 0 else (6 + dist * 5, .5 - dist * .05)
        out += (f'<div style="position:absolute;inset:0;filter:blur({blur}px) brightness({br})">'
                f'{P.heroe(img, cx, by, alto)}</div>')
    return f'<div class="set">{out}</div>'


def escena(t0, contenido, primera=False):
    anim = f'win {STEP}s linear 0s forwards' if primera else f'rk {STEP}s linear {t0}s forwards'
    return f'<div class="sc" style="animation:{anim}">{contenido}</div>'


def body():
    b = ''
    # Gancho legible desde el cuadro 0: todo desenfocado, titular quieto
    b += escena(0, fondo('rgba(242,106,27,.08)') + set_html(None)
                + '''<div class="tit"><div class="lab" style="color:#d8d3cc">Lo básico</div>
 <div class="h" style="font-size:190px;margin-top:22px">¿Qué tomas</div>
 <div class="h o" style="font-size:190px">todos los días?</div></div>''', primera=True)
    for i, (foco, (s1, s2), lab, dato) in enumerate(FOCO):
        t = STEP * (i + 1)
        b += escena(t, fondo('rgba(242,106,27,.07)') + set_html(foco)
                    + f'''<div class="tit"><div class="lab">{lab}</div>
 <div class="h" style="font-size:190px;margin-top:22px;animation:up .45s ease-out {t + .3}s both">{s1}</div>
 <div class="h o" style="font-size:190px;animation:up .45s ease-out {t + .42}s both">{s2}</div></div>
<div class="pie" style="animation:up .45s ease-out {t + .5}s both">{dato}</div>''')
    t = STEP * 5
    b += escena(t, fondo('rgba(242,106,27,.12)') + set_html('all')
                + f'''<div class="tit"><div class="lab" style="color:#d8d3cc">Todo en foco</div>
 <div class="h" style="font-size:200px;margin-top:22px;animation:up .45s ease-out {t + .3}s both">Lo básico.</div>
 <div class="h o" style="font-size:200px;animation:up .45s ease-out {t + .45}s both">Todos los días.</div></div>
<div style="position:absolute;left:0;right:0;top:1610px;text-align:center;font-weight:600;font-size:28px;letter-spacing:6px;text-transform:uppercase">
 Pídelo por DM <span class="o">·</span> Delivery en Caldera $1.500</div>
<div style="position:absolute;left:0;right:0;top:1660px;text-align:center;font-weight:500;font-size:25px;letter-spacing:3px;text-transform:uppercase;color:#a9a39b">
 Mándaselo a quien entrena contigo <span class="o">·</span> Guárdalo</div>''')
    b += P.marca(70, 175) + '<div class="foot" style="right:70px;top:186px">Lo básico</div>'
    return b + '<div class="grain"></div>'


R.scene_css = scene_css
R.body = body
if __name__ == '__main__':
    R.main()
