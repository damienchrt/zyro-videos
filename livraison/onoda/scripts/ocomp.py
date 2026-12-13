import sys, json, math, os, io, random
sys.path.insert(0, '/tmp/on/lib')
from draw import svg, g, pop, text, INK, RED, WHITE, GOLD
from ochars import person, paper_svg
import cairosvg
from PIL import Image, ImageEnhance, ImageFilter
import numpy as np
MARGIN = 0.15
NOOCC = ('s7b',)
def zbuf(k):
    import OpenEXR
    for kk in (k, k + 1, k - 1, k + 2, k - 2):
        p = f'/tmp/on/depth/d{kk:04d}.exr'
        if os.path.exists(p):
            try:
                for part in OpenEXR.File(p).parts:
                    for c, v in part.channels.items():
                        if c.endswith('Depth.Z'): return np.array(v.pixels)
            except Exception: return None
    return None
from multiprocessing import Pool
A = json.load(open('/tmp/on/anchors.json')); M = json.load(open('/tmp/on/meta.json')); C = M['C']; N = M['N']
FPS = 30
T = lambda s: int(round(s * FPS)) + 1
H0 = 585.0
ORDER = sorted(C, key=lambda k: C[k])
def shot(f):
    cur = ORDER[0]
    for k in ORDER:
        if C[k] <= f: cur = k
    return cur
def since(f, s): return (f - T(s)) / FPS

def place(spr, ab, k=1.0, op=1.0, mirror=False, rot=0, dy=0):
    (ax, ay, _), (bx, by, _) = ab
    h = max(1.0, ay - by) * k; s = h / H0
    if mirror: spr = f'<g transform="scale(-1,1)">{spr}</g>'
    return g(spr, ax, ay + dy, s, rot, op)
def head(ab, k=1.0):
    (ax, ay, _), (bx, by, _) = ab; return ax, ay - (ay - by) * k * 1.0
def mk(sym, x, y, t, col=RED, s=1.0): return g(text(0, 50, sym, size=170, fill=col, sw=16), x, y, pop(t) * s)
def rain(f, n=120, op=0.35, slant=0.2):
    rnd = random.Random(f * 7919); o = ''
    for i in range(n):
        x = rnd.uniform(-100, 1180); y = rnd.uniform(-100, 1980); L = rnd.uniform(40, 120)
        o += f'<path d="M{x:.0f},{y:.0f} l{-L*slant:.0f},{L:.0f}" stroke="#d6e4ff" stroke-width="{rnd.uniform(2, 4):.1f}" opacity="{op * rnd.uniform(0.5, 1):.2f}" stroke-linecap="round"/>'
    return o
def tag(label, t, y=300, col=RED, rot=-3, size=84, w=660):
    if t <= 0: return ''
    o = (f'<rect x="{-w/2}" y="-80" width="{w}" height="160" rx="26" fill="{col}" stroke="{INK}" stroke-width="10"/>' + text(0, 30, label, size=size, fill=WHITE, stroke='none', sw=0))
    return g(o, 540, y, pop(t), rot)
def label(l1, l2, t, x, y):
    if t <= 0: return ''
    w = max(len(l1) * 30, len(l2) * 22) + 70
    o = (f'<rect x="{-w/2}" y="-62" width="{w}" height="124" rx="18" fill="{WHITE}" stroke="{INK}" stroke-width="8"/>'
         f'<rect x="{-w/2}" y="-62" width="18" height="124" rx="6" fill="{RED}"/>'
         + text(10, -6, l1, size=50, fill=INK, stroke='none', sw=0) + text(10, 42, l2, size=34, fill='#6a5a48', stroke='none', sw=0))
    x = min(1080 - w / 2 - 20, max(w / 2 + 20, x))
    return g(o, x, y, pop(t))
def pin(l1, l2, t, x=540, y=560):
    if t <= 0: return ''
    o = (f'<path d="M0,40 C-60,-20 -60,-110 0,-110 C60,-110 60,-20 0,40 Z" fill="{RED}" stroke="{INK}" stroke-width="9"/><circle cx="0" cy="-62" r="22" fill="{WHITE}" stroke="{INK}" stroke-width="6"/>'
         f'<rect x="-380" y="70" width="760" height="150" rx="20" fill="{WHITE}" stroke="{INK}" stroke-width="9"/>' + text(0, 140, l1, size=54, fill=INK, stroke='none', sw=0)
         + text(0, 194, l2, size=36, fill='#6a5a48', stroke='none', sw=0))
    return g(o, x, y, pop(t))
def bubble(txt, t, x, y, tail_x, tail_y, size=62):
    if t <= 0: return ''
    w = len(txt) * size * 0.62 + 80; h = size + 70
    o = (f'<path d="M{-w/2+30},{-h/2} H{w/2-30} Q{w/2},{-h/2} {w/2},{-h/2+30} V{h/2-30} Q{w/2},{h/2} {w/2-30},{h/2} H{tail_x-x+40 if False else 40} L{(tail_x-x)*0.6:.0f},{h/2+70} L-20,{h/2} H{-w/2+30} Q{-w/2},{h/2} {-w/2},{h/2-30} V{-h/2+30} Q{-w/2},{-h/2} {-w/2+30},{-h/2} Z" '
         f'fill="{WHITE}" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>' + text(0, size * 0.36, txt, size=size, fill=INK, stroke='none', sw=0))
    x = min(1080 - w / 2 - 20, max(w / 2 + 20, x))
    return g(o, x, y, pop(t))
def card(lines, t, y=560, rot=-4, col='#f4efdc', head_col=RED, w=720):
    if t <= 0: return ''
    h = 120 + 92 * len(lines)
    o = f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="12" fill="{col}" stroke="{INK}" stroke-width="10"/>'
    o += f'<rect x="{-w/2+20}" y="{-h/2+20}" width="{w-40}" height="26" fill="{head_col}"/>'
    for i, ln in enumerate(lines): o += text(0, -h / 2 + 140 + i * 92, ln, size=70, fill=INK, stroke='none', sw=0)
    return g(o, 540, y, pop(t), rot)
def bigtext(txt, t, y=380, col=GOLD, size=190):
    if t <= 0: return ''
    return g(text(0, size * 0.35, txt, size=size, fill=col, sw=22), 540, y, pop(t))
def counter(f):
    t0 = T(26.84); t = (f - t0) / FPS
    if t < 0: return ''
    keys = [(0.0, 1946), (1.24, 1955), (2.04, 1965), (2.86, 1965)]
    yr = keys[0][1]
    if t < 1.24: yr = 1946
    elif t < 2.04: yr = int(1946 + 9 * min(1, (t - 1.24) / 0.35))
    else: yr = int(1955 + 10 * min(1, (t - 2.04) / 0.35))
    o = (f'<rect x="-300" y="-120" width="600" height="240" rx="30" fill="#1b2232" stroke="{INK}" stroke-width="12"/>'
         + text(0, 66, str(yr), size=190, fill=GOLD, sw=0, stroke='none'))
    sub = {1946: 'UN AN', 1955: 'DIX ANS', 1965: 'VINGT ANS'}
    lab = 'UN AN' if t < 1.24 else ('DIX ANS' if t < 2.04 else 'VINGT ANS')
    o += g(f'<rect x="-200" y="-46" width="400" height="92" rx="20" fill="{RED}" stroke="{INK}" stroke-width="8"/>' + text(0, 26, lab, size=60, fill=WHITE, stroke='none', sw=0), 0, 170, 1)
    return g(o, 540, 420, pop(t))
def buttons(f):
    t = since(f, 50.78)
    if t < 0: return ''
    def btn(label, fill, tc, sz):
        return (f'<rect x="-400" y="-82" width="800" height="164" rx="82" fill="{fill}" stroke="{INK}" stroke-width="12"/>' + text(0, 26, label, size=sz, fill=tc, stroke='none', sw=0))
    return g(btn('LES TRACTS', RED, WHITE, 80), 540, 1480, pop(t)) + g(btn('MON ORDRE', WHITE, INK, 80), 540, 1680, pop(since(f, 51.7)))
def vignette(col='#000814', op=0.7):
    return (f'<defs><radialGradient id="vg" cx="50%" cy="50%" r="75%"><stop offset="55%" stop-color="{col}" stop-opacity="0"/>'
            f'<stop offset="100%" stop-color="{col}" stop-opacity="{op}"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#vg)"/>')
def flash(t, d=0.25):
    if t < 0 or t > d: return ''
    return f'<rect width="1080" height="1920" fill="white" opacity="{(1 - t / d) * 0.85:.2f}"/>'

LOGSEAT = ('<rect x="-150" y="-158" width="230" height="128" rx="40" fill="#6a4a2a" stroke="#14182b" stroke-width="8"/>'
           '<path d="M-110,-130 h150 M-120,-95 h170 M-100,-62 h130" stroke="#4a3018" stroke-width="6" stroke-linecap="round"/>'
           '<ellipse cx="62" cy="-94" rx="34" ry="62" fill="#c8a06a" stroke="#14182b" stroke-width="7"/><ellipse cx="62" cy="-94" rx="18" ry="34" fill="none" stroke="#8a6a3a" stroke-width="4"/>'
           '<ellipse cx="-30" cy="-26" rx="150" ry="14" fill="#000" opacity=".25"/>')
def actors(f, a):
    s = shot(f); t = (f - 1) / FPS; L = []   # (depth, svg)
    def add(n, spr, **kw):
        if n in a: L.append((a[n][0][2], place(spr, a[n], **kw)))
    br = 0.0
    if s == 's1':
        add('onoda74', person('onoda74', 'determined', ('port', 'port'), rifle='port', look=0.3 * math.sin(t * 1.3)))
    elif s == 's2':
        add('onoda', person('soldier', 'tired', ('carry', 'carry'), legs='walk', t=t + 0.4, prop='crate', var=dict(skin='#e2b48a')))
        add('sol1', person('soldier', 'tired', ('carry', 'carry'), legs='walk', t=t + 0.7, prop='crate', var=dict(stubble=True)))
        add('sol2', person('soldier', 'neutral', ('carry', 'carry'), legs='walk', t=t + 0.2, prop='crate', var=dict(skin='#d9a880', beard='walrus')))
        add('sol3', person('onoda', 'determined' if t > 6.5 else 'neutral', ('down', 'hold'), rifle='shoulder', look=-0.5 + 0.9 * min(1, max(0, (t - 5.6) / 0.8))))
    elif s == 's2b':
        add('onoda', person('onoda', 'determined' if t > 9.0 else 'neutral', ('down', 'hold'), rifle='shoulder', look=0.7 * math.sin((t - 8.1) * 1.8)))
        add('sol2', person('soldier', 'tired', ('carry', 'carry'), legs='walk', t=t, prop='crate', var=dict(skin='#d9a880', beard='walrus')))
    elif s == 's3':
        sal = t >= 12.25
        add('major', person('major', 'determined' if t > 12.2 else 'neutral', ('down', 'reach' if t > 11.15 else 'hip'), prop='paperR' if t > 11.15 else None, look=0.8))
        add('onoda', person('onoda', 'determined', ('down', 'salute' if sal else 'down'), look=-0.9), mirror=False)
    elif s == 's4':
        add('onoda', person('onoda', 'suspicious', ('binoc', 'binoc'), prop='binoc', rifle=None))
        add('kozuka', person('kozuka', 'worried', ('down', 'hold'), rifle='shoulder', look=1))
    elif s == 's4b':
        lk = math.sin(t * 2.0)
        for n, w, e in (('shimada', 'shimada', 'worried'), ('akatsu', 'akatsu', 'tired'), ('kozuka', 'kozuka', 'worried'), ('onoda', 'onoda', 'suspicious')):
            add(n, person(w, e, ('port', 'port'), crouch=True, rifle='port', look=lk if n == 'onoda' else -lk * 0.6))
    elif s == 's5':
        sh = t >= 20.0
        for n in ('onoda', 'akatsu', 'shimada', 'kozuka'):
            add(n, person(n, 'shock' if sh else 'neutral', ('down', 'point' if (n == 'kozuka' and sh) else 'hold'), rifle=None if n == 'kozuka' else 'shoulder', look=0))
    elif s == 's6':
        cr = t >= 23.56
        add('onoda', person('onoda', 'angry' if t >= 22.62 else 'suspicious', ('down', 'reach'), prop='crumple' if cr else 'leaflet', look=0.6), k=0.9)
        add('akatsu', person('akatsu', 'worried', ('down', 'hold'), rifle='shoulder', look=-0.8))
        add('shimada', person('shimada', 'determined' if cr else 'suspicious', ('hip', 'hold'), rifle='shoulder', look=-1))
    elif s == 's7':
        add('onoda', person('onoda', 'suspicious', ('port', 'port'), crouch=True, rifle='port', look=0.6 * math.sin(t * 3)), k=0.95)
    elif s == 's7b':
        add('onoda', person('onoda', 'determined', ('cleanl2' if int(t * 6) % 2 else 'cleanl', 'hold'), sit=True, rifle='lap', prop='cloth', look=0.4), k=0.82)
    elif s == 's8':
        old = t > 28.5
        add('onoda', LOGSEAT + person('onoda74' if old else 'onoda', 'tired', ('cleanl', 'down'), sit=True, rifle='lap'))
    elif s == 's9':
        fades = {'akatsu': 30.84, 'shimada': 31.92, 'kozuka': 32.22}
        for n in ('akatsu', 'shimada', 'kozuka'):
            op = max(0.0, min(1.0, 1 - (t - fades[n]) / 0.35))
            if op > 0: add(n, LOGSEAT + person(n, 'sad', ('down', 'down'), sit=True), op=op)
        add('onoda', LOGSEAT + person('onoda', 'sad', ('down', 'down'), sit=True, look=-0.5 if t < 31.5 else 0.5))
    elif s == 's10':
        add('onoda74', LOGSEAT + person('onoda74', 'sad', ('down', 'down'), sit=True, tear=True))
    elif s == 's11':
        add('suzuki', LOGSEAT + person('suzuki', 'happy', ('cook', 'down'), sit=True, prop='kettle', look=0.5))
    elif s == 's11b':
        add('onoda74', person('onoda74', 'suspicious', ('port', 'port'), legs='walk' if t < 38.3 else 'stand', t=t, rifle='aim'), k=1.15)
    elif s == 's12':
        up = t < 39.7
        add('suzuki', person('suzuki', 'shock' if up else 'worried', ('up', 'up') if up else ('down', 'carry'), prop=None if up else 'camera', look=0.8))
        shake = 0.9 * math.sin((t - 39.2) * 14) if 39.2 < t < 40.1 else 0.0
        add('onoda74', person('onoda74', 'angry' if t > 40.2 else 'suspicious', ('down', 'hold'), rifle='down', look=-0.7 + shake))
    elif s == 's13':
        add('tani74', person('tani74', 'sad', ('swingb', 'swingf'), legs='walk', t=t))
        add('suzuki', person('suzuki', 'neutral', ('swingf', 'carry'), legs='walk', t=t + 1, prop='camera'))
    elif s == 's14':
        low = t >= 45.26
        add('tani74', person('tani74', 'sad', ('paper', 'paper'), prop='paper', look=0.8))
        add('onoda74', person('onoda74', 'sad' if low else 'determined', ('down', 'down') if low else ('port', 'port'), rifle='down' if low else 'port', tear=t > 45.6, look=-0.8))
        add('suzuki', person('suzuki', 'neutral', ('down', 'carry'), prop='camera', look=0.8))
    elif s == 's15':
        add('tani74', person('tani74', 'sad', ('down', 'down'), look=0.6))
        add('onoda74', person('onoda74', 'determined', ('down', 'salute'), look=-0.4, tear=True))
    elif s == 's16':
        add('onoda74', person('onoda74', 'neutral', ('paper', 'paper'), prop='paper', look=0.0), k=0.92)
    L.sort(key=lambda x: -x[0])
    return L

def overlay(f):
    a = A.get(str(f), {}); s = shot(f); front = ''
    o = actors(f, a)
    if s == 's1': front += bigtext('29 ANS', since(f, 2.44), 360) + (f'<g opacity=".0"></g>')
    if s == 's2':
        front += tag('DÉCEMBRE 1944', since(f, 5.1))
        if 'sol3' in a and f >= T(6.94):
            x, y = head(a['sol3']); front += label('HIROO ONODA', 'LIEUTENANT, 22 ANS', since(f, 6.94), x, y - 130)
    if s == 's2b': front += pin('ÎLE DE LUBANG', 'PHILIPPINES', since(f, 9.68), 540, 430)
    if s == 's3': front += card(['TON ORDRE :', 'NE JAMAIS', 'TE RENDRE'], since(f, 12.22), 470)
    if s == 's4':
        front += tag('AOÛT 1945', since(f, 14.14))
        front += card(['LE JAPON', 'CAPITULE'], since(f, 15.62), 640, rot=3, col='#efe6cc', head_col='#1b1b1b', w=640)
    if s == 's4b':
        for n in ('onoda', 'kozuka'):
            if n in a and f >= T(17.96): x, y = head(a[n]); front += mk('?', x + 30, y - 120, since(f, 17.96) - (0.15 if n == 'kozuka' else 0), s=0.7)
    if s == 's5':
        if 'onoda' in a and f >= T(20.0): x, y = head(a['onoda']); front += mk('!', min(980, x + 60), min(1700, y) - 90, since(f, 20.0), s=0.8)
        front += card(['LA GUERRE', 'EST FINIE'], since(f, 21.26), 560, rot=-5, head_col='#7a2a22')
    if s == 's6' and 'onoda' in a:
        x, y = head(a['onoda'], 0.9); front += bubble('UN PIÈGE !', since(f, 23.56), x + 170, y - 190, x, y - 60, 70)
    if s == 's8': front += counter(f)
    if s == 's9':
        info = {'akatsu': ('AKATSU', 'SE REND EN 1950', 30.84), 'shimada': ('SHIMADA', 'TUÉ EN 1954', 31.92), 'kozuka': ('KOZUKA', 'TUÉ EN 1972', 32.22)}
        for i, (n, (l1, l2, ts)) in enumerate(info.items()):
            if n in a: x, y = head(a[n]); front += label(l1, l2, since(f, ts + 0.1), x, 330 + i * 150)
    if s == 's10': front += rain(f, 170, 0.45) + vignette()
    if s == 's9': front += vignette(op=0.55)
    if s == 's11':
        front += tag('1974', since(f, 34.7), col='#2a4c7a')
        if 'suzuki' in a: x, y = head(a['suzuki']); front += label('NORIO SUZUKI', '24 ANS, AVENTURIER', since(f, 35.86), x + 120, y - 140)
    if s == 's11b' and 'onoda74' in a and f >= T(38.24):
        x, y = head(a['onoda74'], 1.15); front += mk('!', x, y - 110, since(f, 38.24), s=0.8)
    if s == 's12':
        if 'onoda74' in a: x, y = head(a['onoda74']); front += bubble('SEULEMENT SUR ORDRE !', since(f, 40.26), 540, y - 210, x, y - 60, 52)
        front += flash(since(f, 41.1))
    if s == 's13' and 'tani74' in a:
        x, y = head(a['tani74']); front += label('YOSHIMI TANIGUCHI', 'SON ANCIEN COMMANDANT', since(f, 42.72), x, y - 140)
    if s == 's14': front += card(['ORDRE :', 'CESSEZ', 'LE COMBAT'], since(f, 44.32), 430, rot=3) if f < T(45.2) else ''
    if s == 's15': front += bigtext('29 ANS', since(f, 46.82), 380) + g(text(0, 0, 'POUR RIEN', size=110, fill=WHITE, sw=16), 540, 560, pop(since(f, 48.26)))
    if s == 's16': front += buttons(f)
    return o, front

def flatten(im, body):
    if not body: return im
    ov = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg(body).encode(), output_width=1080, output_height=1920))).convert('RGBA')
    im = im.convert('RGBA'); im.alpha_composite(ov); return im.convert('RGB')
def srcframe(f, d='/tmp/on/frames', pre='f'):
    for k in (f, f - 1, f + 1, f - 2):
        p = f'{d}/{pre}{k:04d}.png'
        if os.path.exists(p): return p, k
    return None, None
OUTRO = '/mnt/project-files/style-video/outils/3d/mincemeat/outro.png'
def do(f, dst_dir='/tmp/on/comp', src_dir='/tmp/on/frames', pre='f'):
    dst = f'{dst_dir}/c{f:04d}.png'
    if os.path.exists(dst): return
    if f >= C['out']:
        Image.open(OUTRO).convert('RGB').resize((1080, 1920)).save(dst); return
    p, k = srcframe(f, src_dir, pre)
    if p is None: return
    src = Image.open(p).convert('RGB').resize((1080, 1920), Image.LANCZOS)
    L, front = overlay(f)
    Z = None if shot(f) in NOOCC else zbuf(k)
    im = src
    for d, spr in L:
        im = flatten(im, spr)
        if Z is not None:
            m = Image.fromarray(((Z < d - MARGIN) * 255).astype('uint8')).resize((1080, 1920), Image.BILINEAR).filter(ImageFilter.GaussianBlur(1.5))
            im = Image.composite(src, im, m)
    im = flatten(im, front)
    im.save(dst)

if __name__ == '__main__':
    os.makedirs('/tmp/on/comp', exist_ok=True)
    a, b = int(sys.argv[1]), int(sys.argv[2]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    with Pool(n) as p: p.map(do, range(a, b + 1))
