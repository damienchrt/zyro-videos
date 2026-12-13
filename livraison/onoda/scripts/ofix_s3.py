import bpy, json
from bpy_extras.object_utils import world_to_camera_view as w2c
from mathutils import Vector as V
bpy.ops.wm.open_mainfile(filepath='/tmp/on/on.blend'); sc = bpy.context.scene
M = json.load(open('/tmp/on/meta.json')); C = M['C']
hits = set()
for f in (C['s3'], (C['s3'] + C['s4']) // 2, C['s4'] - 1):
    sc.frame_set(f)
    for o in sc.objects:
        if o.type != 'MESH' or max(o.dimensions) > 6: continue
        cs = [w2c(sc, sc.camera, o.matrix_world @ V(c)) for c in o.bound_box]
        if min(c.z for c in cs) <= 0 or min(c.z for c in cs) > 2.9: continue
        if max(c.x for c in cs) < 0 or min(c.x for c in cs) > 1 or max(c.y for c in cs) < 0 or min(c.y for c in cs) > 1: continue
        hits.add(o.name)
print(sorted(hits))
for n in ('rifle.006', 'rifle.007', 'rifle.008'):
    o = sc.objects[n]
    if o.animation_data: o.animation_data_clear()
    o.location.z -= 40
bpy.ops.wm.save_as_mainfile(filepath='/tmp/on/on_s3.blend')
