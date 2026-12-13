import bpy, math
from mathutils import Vector as V
bpy.ops.wm.open_mainfile(filepath='/tmp/on/on.blend'); sc = bpy.context.scene
cand = [o for o in sc.objects if o.type == 'MESH' and o.data.materials and o.data.materials[0] and 'rope' in o.data.materials[0].name.lower() and max(o.dimensions) > 3.5 and min(o.dimensions) < 0.02]
print([(o.name, tuple(round(x,2) for x in o.dimensions), tuple(round(x,1) for x in o.location)) for o in cand])
r = cand[0]; r.scale = (3.5, 3.5, 1.0)
pole = [o for o in sc.objects if o.type == 'MESH' and o.data.materials and o.data.materials[0] and 'pole' in o.data.materials[0].name.lower()]
pm = pole[0].data.materials[0] if pole else r.data.materials[0]
ax = r.matrix_world.to_3x3() @ V((0, 0, 1)); c = r.matrix_world.translation
for sgn in (-1, 1):
    e = c + ax.normalized() * 1.95 * sgn
    bpy.ops.mesh.primitive_cylinder_add(radius=0.035, depth=e.z + 0.15, location=(e.x, e.y, (e.z + 0.15) / 2 - 0.05), vertices=8)
    p = bpy.context.active_object; p.data.materials.append(pm); p.name = 'ropepole'
    for col in list(p.users_collection): col.objects.unlink(p)
    r.users_collection[0].objects.link(p)
    # copy visibility animation (hidden outside 1974 shots)
    if r.animation_data and r.animation_data.action:
        p.animation_data_create(); p.animation_data.action = r.animation_data.action
print('ok', pm.name)
bpy.ops.wm.save_as_mainfile(filepath='/tmp/on/on_rope.blend')
