# hand-built sets (exec'd after obase)
TX = '/tmp/on/tex/'
M_PLANK = mat('plank', '#ffffff', 0.8, img=TX + 'planks.png', box=True, tex_scale=0.6, bump=0.3)
M_CRATE = mat('crate', '#ffffff', 0.8, img=TX + 'crate.png', box=True, tex_scale=1.6, bump=0.2)
M_CANVAS = mat('canvas', '#8c8258', 0.9, bump=0.4, noisecol='#7a7048', nscale=6)
M_CANVASD = mat('canvasd', '#6a6444', 0.9, bump=0.4)
M_OLIVE = mat('olive', '#4a5232', 0.5, metal=0.3)
M_STEELG = mat('steelg', '#5d646a', 0.45, metal=0.6, noisecol='#4a4f54', nscale=3)
M_RUST = mat('rust', '#6a3a22', 0.7, metal=0.3, noisecol='#8a4a2a', nscale=5)
M_ROPE = mat('rope', '#b49a6a', 0.9)
M_SAND = mat('sandbag', '#a89468', 0.95, bump=0.5, noisecol='#8a7650', nscale=5)
M_POLE = mat('pole', '#a08a4a', 0.6, noisecol='#7a6a38', nscale=4)
M_THATCH = mat('thatch', '#8a7440', 0.85, bump=0.6, noisecol='#5a4a28', nscale=18)
M_STONE = mat('stone', '#6a6660', 0.85, bump=0.6, noisecol='#4a4844', nscale=3)
M_EMBER = mat('ember', '#ff5a1a', 0.5, emit=6.0); M_ASH = mat('ash', '#4a4642', 0.95)
M_CHAR = mat('charcoal', '#1e1a18', 0.9)
M_FLAME = mat('flame', '#ff8a2a', 0.5, emit=2.2, fog=None); M_FLAME2 = mat('flame2', '#ffc050', 0.5, emit=3.0, fog=None)
M_PAPER = mat('paper', '#f2eee0', 0.7, img=TX + 'leaflet.png', emit=0.6)
M_MAP = mat('map', '#ffffff', 0.8, img=TX + 'map.png')
M_TALLY = mat('tally', '#ffffff', 0.85, img=TX + 'tally.png')
M_CLOTH = mat('cloth', '#6a6046', 0.95, noisecol='#5a5038', nscale=8)
M_CLOTHB = mat('clothb', '#3a4a5a', 0.95)
M_NYLON = mat('nylon', '#e0632a', 0.45, noisecol='#c8501f', nscale=2)
M_NYLB = mat('nylonb', '#2a4c7a', 0.5)
M_BAG = mat('sbag', '#7a2a2a', 0.7)
M_BLACK = mat('blackm', '#1b1c1e', 0.4, metal=0.4)
M_LAMPG = mat('lampglass', '#ffd98a', 0.2, emit=8.0)
M_BRASS = mat('brass', '#b08a3a', 0.35, metal=0.9)
M_WATERS = mat('pot', '#2a2a2a', 0.4, metal=0.6)
M_GREY = mat('greyhull', '#5f666a', 0.55, metal=0.2, noisecol='#4c5256', nscale=2)
M_FISH = mat('fish', '#9aa2a6', 0.4, metal=0.2)
M_BANANA = mat('bananaf', '#d8c040', 0.5)
M_COCOS = mat('cocoshell', '#5a3a1e', 0.8)
M_PLANE = mat('plane', '#5a6258', 0.5, metal=0.2)
M_PROP = mat('propm', '#222222', 0.4)
M_HELM = mat('helmet', '#4f5634', 0.6, metal=0.2)

def gz(x, y): return h_at(x, y)
def G(x, y, dz=0.0): return V((x, y, gz(x, y) + dz))
SETOBJ = []
def reg(o): SETOBJ.append(o); return o

# ---------------------------------------------------------------- props
def crate(p, rz=0, s=(0.8, 0.6, 0.55)):
    return reg(box(s, p + V((0, 0, s[2] / 2)), M_CRATE, rot=(0, 0, rz), bevel=0.02))
def drum(p, lying=False, rz=0, m=None):
    m = m or M_OLIVE
    if lying:
        o = cyl(0.29, 0.88, p + V((0, 0, 0.29)), m, rot=(math.pi / 2, 0, rz), v=20)
        for k in (-0.3, 0.3): reg(cyl(0.3, 0.04, p + V((0, 0, 0.29)) + V((math.cos(rz + 1.5708) * 0, 0, 0)), M_RUST, rot=(math.pi / 2, 0, rz), v=20))
    else:
        o = cyl(0.29, 0.88, p + V((0, 0, 0.44)), m, v=20)
        for z in (0.29, 0.59): reg(cyl(0.305, 0.04, p + V((0, 0, z)), M_RUST, v=20))
    return reg(o)
def sandbags(p0, p1, rows=3):
    d = (p1 - p0); n = int(d.length / 0.62); rz = math.atan2(d.y, d.x)
    for r in range(rows):
        for i in range(n - r % 2):
            q = p0 + d * ((i + 0.5 + 0.5 * (r % 2)) / n); q = V((q.x, q.y, gz(q.x, q.y) + 0.12 + r * 0.22))
            reg(box((0.6, 0.36, 0.22), q, M_SAND, rot=(0, 0, rz + random.uniform(-0.06, 0.06)), bevel=0.08))
def rifle_mesh():
    b = MB(); b.box((0, 0, 0), (0.07, 0.04, 0.7), 0); b.box((0, 0, -0.42), (0.11, 0.05, 0.22), 0)
    b.tube([V((0, 0, 0.3)), V((0, 0, 0.98))], [0.012, 0.012], 6, 1); b.box((0.02, 0, 0.1), (0.03, 0.06, 0.08), 1)
    return b.build('rifle', [M_PLANK, M_BLACK])
RIFLE = None
def rifle_stack(p):
    for k in range(3):
        a = k * 2.094; o = link(RIFLE, p + V((0.18 * math.cos(a), 0.18 * math.sin(a), 0.62)), (0.28 * math.sin(a), -0.28 * math.cos(a), a)); reg(o)
def ridge_tent(p, rz, L=2.6, W=2.0, H=1.6, m=None, open_front=False):
    m = m or M_CANVAS; R = Matrix.Rotation(rz, 3, 'Z')
    P = [V((-L / 2, -W / 2, 0)), V((L / 2, -W / 2, 0)), V((L / 2, 0, H)), V((-L / 2, 0, H)), V((-L / 2, W / 2, 0)), V((L / 2, W / 2, 0))]
    P = [p + R @ q for q in P]
    F_ = [[0, 1, 2, 3], [3, 2, 5, 4]] + ([] if open_front else [[0, 3, 4]]) + [[1, 5, 2]]
    me = bpy.data.meshes.new('tent'); me.from_pydata(P, [], F_); me.update(); o = link(me); o.data.materials.append(m)
    so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = 0.02; reg(o)
    for sx in (-1, 1):  # poles + guy ropes + pegs
        reg(cyl(0.025, H + 0.15, p + R @ V((sx * L / 2, 0, (H + 0.15) / 2)), M_POLE))
        a = p + R @ V((sx * L / 2, 0, H)); bpt = p + R @ V((sx * (L / 2 + 1.0), 0, 0)); bpt.z = gz(bpt.x, bpt.y)
        mid = (a + bpt) / 2; d = bpt - a
        reg(cyl(0.008, d.length, mid, M_ROPE, rot=d.to_track_quat('Z', 'Y').to_euler(), v=4))
        reg(cyl(0.02, 0.25, bpt + V((0, 0, 0.08)), M_PLANK))
    return o
def campfire(p, lit=True, big=1.0):
    for k in range(10):
        a = k * 0.628; reg(sph(0.13 * big, p + V((0.42 * big * math.cos(a), 0.42 * big * math.sin(a), 0.05)), M_STONE, scale=(1.2, 1, 0.75), seg=8))
    reg(cyl(0.38 * big, 0.04, p + V((0, 0, 0.02)), M_ASH, v=16))
    for k in range(5):
        a = k * 1.256; d = V((math.cos(a), math.sin(a), 0))
        reg(cyl(0.05 * big, 0.6 * big, p + d * 0.15 + V((0, 0, 0.12)), M_CHAR, rot=(math.radians(60), 0, a + math.pi / 2), v=8))
    em = reg(sph(0.2 * big, p + V((0, 0, 0.06)), M_EMBER, scale=(1, 1, 0.35), seg=10))
    fl = []
    if lit:
        for k in range(5):
            a = k * 1.256; q = p + V((0.12 * math.cos(a) * big, 0.12 * math.sin(a) * big, 0.2 * big))
            fl.append(reg(cyl(0.09 * big, (0.42 + 0.08 * (k % 3)) * big, q, M_FLAME, r2=0.0, v=7, rot=(0.15 * math.sin(a), 0.15 * math.cos(a), 0))))
        fl.append(reg(cyl(0.08 * big, 0.3 * big, p + V((0, 0, 0.2 * big)), M_FLAME2, r2=0.0, v=7)))
    return em, fl

def barge(p):
    """Daihatsu landing craft, bow ramp lowered on the sand (bow toward +y)"""
    o = []; L = 13.0; W = 3.4
    b = MB()
    # hull: tapered box, deck height 1.4
    for sx in (-1, 1):
        b.add([V((sx * W / 2, -L, 0.0)), V((sx * W / 2, 0, 0.2)), V((sx * W / 2, 0, 1.5)), V((sx * W / 2, -L, 1.6))], [[0, 1, 2, 3]], 0)
    b.add([V((-W / 2, -L, 0)), V((W / 2, -L, 0)), V((W / 2, -L, 1.6)), V((-W / 2, -L, 1.6))], [[0, 1, 2, 3]], 0)
    b.add([V((-W / 2, -L, 0.0)), V((W / 2, -L, 0.0)), V((W / 2, 0, 0.2)), V((-W / 2, 0, 0.2))], [[0, 1, 2, 3]], 0)
    b.add([V((-W / 2 + .1, -L + .1, 0.5)), V((W / 2 - .1, -L + .1, 0.5)), V((W / 2 - .1, -0.1, 0.55)), V((-W / 2 + .1, -0.1, 0.55))], [[0, 1, 2, 3]], 1)
    for k in range(9): b.box(V((0, -1.2 - k * 1.2, 1.55)), (W + 0.08, 0.08, 0.1), 0)   # ribs/gunwale beams
    for sx in (-1, 1): b.box(V((sx * (W / 2 + 0.03), -L / 2, 1.6)), (0.1, L, 0.12), 0)
    b.box(V((0, -L + 1.6, 1.9)), (2.2, 2.4, 1.0), 0)  # stern engine house
    b.box(V((0, -L + 1.6, 2.5)), (1.2, 1.2, 0.4), 2)
    b.tube([V((0.6, -L + 1.3, 2.4)), V((0.6, -L + 1.3, 3.2))], [0.12, 0.12], 10, 2)
    me = b.build('barge', [M_GREY, M_PLANK, M_RUST], smooth=False)
    hull = link(me, p, (0, 0, 0)); reg(hull)
    # ramp lowered onto the sand
    rp = p + V((0, 0, 0.25)); ramp = box((W - 0.2, 2.6, 0.12), rp + V((0, 1.25, -0.3)), M_GREY, rot=(math.radians(-14), 0, 0)); reg(ramp)
    for k in range(6): reg(box((W - 0.3, 0.06, 0.06), rp + V((0, 0.3 + k * 0.4, -0.06 - k * 0.1)), M_RUST, rot=(math.radians(-14), 0, 0)))
    for k in range(3): crate(p + V((-0.8 + k * 0.8, -4 - k * 0.3, 0.55)), rz=0.1 * k)
    drum(p + V((0.9, -6.5, 0.55))); drum(p + V((-0.9, -7.2, 0.55)))
    return hull

def lean_to(c, rz):
    """Onoda's hideout: bamboo frame, thatched roof, raised bed, shelves"""
    R = Matrix.Rotation(rz, 3, 'Z'); P = lambda x, y, z=0: (lambda q: V((q.x, q.y, gz(q.x, q.y) + z)))(c + R @ V((x, y, 0)))
    def pole(a, b, r=0.045, m=M_POLE):
        d = b - a; return reg(cyl(r, d.length, (a + b) / 2, m, rot=d.to_track_quat('Z', 'Y').to_euler(), v=8))
    W, D = 3.2, 2.4
    for x in (-W / 2, 0, W / 2):
        pole(P(x, -D / 2, -0.3), P(x, -D / 2, 1.0)); pole(P(x, D / 2, -0.3), P(x, D / 2, 2.2))
        pole(P(x, -D / 2 - 0.3, 0.8), P(x, D / 2 + 0.1, 2.25), 0.035)   # rafters
    pole(P(-W / 2 - 0.2, D / 2, 2.15), P(W / 2 + 0.2, D / 2, 2.15)); pole(P(-W / 2 - 0.2, -D / 2, 0.95), P(W / 2 + 0.2, -D / 2, 0.95))
    # thatch roof : overlapping slabs of dry fronds
    a, bq = P(0, -D / 2 - 0.4, 0.82), P(0, D / 2 + 0.15, 2.3); d = bq - a; ang = math.atan2(d.z, (d.xy).length)
    for k in range(6):
        t = k / 6; q = a.lerp(bq, t + 0.08)
        o = box((W + 0.6, d.length / 5.2, 0.07), q + V((0, 0, 0.06)), M_THATCH, rot=(ang, 0, rz), bevel=0.02); reg(o)
        o.rotation_euler = (look(a, bq).to_matrix() @ Matrix.Rotation(-math.pi / 2, 3, 'X')).to_euler(); o.rotation_euler.z = rz
        o.rotation_euler = (math.atan2(d.z, (d.xy).length) * -1, 0, rz) if False else o.rotation_euler
    # palm fronds layered on the roof (real foliage)
    for k in range(7):
        q = a.lerp(bq, random.uniform(0.1, 0.9)) + R @ V((random.uniform(-W / 2, W / 2), 0, 0.15))
        o = link(PROTO['fern'][k % 6], q, (random.uniform(-0.3, 0.3), random.uniform(-0.3, 0.3), random.uniform(0, 6)), 0.9); reg(o)
    # side walls of woven palm (thatch) on one side
    reg(box((0.06, D, 1.6), P(-W / 2 - 0.05, 0.1, 0.9), M_THATCH, rot=(0, 0.08, rz), bevel=0.02))
    # raised bamboo bed
    for k in range(14): pole(P(-1.2 + k * 0.16 * 0 - 0.0, 0.3 + 0 * k, 0.5) + R @ V((0, 0, 0)), P(-1.2, 0.3, 0.5), 0.0001) if False else None
    for k in range(12):
        x = 0.1 + k * 0.11; pole(P(x, -0.3, 0.55), P(x, D / 2 - 0.1, 0.55), 0.04)
    for (x, y) in ((0.1, -0.3), (1.35, -0.3), (0.1, 1.1), (1.35, 1.1)): pole(P(x, y, -0.1), P(x, y, 0.55), 0.05)
    reg(box((1.1, 1.3, 0.06), P(0.72, 0.45, 0.62), M_CLOTH, rot=(0, 0, rz), bevel=0.03))   # mat / blanket
    # shelf with tins, canteen, bamboo tubes
    pole(P(-1.4, D / 2 - 0.05, 1.2), P(-0.2, D / 2 - 0.05, 1.2), 0.03)
    reg(box((1.3, 0.3, 0.04), P(-0.8, D / 2 - 0.2, 1.22), M_PLANK, rot=(0, 0, rz)))
    for k in range(4): reg(cyl(0.06, 0.16, P(-1.3 + k * 0.25, D / 2 - 0.2, 1.32), [M_STEELG, M_RUST, M_OLIVE, M_STEELG][k]))
    for k in range(5): reg(cyl(0.05, random.uniform(0.5, 0.9), P(-1.5 + k * 0.12, -D / 2 + 0.2, 0.3), M_BAMB, rot=(0.08, 0.05 * k, 0), v=10))
    # helmet on a stake, rifle rack
    pole(P(1.9, -1.4, -0.2), P(1.9, -1.4, 1.2), 0.03); reg(sph(0.17, P(1.9, -1.4, 1.27), M_HELM, scale=(1, 1.05, 0.7), seg=12))
    pole(P(-2.0, -0.5, 0), P(-2.0, -0.5, 1.4), 0.04); pole(P(-2.0, 0.6, 0), P(-2.0, 0.6, 1.4), 0.04); pole(P(-2.0, -0.6, 1.0), P(-2.0, 0.7, 1.0), 0.03)
    for k in range(2):
        reg(link(RIFLE, P(-1.95, -0.2 + k * 0.5, 0.62), (0.15, 0, rz)))
    # tally board nailed to the left post + crate + ammo box
    reg(box((0.04, 0.6, 0.3), P(-W / 2 - 0.1, -D / 2 + 0.5, 1.1), M_TALLY, rot=(0, 0, rz)))
    crate(P(1.8, 0.6), rz + 0.3, (0.6, 0.45, 0.4)); crate(P(1.85, 0.55, 0.4), rz + 0.5, (0.45, 0.35, 0.3))
    # washing line with rags
    pole(P(2.4, 1.6, -0.1), P(2.4, 1.6, 1.8), 0.03); pole(P(4.6, -0.2, -0.1), P(4.6, -0.2, 1.8), 0.03)
    pole(P(2.4, 1.6, 1.75), P(4.6, -0.2, 1.75), 0.006, M_ROPE)
    for k, m in enumerate((M_CLOTH, M_CLOTHB, M_CLOTH)):
        q = P(2.4, 1.6, 1.75).lerp(P(4.6, -0.2, 1.75), 0.25 + k * 0.25); q.z = P(2.4, 1.6, 1.75).z + (P(4.6, -0.2, 1.75).z - P(2.4, 1.6, 1.75).z) * (0.25 + k * .25) - 0.25
        reg(box((0.5, 0.02, 0.5), q, m, rot=(0, 0, rz - 0.68)))
    # drying rack with fish and bananas
    pole(P(-3.2, 1.6, -0.1), P(-3.2, 1.6, 1.3)); pole(P(-3.2, 3.0, -0.1), P(-3.2, 3.0, 1.3)); pole(P(-3.2, 1.5, 1.25), P(-3.2, 3.1, 1.25), 0.03)
    for k in range(4): reg(box((0.04, 0.09, 0.28), P(-3.2, 1.8 + k * 0.32, 1.05), M_FISH, rot=(0, 0, rz), bevel=0.02))
    for k in range(6): reg(cyl(0.035, 0.2, P(-3.15, 2.0 + k * 0.08, 0.85), M_BANANA, rot=(0.3, 0, 0), v=6))
    # coconut shells, pot on a tripod over the fire
    for k in range(4): reg(sph(0.11, P(1.2 + k * 0.2, -1.6 - (k % 2) * 0.2, 0.06), M_COCOS, scale=(1, 1, 0.55), seg=10))
    return P

def tripod_pot(p):
    for k in range(3):
        a = k * 2.094; base = p + V((0.6 * math.cos(a), 0.6 * math.sin(a), 0)); base.z = gz(base.x, base.y); top = p + V((0, 0, 1.3))
        d = top - base; reg(cyl(0.03, d.length, (top + base) / 2, M_POLE, rot=d.to_track_quat('Z', 'Y').to_euler(), v=6))
    reg(cyl(0.006, 0.6, p + V((0, 0, 1.0)), M_ROPE, v=4)); reg(cyl(0.17, 0.2, p + V((0, 0, 0.62)), M_WATERS, v=16))

def dome_tent(p, rz):
    """Suzuki's 1974 orange dome tent"""
    b = MB(); n = 14; rings = 6; verts = []
    for i in range(rings + 1):
        ph = (math.pi / 2) * i / rings
        for k in range(n):
            a = 2 * math.pi * k / n; verts.append(V((1.3 * math.cos(a) * math.cos(ph), 1.05 * math.sin(a) * math.cos(ph), 1.15 * math.sin(ph))))
    faces = []
    for i in range(rings):
        for k in range(n):
            if i < 3 and k in (0, 13): continue  # door opening
            k2 = (k + 1) % n; faces.append([i * n + k, i * n + k2, (i + 1) * n + k2, (i + 1) * n + k])
    b.add(verts, faces, 0)
    for k in (2, 5, 9, 12):  # poles
        b.tube([verts[i * n + k] * 1.01 for i in range(rings + 1)], [0.015] * (rings + 1), 4, 1, cap=False)
    b.add([V((1.25, -0.3, 0.02)), V((1.6, -0.5, 0.02)), V((1.6, 0.5, 0.02)), V((1.25, 0.3, 0.02))], [[0, 1, 2, 3]], 2)  # door mat
    me = b.build('dome', [M_NYLON, M_BLACK, M_NYLB]); o = link(me, p, (0, 0, rz)); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = 0.015; reg(o)
    return o

def plane_mesh():
    b = MB(); b.tube([V((-7, 0, 0)), V((-6, 0, 0.1)), V((3, 0, 0.1)), V((8, 0, 0.3))], [0.25, 1.0, 1.0, 0.25], 12, 0)
    b.box(V((-0.5, 0, 0)), (2.2, 22, 0.18), 0); b.box(V((7, 0, 0.3)), (1.2, 7, 0.1), 0); b.box(V((7.3, 0, 1.3)), (1.4, 0.12, 2.0), 0)
    for sy in (-4, 4):
        b.tube([V((-2.5, sy, -0.1)), V((1.2, sy, -0.1))], [0.45, 0.4], 10, 0); b.box(V((-2.65, sy, -0.1)), (0.05, 2.8, 0.18), 1)
    return b.build('plane', [M_PLANE, M_PROP])
def leaflet_mesh():
    me = bpy.data.meshes.new('leaflet'); me.from_pydata([(-0.07, -0.1, 0), (0.07, -0.1, 0), (0.07, 0.1, 0), (-0.07, 0.1, 0)], [], [[0, 1, 2, 3]]); me.update()
    uv = me.uv_layers.new(); 
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): uv.data[i].uv = c
    me.materials.append(M_PAPER); return me

def command_tent(c, rz):
    """open-front command tent: table, map, lamp, radio, chairs, sword, crates"""
    R = Matrix.Rotation(rz, 3, 'Z'); z0 = gz(c.x, c.y); P = lambda x, y, z=0: c + R @ V((x, y, 0)) + V((0, 0, z0 + z))
    L, W, H, Hs = 5.0, 4.2, 2.6, 1.6
    pts = [P(-L / 2, -W / 2, Hs), P(L / 2, -W / 2, Hs), P(L / 2, 0, H), P(-L / 2, 0, H), P(-L / 2, W / 2, Hs), P(L / 2, W / 2, Hs),
           P(-L / 2, -W / 2, 0), P(L / 2, -W / 2, 0), P(-L / 2, W / 2, 0), P(L / 2, W / 2, 0)]
    F_ = [[0, 1, 2, 3], [3, 2, 5, 4], [6, 7, 1, 0], [8, 0, 3, 4], [9, 5, 2, 1, 7] if False else [7, 9, 5, 1] if False else [8, 4, 3, 0, 6] if False else [6, 0, 3, 4, 8]]
    me = bpy.data.meshes.new('ctent'); me.from_pydata(pts, [], [[0, 1, 2, 3], [3, 2, 5, 4], [6, 7, 1, 0], [6, 0, 3, 4, 8], [8, 4, 5, 9]]); me.update()
    o = link(me); o.data.materials.append(M_CANVAS); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = 0.03; reg(o)
    # open front flaps rolled up (+x side is open)
    reg(cyl(0.09, W * 0.95, P(L / 2, -W / 4, Hs + 0.1), M_CANVASD, rot=(math.pi / 2, 0, rz + 0.25), v=10))
    for (x, y, h) in ((-L / 2, -W / 2, Hs), (L / 2, -W / 2, Hs), (-L / 2, W / 2, Hs), (L / 2, W / 2, Hs), (-L / 2, 0, H), (L / 2, 0, H), (0, 0, H)):
        reg(cyl(0.04, h, P(x, y, h / 2), M_POLE, v=8))
    for (x, y) in ((L / 2 + 1.2, -W / 2 - 0.6), (L / 2 + 1.2, W / 2 + 0.6), (-L / 2 - 1.2, -W / 2 - 0.6), (-L / 2 - 1.2, W / 2 + 0.6)):
        a = P(x * 0.0 + (L / 2 if x > 0 else -L / 2), (W / 2 if y > 0 else -W / 2), Hs); bq = P(x, y, 0); d = bq - a
        reg(cyl(0.008, d.length, (a + bq) / 2, M_ROPE, rot=d.to_track_quat('Z', 'Y').to_euler(), v=4))
    reg(box((L - 0.2, W - 0.2, 0.03), P(0, 0, 0.02), M_PLANK, rot=(0, 0, rz)))     # duckboard floor
    # table
    reg(box((1.9, 1.0, 0.06), P(-0.6, 0.0, 0.8), M_PLANK, rot=(0, 0, rz), bevel=0.01))
    for (x, y) in ((-1.45, -0.4), (0.25, -0.4), (-1.45, 0.4), (0.25, 0.4)): reg(box((0.06, 0.06, 0.78), P(x, y, 0.39), M_PLANK, rot=(0, 0, rz)))
    mp = plane(1.3, 0.85, P(-0.6, 0.0, 0.835), M_MAP, rot=(0, 0, rz + math.pi / 2)); reg(mp)
    # lamp, radio, phone, sword, cups, papers
    reg(cyl(0.07, 0.04, P(-1.3, -0.35, 0.86), M_BLACK)); reg(cyl(0.05, 0.16, P(-1.3, -0.35, 0.96), M_LAMPG, v=12)); reg(cyl(0.035, 0.04, P(-1.3, -0.35, 1.06), M_BLACK))
    LAMP = light('POINT', P(-1.3, -0.35, 1.1), 35, '#ffc070', 0.05)
    reg(box((0.5, 0.32, 0.36), P(0.95, 1.5, 0.2), M_OLIVE, rot=(0, 0, rz), bevel=0.02))      # radio on crate
    crate(P(0.95, 1.5, -0.0), rz, (0.7, 0.5, 0.02))
    for k in range(3): reg(cyl(0.03, 0.03, P(0.75 + k * 0.12, 1.33, 0.26), M_BLACK, rot=(math.pi / 2, 0, rz), v=10))
    reg(cyl(0.006, 1.2, P(1.05, 1.5, 0.95), M_BLACK, v=4))   # antenna
    reg(box((0.18, 0.12, 0.1), P(0.0, 0.33, 0.88), M_BLACK, rot=(0, 0, rz), bevel=0.02))     # field phone
    reg(cyl(0.02, 0.95, P(-0.9, 0.33, 0.86), M_BLACK, rot=(0, math.pi / 2, rz + 0.1), v=8))   # sword scabbard
    reg(cyl(0.025, 0.22, P(-0.33, 0.33, 0.86), M_BRASS, rot=(0, math.pi / 2, rz + 0.1), v=8))
    for k in range(3): reg(box((0.21, 0.29, 0.004), P(-0.1 - k * 0.05, -0.3 + k * 0.03, 0.835 + k * 0.002), M_PAPER, rot=(0, 0, rz + k * 0.2)))
    reg(cyl(0.04, 0.08, P(0.1, -0.1, 0.87), M_STEELG, v=10))
    # folding chairs
    for (x, y, a) in ((-0.6, -0.9, 0), (-1.9, 0.4, 1.4)):
        reg(box((0.42, 0.42, 0.04), P(x, y, 0.45), M_CANVASD, rot=(0, 0, rz + a)))
        reg(box((0.42, 0.04, 0.4), P(x, y, 0.45) + R @ Matrix.Rotation(a, 3, 'Z') @ V((0, -0.22, 0.22)), M_CANVASD, rot=(0, 0, rz + a)))
        for (u, v) in ((-0.18, -0.18), (0.18, -0.18), (-0.18, 0.18), (0.18, 0.18)): reg(box((0.03, 0.03, 0.45), P(x, y, 0.22) + R @ Matrix.Rotation(a, 3, 'Z') @ V((u, v, 0)), M_POLE, rot=(0, 0, rz + a)))
    # crates, rifle rack, kit bags, board with pinned map at the back
    for k in range(3): crate(P(-2.0 + k * 0.0, -1.5 + k * 0.62), rz + 0.05 * k, (0.75, 0.55, 0.45))
    crate(P(-2.0, -1.2, 0.45), rz + 0.2, (0.6, 0.45, 0.35))
    reg(box((1.4, 0.04, 0.9), P(-0.6, W / 2 - 0.25, 1.3), M_PLANK, rot=(0, 0, rz)))
    reg(plane(1.2, 0.75, P(-0.6, W / 2 - 0.28, 1.32), M_MAP, rot=(math.pi / 2, 0, rz + math.pi)))
    rifle_stack(P(1.9, -1.4))
    reg(sph(0.25, P(1.6, 1.0, 0.18), M_CANVASD, scale=(1.3, 0.8, 0.7), seg=12))
    return P, LAMP
