import bpy, os, sys, json
import os; bpy.ops.wm.open_mainfile(filepath=os.environ.get('BLEND', '/tmp/on/on.blend')); sc = bpy.context.scene
A = json.load(open('/tmp/on/anchors.json'))
a, b = int(sys.argv[-2]), int(sys.argv[-1])
sc.cycles.samples = 1; sc.cycles.use_denoising = False; sc.cycles.use_adaptive_sampling = False
sc.cycles.max_bounces = 0; sc.cycles.transparent_max_bounces = 2
sc.render.resolution_x, sc.render.resolution_y = 270, 480; sc.render.resolution_percentage = 100
sc.view_layers[0].use_pass_z = True
sc.render.image_settings.media_type = 'MULTI_LAYER_IMAGE'; sc.render.image_settings.file_format = 'OPEN_EXR_MULTILAYER'; sc.render.image_settings.color_depth = '32'
os.makedirs('/tmp/on/depth', exist_ok=True)
for f in range(a, b + 1):
    if str(f) not in A or not A[str(f)]: continue
    if not (f % 2 == 1): continue
    dst = f'/tmp/on/depth/d{f:04d}.exr'
    if os.path.exists(dst): continue
    sc.frame_set(f); sc.render.filepath = dst; bpy.ops.render.render(write_still=True)
