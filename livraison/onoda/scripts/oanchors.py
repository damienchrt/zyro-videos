import bpy, json, math, sys
from mathutils import Vector as V
from bpy_extras.object_utils import world_to_camera_view
bpy.ops.wm.open_mainfile(filepath='/tmp/on/on.blend'); sc = bpy.context.scene
exec(open('/tmp/on/tools/ohelp.py').read())
exec(open('/tmp/on/tools/obase.py').read())
M = json.load(open('/tmp/on/meta.json')); C = M['C']; N = M['N']; ACT = {s: {k: V(v) for k, v in d.items()} for s, d in M['ACT'].items()}
ORDER = sorted(C, key=lambda k: C[k])
def shot(f):
    cur = ORDER[0]
    for k in ORDER:
        if C[k] <= f: cur = k
    return cur
def u(f, k):
    i = ORDER.index(k); e = C[ORDER[i + 1]] if i + 1 < len(ORDER) else N + 1
    return (f - C[k]) / max(1, e - C[k])
exec(open('/tmp/on/tools/oshots.py').read())
def pos(s, n, f): return apos(s, n, f)
def P(w):
    p = world_to_camera_view(sc, sc.camera, w); return [round(p.x * 1080, 1), round((1 - p.y) * 1920, 1), round(p.z, 3)]
out = {}
for f in range(1, N + 1):
    s = shot(f)
    if s not in ACT: continue
    sc.frame_set(f); a = {}
    for n in ACT[s]:
        w = pos(s, n, f); a[n] = [P(w), P(w + V((0, 0, 1.72)))]
    # extra points
    if s in ('s9', 's10', 's8'): a['fire'] = P(V(M['FIRE_C']) + V((0, 0, 0.4)))
    if s in ('s11', 's11b', 's12'): a['fire'] = P(V(M['FIRE_S']) + V((0, 0, 0.4)))
    out[f] = a
json.dump(out, open('/tmp/on/anchors.json', 'w'))
for f in (74, 160, 230, 376, 464, 543, 628, 706, 752, 786, 849, 938, 1012, 1084, 1146, 1205, 1282, 1360, 1441, 1543):
    print(f, shot(f), json.dumps(out.get(f))[:300])
