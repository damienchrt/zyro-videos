import bpy, os, sys, json
from mathutils import Vector as V
from bpy_extras.object_utils import world_to_camera_view as w2c
bpy.ops.wm.open_mainfile(filepath='/tmp/on/on.blend'); sc = bpy.context.scene
M = json.load(open('/tmp/on/meta.json')); C = M['C']; N = M['N']
A = json.load(open('/tmp/on/anchors.json'))
ORDER = sorted(C, key=lambda k: C[k])
def rng(k):
    i = ORDER.index(k); return C[k], (C[ORDER[i + 1]] - 1 if i + 1 < len(ORDER) else N)
sc.render.film_transparent = True; sc.cycles.samples = 1; sc.cycles.use_denoising = False; sc.cycles.use_adaptive_sampling = False
sc.render.resolution_x, sc.render.resolution_y = 540, 960; sc.render.image_settings.color_mode = 'RGBA'
os.makedirs('/tmp/on/mask', exist_ok=True)
shots = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else [k for k in ORDER if k != 'out']
meshes = [o for o in sc.objects if o.type == 'MESH']
for k in shots:
    a, b = rng(k)
    fs = [f for f in range(a, b + 1) if str(f) in A and A[str(f)]]
    if not fs: continue
    sel = set()
    for f in (fs[0], fs[len(fs) // 2], fs[-1]):
        sc.frame_set(f); cam = sc.camera
        dmin = min(v[0][2] for v in A[str(f)].values() if isinstance(v[0], list)) - 0.25
        for o in meshes:
            if o.name in sel or o.hide_render: continue
            if max(o.dimensions) > 25: continue
            nm = o.name.lower()
            if any(s in nm for s in ('terrain', 'sea', 'ground', 'sky', 'cloud')): continue
            cs = [w2c(sc, cam, o.matrix_world @ V(c)) for c in o.bound_box]
            if min(c.z for c in cs) <= 0 or min(c.z for c in cs) > dmin: continue
            if max(c.x for c in cs) < 0 or min(c.x for c in cs) > 1 or max(c.y for c in cs) < 0 or min(c.y for c in cs) > 1: continue
            sel.add(o.name)
    print(k, len(sel), sorted(sel)[:12], flush=True)
    if not sel: continue
    for o in meshes: o.is_holdout = o.name not in sel
    for f in range(a, b + 1):
        if not (f % 2 == 1 or f == a): continue
        dst = f'/tmp/on/mask/m{f:04d}.png'
        if os.path.exists(dst): continue
        sc.frame_set(f); sc.render.filepath = dst; bpy.ops.render.render(write_still=True)
    print('done', k, flush=True)
