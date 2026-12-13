# Hiroo Onoda : detailed flat 2D characters. Origin = feet centre, height ~585 units.
import math, sys
sys.path.insert(0, '/tmp/on/lib')
from draw import INK, RED, WHITE, GOLD, text, _shade
import chars_base as CB
from chars_base import L, hand, face

KHAKI = '#8c7d4e'; KHAKI_W = '#7c7250'; OLIVE = '#5a5a36'
def puttee_leg(x0, y0, x1, y1, col='#7a6e46'):
    o = L(f'M{x0},{y0} L{x1},{y1}', col, 40)
    n = 7
    for i in range(1, n):
        t = 0.45 + 0.55 * i / n; x = x0 + (x1 - x0) * t; y = y0 + (y1 - y0) * t
        o += f'<path d="M{x-20},{y-6} L{x+20},{y+6}" stroke="{_shade(col,.7)}" stroke-width="4"/>'
    return o
def tabi(sx, x=0, y=0, col='#2a2420'):
    return (f'<path d="M{x-sx*14},{y-28} L{x+sx*34},{y-28} Q{x+sx*52},{y-8} {x+sx*36},{y+2} L{x-sx*14},{y+2} Z" fill="{col}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{x+sx*20},{y-26} v26" stroke="{_shade(col,1.6)}" stroke-width="3"/>')
def sneaker(sx, x=0, y=0):
    return (f'<path d="M{x-sx*14},{y-26} L{x+sx*30},{y-26} Q{x+sx*54},{y-10} {x+sx*42},{y+2} L{x-sx*14},{y+2} Z" fill="#e8e4da" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{x-sx*14},{y-4} H{x+sx*48}" stroke="#2a4c7a" stroke-width="6"/>')
def shoe(sx, x=0, y=0): return CB.boot(sx, x, y)

# ------------------------------------------------ hats
def _ijacap(hy, col=KHAKI, flaps=True, worn=False):
    o = ''
    if flaps:   # neck cloth flaps (sun curtain)
        o += f'<path d="M-76,{hy-40} L-86,{hy+40} L-50,{hy+30} L-60,{hy-20} Z M76,{hy-40} L86,{hy+40} L50,{hy+30} L60,{hy-20} Z" fill="{_shade(col,.92)}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    o += (f'<path d="M-72,{hy-40} Q-76,{hy-108} 0,{hy-112} Q76,{hy-108} 72,{hy-40} Z" fill="{col}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
          f'<path d="M-72,{hy-50} Q0,{hy-64} 72,{hy-50} L72,{hy-38} Q0,{hy-52} -72,{hy-38} Z" fill="{_shade(col,.8)}" stroke="{INK}" stroke-width="4"/>'
          f'<path d="M-62,{hy-40} Q0,{hy-52} 62,{hy-40} Q44,{hy-20} 0,{hy-22} Q-44,{hy-20} -62,{hy-40} Z" fill="{_shade(col,.55)}" stroke="{INK}" stroke-width="5"/>'
          f'<path d="M0,{hy-92} l6,14 h15 l-12,9 5,15 -14,-9 -14,9 5,-15 -12,-9 h15 Z" fill="#e2b23a" stroke="{INK}" stroke-width="3"/>'
          f'<path d="M-30,{hy-104} Q-20,{hy-80} -24,{hy-56}" stroke="{_shade(col,.75)}" stroke-width="4" fill="none"/>')
    if worn:
        o += f'<path d="M30,{hy-100} l14,10 -8,8 Z" fill="{_shade(col,.6)}"/><path d="M-50,{hy-84} h20 M-46,{hy-78} h12" stroke="{_shade(col,.6)}" stroke-width="3"/>'
    return o
def _officer(hy):
    return (f'<path d="M-82,{hy-44} Q0,{hy-64} 82,{hy-44} L84,{hy-32} Q0,{hy-52} -84,{hy-32} Z" fill="#2a2418" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-74,{hy-48} L-86,{hy-96} Q0,{hy-124} 86,{hy-96} L74,{hy-48} Q0,{hy-66} -74,{hy-48} Z" fill="{KHAKI}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-76,{hy-56} Q0,{hy-76} 76,{hy-56} L76,{hy-44} Q0,{hy-64} -76,{hy-44} Z" fill="#9a2a22"/>'
            f'<path d="M0,{hy-96} l6,12 h13 l-10,8 4,13 -13,-8 -13,8 4,-13 -10,-8 h13 Z" fill="#e2b23a" stroke="{INK}" stroke-width="3"/>')
def _fedora(hy, col='#4a4a46'):
    return (f'<path d="M-104,{hy-38} Q0,{hy-66} 104,{hy-38} Q96,{hy-24} 0,{hy-40} Q-96,{hy-24} -104,{hy-38} Z" fill="{_shade(col,.85)}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-66,{hy-44} Q-70,{hy-112} -20,{hy-108} Q0,{hy-96} 20,{hy-108} Q70,{hy-112} 66,{hy-44} Q0,{hy-58} -66,{hy-44} Z" fill="{col}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-66,{hy-58} Q0,{hy-72} 66,{hy-58} L66,{hy-46} Q0,{hy-60} -66,{hy-46} Z" fill="#1e1e1c"/>')
def _headband(hy):
    return f'<path d="M-74,{hy-54} Q0,{hy-74} 74,{hy-54} L74,{hy-40} Q0,{hy-60} -74,{hy-40} Z" fill="#c8321e" stroke="{INK}" stroke-width="4"/>'
CB.HATS.update({'ijacap': _ijacap, 'ijacap_w': lambda hy: _ijacap(hy, KHAKI_W, True, True), 'officer': _officer, 'fedora': _fedora})

def long_hair(hy, col):   # Suzuki : 70s long hair, drawn behind + fringe
    back = f'<path d="M-80,{hy-30} Q-96,{hy+70} -70,{hy+96} L-40,{hy+60} L40,{hy+60} L70,{hy+96} Q96,{hy+70} 80,{hy-30} Z" fill="{col}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    front = (f'<path d="M-74,{hy-6} Q-84,{hy-100} 0,{hy-104} Q84,{hy-100} 74,{hy-6} Q66,{hy-50} 30,{hy-56} Q10,{hy-40} -10,{hy-60} Q-40,{hy-44} -60,{hy-56} Q-70,{hy-40} -74,{hy-6} Z" '
             f'fill="{col}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M-20,{hy-96} Q-30,{hy-70} -44,{hy-56} M20,{hy-96} Q24,{hy-72} 34,{hy-58}" stroke="{_shade(col,1.5)}" stroke-width="4" fill="none"/>')
    return back, front

# ------------------------------------------------ props
def rifle_svg(x0, y0, x1, y1, bayonet=False):
    """Arisaka rifle from butt (x0,y0) to muzzle (x1,y1)"""
    dx, dy = x1 - x0, y1 - y0; Lg = math.hypot(dx, dy); a = math.degrees(math.atan2(dy, dx))
    body = (f'<path d="M0,-14 L{Lg*0.30},-10 L{Lg*0.72},-7 L{Lg*0.72},5 L{Lg*0.30},9 L{Lg*0.18},12 Q{Lg*0.08},26 0,24 Z" fill="#7a4a26" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="{Lg*0.26}" y="-17" width="{Lg*0.2}" height="9" fill="#3a3a3c" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M{Lg*0.36},-14 l10,-14 h8" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
            f'<rect x="{Lg*0.70}" y="-8" width="{Lg*0.30}" height="9" rx="3" fill="#3a3a3c" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M{Lg*0.28},9 q10,14 22,2" stroke="{INK}" stroke-width="5" fill="none"/>'
            f'<path d="M{Lg*0.12},-10 L{Lg*0.62},-4" stroke="#9a6a3a" stroke-width="3"/>')
    if bayonet: body += f'<path d="M{Lg},-8 l70,4 -70,6 Z" fill="#c8ccd0" stroke="{INK}" stroke-width="4"/>'
    return f'<g transform="translate({x0},{y0}) rotate({a:.1f})">{body}</g>'
def paper_svg(x, y, w=150, h=190, rot=0, txt=None, col='#f4efdc'):
    o = f'<g transform="translate({x},{y}) rotate({rot})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="6" fill="{col}" stroke="{INK}" stroke-width="6"/>'
    for k in range(5): o += f'<path d="M{-w/2+18},{-h/2+40+k*26} h{w-36}" stroke="#7a7262" stroke-width="6"/>'
    o += f'<rect x="{-w/2+12}" y="{-h/2+10}" width="{w-24}" height="14" fill="#9a2a22"/>'
    return o + '</g>'
def binoc_svg(x, y):
    o = f'<g transform="translate({x},{y})">'
    o += f'<path d="M-52,30 Q-70,120 -40,190 M52,30 Q70,120 40,190" stroke="#3a2a1a" stroke-width="6" fill="none"/>'
    for sx in (-1, 1):
        cx = sx * 34
        o += f'<path d="M{cx-26},-34 L{cx+26},-34 L{cx+30},34 L{cx-30},34 Z" fill="#3c3a2a" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
        o += f'<rect x="{cx-30}" y="-6" width="60" height="16" fill="#2a281e"/>'
        o += f'<circle cx="{cx}" cy="2" r="22" fill="#1a1a1a" stroke="{INK}" stroke-width="5"/><circle cx="{cx}" cy="2" r="15" fill="#4f7fa8"/>'
        o += f'<circle cx="{cx-6}" cy="-4" r="5" fill="#e8f2ff"/>'
    o += f'<rect x="-10" y="-26" width="20" height="36" rx="5" fill="#2a281e" stroke="{INK}" stroke-width="4"/></g>'
    return o
def camera_svg(x, y):
    return (f'<g transform="translate({x},{y})"><rect x="-50" y="-30" width="100" height="62" rx="8" fill="#222" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="-50" y="-30" width="100" height="16" fill="#b8bcc0"/><circle cx="0" cy="6" r="22" fill="#444" stroke="{INK}" stroke-width="5"/><circle cx="0" cy="6" r="10" fill="#6a8ab0"/>'
            f'<rect x="22" y="-40" width="20" height="10" fill="#b8bcc0" stroke="{INK}" stroke-width="3"/></g>')
def backpack_svg():
    return (f'<rect x="-86" y="-400" width="172" height="200" rx="30" fill="#2a4c7a" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-96" y="-430" width="192" height="50" rx="20" fill="#7a2a2a" stroke="{INK}" stroke-width="5"/>')

# ------------------------------------------------ arm poses (shoulder-relative, +x towards screen-right for side=+1)
ARMS = dict(CB.ARMS)
ARMS.update({
    'salute': [(0, 0), (80, -30), (-14, -96)],
    'paper': [(0, 0), (30, 90), (-26, 70)],
    'binoc': [(0, 0), (40, 40), (-22, -92)],
    'port': [(0, 0), (30, 92), (-20, 110)],
    'portup': [(0, 0), (34, 60), (-30, 30)],
    'hold': [(0, 0), (26, 92), (30, 176)],
    'cleanl': [(0, 0), (20, 100), (60, 170)],
    'cleanl2': [(0, 0), (0, 100), (5, 178)],
    'shrug': [(0, 0), (70, 40), (110, -20)],
    'cook': [(0, 0), (50, 90), (110, 130)],
})
def arm(side, pose, col, skin, cuff=None, torn=False):
    pts = ARMS[pose]; sx0 = side * 60
    p = [(sx0 + side * x, -380 + y) for x, y in pts]
    d = f'M{p[0][0]},{p[0][1]} Q{p[1][0]},{p[1][1]} {p[2][0]},{p[2][1]}'
    o = L(d, col, 34)
    if torn:  # frayed sleeve end, bare forearm
        mx = (p[1][0] + p[2][0]) / 2; my = (p[1][1] + p[2][1]) / 2
        o += L(f'M{mx},{my} L{p[2][0]},{p[2][1]}', skin, 26)
        o += f'<path d="M{mx-18},{my-8} l8,12 6,-10 6,12 6,-10" stroke="{_shade(col,.6)}" stroke-width="4" fill="none"/>'
    if cuff: o += f'<circle cx="{p[2][0]}" cy="{p[2][1]}" r="16" fill="{cuff}" stroke="{INK}" stroke-width="4"/>'
    return o + hand(p[2][0], p[2][1] + 4, skin), p[2]

# ------------------------------------------------ people
PEOPLE = {
    'onoda':   dict(skin='#e8c49a', hair='#1c1612', style='side', outfit='ija', hat='ijacap', age=0, iris='#3a2818', almond=True, pants=KHAKI),
    'onoda74': dict(skin='#c99a6a', hair='#2a2420', style='side', outfit='ija_worn', hat='ijacap_w', age=1, iris='#3a2818', almond=True, pants=KHAKI_W, stubble=True, scar=True),
    'major':   dict(skin='#e2b98e', hair='#2a2420', style='side', outfit='officer', hat='officer', age=1, iris='#3a2818', almond=True, pants=KHAKI, beard='walrus'),
    'tani74':  dict(skin='#e0b48c', hair='#c8c4bc', style='side', outfit='suit', hat='fedora', age=2, iris='#3a2818', almond=True, pants='#3a3c42', glasses=True),
    'suzuki':  dict(skin='#ecc39a', hair='#221a14', style='long', outfit='tshirt', hat=None, age=0, iris='#3a2818', almond=True, pants='#3a5a8a'),
    'akatsu':  dict(skin='#e4bd92', hair='#1c1612', style='side', outfit='ija', hat='ijacap', age=0, iris='#3a2818', almond=True, pants=KHAKI, stubble=True),
    'shimada': dict(skin='#d8aa80', hair='#1c1612', style='bald', outfit='ija', hat='ijacap', age=1, iris='#3a2818', almond=True, pants=KHAKI, beard='walrus'),
    'kozuka':  dict(skin='#e9c29a', hair='#1c1612', style='messy', outfit='ija', hat=None, age=0, iris='#3a2818', almond=True, pants=KHAKI, freckles=False),
    'soldier': dict(skin='#e0b58a', hair='#1c1612', style='side', outfit='ija', hat='ijacap', age=0, iris='#3a2818', almond=True, pants=KHAKI),
}
NAMES = {'onoda': 'HIROO ONODA (1944)', 'onoda74': 'HIROO ONODA (1974)', 'major': 'MAJOR TANIGUCHI (1944)', 'tani74': 'TANIGUCHI, LIBRAIRE (1974)',
         'suzuki': 'NORIO SUZUKI (1974)', 'akatsu': 'AKATSU', 'shimada': 'SHIMADA', 'kozuka': 'KOZUKA'}

def person(who='onoda', expr='neutral', arms=('down', 'down'), legs='stand', t=0.0, look=0, prop=None, sit=False, crouch=False, tear=False, rifle=None, var=None):
    P = dict(PEOPLE[who]); P.update(var or {}); skin = P['skin']; o = ''; outfit = P['outfit']
    top = {'ija': KHAKI, 'ija_worn': KHAKI_W, 'officer': '#857a50', 'suit': '#5a5c62', 'tshirt': '#e8e0c8'}[outfit]
    pants = P.get('pants', KHAKI)
    worn = outfit == 'ija_worn'
    o += '<ellipse cx="0" cy="2" rx="90" ry="14" fill="#000" opacity=".3"/>'
    if outfit == 'tshirt' and prop != 'nobackpack': o += backpack_svg()
    # legs
    soldier = outfit in ('ija', 'ija_worn', 'officer')
    foot = (lambda sx, x, y: tabi(sx, x, y)) if outfit in ('ija', 'ija_worn') else (sneaker if outfit == 'tshirt' else shoe)
    if sit:
        o += L('M-28,-190 Q-30,-150 -90,-150 L-90,-40', pants, 40) + L('M28,-190 Q30,-150 -30,-150 L-30,-40', pants, 40)
        o += foot(-1, -90, 0) + foot(-1, -30, 0)
    elif crouch:
        o += L('M-30,-170 Q-70,-120 -40,-30', pants, 42) + L('M30,-170 Q90,-110 50,-30', pants, 42) + foot(-1, -40, 0) + foot(1, 50, 0)
    else:
        if legs in ('walk', 'run'):
            amp = 26 if legs == 'walk' else 46; ph = math.sin(t * (7 if legs == 'walk' else 11))
            for sx, s in ((-1, ph), (1, -ph)):
                kx = sx * 26 + s * amp * 0.6; fx = sx * 24 + s * amp
                o += (puttee_leg(sx * 26, -200, fx, -28, pants) if soldier and outfit != 'officer' else L(f'M{sx*26},-200 Q{kx},-100 {fx},-28', pants, 40)) + foot(1 if fx >= 0 else -1, fx, 0)
        else:
            for sx in (-1, 1):
                o += (puttee_leg(sx * 28, -200, sx * 30, -30, pants) if soldier and outfit != 'officer' else L(f'M{sx*28},-200 L{sx*30},-30', pants, 40)) + foot(sx, sx * 30, 0)
            if outfit == 'officer':
                o += '<path d="M-30,-120 h60" stroke="#2a2418" stroke-width="0"/>'
    yo = 40 if crouch else 0
    body = ''
    # torso
    body += (f'<path d="M-64,-392 Q-76,-300 -62,-196 Q0,-184 62,-196 Q76,-300 64,-392 Q0,-410 -64,-392 Z" fill="{top}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
             f'<path d="M28,-392 Q52,-300 46,-196 L62,-196 Q76,-300 64,-392 Z" fill="{_shade(top,.78)}" opacity=".85"/>')
    if soldier:
        # stand collar with red tabs, 5 buttons, 4 pockets, belt with cartridge pouches
        body += f'<path d="M-36,-408 L-30,-382 L30,-382 L36,-408 Z" fill="{_shade(top,.9)}" stroke="{INK}" stroke-width="5"/>'
        tabc = '#b0281e' if not worn else '#7a3a2a'
        body += f'<rect x="-34" y="-404" width="18" height="16" fill="{tabc}" stroke="{INK}" stroke-width="3"/><rect x="16" y="-404" width="18" height="16" fill="{tabc}" stroke="{INK}" stroke-width="3"/>'
        if outfit == 'officer': body += f'<path d="M-30,-396 h10 M20,-396 h10" stroke="{GOLD}" stroke-width="4"/>'
        body += '<path d="M0,-384 L0,-200" stroke="#3a3420" stroke-width="4"/>'
        for yy in (-370, -335, -300, -265, -232): body += f'<circle cx="0" cy="{yy}" r="5.5" fill="#c9a24a" stroke="{INK}" stroke-width="2.5"/>'
        for sx in (-1, 1):
            body += f'<rect x="{sx*38-20}" y="-366" width="40" height="40" rx="4" fill="{_shade(top,.92)}" stroke="{INK}" stroke-width="3"/><path d="M{sx*38-22},-366 h44 v10 h-44 Z" fill="{_shade(top,.85)}" stroke="{INK}" stroke-width="3"/>'
        body += f'<rect x="-64" y="-218" width="128" height="22" fill="#3a2a1a" stroke="{INK}" stroke-width="4"/><rect x="-11" y="-222" width="22" height="30" rx="3" fill="#8a8a8a" stroke="{INK}" stroke-width="3"/>'
        if outfit != 'officer':
            for xx in (-48, 30): body += f'<rect x="{xx}" y="-230" width="30" height="34" rx="4" fill="#5a4020" stroke="{INK}" stroke-width="4"/>'
            body += f'<path d="M-60,-392 L52,-210" stroke="#5a4a2a" stroke-width="9"/><ellipse cx="54" cy="-212" rx="24" ry="30" fill="#4a5a3a" stroke="{INK}" stroke-width="4"/>'  # canteen strap
        else:
            body += f'<path d="M58,-206 L90,-40" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M58,-206 L90,-40" stroke="#2a2a2a" stroke-width="9" stroke-linecap="round"/><rect x="48" y="-214" width="24" height="14" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>'
        if worn:
            body += (f'<path d="M-50,-320 h30 v28 h-30 Z" fill="#6a6a48" stroke="{INK}" stroke-width="3" stroke-dasharray="6 4"/>'
                     f'<path d="M20,-280 h34 v26 h-34 Z" fill="#8a7a58" stroke="{INK}" stroke-width="3" stroke-dasharray="6 4"/>'
                     f'<path d="M-62,-206 l10,-14 8,12 8,-14 8,12" stroke="{INK}" stroke-width="3" fill="none"/>'
                     f'<path d="M-40,-250 q10,6 4,16 M30,-340 q-8,10 2,18" stroke="{_shade(top,.6)}" stroke-width="3" fill="none"/>')
    elif outfit == 'suit':
        body += (f'<path d="M-24,-404 L0,-330 L24,-404 Z" fill="#f2f0ea" stroke="{INK}" stroke-width="4"/><path d="M-7,-392 L7,-392 L4,-300 L0,-290 L-4,-300 Z" fill="#7a2a2a" stroke="{INK}" stroke-width="3"/>'
                 f'<path d="M-44,-402 L-6,-320 L-46,-300 L-60,-380 Z M44,-402 L6,-320 L46,-300 L60,-380 Z" fill="{_shade(top,.8)}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
                 f'<circle cx="0" cy="-260" r="6" fill="#222"/><circle cx="0" cy="-226" r="6" fill="#222"/><path d="M28,-330 h26" stroke="#f2f0ea" stroke-width="8"/>')
    elif outfit == 'tshirt':
        body += (f'<path d="M-30,-404 Q0,-384 30,-404" fill="none" stroke="{_shade(top,.7)}" stroke-width="10"/>'
                 f'<path d="M-50,-330 q50,-30 100,0 q-50,50 -100,0 Z" fill="#c8501f" opacity=".85"/>'
                 f'<path d="M-62,-206 h124" stroke="#2a3a5a" stroke-width="16"/><path d="M-70,-396 L-46,-300 M70,-396 L46,-300" stroke="#2a4c7a" stroke-width="14"/>')
    o += f'<g transform="translate(0,{yo})">' + body
    # arms
    hands = {}
    slv = top; torn = worn
    for side, pose in ((-1, arms[0]), (1, arms[1])):
        a, hp = arm(side, pose, slv, skin, cuff=('#f2f0ea' if outfit == 'suit' else None), torn=torn); o += a; hands[side] = hp
    o += f'<path d="M-18,-430 L-18,-396 L18,-396 L18,-430 Z" fill="{_shade(skin,.85)}" stroke="{INK}" stroke-width="5"/>'
    hat = P.get('hat'); style = P['style']; extra_back = extra_front = ''
    if style == 'long': extra_back, extra_front = long_hair(-500, P['hair']); style = 'bald'
    o += extra_back.replace('fill="#', 'fill="#', 1)
    fc = face(-500, skin, P['hair'], style if style != 'bald' or who == 'shimada' else 'bald', P.get('beard'), expr, look, P.get('age', 0), P.get('freckles', False),
              hat=hat, stubble=P.get('stubble', False), iris=P.get('iris', '#3a2818'), almond=P.get('almond', False), glasses=P.get('glasses', False), tear=tear, scar=P.get('scar', False))
    if who == 'suzuki': fc = fc  # hair drawn over
    o += fc + extra_front
    # props
    hl, hr = hands[-1], hands[1]
    if rifle == 'port':  o += rifle_svg(hr[0] + 30, hr[1] + 60, hl[0] - 70, hl[1] - 150)
    elif rifle == 'shoulder': o += rifle_svg(hr[0] - 6, hr[1] + 50, hr[0] + 40, hr[1] - 300, bayonet=False)
    elif rifle == 'down': o += rifle_svg(hr[0] - 10, hr[1] - 30, hr[0] + 30, hr[1] + 150 - 10)
    elif rifle == 'aim': o += rifle_svg(hl[0] - 30, hl[1] + 20, hl[0] + 330, hl[1] - 20, bayonet=True)
    elif rifle == 'lap': o += rifle_svg(-150, -170, 170, -200)
    elif rifle == 'ground': o += rifle_svg(hr[0] - 40, 0, hr[0] + 180, -16)
    if prop == 'paperR': o += paper_svg(hr[0] + 46, hr[1] - 10, 120, 150, 10)
    if prop == 'paper': o += paper_svg((hl[0] + hr[0]) / 2, (hl[1] + hr[1]) / 2 + 20, 140, 170, -4)
    if prop == 'leaflet': o += paper_svg(hr[0] + 10, hr[1] - 50, 110, 140, -8, col='#f2eee0')
    if prop == 'crumple':
        cx, cy = hr[0], hr[1] - 8
        pts = [(cx + r * math.cos(a), cy + r * math.sin(a)) for a, r in zip([k * 0.5236 for k in range(12)], [36, 28, 38, 30, 40, 26, 36, 31, 39, 27, 35, 30])]
        o += '<path d="M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in pts) + f' Z" fill="#efe8d4" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
        o += f'<path d="M{cx-22},{cy-8} L{cx-4},{cy+4} L{cx+8},{cy-16} M{cx-10},{cy+18} L{cx+6},{cy+6} L{cx+24},{cy+14} M{cx+2},{cy-26} L{cx-6},{cy-10}" stroke="#8a8270" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
        o += f'<path d="M{cx-18},{cy+2} h16" stroke="#7a2a22" stroke-width="5"/>'
    if prop == 'binoc': o += binoc_svg(0, -510)
    if prop == 'camera': o += camera_svg(hr[0] - 10, hr[1] - 30)
    if prop == 'crate': o += f'<rect x="-90" y="{hl[1]-120}" width="180" height="120" rx="6" fill="#8a6a42" stroke="{INK}" stroke-width="6"/><path d="M-90,{hl[1]-60} h180" stroke="#5a4228" stroke-width="5"/>'
    if prop == 'cloth': o += f'<path d="M{hl[0]-30},{hl[1]-6} q30,26 62,0 q-8,34 -46,30 Z" fill="#e2dac2" stroke="{INK}" stroke-width="5"/>'
    if prop == 'kettle': o += f'<path d="M{hr[0]-30},{hr[1]+10} h60 l-8,60 h-44 Z" fill="#9aa0a6" stroke="{INK}" stroke-width="5"/>'
    o += '</g>'
    return o
