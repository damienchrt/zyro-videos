import bpy, sys, os, time, json
args = sys.argv[sys.argv.index('--') + 1:]
import os; bpy.ops.wm.open_mainfile(filepath=os.environ.get('BLEND', '/tmp/on/on.blend')); sc = bpy.context.scene
mode = args[0]
if mode == 'preview':
    sc.render.resolution_x, sc.render.resolution_y = int(args[1]), int(args[2]); sc.cycles.samples = 6; os.makedirs('/tmp/on/prev', exist_ok=True)
    for f in args[3:]:
        t = time.time(); sc.frame_set(int(f)); sc.render.filepath = f'/tmp/on/prev/p{int(f):04d}.png'
        bpy.ops.render.render(write_still=True); print('done', f, round(time.time() - t, 1), flush=True)
else:
    sc.render.resolution_x, sc.render.resolution_y = 540, 960; sc.cycles.samples = int(os.environ.get('SAMPLES', 8))
    a, b = int(args[1]), int(args[2]); FD = os.environ.get('FDIR', '/tmp/on/frames'); os.makedirs(FD, exist_ok=True)
    T0 = time.time(); lim = float(args[3]) if len(args) > 3 else 1e9
    M = json.load(open('/tmp/on/meta.json')); ST = set(M['C'].values())
    for f in range(a, b + 1):
        if time.time() - T0 > lim: break
        if f % 2 == 0 and f not in ST: continue
        p = f'{FD}/f{f:04d}.png'
        if os.path.exists(p): continue
        t = time.time(); sc.frame_set(f); sc.render.filepath = p
        bpy.ops.render.render(write_still=True); print('done', f, round(time.time() - t, 1), flush=True)
