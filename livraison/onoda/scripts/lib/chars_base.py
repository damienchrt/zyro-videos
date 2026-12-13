# Flannan Isles : detailed flat 2D characters (SVG strings). Origin = feet centre, height ~560 units.
import math, sys
sys.path.insert(0, '/tmp/on/lib')
from draw import INK, RED, WHITE, GOLD, text, _shade

SW = 7
def L(path, col, w=26, ink=True):
    o = f'<path d="{path}" stroke="{INK}" stroke-width="{w+11}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' if ink else ''
    return o + f'<path d="{path}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'

def hand(x, y, skin, r=15):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*1.1}" fill="{skin}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M{x-r*0.5},{y-r*0.2} q{r*0.4},{r*0.5} {r*0.9},{r*0.3}" stroke="{_shade(skin,.75)}" stroke-width="3" fill="none"/>')

def boot(sx, x=0, y=0):
    return (f'<path d="M{x+sx*4},{y-30} L{x+sx*40},{y-30} Q{x+sx*58},{y-6} {x+sx*40},{y+2} L{x-sx*12},{y+2} L{x-sx*12},{y-30} Z" '
            f'fill="#231a14" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{x-sx*12},{y-4} H{x+sx*44}" stroke="#4a3a2c" stroke-width="4"/>')

# ---------------------------------------------------------------- face
def face(hy, skin, hair, style, beard, expr, look=0, age=0, freckles=False, brow_col=None, hat=None, stubble=False, iris='#4a6a8a', almond=False, glasses=False, tear=False, scar=False):
    o = ''; bc = brow_col or _shade(hair, .8); ex = look * 9; shade = _shade(skin, .82)
    # back hair (long/curly volume)
    if style == 'curly' and hat is None:
        for i in range(9):
            a = math.pi * (0.95 + i * 0.14); o += f'<circle cx="{82*math.cos(a)}" cy="{hy+70*math.sin(a)-6}" r="28" fill="{hair}" stroke="{INK}" stroke-width="5"/>'
    # ears
    for sx in (-1, 1):
        o += (f'<ellipse cx="{sx*70}" cy="{hy+6}" rx="14" ry="20" fill="{skin}" stroke="{INK}" stroke-width="5"/>'
              f'<path d="M{sx*70},{hy-4} q{sx*6},8 0,16" stroke="{_shade(skin,.7)}" stroke-width="4" fill="none"/>')
    # head : slightly long oval with jaw
    jaw = 76 if age < 2 else 80
    o += (f'<path d="M-68,{hy-20} Q-72,{hy-84} 0,{hy-86} Q72,{hy-84} 68,{hy-20} Q70,{hy+42} 40,{hy+jaw-6} Q0,{hy+jaw+8} -40,{hy+jaw-6} Q-70,{hy+42} -68,{hy-20} Z" '
          f'fill="{skin}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>')
    o += f'<path d="M30,{hy-80} Q72,{hy-60} 66,{hy} Q66,{hy+44} 36,{hy+jaw-8} Q60,{hy+20} 48,{hy-30} Q44,{hy-62} 30,{hy-80} Z" fill="{shade}" opacity=".7"/>'
    if stubble:
        o += f'<path d="M-62,{hy+20} Q-60,{hy+60} -36,{hy+jaw-8} Q0,{hy+jaw+6} 36,{hy+jaw-8} Q60,{hy+60} 62,{hy+20} Q30,{hy+40} 0,{hy+38} Q-30,{hy+40} -62,{hy+20} Z" fill="#3a3530" opacity=".22"/>'
    # eyes
    ey = hy - 8
    big = expr in ('scared', 'shock')
    for sx in (-1, 1):
        cx = sx * 28 + ex
        rx, ry = (17, 19) if big else ((16, 10) if almond else (15, 12))
        if expr == 'closed':
            o += f'<path d="M{cx-14},{ey} q14,10 28,0" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
            continue
        o += f'<ellipse cx="{cx}" cy="{ey}" rx="{rx}" ry="{ry}" fill="#fbfaf6" stroke="{INK}" stroke-width="4"/>'
        ir = 8 if big else 9
        o += f'<circle cx="{cx+ex*0.5}" cy="{ey+1}" r="{ir}" fill="{iris}"/><circle cx="{cx+ex*0.5}" cy="{ey+1}" r="{ir*0.55}" fill="{INK}"/>'
        o += f'<circle cx="{cx+ex*0.5+3}" cy="{ey-3}" r="2.6" fill="white"/>'
        if not big:  # upper lid
            lid = 'M{0},{1} Q{2},{3} {4},{1}'.format(cx - rx - 2, ey - 2, cx, ey - ry - 6, cx + rx + 2)
            o += f'<path d="{lid}" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
            if expr in ('tired', 'sad', 'worried'):
                o += f'<path d="M{cx-rx},{ey-4} Q{cx},{ey-14} {cx+rx},{ey-4} L{cx+rx},{ey-12} Q{cx},{ey-20} {cx-rx},{ey-12} Z" fill="{skin}"/>'
        if age >= 1:  # crow's feet + bags
            o += f'<path d="M{sx*50},{ey-4} l{sx*10},-4 M{sx*50},{ey+3} l{sx*11},2" stroke="{_shade(skin,.65)}" stroke-width="3" stroke-linecap="round"/>'
            o += f'<path d="M{cx-10},{ey+ry+4} q10,5 20,0" stroke="{_shade(skin,.7)}" stroke-width="3" fill="none"/>'
    # brows
    by = hy - 34; bw = 9 if age < 2 else 11
    br = {'neutral': (0, 0), 'happy': (-3, -3), 'worried': (6, -8), 'sad': (6, -8), 'scared': (8, -12), 'shock': (-10, -10),
          'angry': (-8, 8), 'suspicious': (-2, 6), 'tired': (2, -2), 'closed': (0, 0), 'determined': (-4, 6)}.get(expr, (0, 0))
    for sx in (-1, 1):
        inner, outer = (sx * 12 + ex, by + br[1] + br[0] * 0), (sx * 46 + ex, by + br[0] * 0 - br[1] * 0.2)
        iy = by - br[0] + (br[1] if expr in ('angry', 'determined', 'suspicious') and sx == -1 else 0)
        if expr in ('worried', 'sad', 'scared'): iy = by - br[0] - 6
        if expr in ('angry', 'determined'): iy = by + 6
        oy = by - 2 + (4 if expr in ('worried', 'sad', 'scared') else 0) + (-6 if expr == 'shock' else 0)
        if expr == 'suspicious' and sx == 1: iy, oy = by - 6, by - 10
        o += f'<path d="M{sx*10+ex},{iy} Q{sx*28+ex},{min(iy,oy)-7} {sx*48+ex},{oy}" stroke="{bc}" stroke-width="{bw}" fill="none" stroke-linecap="round"/>'
    if age >= 1:
        o += f'<path d="M-26,{hy-56} q26,-6 52,0 M-20,{hy-48} q20,-4 40,0" stroke="{_shade(skin,.7)}" stroke-width="3" fill="none"/>'
    if expr in ('worried', 'scared', 'angry', 'determined'):
        o += f'<path d="M-4,{hy-40} v10 M4,{hy-40} v10" stroke="{_shade(skin,.7)}" stroke-width="3"/>'
    # nose
    nx = ex * 0.8
    o += (f'<path d="M{nx-14},{hy+24} Q{nx-16},{hy+34} {nx-4},{hy+32} Q{nx+4},{hy+38} {nx+12},{hy+32} Q{nx+20},{hy+30} {nx+14},{hy+20} L{nx+4},{hy-6}" '
          f'stroke="{_shade(skin,.6)}" stroke-width="4.5" fill="{_shade(skin,.92)}" stroke-linecap="round" stroke-linejoin="round"/>')
    if age >= 1:
        o += f'<path d="M-22,{hy+22} q-10,16 -6,30 M24,{hy+22} q10,16 6,30" stroke="{_shade(skin,.7)}" stroke-width="3" fill="none"/>'
    # cheeks / freckles
    if freckles:
        for (fx, fy) in ((-40, 14), (-34, 22), (-48, 22), (-28, 14), (40, 14), (34, 22), (48, 22), (28, 14), (-4, 10), (6, 12)):
            o += f'<circle cx="{fx+ex*0.5}" cy="{hy+fy}" r="2.6" fill="#b8643a" opacity=".75"/>'
    if expr in ('happy', 'neutral', 'determined'):
        o += f'<ellipse cx="-42" cy="{hy+24}" rx="12" ry="6" fill="#e86a6a" opacity=".35"/><ellipse cx="42" cy="{hy+24}" rx="12" ry="6" fill="#e86a6a" opacity=".35"/>'
    # beard / moustache (under mouth)
    my = hy + 48 + ex * 0
    if beard == 'full':
        o += (f'<path d="M-66,{hy+4} Q-70,{hy+104} 0,{hy+122} Q70,{hy+104} 66,{hy+4} Q52,{hy+30} 34,{hy+34} Q0,{hy+30} -34,{hy+34} Q-52,{hy+30} -66,{hy+4} Z" '
              f'fill="{hair}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
        for k in range(5):
            xx = -40 + k * 20; o += f'<path d="M{xx},{hy+60} q4,20 0,40" stroke="{_shade(hair,.75)}" stroke-width="3" fill="none"/>'
    if beard == 'chops':
        for sx in (-1, 1):
            o += f'<path d="M{sx*67},{hy-10} Q{sx*70},{hy+44} {sx*46},{hy+62} Q{sx*48},{hy+30} {sx*56},{hy-10} Z" fill="{hair}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    # mouth
    mx = ex * 0.6
    if expr in ('scared', 'shock'):
        o += (f'<path d="M{mx-16},{my} Q{mx},{my-8} {mx+16},{my} Q{mx+20},{my+28} {mx},{my+30} Q{mx-20},{my+28} {mx-16},{my} Z" fill="#5a1a22" stroke="{INK}" stroke-width="5"/>'
              f'<path d="M{mx-12},{my+2} h24" stroke="white" stroke-width="4"/>')
    elif expr == 'happy':
        o += (f'<path d="M{mx-24},{my} Q{mx},{my+30} {mx+24},{my} Z" fill="#6a1f28" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
              f'<path d="M{mx-18},{my+2} h36 v5 h-36 Z" fill="white"/>')
    elif expr in ('worried', 'sad', 'tired'):
        o += f'<path d="M{mx-18},{my+10} Q{mx},{my} {mx+18},{my+10}" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    elif expr in ('angry', 'determined'):
        o += f'<path d="M{mx-18},{my+6} h36" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    elif expr == 'suspicious':
        o += f'<path d="M{mx-18},{my+8} q20,0 30,-6" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    else:
        o += f'<path d="M{mx-16},{my+4} Q{mx},{my+12} {mx+16},{my+4}" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    o += f'<path d="M{mx-6},{my+20} q6,3 12,0" stroke="{_shade(skin,.7)}" stroke-width="3" fill="none"/>' if beard != 'full' else ''
    if beard in ('walrus', 'full'):
        o += (f'<path d="M{mx-38},{my+2} Q{mx-30},{my-24} {mx},{my-16} Q{mx+30},{my-24} {mx+38},{my+2} Q{mx+18},{my-6} {mx},{my-4} Q{mx-18},{my-6} {mx-38},{my+2} Z" '
              f'fill="{_shade(hair,1.05)}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    if glasses:
        for sx in (-1, 1): o += f'<circle cx="{sx*28+ex}" cy="{ey}" r="24" fill="#dfefff" fill-opacity=".18" stroke="#2a2a2a" stroke-width="6"/>'
        o += f'<path d="M{-4+ex},{ey-2} q4,-6 8,0 M{-52+ex},{ey-6} L-70,{ey-10} M{52+ex},{ey-6} L70,{ey-10}" stroke="#2a2a2a" stroke-width="6" fill="none"/>'
    if tear:
        o += f'<path d="M{30+ex},{ey+14} q-8,16 0,26 q8,-10 0,-26 Z" fill="#8fd0ff" stroke="#2a5a8a" stroke-width="3"/>'
    if scar:
        o += f'<path d="M-44,{hy+2} l18,20 M-40,{hy+12} l8,-4" stroke="{_shade(skin,.6)}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    # hair on top
    if hat is None:
        if style == 'side':
            o += (f'<path d="M-70,{hy-14} Q-80,{hy-96} -6,{hy-100} Q76,{hy-102} 72,{hy-16} Q64,{hy-56} 40,{hy-62} Q4,{hy-50} -30,{hy-70} Q-52,{hy-46} -70,{hy-14} Z" '
                  f'fill="{hair}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
                  f'<path d="M-30,{hy-70} Q-10,{hy-92} 30,{hy-90}" stroke="{_shade(hair,1.4)}" stroke-width="4" fill="none"/>')
        elif style == 'curly':
            for i in range(8):
                a = math.pi * (1.05 + i * 0.13); o += f'<circle cx="{60*math.cos(a)}" cy="{hy-30+50*math.sin(a)}" r="22" fill="{hair}" stroke="{INK}" stroke-width="5"/>'
        elif style == 'bald':
            for sx in (-1, 1):
                o += f'<path d="M{sx*70},{hy-4} Q{sx*76},{hy-50} {sx*50},{hy-62} Q{sx*58},{hy-30} {sx*60},{hy-4} Z" fill="{hair}" stroke="{INK}" stroke-width="4"/>'
            o += f'<path d="M-24,{hy-74} q14,-6 22,2" stroke="white" stroke-width="6" opacity=".5" fill="none" stroke-linecap="round"/>'
        elif style == 'messy':
            o += (f'<path d="M-72,{hy-10} L-80,{hy-60} L-58,{hy-54} L-60,{hy-98} L-30,{hy-80} L-14,{hy-112} L8,{hy-86} L34,{hy-110} L42,{hy-80} L72,{hy-90} L64,{hy-56} L80,{hy-44} L70,{hy-12} '
                  f'Q56,{hy-50} 20,{hy-58} Q-20,{hy-40} -50,{hy-58} Q-66,{hy-40} -72,{hy-10} Z" fill="{hair}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    else:
        # short hair visible under hat at temples
        for sx in (-1, 1):
            o += f'<path d="M{sx*70},{hy-6} Q{sx*74},{hy-40} {sx*58},{hy-52} L{sx*52},{hy-20} Z" fill="{hair}" stroke="{INK}" stroke-width="4"/>'
    o += HATS[hat](hy - (16 if hat in ('cap','beanie','captain') else 4)) if hat else ''
    return o

def _cap(hy, col='#1c2440', band='#0f1424', badge=True):
    o = (f'<path d="M-74,{hy-46} Q-78,{hy-104} 0,{hy-110} Q78,{hy-104} 74,{hy-46} Z" fill="{col}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
         f'<path d="M-76,{hy-46} Q0,{hy-62} 76,{hy-46} L74,{hy-32} Q0,{hy-48} -74,{hy-32} Z" fill="{band}" stroke="{INK}" stroke-width="5"/>'
         f'<path d="M-60,{hy-34} Q0,{hy-46} 60,{hy-34} Q40,{hy-14} 0,{hy-16} Q-40,{hy-14} -60,{hy-34} Z" fill="#090c16" stroke="{INK}" stroke-width="5"/>')
    if badge:
        o += f'<path d="M-12,{hy-74} h24 l-4,18 h-16 Z" fill="{GOLD}" stroke="{INK}" stroke-width="3"/><circle cx="0" cy="{hy-80}" r="6" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>'
    return o
def _beanie(hy, col='#7a2a2a'):
    o = f'<path d="M-72,{hy-38} Q-80,{hy-116} 0,{hy-120} Q80,{hy-116} 72,{hy-38} Z" fill="{col}" stroke="{INK}" stroke-width="6"/>'
    o += f'<rect x="-76" y="{hy-50}" width="152" height="26" rx="10" fill="{_shade(col,.8)}" stroke="{INK}" stroke-width="5"/>'
    for k in range(-60, 70, 16): o += f'<path d="M{k},{hy-48} v20" stroke="{_shade(col,.6)}" stroke-width="3"/>'
    return o
def _souwester(hy, col='#f2c230'):
    return (f'<path d="M-100,{hy-26} Q-60,{hy-52} 0,{hy-50} Q60,{hy-52} 100,{hy-26} Q110,{hy-10} 96,{hy-6} Q50,{hy-30} 0,{hy-30} Q-50,{hy-30} -96,{hy-6} Q-110,{hy-10} -100,{hy-26} Z" fill="{_shade(col,.85)}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-66,{hy-40} Q-70,{hy-110} 0,{hy-112} Q70,{hy-110} 66,{hy-40} Q0,{hy-56} -66,{hy-40} Z" fill="{col}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-20,{hy-104} Q-10,{hy-70} -14,{hy-44}" stroke="{_shade(col,.7)}" stroke-width="4" fill="none"/>')
def _captain(hy):
    return (f'<path d="M-80,{hy-44} Q0,{hy-66} 80,{hy-44} L84,{hy-30} Q0,{hy-52} -84,{hy-30} Z" fill="#0c0f1a" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-74,{hy-48} L-84,{hy-98} Q0,{hy-128} 84,{hy-98} L74,{hy-48} Q0,{hy-66} -74,{hy-48} Z" fill="#f4f1ea" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-76,{hy-56} Q0,{hy-76} 76,{hy-56} L76,{hy-46} Q0,{hy-66} -76,{hy-46} Z" fill="#1d2440"/>'
            f'<path d="M-12,{hy-84} L0,{hy-98} L12,{hy-84} L0,{hy-70} Z" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>')
HATS = {'cap': _cap, 'beanie': _beanie, 'souwester': _souwester, 'captain': _captain}

# ---------------------------------------------------------------- arms
ARMS = {  # side=+1 is screen right; points (shoulder, elbow, hand) relative to shoulder (±62, -380)
    'down': [(0, 0), (16, 90), (20, 180)],
    'hip': [(0, 0), (52, 70), (18, 150)],
    'reach': [(0, 0), (80, 40), (168, 26)],
    'reachup': [(0, 0), (70, -40), (130, -120)],
    'up': [(0, 0), (40, -90), (56, -190)],
    'face': [(0, 0), (40, 90), (-6, -40)],
    'point': [(0, 0), (90, -10), (190, -40)],
    'carry': [(0, 0), (20, 92), (40, 170)],
    'lantern': [(0, 0), (40, 80), (90, 120)],
    'swingf': [(0, 0), (40, 80), (90, 140)],
    'swingb': [(0, 0), (-20, 88), (-50, 170)],
    'wipe': [(0, 0), (30, 60), (-30, 10)],
}

def arm(side, pose, col, skin, cuff=None):
    pts = ARMS[pose]; sx0 = side * 60
    p = [(sx0 + side * x, -380 + y) for x, y in pts]
    d = f'M{p[0][0]},{p[0][1]} Q{p[1][0]},{p[1][1]} {p[2][0]},{p[2][1]}'
    o = L(d, col, 34)
    if cuff:
        o += f'<circle cx="{p[2][0]}" cy="{p[2][1]}" r="16" fill="{cuff}" stroke="{INK}" stroke-width="4"/>'
    return o + hand(p[2][0], p[2][1] + 4, skin), p[2]

# ---------------------------------------------------------------- props
def lantern(x, y, lit=True):
    o = (f'<path d="M{x},{y} v18" stroke="{INK}" stroke-width="5"/><path d="M{x-16},{y+20} Q{x},{y-4} {x+16},{y+20}" stroke="{INK}" stroke-width="5" fill="none"/>'
         f'<rect x="{x-20}" y="{y+20}" width="40" height="12" rx="3" fill="#3a3a3a" stroke="{INK}" stroke-width="4"/>'
         f'<rect x="{x-18}" y="{y+32}" width="36" height="48" rx="6" fill="{"#ffd86a" if lit else "#6c7a88"}" stroke="{INK}" stroke-width="5"/>'
         f'<rect x="{x-22}" y="{y+80}" width="44" height="12" rx="3" fill="#3a3a3a" stroke="{INK}" stroke-width="4"/>')
    if lit: o = f'<circle cx="{x}" cy="{y+56}" r="70" fill="#ffd86a" opacity=".22"/>' + o + f'<ellipse cx="{x}" cy="{y+58}" rx="6" ry="12" fill="#fff6c8"/>'
    return o
def kitbag(x, y):
    return (f'<path d="M{x-10},{y} Q{x+20},{y-26} {x+50},{y}" stroke="#5a4630" stroke-width="7" fill="none"/>'
            f'<rect x="{x-30}" y="{y}" width="110" height="80" rx="24" fill="#b8a27a" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M{x-24},{y+28} H{x+74}" stroke="#8a7450" stroke-width="5"/>')
def pipe(x, y):
    return f'<path d="M{x},{y} q26,4 34,-6" stroke="#4a2e1a" stroke-width="7" fill="none" stroke-linecap="round"/><rect x="{x+28}" y="{y-22}" width="16" height="20" rx="4" fill="#5a3820" stroke="{INK}" stroke-width="4"/>'

# ---------------------------------------------------------------- full body
def keeper(who='joseph', expr='neutral', arms=('down', 'down'), legs='stand', t=0.0, look=0, prop=None, coat=None, nohat=False, sit=False):
    P = PEOPLE[who]; skin = P['skin']; o = ''
    outfit = coat or P['outfit']
    top = {'uniform': '#1f2a4a', 'gansey': '#2c3e5c', 'oilskin': '#f2c230', 'shirt': '#e9e2cf', 'captain': '#1b2238', 'sweater': '#6a4a3a'}[outfit]
    sleeve = top
    pants = P.get('pants', '#2a2c34')
    o += '<ellipse cx="0" cy="2" rx="90" ry="14" fill="#000" opacity=".28"/>'
    # legs
    if sit:
        o += L('M-28,-190 Q-30,-150 -90,-150 L-90,-40', pants, 40) + L('M28,-190 Q30,-150 -30,-150 L-30,-40', pants, 40)
        o += boot(-1, -90, 0) + boot(-1, -30, 0)
    else:
        if legs == 'walk' or legs == 'run':
            amp = 26 if legs == 'walk' else 46; ph = math.sin(t * (7 if legs == 'walk' else 11))
            for sx, s in ((-1, ph), (1, -ph)):
                kx = sx * 26 + s * amp * 0.6; fx = sx * 24 + s * amp
                o += L(f'M{sx*26},-200 Q{kx},-100 {fx},-28', pants, 40) + boot(1 if fx >= 0 else -1, fx, -abs(s) * 8 * (legs == 'run'))
        else:
            for sx in (-1, 1):
                o += L(f'M{sx*28},-200 L{sx*30},-30', pants, 40) + boot(sx, sx * 30, 0)
    # back arm order: draw arms after torso except 'swingb'
    # torso
    if outfit == 'oilskin':
        o += (f'<path d="M-62,-392 Q-80,-250 -88,-110 Q0,-96 88,-110 Q80,-250 62,-392 Q0,-410 -62,-392 Z" fill="{top}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
              f'<path d="M30,-392 Q56,-250 60,-108 L88,-110 Q80,-250 62,-392 Z" fill="{_shade(top,.8)}"/>'
              f'<path d="M0,-386 L-4,-104" stroke="{_shade(top,.6)}" stroke-width="5"/>')
        for yy in (-340, -280, -220, -160): o += f'<circle cx="-14" cy="{yy}" r="6" fill="#3a3a3a"/>'
        o += f'<path d="M-50,-300 q8,40 0,80 M44,-260 q-6,30 0,60" stroke="{_shade(top,.7)}" stroke-width="4" fill="none"/>'
        o += f'<path d="M-38,-402 L0,-370 L38,-402 L30,-384 L0,-356 L-30,-384 Z" fill="{_shade(top,.85)}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    else:
        o += (f'<path d="M-64,-392 Q-74,-300 -60,-196 Q0,-184 60,-196 Q74,-300 64,-392 Q0,-410 -64,-392 Z" fill="{top}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
              f'<path d="M28,-392 Q52,-300 44,-196 L60,-196 Q74,-300 64,-392 Z" fill="{_shade(top,.75)}" opacity=".8"/>')
        o += f'<rect x="-62" y="-214" width="124" height="20" fill="#2a1f18" stroke="{INK}" stroke-width="4"/><rect x="-12" y="-218" width="24" height="28" rx="3" fill="#c9a24a" stroke="{INK}" stroke-width="4"/>'
        if outfit in ('uniform', 'captain'):
            o += f'<path d="M-40,-400 L0,-330 L40,-400" fill="#f4f1ea" stroke="{INK}" stroke-width="5"/><path d="M-8,-372 L8,-372 L0,-330 Z" fill="#111"/>'
            o += f'<path d="M-46,-402 L-6,-320 L-52,-336 Z M46,-402 L6,-320 L52,-336 Z" fill="{_shade(top,.7)}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            for yy in (-310, -270, -232):
                for xx in (-24, 24): o += f'<circle cx="{xx}" cy="{yy}" r="6" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>'
            if outfit == 'captain':
                o += f'<path d="M-64,-388 h22 M64,-388 h-22" stroke="{GOLD}" stroke-width="10"/>'
        elif outfit in ('gansey', 'sweater'):
            o += f'<path d="M-34,-404 Q0,-380 34,-404" fill="none" stroke="{_shade(top,.6)}" stroke-width="12"/>'
            for xx in (-30, 0, 30):
                o += f'<path d="M{xx},-370 q-8,14 0,28 q8,14 0,28 q-8,14 0,28 q8,14 0,28 q-8,14 0,28 q8,14 0,28" stroke="{_shade(top,1.35)}" stroke-width="4" fill="none"/>'
            o += f'<path d="M-60,-250 Q0,-240 60,-250" stroke="{_shade(top,.6)}" stroke-width="4" fill="none"/>'
        elif outfit == 'shirt':  # shirt + waistcoat, sleeves rolled
            o += (f'<path d="M-50,-396 L-58,-206 Q0,-196 58,-206 L50,-396 L18,-396 L0,-330 L-18,-396 Z" fill="#4a3a2c" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
                  f'<path d="M-18,-396 L0,-330 L18,-396" fill="{top}" stroke="{INK}" stroke-width="4"/>')
            for yy in (-310, -276, -242): o += f'<circle cx="0" cy="{yy}" r="5" fill="#c9a24a" stroke="{INK}" stroke-width="2"/>'
            o += f'<path d="M-34,-404 L0,-388 L34,-404" fill="none" stroke="{INK}" stroke-width="5"/>'
    # arms
    hands = {}
    for side, pose in ((-1, arms[0]), (1, arms[1])):
        cuff = skin if outfit == 'shirt' else None
        a, hp = arm(side, pose, sleeve, skin, cuff=cuff); o += a; hands[side] = hp
        if outfit == 'shirt':
            pts = ARMS[pose]; ex_ = side * 60 + side * pts[1][0]; ey_ = -380 + pts[1][1]
            pass
    # neck
    o += f'<path d="M-18,-430 L-18,-396 L18,-396 L18,-430 Z" fill="{_shade(skin,.85)}" stroke="{INK}" stroke-width="5"/>'
    if outfit in ('gansey', 'sweater', 'oilskin') or P.get('scarf'):
        o += f'<path d="M-40,-404 Q0,-386 40,-404 L36,-392 Q0,-376 -36,-392 Z" fill="{P.get("scarf", _shade(top,.8))}" stroke="{INK}" stroke-width="4"/>'
    hat = None if nohat else ('souwester' if outfit == 'oilskin' and P.get('hat') != 'captain' else P.get('hat'))
    o += face(-500, skin, P['hair'], P['style'], P.get('beard'), expr, look, P.get('age', 0), P.get('freckles', False), hat=hat, stubble=P.get('stubble', False))
    # props in hand
    if prop == 'lantern': o += lantern(hands[1][0], hands[1][1] + 6)
    if prop == 'bag': o += kitbag(hands[1][0] - 20, hands[1][1] + 10)
    if prop == 'pipe': o += pipe(14, -452)
    if prop == 'rope':
        hx, hy_ = hands[1]; o += f'<path d="M{hx},{hy_} q40,30 10,80 q-30,50 20,90" stroke="#c9a96a" stroke-width="10" fill="none"/><path d="M{hx},{hy_} q40,30 10,80 q-30,50 20,90" stroke="{INK}" stroke-width="2" stroke-dasharray="8 8" fill="none"/>'
    return o

PEOPLE = {
    'joseph': dict(skin='#f0c6a0', hair='#5a3a22', style='side', outfit='uniform', hat='cap', age=0, stubble=True, pants='#1a2038'),
    'ducat': dict(skin='#e9b993', hair='#8d8a86', style='bald', beard='full', outfit='uniform', hat='cap', age=2, pants='#1a2038'),
    'marshall': dict(skin='#f2c9a8', hair='#2a1d16', style='curly', beard='walrus', outfit='gansey', hat='beanie', age=0, pants='#2a2c34', scarf='#8a2f2f'),
    'macarthur': dict(skin='#f6cfb0', hair='#c25a24', style='messy', beard='chops', outfit='shirt', age=1, freckles=True, pants='#3a3226'),
    'captain': dict(skin='#dca882', hair='#e8e4dc', style='bald', beard='full', outfit='captain', hat='captain', age=2, pants='#1b2238'),
    'sailor': dict(skin='#c98f68', hair='#1e1a18', style='messy', outfit='sweater', hat='beanie', age=0, stubble=True, pants='#2f3a4a'),
}
NAMES = {'joseph': 'JOSEPH MOORE', 'ducat': 'JAMES DUCAT', 'marshall': 'THOMAS MARSHALL', 'macarthur': 'DONALD MACARTHUR',
         'captain': 'LE CAPITAINE', 'sailor': 'LE MATELOT'}
