# fast framing check: actors on screen per shot without the full scene
import bpy, sys, json
exec(open('/tmp/on/tools/ohelp.py').read())
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
sc.render.resolution_x, sc.render.resolution_y = 540, 960
exec(open('/tmp/on/tools/obase.py').read())
exec(open('/tmp/on/tools/oshots.py').read())
from bpy_extras.object_utils import world_to_camera_view
cd = bpy.data.cameras.new('c'); cd.sensor_fit = 'VERTICAL'; cam = bpy.data.objects.new('c', cd); sc.collection.objects.link(cam); sc.camera = cam
shots = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ORDER[:-1]
for s in shots:
    for fr in (0.05, 0.95):
        i = ORDER.index(s); e = C[ORDER[i + 1]]; f = int(C[s] + (e - C[s]) * fr)
        p, t, l = cam_at(f); cam.location = p; cam.rotation_euler = look(p, t); cd.lens = l; bpy.context.view_layer.update()
        out = []
        for n in ACT.get(s, {}):
            w = apos(s, n, f)
            a = world_to_camera_view(sc, cam, w); b = world_to_camera_view(sc, cam, w + V((0, 0, 1.72)))
            out.append(f"{n}: x={a.x*1080:.0f} feet={1920*(1-a.y):.0f} h={1920*(b.y-a.y):.0f} d={a.z:.1f}")
        print(s, f, ' | '.join(out))
