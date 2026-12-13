# Hiroo Onoda : full 3D scene (Blender bpy + Cycles CPU)
import bpy, sys, json, time
exec(open('/tmp/on/tools/ohelp.py').read())
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 8; sc.cycles.use_denoising = True; sc.cycles.use_adaptive_sampling = True
sc.cycles.max_bounces = 3; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 1; sc.cycles.transmission_bounces = 2; sc.cycles.transparent_max_bounces = 4
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Base Contrast'
sc.render.use_persistent_data = True
VEGC = bpy.data.collections.new('veg'); sc.collection.children.link(VEGC)
exec(open('/tmp/on/tools/oveg.py').read())
exec(open('/tmp/on/tools/obase.py').read())
exec(open('/tmp/on/tools/oset.py').read())
exec(open('/tmp/on/tools/oshots.py').read())
sc.render.resolution_x, sc.render.resolution_y = 540, 960; sc.render.fps = FPS; sc.frame_start, sc.frame_end = 1, N
random.seed(5)
make_protos(); TERR = build_terrain(); SEA = build_sea(); scatter()
RIFLE = rifle_mesh()

# ================= sets =================
BARGE_P = V((0.0, shore_y(0) - 1.0, -0.2)); barge(BARGE_P)
# beach supplies
for k in range(7): crate(G(3.2 + (k % 3) * 0.85, -90.5 - (k // 3) * 0.7), 0.05 * k)
for k in range(3): crate(G(3.6 + k * 0.8, -90.6, 0.55), 0.1 * k, (0.7, 0.5, 0.45))
for k in range(5): drum(G(-3.5 - k * 0.65, -89.5 - (k % 2) * 0.5))
drum(G(-2.6, -92.0), lying=True, rz=0.4); drum(G(-6.0, -91.0), lying=True, rz=1.2)
sandbags(V((-9, -84, 0)), V((-4, -82.5, 0))); sandbags(V((6.5, -83, 0)), V((10, -84.5, 0)), 2)
rifle_stack(G(-1.5, -88.0)); rifle_stack(G(-6.2, -86.8))
for (x, y, r) in ((-12, -80.5, 0.2), (-6.5, -79.5, -0.1), (22, -81.5, 0.3)): ridge_tent(G(x, y), r)
CT_P, CT_LAMP = command_tent(V((TENT.x, TENT.y, 0)), -math.pi / 2)
# more supplies around the ramp, in the S2 frame
for k, (dx, dy) in enumerate(((-2.6, 3.0), (-3.3, 3.6), (2.4, 3.4), (2.9, 4.4), (-2.2, 5.2))):
    crate(G(dx, shore_y(0) + dy), 0.3 * k, (0.75, 0.55, 0.5))
for k, (dx, dy) in enumerate(((3.6, 2.6), (4.2, 3.0), (-4.2, 4.4))): drum(G(dx, shore_y(0) + dy))
drum(G(1.9, shore_y(0) + 5.6), lying=True, rz=0.8)
sandbags(V((-5.5, shore_y(0) + 6.5, 0)), V((-2.6, shore_y(0) + 7.6, 0)), 2)
for k in range(3): reg(cyl(0.05, 2.2, G(-6 + k * 0.3, shore_y(0) + 8.0, 1.1), M_POLE, rot=(0.1 * k, 0.15, 0), v=6))
# second barge further along the beach, distant transport ship, clouds
B2 = barge(V((-15.0, shore_y(-15) - 1.4, -0.2))); B2.rotation_euler = (0, 0, 0.18)
M_SHIP = mat('shipfar', '#5a646c', 0.6, fog=(40, 900))
reg(box((60, 9, 7), V((-60, -330, 2.5)), M_SHIP)); reg(box((14, 7, 6), V((-62, -330, 8.5)), M_SHIP)); reg(cyl(1.6, 9, V((-56, -330, 14)), M_SHIP))
reg(box((4, 4, 10), V((-80, -330, 9)), M_SHIP)); reg(box((4, 4, 8), V((-38, -330, 8)), M_SHIP))
M_CLOUD = mat('cloud', '#ffffff', 0.9, emit=0.6, fog=(200, 3000), trans=0.3)
random.seed(21)
for k in range(26):
    cb = MB(); c0 = V((random.uniform(-400, 400), random.uniform(-700, -250), random.uniform(60, 160)))
    for j in range(5): cb.blob(c0 + V((random.uniform(-30, 30), random.uniform(-10, 10), random.uniform(-4, 6))), random.uniform(12, 22), 0, 2, (1.6, 1, 0.55), 0.35, k * 9 + j)
    reg(link(cb.build(f'cloud{k}', [M_CLOUD]), (0, 0, 0)))
# landing marks: footprints as small dark dents on sand along the path
M_PRINT = mat('print', '#a8966c', 0.95)
for k in range(40):
    x = 1.0 + 0.3 * math.sin(k) + random.uniform(-1.5, 1.5); y = shore_y(0) + 1.5 + k * 0.35
    reg(sph(0.09, G(x, y, -0.03), M_PRINT, scale=(0.7, 1.4, 0.3), seg=8))
# lookout rocks
for k, (dx, dy, sc_) in enumerate(((3.2, -1.0, 1.1), (4.6, 0.8, 0.8), (-3.6, -2.6, 0.9), (2.4, -3.6, 0.7), (6.0, -2.4, 1.3), (-1.8, -4.2, 0.6), (5.0, 3.0, 1.0))):
    o = link(PROTO['rock'][k % 6], G(LOOK.x + dx, LOOK.y + dy, -0.35), (0, 0, random.uniform(0, 6)), sc_); reg(o)
for k in range(14):   # grass tufts and low ferns on the lookout top
    a = random.uniform(0, 6.283); r = random.uniform(1.0, 6.5); x, y = LOOK.x + r * math.cos(a), LOOK.y - 1.5 + r * math.sin(a)
    o = link(PROTO['grass' if k % 3 else 'fern'][k % 5], G(x, y), (0, 0, a), 0.8); reg(o)
# camp
CAMP_RZ = math.radians(200)
CP = lean_to(V((CAMP.x, CAMP.y, 0)), CAMP_RZ)
FIRE_C = CP(0.9, 3.0, 0); EM_C, FL_C = campfire(FIRE_C); tripod_pot(FIRE_C)
for (dx, dy, r) in ((-1.3, -0.2, 1.4), (1.4, 0.3, 1.7)):   # log seats
    o = link(PROTO['log'][0], CP(0.9 + dx, 3.0 + dy, -0.05), (0, 0, CAMP_RZ + r), (0.35, 0.55, 0.6)); reg(o)
FIRELIGHT_C = light('POINT', FIRE_C + V((0, 0, 0.6)), 0, '#ff8a3a', 0.15)
CAMPFILL = light('AREA', CP(0.6, 2.6, 2.6), 0, '#e8f0e0', 3.0, rot=(math.radians(20), 0, CAMP_RZ + math.pi))
# clearing (1945 leaflets, 1974 Suzuki camp)
SUZ = G(CLEAR.x - 1.5, CLEAR.y + 2.5); TENT74 = dome_tent(SUZ + V((0, 0, -0.02)), math.radians(-60))
FIRE_S = G(CLEAR.x + 0.6, CLEAR.y + 0.2); EM_S, FL_S = campfire(FIRE_S, big=0.8)
FIRELIGHT_S = light('POINT', FIRE_S + V((0, 0, 0.5)), 0, '#ff9a4a', 0.15)
S74 = [TENT74, EM_S] + FL_S
for (dx, dy, m, s) in ((-0.4, 1.0, M_NYLB, (0.32, 0.22, 0.48)), (0.5, 1.7, M_BAG, (0.9, 0.3, 0.22))):
    S74.append(reg(box(s, G(SUZ.x + dx + 1.3, SUZ.y + dy - 1.0, s[2] / 2), m, bevel=0.06)))
S74.append(reg(cyl(0.09, 0.12, G(FIRE_S.x - 0.6, FIRE_S.y + 0.3, 0.06), M_STEELG)))              # stove
S74.append(reg(cyl(0.08, 0.14, G(FIRE_S.x - 0.6, FIRE_S.y + 0.3, 0.19), M_WATERS)))              # kettle
for k in range(3):   # camera tripod
    a = k * 2.094; base = G(CLEAR.x + 2.6 + 0.35 * math.cos(a), CLEAR.y + 2.0 + 0.35 * math.sin(a)); top = G(CLEAR.x + 2.6, CLEAR.y + 2.0, 1.3); d = top - base
    S74.append(reg(cyl(0.012, d.length, (top + base) / 2, M_BLACK, rot=d.to_track_quat('Z', 'Y').to_euler(), v=5)))
S74.append(reg(box((0.14, 0.08, 0.1), G(CLEAR.x + 2.6, CLEAR.y + 2.0, 1.36), M_BLACK, bevel=0.01)))
S74.append(reg(cyl(0.004, 4.0, G(SUZ.x + 1.2, SUZ.y - 1.5, 1.0), M_ROPE, rot=(0, math.pi / 2, 0.3), v=4)))
S74.append(reg(box((0.5, 0.02, 0.35), G(SUZ.x + 1.6, SUZ.y - 1.4, 0.9), M_CLOTHB, rot=(0, 0, 0.3))))
LEAF_ME = leaflet_mesh(); LEAFS = []
for k in range(80):
    o = link(LEAF_ME, (0, 0, -60), name=f'leaflet{k}'); LEAFS.append(o)
PLANE = link(plane_mesh(), (0, 0, -80), name='plane')

cam_d = bpy.data.cameras.new('cam'); cam_d.lens = 24; cam_d.clip_start = 0.05; cam_d.clip_end = 3000; cam_d.sensor_fit = 'VERTICAL'
CAM = bpy.data.objects.new('CAM', cam_d); sc.collection.objects.link(CAM); sc.camera = CAM
# clear vegetation that would block camera or actors (keep deliberate foreground ferns for S7)
KEEP_FG = []
paths = [cam_at(f)[0] for f in range(1, N + 1, 3)]
actors = [p for s in ACT.values() for p in s.values()] + [apos(s_, n_, f_) for s_ in ('s2', 's11b', 's13') for n_ in ACT[s_] for f_ in range(C[s_], C[ORDER[ORDER.index(s_) + 1]], 6)]
rm = 0
for o in list(VEGC.objects):
    q = o.location; big = o.data.name.startswith(('tree', 'palm', 'bamboo'))
    rad = 0.9 if not big else 1.6
    hit = any((V((q.x, q.y, 0)) - V((c.x, c.y, 0))).length < rad and c.z - q.z < (25 if big else 2.2) for c in paths)
    hit = hit or any((V((q.x, q.y, 0)) - V((a.x, a.y, 0))).length < (0.75 if not big else 1.3) for a in actors)
    if hit: bpy.data.objects.remove(o); rm += 1
print('veg removed', rm)
def seg2(p, a, b):
    ab = b - a; t = max(0, min(1, (p - a).dot(ab) / max(1e-6, ab.length_squared))); return (p - (a + ab * t)).length, t
rm2 = 0
for f in range(1, N + 1, 4):
    s_ = shot(f); cp = cam_at(f)[0]
    for a in [apos(s_, n_, f) for n_ in ACT.get(s_, {})]:
        for o in list(VEGC.objects):
            q = o.location; big = o.data.name.startswith(('tree', 'palm', 'bamboo'))
            d, t = seg2(V((q.x, q.y, 0)), V((cp.x, cp.y, 0)), V((a.x, a.y, 0)))
            if 0.02 < t < 0.98 and d < (0.75 if not big else 1.1):
                bpy.data.objects.remove(o); rm2 += 1
    for o in list(VEGC.objects):
        q = o.location
        big = o.data.name.startswith(('tree', 'palm', 'bamboo'))
        if (V((q.x, q.y, 0)) - V((cp.x, cp.y, 0))).length < (2.0 if not big else 1.6): bpy.data.objects.remove(o); rm2 += 1
for o in list(VEGC.objects):
    q = o.location
    if math.hypot(q.x - LOOK.x, q.y - (LOOK.y - 1.5)) < 8.0: bpy.data.objects.remove(o); rm2 += 1
for f in range(C['s13'], C['s14'], 3):
    cp = cam_at(f)[0]
    for o in list(VEGC.objects):
        q = o.location
        if (V((q.x, q.y, 0)) - V((cp.x, cp.y, 0))).length < 3.2 and not o.data.name.startswith(('tree', 'palm')): bpy.data.objects.remove(o); rm2 += 1
print('LOS removed', rm2)
# deliberate foreground ferns for the hiding shot
a7 = ACT['s7']['onoda']; 
for k, (dx, dy) in enumerate(((1.1, -0.6), (1.3, 0.2), (0.9, -1.1), (1.6, -0.2), (1.2, 0.7))):
    o = place('fern', a7.x + dx, a7.y + dy, s=1.5, name=f'fg7_{k}', idx=k % 6); KEEP_FG.append(o.name)
o = place('taro', a7.x + 1.5, a7.y - 0.4, s=1.3, name='fg7_t', idx=1); KEEP_FG.append(o.name)

# ================= world / lights =================
SUN = light('SUN', (0, 0, 50), 4.0, '#fff1d6', rot=(math.radians(40), math.radians(15), math.radians(30)))
wd = bpy.data.worlds.new('W'); sc.world = wd; wd.use_nodes = True; wn = wd.node_tree.nodes; wl = wd.node_tree.links
bg = wn['Background']; tc = wn.new('ShaderNodeTexCoord'); sep = wn.new('ShaderNodeSeparateXYZ'); wl.new(tc.outputs['Generated'], sep.inputs[0])
mr = wn.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0.0; mr.inputs['From Max'].default_value = 0.6; wl.new(sep.outputs['Z'], mr.inputs['Value'])
mx = wn.new('ShaderNodeMix'); mx.data_type = 'RGBA'; wl.new(mr.outputs['Result'], mx.inputs['Factor']); wl.new(mx.outputs[2], bg.inputs['Color'])
HOR, ZEN = mx.inputs[6], mx.inputs[7]
MODES = {   # fog colour, fog factor, horizon, zenith, world strength, sun strength, sun colour, sun elevation
 'jungle': ('#a9baa2', 0.9, '#cfe0e6', '#6f9cc8', 2.6, 5.0, '#fff0d0', 58),
 'mist':   ('#b8c6b4', 1.0, '#d8e2e0', '#8eaec8', 2.6, 4.0, '#fff2dc', 40),
 'beach':  ('#c8dbe6', 0.35, '#e8f0f2', '#4f8ccc', 1.2, 4.6, '#fff4dc', 48),
 'tent':   ('#c8d4d0', 0.6, '#e8f0f2', '#4f8ccc', 1.3, 4.0, '#fff2d8', 50),
 'dusk':   ('#d89a70', 0.7, '#f6a860', '#3c4a7a', 1.8, 3.6, '#ff9a50', 9),
 'night':  ('#1a2440', 1.0, '#2c3c66', '#0e1830', 1.0, 0.8, '#8fa6d6', 40),
 'rain':   ('#1c2534', 1.0, '#2a3444', '#121822', 0.6, 0.35, '#8fa6d6', 40),
}
def mode(f):
    s = shot(f)
    if s == 's1': return 'mist'
    if s in ('s2', 's2b'): return 'beach'
    if s == 's3': return 'tent'
    if s in ('s4', 's15'): return 'dusk'
    if s == 's9': return 'night'
    if s == 's10': return 'rain'
    if s == 's8':
        k = u(f, 's8'); ph = int(k * 8) % 4; return ['jungle', 'dusk', 'night', 'mist'][ph]
    return 'jungle'
def leaf_pos(i, f):
    rnd = random.Random(i * 31); x0 = CLEAR.x + rnd.uniform(-7, 7); y0 = CLEAR.y + rnd.uniform(-7, 5)
    t0 = C['s5'] + 25 + rnd.uniform(0, 40); fall = 3.2 * FPS
    zg = gz(x0, y0) + 0.02
    if f < t0: return None
    k = (f - t0) / fall
    if k >= 1: return V((x0, y0, zg)), (rnd.uniform(-.1, .1), rnd.uniform(-.1, .1), rnd.uniform(0, 6))
    z = zg + 16 * (1 - k); sw = math.sin((f - t0) * 0.25 + i)
    return V((x0 + 0.6 * sw, y0 + 0.4 * math.cos((f - t0) * 0.2 + i), z)), (0.9 * sw, 0.6 * math.cos((f - t0) * 0.3 + i), (f - t0) * 0.08 + i)

for f in range(1, N + 1):
    pos, tgt, lens = cam_at(f); s = shot(f); t = (f - 1) / FPS
    CAM.location = pos; CAM.rotation_euler = look(pos, tgt); cam_d.lens = lens
    CAM.keyframe_insert('location', frame=f); CAM.keyframe_insert('rotation_euler', frame=f); cam_d.keyframe_insert('lens', frame=f)
    md = MODES[mode(f)]
    for n_ in FOGNODES: n_.default_value = hexc(md[0]); n_.keyframe_insert('default_value', frame=f)
    for n_ in FOGK: n_.default_value = md[1]; n_.keyframe_insert('default_value', frame=f)
    HOR.default_value = hexc(md[2]); ZEN.default_value = hexc(md[3]); HOR.keyframe_insert('default_value', frame=f); ZEN.keyframe_insert('default_value', frame=f)
    bg.inputs['Strength'].default_value = md[4]; bg.inputs['Strength'].keyframe_insert('default_value', frame=f)
    SUN.data.energy = md[5]; SUN.data.color = hexc(md[6])[:3]; SUN.data.keyframe_insert('energy', frame=f); SUN.data.keyframe_insert('color', frame=f)
    az = math.radians(200 if mode(f) == 'dusk' else 30); el = math.radians(md[7])
    SUN.rotation_euler = (math.pi / 2 - el, 0, az); SUN.keyframe_insert('rotation_euler', frame=f)
    SEACOL[0].default_value = hexc('#1d5a6a' if mode(f) in ('beach', 'tent') else '#2a3c52'); SEACOL[0].keyframe_insert('default_value', frame=f)
    # camp fire : lit at night / time-lapse night phases
    lit_c = s in ('s9', 's10') or (s == 's8' and mode(f) in ('night', 'dusk'))
    fl = 1 + 0.18 * math.sin(f * 1.9) + 0.1 * math.sin(f * 3.7)
    FIRELIGHT_C.data.energy = (160 if s != 's10' else 90) * fl if lit_c else 0; FIRELIGHT_C.data.keyframe_insert('energy', frame=f)
    for i, o in enumerate(FL_C):
        o.scale = (1, 1, fl * (0.8 + 0.2 * i)) if lit_c else (0.001,) * 3; o.keyframe_insert('scale', frame=f)
    CAMPFILL.data.energy = 160 if s in ('s7b',) or (s == 's8' and mode(f) in ('jungle', 'mist')) else (25 if s in ('s9', 's8') else 0); CAMPFILL.data.keyframe_insert('energy', frame=f)
    lit_s = s in ('s11', 's11b', 's12')
    FIRELIGHT_S.data.energy = 60 * fl if lit_s else 0; FIRELIGHT_S.data.keyframe_insert('energy', frame=f)
    show74 = s in ('s11', 's11b', 's12', 's14', 's16')
    for o in S74:
        if o in FL_S: o.scale = (1, 1, fl) if lit_s else (0.001,) * 3; o.keyframe_insert('scale', frame=f)
        o.hide_render = not show74; o.keyframe_insert('hide_render', frame=f)
    CT_LAMP.data.energy = 35 if s == 's3' else 0; CT_LAMP.data.keyframe_insert('energy', frame=f)
    # leaflets
    for i, o in enumerate(LEAFS):
        r = leaf_pos(i, f) if s in ('s5', 's6') else None
        if r is None: o.location = (0, 0, -60)
        else: o.location, o.rotation_euler = r[0], r[1]
        o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
    # plane overhead at the start of S5
    if s == 's5':
        k = (f - C['s5']) / 60.0; PLANE.location = CLEAR + V((-70 + 120 * k, 4, 42)); PLANE.rotation_euler = (0.08, 0, 0)
    else: PLANE.location = (0, 0, -80)
    PLANE.keyframe_insert('location', frame=f); PLANE.keyframe_insert('rotation_euler', frame=f)
    SEA.modifiers['ocean'].time = 1.0 + t * 0.6; SEA.modifiers['ocean'].keyframe_insert('time', frame=f)

def all_constant(idb):
    ad = getattr(idb, 'animation_data', None)
    if ad and ad.action:
        for layer in getattr(ad.action, 'layers', []):
            for strip in layer.strips:
                for cb in strip.channelbags:
                    for fc in cb.fcurves:
                        if 'time' in fc.data_path: continue
                        for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
for idb in list(bpy.data.objects) + list(bpy.data.cameras) + list(bpy.data.lights) + list(bpy.data.materials) + [wd]:
    try: all_constant(idb)
    except Exception as ex: print('interp', idb.name, ex)
    nt = getattr(idb, 'node_tree', None)
    if nt is not None:
        try: all_constant(nt)
        except Exception as ex: print('interp nt', idb.name, ex)
meta = dict(C=C, N=N, ACT={s: {k: list(v) for k, v in d.items()} for s, d in ACT.items()}, KEEP_FG=KEEP_FG,
            FIRE_C=list(FIRE_C), FIRE_S=list(FIRE_S), CLEAR=list(CLEAR), CAMP=list(CAMP), LOOK=list(LOOK),
            TRAIL=[list(p) for p in TRAIL], CAMP_RZ=CAMP_RZ)
json.dump(meta, open('/tmp/on/meta.json', 'w'))
bpy.ops.wm.save_as_mainfile(filepath='/tmp/on/on.blend'); print('saved')
