# helpers for the Onoda scene (exec'd into scene globals)
import bpy, bmesh, math, random
from mathutils import Vector as V, Matrix, noise
def hexc(h, a=1.0):
    h = h.lstrip('#'); r, g, b = (int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return (f(r), f(g), f(b), a)
def _sh(h, f):
    h = h.lstrip('#'); return '#%02x%02x%02x' % tuple(max(0, min(255, int(int(h[i:i+2], 16) * f))) for i in (0, 2, 4))
FOGNODES = []; FOGK = []
MATS = {}
def _fogwrap(n, l, sh, fog):
    cam = n.new('ShaderNodeCameraData'); mr = n.new('ShaderNodeMapRange')
    mr.inputs['From Min'].default_value = fog[0]; mr.inputs['From Max'].default_value = fog[1]; mr.inputs['To Max'].default_value = 0.96
    l.new(cam.outputs['View Distance'], mr.inputs['Value'])
    mul = n.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; mul.inputs[1].default_value = 1.0; FOGK.append(mul.inputs[1])
    l.new(mr.outputs['Result'], mul.inputs[0])
    em = n.new('ShaderNodeEmission'); em.inputs['Color'].default_value = hexc('#9fb0a0'); FOGNODES.append(em.inputs['Color'])
    mx = n.new('ShaderNodeMixShader'); l.new(mul.outputs[0], mx.inputs['Fac']); l.new(sh, mx.inputs[1]); l.new(em.outputs[0], mx.inputs[2])
    return mx.outputs[0]
def mat(name, color, rough=0.6, emit=0.0, metal=0.0, img=None, bump=0.0, fog=(18, 160), var=0.0, trans=0.0, tex_scale=1.0, box=False, noisecol=None, nscale=4.0, attr=None):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; n = nt.nodes; l = nt.links; n.clear()
    out = n.new('ShaderNodeOutputMaterial'); p = n.new('ShaderNodeBsdfPrincipled')
    p.inputs['Base Color'].default_value = hexc(color); p.inputs['Roughness'].default_value = rough; p.inputs['Metallic'].default_value = metal
    col = None
    if img:
        t = n.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(img)
        if box:
            geo = n.new('ShaderNodeNewGeometry'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (tex_scale,) * 3
            l.new(geo.outputs['Position'], mp.inputs['Vector']); l.new(mp.outputs[0], t.inputs['Vector']); t.projection = 'BOX'; t.projection_blend = 0.3
        elif tex_scale != 1.0:
            tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (tex_scale,) * 3
            l.new(tc.outputs['UV'], mp.inputs['Vector']); l.new(mp.outputs[0], t.inputs['Vector'])
        col = t.outputs['Color']
    if attr:
        at = n.new('ShaderNodeAttribute'); at.attribute_name = attr; col = at.outputs['Color']
    if noisecol:
        nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = nscale; nz.inputs['Detail'].default_value = 5
        rp = n.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color = hexc(color); rp.color_ramp.elements[1].color = hexc(noisecol)
        l.new(nz.outputs['Fac'], rp.inputs['Fac'])
        if col is not None:
            mxc = n.new('ShaderNodeMix'); mxc.data_type = 'RGBA'; mxc.blend_type = 'MULTIPLY'; mxc.inputs['Factor'].default_value = 1.0
            l.new(col, mxc.inputs[6]); l.new(rp.outputs['Color'], mxc.inputs[7]); col = mxc.outputs[2]
        else: col = rp.outputs['Color']
    if var:
        oi = n.new('ShaderNodeObjectInfo'); hs = n.new('ShaderNodeHueSaturation')
        mr = n.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = 1 - var; mr.inputs['To Max'].default_value = 1 + var
        l.new(oi.outputs['Random'], mr.inputs['Value']); l.new(mr.outputs[0], hs.inputs['Value'])
        mr2 = n.new('ShaderNodeMapRange'); mr2.inputs['To Min'].default_value = 0.5 - var * 0.12; mr2.inputs['To Max'].default_value = 0.5 + var * 0.12
        l.new(oi.outputs['Random'], mr2.inputs['Value']); l.new(mr2.outputs[0], hs.inputs['Hue'])
        if col is None:
            rgb = n.new('ShaderNodeRGB'); rgb.outputs[0].default_value = hexc(color); col = rgb.outputs[0]
        l.new(col, hs.inputs['Color']); col = hs.outputs[0]
    if col is not None: l.new(col, p.inputs['Base Color'])
    if emit:
        p.inputs['Emission Color'].default_value = hexc(color); p.inputs['Emission Strength'].default_value = emit
    if bump:
        nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 14; bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump
        l.new(nz.outputs['Fac'], bp.inputs['Height']); l.new(bp.outputs['Normal'], p.inputs['Normal'])
    sh = p.outputs[0]
    if trans:
        tr = n.new('ShaderNodeBsdfTranslucent')
        if col is not None: l.new(col, tr.inputs['Color'])
        else: tr.inputs['Color'].default_value = hexc(color)
        mx = n.new('ShaderNodeMixShader'); mx.inputs['Fac'].default_value = trans; l.new(sh, mx.inputs[1]); l.new(tr.outputs[0], mx.inputs[2]); sh = mx.outputs[0]
    if fog: sh = _fogwrap(n, l, sh, fog)
    l.new(sh, out.inputs['Surface']); MATS[name] = (m, p); return m

class MB:
    """mesh builder: accumulate parts with material index"""
    def __init__(s): s.v = []; s.f = []; s.mi = []
    def add(s, verts, faces, mi=0):
        o = len(s.v); s.v += [tuple(x) for x in verts]; s.f += [[i + o for i in fc] for fc in faces]; s.mi += [mi] * len(faces)
    def tube(s, pts, radii, seg=8, mi=0, cap=True):
        """generalized cylinder along a polyline"""
        n = len(pts); verts = []; faces = []
        for i, p in enumerate(pts):
            p = V(p); d = (V(pts[min(i + 1, n - 1)]) - V(pts[max(i - 1, 0)])).normalized()
            a = d.orthogonal().normalized(); b = d.cross(a)
            for k in range(seg):
                t = 2 * math.pi * k / seg; verts.append(p + radii[i] * (math.cos(t) * a + math.sin(t) * b))
        for i in range(n - 1):
            for k in range(seg):
                k2 = (k + 1) % seg; faces.append([i * seg + k, i * seg + k2, (i + 1) * seg + k2, (i + 1) * seg + k])
        if cap: faces.append(list(range(seg))[::-1]); faces.append([(n - 1) * seg + k for k in range(seg)])
        s.add(verts, faces, mi)
    def blob(s, c, r, mi=0, sub=2, sq=(1, 1, 1), rough=0.35, seed=0):
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1.0)
        verts = []
        for vv in bm.verts:
            p = vv.co.copy(); nz = noise.noise(p * 1.7 + V((seed * 3.1, seed * 1.7, seed * 0.3)))
            p = p * (1 + rough * nz); verts.append(V(c) + V((p.x * r * sq[0], p.y * r * sq[1], p.z * r * sq[2])))
        faces = [[vv.index for vv in fc.verts] for fc in bm.faces]; bm.free(); s.add(verts, faces, mi)
    def box(s, c, size, mi=0, rz=0.0):
        R = Matrix.Rotation(rz, 3, 'Z'); hx, hy, hz = [x / 2 for x in size]
        P = [V(c) + R @ V((x, y, z)) for z in (-hz, hz) for y in (-hy, hy) for x in (-hx, hx)]
        s.add(P, [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]], mi)
    def leaf(s, base, d, up, L, W, droop=0.3, mi=0, n=6, fold=0.15, shape='ellipse', curl=0.0):
        """leaf strip from base along direction d, width along side = d x up"""
        d = V(d).normalized(); side = d.cross(V(up)).normalized(); nrm = side.cross(d).normalized()
        verts = []; faces = []
        for i in range(n + 1):
            t = i / n
            if shape == 'ellipse': w = W * math.sin(math.pi * min(1, t * 1.02)) ** 0.8
            elif shape == 'heart': w = W * (math.sin(math.pi * (0.15 + 0.85 * t)) ** 0.7) * (1.15 - 0.4 * t)
            elif shape == 'paddle': w = W * min(1, 4 * t) * (1 - t ** 6)
            elif shape == 'blade': w = W * (1 - t)
            else: w = W * (1 - t)
            p = V(base) + d * (L * t) - nrm * (droop * L * t * t)
            verts += [p + side * w * 0.5 - nrm * fold * w, p, p - side * w * 0.5 - nrm * fold * w + nrm * curl * w * t]
        for i in range(n):
            a = i * 3; faces += [[a, a + 1, a + 4, a + 3], [a + 1, a + 2, a + 5, a + 4]]
        s.add(verts, faces, mi)
    def build(s, name, mats, smooth=True):
        me = bpy.data.meshes.new(name); me.from_pydata([tuple(x) for x in s.v], [], s.f); me.update()
        for m in mats: me.materials.append(m)
        for i, p in enumerate(me.polygons): p.material_index = s.mi[i]; p.use_smooth = smooth
        return me

def link(me, loc=(0, 0, 0), rot=(0, 0, 0), scale=1.0, name=None, coll=None):
    o = bpy.data.objects.new(name or me.name, me); (coll or bpy.context.scene.collection).objects.link(o)
    o.location = loc; o.rotation_euler = rot; o.scale = (scale,) * 3 if not isinstance(scale, tuple) else scale; return o
def put(o, m, smooth=True, parent=None):
    o.data.materials.clear(); o.data.materials.append(m)
    if smooth and hasattr(o.data, 'polygons'):
        for p in o.data.polygons: p.use_smooth = True
    if parent: o.parent = parent
    return o
def applyscale(o):
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
def box(size, loc, m, rot=(0, 0, 0), bevel=0.0, parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object
    o.scale = size; applyscale(o)
    if bevel: b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 2
    return put(o, m, smooth=bool(bevel), parent=parent)
def cyl(r, h, loc, m, rot=(0, 0, 0), v=16, parent=None, r2=None, fill=True):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=h, location=loc, rotation=rot, end_fill_type='NGON' if fill else 'NOTHING')
    else: bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r, radius2=r2, depth=h, location=loc, rotation=rot)
    return put(bpy.context.object, m, parent=parent)
def sph(r, loc, m, scale=(1, 1, 1), parent=None, seg=16):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r, location=loc); o = bpy.context.object; o.scale = scale; return put(o, m, parent=parent)
def plane(sx, sy, loc, m, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = (sx, sy, 1)
    applyscale(o); return put(o, m, smooth=False, parent=parent)
def light(kind, loc, energy, color='#ffffff', size=1.0, rot=(0, 0, 0)):
    d = bpy.data.lights.new('L', kind); d.energy = energy; d.color = hexc(color)[:3]
    if kind == 'AREA': d.size = size
    elif kind in ('POINT', 'SPOT'): d.shadow_soft_size = size
    elif kind == 'SUN': d.angle = 0.03
    o = bpy.data.objects.new('L', d); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = rot; return o
def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def look(pos, tgt, roll=0.0):
    q = (V(tgt) - V(pos)).to_track_quat('-Z', 'Y'); e = q.to_euler()
    if roll: e = (q.to_matrix().to_4x4() @ Matrix.Rotation(roll, 4, 'Z')).to_euler()
    return e
