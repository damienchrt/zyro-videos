import bpy, json, random, math, sys
from mathutils import Vector as V
from bpy_extras.object_utils import world_to_camera_view as w2c
src = sys.argv[sys.argv.index('--') + 1]; dst = sys.argv[sys.argv.index('--') + 2]; shots = sys.argv[sys.argv.index('--') + 3:]
bpy.ops.wm.open_mainfile(filepath=src); sc = bpy.context.scene
M = json.load(open('/tmp/on/meta.json')); C = M['C']; N = M['N']
exec(open('/tmp/on/tools/ohelp.py').read()); exec(open('/tmp/on/tools/obase.py').read().split('def build_terrain')[0]) if False else None
ACTW = {s: [V(v) for v in d.values()] for s, d in M['ACT'].items()}
ORDER = sorted(C, key=lambda k: C[k])
def meshes(prefix):
    out = []
    for o in sc.objects:
        if o.type == 'MESH' and o.name.split('.')[0] == prefix and o.data not in out: out.append(o.data)
    return out
LIB = {k: meshes(k) for k in ('litter', 'rock', 'grass', 'fern', 'log', 'taro')}
print({k: len(v) for k, v in LIB.items()})
col = bpy.data.collections.new('floorfix'); sc.collection.children.link(col)
rnd = random.Random(11); dg = bpy.context.evaluated_depsgraph_get()
n = 0
for s in shots:
    i = ORDER.index(s); a, b = C[s], C[ORDER[i + 1]] - 1
    cams = []
    for f in (a, (a + b) // 2, b):
        sc.frame_set(f); cams.append(sc.camera.matrix_world.translation.copy())
    sc.frame_set((a + b) // 2); cam = sc.camera; dg = bpy.context.evaluated_depsgraph_get()
    fr = cam.data.view_frame(scene=sc); mw = cam.matrix_world; org = mw.translation
    # view_frame corners: tr, br, bl, tl (camera space)
    tr, br, bl, tl = [mw @ c for c in fr]
    acts = ACTW.get(s, [])
    for vi in range(4):
        for ui in range(9):
            u = (ui + rnd.uniform(0.1, 0.9)) / 9; v = (vi + rnd.uniform(0.1, 0.9)) / 4 * 0.3
            p = bl.lerp(br, u).lerp(tl.lerp(tr, u), v)
            d = (p - org).normalized()
            hit, loc, nor, idx, ob, _ = sc.ray_cast(dg, org, d, distance=40)
            if not hit or nor.z < 0.6: continue
            if any((loc.xy - aw.xy).length < 0.8 for aw in acts): continue
            if min((loc.xy - c.xy).length for c in cams) < 2.2: continue
            side = u < 0.22 or u > 0.78
            if side and rnd.random() < 0.4 and min((loc.xy - c.xy).length for c in cams) > 3.0: kind, sc_ = 'fern', rnd.uniform(0.4, 0.6)
            else: kind, sc_ = rnd.choice(['litter', 'litter', 'rock', 'grass', 'log']), rnd.uniform(0.35, 0.55)
            if kind == 'log': sc_ *= 0.35
            if kind == 'rock': sc_ *= 0.3
            L = LIB.get(kind)
            if not L: continue
            o = bpy.data.objects.new('ff_' + kind, rnd.choice(L)); col.objects.link(o)
            o.location = loc - V((0, 0, 0.03)); o.rotation_euler = (0, 0, rnd.uniform(0, 6.28)); o.scale = (sc_,) * 3; n += 1
    print(s, n, flush=True)
bpy.ops.wm.save_as_mainfile(filepath=dst)
