import bpy, sys, json
shots = sys.argv[sys.argv.index('--') + 1:]
bpy.ops.wm.open_mainfile(filepath='/tmp/on/on.blend'); sc = bpy.context.scene
exec(open('/tmp/on/tools/ohelp.py').read())
exec(open('/tmp/on/tools/obase.py').read())
exec(open('/tmp/on/tools/oshots.py').read())
CAM = sc.camera; cam_d = CAM.data
for f in range(1, N + 1):
    if shot(f) not in shots: continue
    pos, tgt, lens = cam_at(f)
    CAM.location = pos; CAM.rotation_euler = look(pos, tgt); cam_d.lens = lens
    CAM.keyframe_insert('location', frame=f); CAM.keyframe_insert('rotation_euler', frame=f); cam_d.keyframe_insert('lens', frame=f)
bpy.ops.wm.save_as_mainfile(filepath='/tmp/on/on_cam.blend'); print('saved')
