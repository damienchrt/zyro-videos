# vegetation prototypes (exec'd after ohelp). Each returns a mesh.
M_BARK = mat('bark', '#4a3a2c', 0.9, bump=0.6, noisecol='#6a5a48', nscale=9, var=0.15)
M_LEAF = mat('leaf', '#2f5a24', 0.55, var=0.25, trans=0.3, noisecol='#3e6e2a', nscale=3)
M_LEAFD = mat('leafdark', '#1f4019', 0.6, var=0.2, trans=0.25, noisecol='#2c5420', nscale=2)
M_LEAFL = mat('leaflight', '#5c8c2e', 0.5, var=0.2, trans=0.35, noisecol='#7aa83a', nscale=3)
M_PALMT = mat('palmtrunk', '#7a6a55', 0.9, bump=0.5, noisecol='#5a4c3c', nscale=6, var=0.1)
M_FROND = mat('frond', '#4f7a2a', 0.55, var=0.18, trans=0.3, noisecol='#6a8f35', nscale=2)
M_DRYF = mat('dryfrond', '#8a7440', 0.8, var=0.15, trans=0.2)
M_COCO = mat('coconut', '#5a4a22', 0.6, var=0.2)
M_BAMB = mat('bamboo', '#6f8a35', 0.45, var=0.2, noisecol='#8a9a45', nscale=2)
M_NODE = mat('bamboonode', '#4f5a28', 0.6)
M_RED = mat('heliconia', '#c8321e', 0.45, var=0.1, noisecol='#e8b020', nscale=1.2)
M_ROCK = mat('rock', '#5e5a52', 0.85, bump=0.8, noisecol='#3e4a30', nscale=1.4, var=0.15)
M_MOSS = mat('moss', '#3c5a22', 0.95, bump=0.5, noisecol='#56742c', nscale=12)
M_LOG = mat('log', '#3e3024', 0.9, bump=0.7, noisecol='#55442f', nscale=7)
M_GRASS = mat('grass', '#5a7e30', 0.6, var=0.2, trans=0.25)
M_LITTER = mat('litter', '#7a5a32', 0.85, var=0.35, trans=0.1, noisecol='#5a4424', nscale=5)
M_VINE = mat('vine', '#3e4a26', 0.8)
M_MUSH = mat('mush', '#d8c8a0', 0.5)

def rnd(a, b): return random.uniform(a, b)
def tree_big(seed):
    random.seed(seed); b = MB(); H = rnd(14, 24); lean = V((rnd(-0.6, 0.6), rnd(-0.6, 0.6), 0))
    pts = [V((0, 0, 0)) + lean * (t * t) + V((0, 0, H * t)) for t in [i / 8 for i in range(9)]]
    b.tube(pts, [rnd(0.5, 0.7) * (1 - 0.6 * i / 8) for i in range(9)], 10, 0)
    for k in range(rnd(4, 6).__int__()):  # buttress roots
        a = k * 2 * math.pi / 5 + rnd(-0.3, 0.3); d = V((math.cos(a), math.sin(a), 0)); w = rnd(1.2, 2.0)
        P = [V((0, 0, 0)) + d * 0.3, V((0, 0, 0)) + d * w + V((0, 0, -0.1)), V((0, 0, rnd(1.4, 2.4))) + d * 0.35]
        side = V((-d.y, d.x, 0)) * 0.08
        b.add([P[0] + side, P[1] + side, P[2] + side, P[0] - side, P[1] - side, P[2] - side], [[0, 1, 2], [5, 4, 3], [0, 3, 4, 1], [1, 4, 5, 2], [2, 5, 3, 0]], 0)
    tops = []
    for k in range(int(rnd(4, 7))):
        z0 = H * rnd(0.6, 0.88); a = rnd(0, 2 * math.pi); L = rnd(3, 6)
        p0 = pts[0] + lean * (z0 / H) ** 2 + V((0, 0, z0)); p1 = p0 + V((math.cos(a) * L, math.sin(a) * L, L * rnd(0.3, 0.7)))
        b.tube([p0, (p0 + p1) / 2 + V((0, 0, 0.4)), p1], [0.2, 0.13, 0.07], 6, 0, cap=False); tops.append(p1)
    tops.append(pts[-1])
    for i, t in enumerate(tops):
        for j in range(3):
            b.blob(t + V((rnd(-1.5, 1.5), rnd(-1.5, 1.5), rnd(-0.3, 1.0))), rnd(1.8, 3.2), 1 + (j % 2), 2, (1, 1, 0.6), 0.45, seed + i * 7 + j)
    for k in range(int(rnd(2, 6))):  # hanging lianas
        t = random.choice(tops); x = t + V((rnd(-1.5, 1.5), rnd(-1.5, 1.5), -0.5)); low = rnd(1.5, 6)
        b.tube([x, x + V((rnd(-.3, .3), rnd(-.3, .3), -(x.z - low) * 0.5)), V((x.x, x.y, low))], [0.035, 0.03, 0.025], 5, 3, cap=False)
    return b.build(f'tree{seed}', [M_BARK, M_LEAFD, M_LEAF, M_VINE])

def palm(seed, H=None):
    random.seed(seed); b = MB(); H = H or rnd(7, 13); bend = V((rnd(-1, 1), rnd(-1, 1), 0)).normalized() * rnd(1, 3)
    n = 14; pts = [bend * (i / n) ** 2 + V((0, 0, H * i / n)) for i in range(n + 1)]
    b.tube(pts, [0.24 if i % 2 else 0.21 for i in range(n)] + [0.17], 8, 0)
    top = pts[-1]
    for k in range(13):
        a = k * 2 * math.pi / 13 + rnd(-0.15, 0.15); el = rnd(-0.1, 0.9) if k % 3 else rnd(-0.9, -0.3)
        dry = k % 6 == 0
        d = V((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el)))
        L = rnd(3.2, 4.4); R = [top]; p = top.copy(); dd = d.copy()
        for s_ in range(8):
            p = p + dd * (L / 8); dd = (dd + V((0, 0, -0.16))).normalized(); R.append(p.copy())
        b.tube(R, [0.06 - 0.006 * i for i in range(9)], 4, 3 if dry else 2, cap=False)
        side = d.cross(V((0, 0, 1))).normalized()
        for s_ in range(1, 8):
            q = R[s_]; tng = (R[s_ + 1] - R[s_ - 1]).normalized()
            for sg in (-1, 1):
                lfd = (side * sg * 0.85 + tng * 0.5 + V((0, 0, -0.35))).normalized()
                b.leaf(q, lfd, V((0, 0, 1)), 0.9 * math.sin(math.pi * (s_ + 1) / 9) + 0.25, 0.12, 0.25, 3 if dry else 1, 3, 0.0, 'blade')
    for k in range(int(rnd(3, 6))):
        a = rnd(0, 6.3); b.blob(top + V((math.cos(a) * 0.3, math.sin(a) * 0.3, -0.35)), 0.15, 4, 1, (1, 1, 1.1), 0.05, k)
    return b.build(f'palm{seed}', [M_PALMT, M_FROND, M_BARK, M_DRYF, M_COCO])

def banana(seed):
    random.seed(seed); b = MB(); H = rnd(1.6, 2.6)
    b.tube([V((0, 0, 0)), V((0, 0, H))], [0.13, 0.09], 8, 0)
    for k in range(int(rnd(6, 9))):
        a = k * 2.4 + rnd(-0.2, 0.2); d = V((math.cos(a), math.sin(a), rnd(0.6, 1.6))).normalized()
        b.leaf(V((0, 0, H * rnd(0.85, 1.0))), d, V((0, 0, 1)), rnd(1.4, 2.2), rnd(0.45, 0.6), rnd(0.25, 0.55), 1, 8, 0.05, 'paddle')
    if random.random() < 0.4:  # bunch
        for k in range(8): b.blob(V((0.25, 0, H * 0.75 - k * 0.06)) + V((rnd(-0.08, .08), rnd(-.08, .08), 0)), 0.07, 2, 1, (1, 1, 2.2), 0.05, k)
    return b.build(f'banana{seed}', [M_BAMB, M_LEAFL, M_BAMB])

def fern(seed):
    random.seed(seed); b = MB(); n = int(rnd(9, 14))
    for k in range(n):
        a = k * 2 * math.pi / n + rnd(-0.2, 0.2); el = rnd(0.5, 1.1); L = rnd(0.9, 1.6)
        d = V((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el))); R = [V((0, 0, 0.05))]; p = R[0].copy(); dd = d.copy()
        for s_ in range(6): p = p + dd * (L / 6); dd = (dd + V((0, 0, -0.3))).normalized(); R.append(p.copy())
        b.tube(R, [0.012] * 7, 3, 0, cap=False); side = d.cross(V((0, 0, 1))).normalized()
        for s_ in range(1, 6):
            for sg in (-1, 1):
                b.leaf(R[s_], (side * sg + (R[s_ + 1] - R[s_]).normalized() * 0.6).normalized(), V((0, 0, 1)), 0.32 * (1 - s_ / 7), 0.09, 0.1, 0, 2, 0, 'blade')
    return b.build(f'fern{seed}', [M_LEAF])

def taro(seed):
    random.seed(seed); b = MB()
    for k in range(int(rnd(4, 7))):
        a = rnd(0, 6.3); h = rnd(0.6, 1.4); top = V((math.cos(a) * 0.3, math.sin(a) * 0.3, h))
        b.tube([V((0, 0, 0)), top * 0.5 + V((0, 0, h * 0.1)), top], [0.025, 0.02, 0.015], 4, 1, cap=False)
        d = V((math.cos(a), math.sin(a), rnd(-0.4, 0.3))).normalized()
        b.leaf(top, d, V((0, 0, 1)), rnd(0.6, 1.0), rnd(0.55, 0.8), 0.25, 0, 7, 0.08, 'heart')
    return b.build(f'taro{seed}', [M_LEAFL, M_BAMB])

def bush(seed):
    random.seed(seed); b = MB()
    for k in range(int(rnd(3, 6))):
        b.blob(V((rnd(-0.6, 0.6), rnd(-0.6, 0.6), rnd(0.4, 0.9))), rnd(0.45, 0.8), k % 2, 2, (1, 1, 0.8), 0.5, seed * 3 + k)
    for k in range(10):
        a = rnd(0, 6.3); b.leaf(V((math.cos(a) * 0.6, math.sin(a) * 0.6, rnd(0.3, 0.9))), V((math.cos(a), math.sin(a), rnd(-.2, .5))), V((0, 0, 1)), 0.35, 0.16, 0.2, 2, 4)
    return b.build(f'bush{seed}', [M_LEAF, M_LEAFD, M_LEAFL])

def heliconia(seed):
    random.seed(seed); b = MB(); H = rnd(1.2, 1.8)
    b.tube([V((0, 0, 0)), V((0, 0, H))], [0.025, 0.02], 5, 0)
    for k in range(6):
        z = H - 0.1 - k * 0.12; sg = 1 if k % 2 else -1
        b.leaf(V((0, 0, z)), V((sg, 0.2, 0.9)), V((0, 1, 0)), 0.22, 0.08, -0.2, 2, 3, 0.3, 'blade')
    for k in range(4):
        a = rnd(0, 6.3); b.leaf(V((0, 0, rnd(0.2, 0.6))), V((math.cos(a), math.sin(a), 1.4)), V((0, 0, 1)), rnd(0.8, 1.2), 0.25, 0.4, 1, 6)
    return b.build(f'heli{seed}', [M_BAMB, M_LEAFL, M_RED])

def bamboo(seed):
    random.seed(seed); b = MB()
    for k in range(int(rnd(10, 16))):
        x = V((rnd(-0.7, 0.7), rnd(-0.7, 0.7), 0)); H = rnd(6, 11); lean = V((x.x, x.y, 0)) * rnd(0.3, 0.8)
        n = int(H / 0.5); pts = [x + lean * (i / n) ** 2 + V((0, 0, H * i / n)) for i in range(n + 1)]
        b.tube(pts, [0.05] * (n + 1), 6, 0)
        for i in range(1, n, 1):
            b.tube([pts[i] - V((0, 0, 0.02)), pts[i] + V((0, 0, 0.02))], [0.058, 0.058], 6, 1)
        for i in range(n - 6, n + 1):
            for j in range(3):
                a = rnd(0, 6.3); b.leaf(pts[i], V((math.cos(a), math.sin(a), rnd(-0.4, 0.2))), V((0, 0, 1)), rnd(0.25, 0.4), 0.05, 0.2, 2, 3)
    return b.build(f'bamboo{seed}', [M_BAMB, M_NODE, M_LEAFL])

def grass(seed):
    random.seed(seed); b = MB()
    for k in range(int(rnd(12, 22))):
        a = rnd(0, 6.3); d = V((math.cos(a) * rnd(0.1, 0.5), math.sin(a) * rnd(0.1, 0.5), 1)).normalized()
        b.leaf(V((rnd(-0.08, .08), rnd(-.08, .08), 0)), d, V((math.cos(a + 1.57), math.sin(a + 1.57), 0)), rnd(0.3, 0.7), 0.03, 0.4, 0, 3, 0, 'blade')
    return b.build(f'grass{seed}', [M_GRASS])

def rock(seed):
    random.seed(seed); b = MB(); b.blob(V((0, 0, 0.1)), 1.0, 0, 3, (rnd(1, 1.6), 1, rnd(0.5, 0.8)), 0.4, seed)
    b.blob(V((0.2, 0, 0.55)), 0.6, 1, 2, (1.5, 1.2, 0.18), 0.3, seed + 1)
    return b.build(f'rock{seed}', [M_ROCK, M_MOSS])

def log(seed):
    random.seed(seed); b = MB(); L = rnd(3, 6)
    b.tube([V((-L / 2, 0, 0.25)), V((0, 0.1, 0.27)), V((L / 2, 0, 0.22))], [0.28, 0.27, 0.24], 10, 0)
    b.blob(V((0, 0, 0.45)), 0.5, 1, 2, (L / 2 * 0.8, 0.5, 0.15), 0.4, seed)
    for k in range(5): b.blob(V((rnd(-L / 2, L / 2), 0.28, rnd(0.25, 0.4))), 0.05, 2, 1, (1, 1, 0.4), 0.05, k)
    for k in range(3):
        x = rnd(-L / 2, L / 2); b.tube([V((x, -0.1, 0.4)), V((x + rnd(-.4, .4), -0.6, 0.1))], [0.06, 0.04], 5, 0, cap=False)
    return b.build(f'log{seed}', [M_LOG, M_MOSS, M_MUSH])

def litter(seed):
    random.seed(seed); b = MB()
    for k in range(40):
        a = rnd(0, 6.3); p = V((rnd(-0.9, 0.9), rnd(-0.9, 0.9), 0.02))
        b.leaf(p, V((math.cos(a), math.sin(a), 0.05)), V((0, 0, 1)), rnd(0.12, 0.25), rnd(0.06, 0.1), -0.1, 0, 3, -0.1)
    for k in range(4):
        a = rnd(0, 6.3); p = V((rnd(-0.8, 0.8), rnd(-0.8, 0.8), 0.03)); b.tube([p, p + V((math.cos(a) * rnd(.3, .7), math.sin(a) * rnd(.3, .7), 0))], [0.015, 0.012], 4, 1, cap=False)
    return b.build(f'litter{seed}', [M_LITTER, M_LOG])

PROTO = {}
def make_protos():
    PROTO['tree'] = [tree_big(100 + i) for i in range(8)]
    PROTO['palm'] = [palm(200 + i) for i in range(8)]
    PROTO['banana'] = [banana(300 + i) for i in range(5)]
    PROTO['fern'] = [fern(400 + i) for i in range(6)]
    PROTO['taro'] = [taro(500 + i) for i in range(5)]
    PROTO['bush'] = [bush(600 + i) for i in range(6)]
    PROTO['heli'] = [heliconia(700 + i) for i in range(3)]
    PROTO['bamboo'] = [bamboo(800 + i) for i in range(3)]
    PROTO['grass'] = [grass(900 + i) for i in range(5)]
    PROTO['rock'] = [rock(1000 + i) for i in range(6)]
    PROTO['log'] = [log(1100 + i) for i in range(4)]
    PROTO['litter'] = [litter(1200 + i) for i in range(5)]
