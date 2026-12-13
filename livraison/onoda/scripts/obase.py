# terrain + sea + vegetation scatter (exec'd)
BEACH = V((0, -100, 0)); TENT = V((12, -86, 0)); LOOK = V((44, -64, 0)); CAMP = V((-22, 18, 0)); CLEAR = V((18, 24, 0))
TRAIL = [V((4, -82, 0)), V((2, -60, 0)), V((-4, -36, 0)), V((-6, -12, 0)), V((0, 6, 0)), V((10, 18, 0)), V((18, 24, 0))]
TRAIL2 = [V((-6, -12, 0)), V((-14, 4, 0)), V((-22, 18, 0))]
def shore_y(x): return -100 + 6 * math.sin(x / 23.0) + 3 * math.sin(x / 9.0 + 1)
def _sm(e0, e1, v):
    t = max(0.0, min(1.0, (v - e0) / (e1 - e0))); return t * t * (3 - 2 * t)
def seg_dist(p, a, b):
    ab = b - a; t = max(0, min(1, (p - a).dot(ab) / ab.length_squared)); return (p - (a + ab * t)).length
def trail_d(x, y):
    p = V((x, y, 0)); d = 1e9
    for T_ in (TRAIL, TRAIL2):
        for i in range(len(T_) - 1): d = min(d, seg_dist(p, T_[i], T_[i + 1]))
    return d
def h_raw(x, y):
    sy = shore_y(x); d = y - sy   # metres inland
    if d < 0: return max(-6.0, d * 0.12)
    beach = d * 0.07 if d < 22 else 1.54 + (d - 22) * 0.12
    z = min(beach, 1.54 + max(0, d - 22) * 0.12)
    inland = _sm(18, 60, d)
    z += inland * (6 * noise.noise(V((x * 0.018, y * 0.018, 0.5))) + 2.5 * noise.noise(V((x * 0.06, y * 0.06, 1.7))) + 4)
    # lookout hill with cliff to the south
    r = math.hypot((x - LOOK.x) / 1.3, y - LOOK.y)
    z += 15 * math.exp(-(r / 16) ** 2) * _sm(-6, 4, y - LOOK.y + 8)
    z += 0.35 * noise.noise(V((x * 0.4, y * 0.4, 3.3)))
    return z
def h_at(x, y):
    z = h_raw(x, y)
    for c, R in ((CAMP, 7), (CLEAR, 11), (TENT, 9)):
        d = math.hypot(x - c.x, y - c.y)
        if d < R + 6:
            z0 = h_raw(c.x, c.y); k = 1 - _sm(R * 0.7, R + 6, d); z = z * (1 - k) + (z0 + 0.12 * noise.noise(V((x, y, 9)))) * k
    return z
SETS = [(CAMP, 6.0), (CLEAR, 10.0)]
def ground_col(x, y, z):
    d = y - shore_y(x); td = trail_d(x, y)
    if d < 1.5: return '#8f8064'   # wet sand
    if d < 20: return '#d8c79a' if d > 4 else '#b8a678'
    if d < 26: k = _sm(20, 26, d); return '#a89060' if k < 0.5 else '#5a4630'
    if td < 1.1: return '#7a5f3e'
    for c, R in SETS:
        if math.hypot(x - c.x, y - c.y) < R * 0.85: return '#6a5236'
    return '#3f3424' if noise.noise(V((x * 0.15, y * 0.15, 2))) > 0 else '#463a22'

def build_terrain():
    step = 1.25; xs = [-150 + i * step for i in range(int(300 / step) + 1)]; ys = [-125 + j * step for j in range(int(250 / step) + 1)]
    verts = []; cols = []
    for y in ys:
        for x in xs:
            z = h_at(x, y); verts.append((x, y, z)); cols.append(hexc(ground_col(x, y, z)))
    nx = len(xs); faces = []
    for j in range(len(ys) - 1):
        for i in range(nx - 1): faces.append([j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i])
    me = bpy.data.meshes.new('terrain'); me.from_pydata(verts, [], faces); me.update()
    ca = me.color_attributes.new('col', 'FLOAT_COLOR', 'POINT')
    for i, c in enumerate(cols): ca.data[i].color = c
    for p in me.polygons: p.use_smooth = True
    o = link(me, name='terrain'); o.data.materials.append(M_GROUND); return o

M_GROUND = mat('ground', '#ffffff', 0.92, bump=0.9, attr='col', noisecol='#c8c0b0', nscale=2.5)
M_SEA = None
def build_sea():
    global M_SEA
    m = bpy.data.materials.new('sea'); m.use_nodes = True; nt = m.node_tree; n = nt.nodes; l = nt.links; n.clear()
    out = n.new('ShaderNodeOutputMaterial'); p = n.new('ShaderNodeBsdfPrincipled'); p.inputs['Roughness'].default_value = 0.08
    at = n.new('ShaderNodeAttribute'); at.attribute_name = 'foam'
    mr = n.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0.3; mr.inputs['From Max'].default_value = 0.8; l.new(at.outputs['Fac'], mr.inputs['Value'])
    mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = hexc('#1d6a78'); mx.inputs[7].default_value = hexc('#eef4f2')
    SEACOL.append(mx.inputs[6]); l.new(mr.outputs['Result'], mx.inputs['Factor']); l.new(mx.outputs[2], p.inputs['Base Color'])
    l.new(_fogwrap(n, l, p.outputs[0], (40, 900)), out.inputs['Surface']); M_SEA = m
    bpy.ops.mesh.primitive_plane_add(size=10, location=(0, -150, 0)); o = bpy.context.object; o.name = 'sea'
    om = o.modifiers.new('ocean', 'OCEAN'); om.geometry_mode = 'GENERATE'; om.size = 1.0; om.spatial_size = 400; om.resolution = 12
    om.repeat_x = 2; om.repeat_y = 2; om.wave_scale = 0.6; om.choppiness = 1.0; om.use_foam = False; om.foam_layer_name = 'foam'; om.foam_coverage = -0.2
    om.time = 1.0; o.data.materials.append(m); return o
SEACOL = []

PLACED = []
def place(kind, x, y, rz=None, s=None, sink=0.05, name=None, idx=None):
    L = PROTO[kind]; me = L[idx if idx is not None else random.randrange(len(L))]
    z = h_at(x, y) - sink
    o = bpy.data.objects.new(name or kind, me); VEGC.objects.link(o)
    o.location = (x, y, z); o.rotation_euler = (0, 0, rz if rz is not None else random.uniform(0, 6.283))
    sc_ = s if s is not None else random.uniform(0.8, 1.2); o.scale = (sc_, sc_, sc_); PLACED.append(o); return o

def keepout(x, y):
    """0 = free, larger = how far inside a protected zone"""
    for c, R in ((CAMP, 5.0), (CLEAR, 9.5), (TENT, 8.5)):
        if math.hypot(x - c.x, y - c.y) < R: return True
    return trail_d(x, y) < 1.3

NEAR = [CAMP, CLEAR, TENT, LOOK, V((-2, -40, 0)), V((-5, -10, 0)), V((6, 10, 0))]
def near(x, y, R=38):
    return min(math.hypot(x - c.x, y - c.y) for c in NEAR) < R or trail_d(x, y) < 16

def scatter():
    random.seed(7)
    def jit(step, x0=-148, x1=148, y0=-120, y1=123):
        y = y0
        while y < y1:
            x = x0
            while x < x1:
                yield x + random.uniform(-step * 0.45, step * 0.45), y + random.uniform(-step * 0.45, step * 0.45)
                x += step
            y += step
    for x, y in jit(8.5):   # canopy trees
        d = y - shore_y(x)
        if d < 26 or keepout(x, y): continue
        if math.hypot(x - CLEAR.x, y - CLEAR.y) < 13 or math.hypot(x - CAMP.x, y - CAMP.y) < 6.5: continue
        if trail_d(x, y) < 3: continue
        place('tree', x, y, s=random.uniform(0.85, 1.25))
    for x, y in jit(5.5):   # palms: coast band + scattered
        d = y - shore_y(x)
        if d < 5 or keepout(x, y): continue
        if d < 40 or (random.random() < 0.25 and near(x, y, 60)):
            if d < 22 and random.random() < 0.55: continue
            o = place('palm', x, y, s=random.uniform(0.9, 1.25))
            if d < 30: o.rotation_euler.z = math.atan2(-1, 0) + random.uniform(-0.8, 0.8)
    for x, y in jit(1.7):   # understory near the sets
        d = y - shore_y(x)
        if d < 24 or not near(x, y) or keepout(x, y): continue
        r = random.random()
        if r < 0.36: place('fern', x, y, s=random.uniform(0.8, 1.4))
        elif r < 0.46: place('bush', x, y, s=random.uniform(0.7, 1.2))
        elif r < 0.53: place('taro', x, y, s=random.uniform(0.8, 1.3))
        elif r < 0.58: place('banana', x, y)
        elif r < 0.61: place('heli', x, y)
        elif r < 0.75: place('grass', x, y)
        elif r < 0.9: place('litter', x, y, s=random.uniform(0.8, 1.5))
    for x, y in jit(9):
        d = y - shore_y(x)
        if d < 24 or not near(x, y) or keepout(x, y): continue
        r = random.random()
        if r < 0.35: place('rock', x, y, s=random.uniform(0.4, 1.2), sink=0.25)
        elif r < 0.55: place('log', x, y, s=random.uniform(0.8, 1.1), sink=0.08)
        elif r < 0.68: place('bamboo', x, y)
    # edges of clearings / camp / trail: dense ferns + litter on the pads
    for c, R in ((CAMP, 5.0), (CLEAR, 9.5)):
        for k in range(int(R * 9)):
            a = random.uniform(0, 6.283); rr = R + random.uniform(-0.6, 1.8); x, y = c.x + rr * math.cos(a), c.y + rr * math.sin(a)
            if trail_d(x, y) < 1.3: continue
            place(random.choice(['fern', 'fern', 'taro', 'bush', 'grass', 'banana']), x, y)
        for k in range(int(R * R * 1.3)):
            a = random.uniform(0, 6.283); rr = R * math.sqrt(random.random()) * 0.95; place('litter', c.x + rr * math.cos(a), c.y + rr * math.sin(a), sink=0.0)
        for k in range(int(R * 3)):
            a = random.uniform(0, 6.283); rr = R * (0.45 + 0.55 * random.random()); place(random.choice(['grass', 'grass', 'rock', 'fern']), c.x + rr * math.cos(a), c.y + rr * math.sin(a), s=random.uniform(0.25, 0.6), sink=0.12)
    for i in range(1200):   # along the trails
        T_ = random.choice([TRAIL, TRAIL, TRAIL2]); k = random.randrange(len(T_) - 1); t = random.random()
        p = T_[k].lerp(T_[k + 1], t); dirv = (T_[k + 1] - T_[k]).normalized(); sd = V((-dirv.y, dirv.x, 0)) * random.choice((-1, 1)) * random.uniform(1.4, 3.0)
        x, y = p.x + sd.x, p.y + sd.y
        if y - shore_y(x) < 24 or keepout(x, y): continue
        place(random.choice(['fern', 'grass', 'litter', 'taro', 'fern', 'bush']), x, y)
    for i in range(300):   # litter on the trail itself
        T_ = random.choice([TRAIL, TRAIL2]); k = random.randrange(len(T_) - 1); p = T_[k].lerp(T_[k + 1], random.random())
        if p.y - shore_y(p.x) < 26: continue
        place('litter', p.x + random.uniform(-0.6, 0.6), p.y + random.uniform(-0.6, 0.6), sink=0.0, s=0.8)
    # beach: driftwood, rocks, grass at the sand edge
    for i in range(160):
        x = random.uniform(-90, 90); d = random.uniform(2, 26); y = shore_y(x) + d
        if keepout(x, y): continue
        r = random.random()
        if r < 0.3: place('rock', x, y, s=random.uniform(0.3, 0.9), sink=0.3)
        elif r < 0.45: place('log', x, y, s=0.7, sink=0.15)
        elif d > 14: place('grass', x, y)
    print('placed', len(PLACED))
