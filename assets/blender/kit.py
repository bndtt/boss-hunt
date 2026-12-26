"""Sculpting kit. Shapes are written in Roblox axes (x right, y up, facing -z, 1 unit = 1 stud) and exported as Luau mesh data."""
import bpy, bmesh, math, random, base64, struct, pathlib, colorsys
import numpy as np
from mathutils import Vector, Matrix, Quaternion, noise
from mathutils.bvhtree import BVHTree

ROOT = pathlib.Path(__file__).resolve().parents[2]
def B(v): return Vector((v[0], -v[2], v[1]))
def R(v): return (v[0], v[2], -v[1])
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
def mix(a, b, t): t = max(0, min(1, t)); return tuple(x + (y - x) * t for x, y in zip(a, b))
def smooth(a, b, x): t = max(0, min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t)

class Shape:
    """A bmesh in Blender axes with one colour function (called with Roblox-axis position and normal)."""
    pal = None # colours per face: [f(p, n, k)...], chosen by the face layer 'c'; k comes from the vertex layer 'k' (see skin() in moor_kit)
    def __init__(s, bm, color, hard=40): s.bm, s.color, s.hard = bm, color if callable(color) else (lambda p, n, c=(rgb(color) if isinstance(color, str) else color): c), hard

def _bm(): return bmesh.new()
def rot(rx=0, ry=0, rz=0): return Matrix.Rotation(math.radians(ry), 3, 'Y') @ Matrix.Rotation(math.radians(rx), 3, 'X') @ Matrix.Rotation(math.radians(rz), 3, 'Z')
def _outward(bm):
    """Blender's own recalculation now and then turns a closed shape inside out; in Roblox that is a hole. The volume tells."""
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bm.calc_volume(signed=True) < -1e-9: bmesh.ops.reverse_faces(bm, faces=bm.faces)
def _place(bm, fn):
    for v in bm.verts: v.co = B(fn(Vector(v.co)))
    _outward(bm)

def ball(c, r, color, rot_=None, sub=None, hard=60):
    bm = _bm(); big = r if isinstance(r, (int, float)) else max(r); sub = sub or (3 if big > .9 else 2); sub = min(sub, 1 if big < .16 else 2 if big < .9 else 3); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1); r = (r, r, r) if isinstance(r, (int, float)) else r; m = rot_ or Matrix.Identity(3); c = Vector(c)
    _place(bm, lambda v: c + m @ Vector((v.x * r[0], v.y * r[1], v.z * r[2]))); return Shape(bm, color, hard)

def catmull(pts, n):
    P = [Vector(p) for p in pts]; P = [P[0] * 2 - P[1]] + P + [P[-1] * 2 - P[-2]]; out = []
    segs = len(P) - 3
    for i in range(n + 1):
        t = i / n * segs; k = min(int(t), segs - 1); u = t - k; a, b, c, d = P[k:k+4]
        out.append(0.5 * ((2 * b) + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    return out
def lerp_list(vals, t):
    x = t * (len(vals) - 1); i = min(int(x), len(vals) - 2); return vals[i] + (vals[i+1] - vals[i]) * (x - i)

def tube(pts, radii, color, seg=10, n=14, flat=1.0, up=(0, 1, 0), hard=50, twist=0, star=0):
    """Swept tube along a smooth path; flat < 1 squashes it across `up`; star makes a ridged cross-section."""
    path = catmull(pts, n); bm = _bm(); rings = []; upv = Vector(up)
    for i, p in enumerate(path):
        t = (path[min(i+1, n)] - path[max(i-1, 0)]).normalized(); side = t.cross(upv)
        if side.length < 1e-3: side = t.cross(Vector((1, 0, 0.01)))
        side.normalize(); o = side.cross(t).normalized(); r = max(lerp_list(radii, i / n), 0.004); ring = []
        for j in range(seg):
            a = j / seg * math.tau + twist * i / n; k = r * (1 + star * (1 if j % 2 else -1)); ring.append(bm.verts.new(B(p + side * math.cos(a) * k + o * math.sin(a) * k * flat)))
        rings.append(ring)
    for a, b in zip(rings, rings[1:]):
        for j in range(seg): bm.faces.new((a[j], a[(j+1) % seg], b[(j+1) % seg], b[j]))
    bm.faces.new(rings[0]); bm.faces.new(rings[-1]); _outward(bm); return Shape(bm, color, hard)

def lathe(profile, color, seg=20, at=(0, 0, 0), m=None, hard=35, wob=None):
    """profile = [(radius, height)...] spun about y."""
    bm = _bm(); rings = []; m = m or Matrix.Identity(3); at = Vector(at)
    for r, h in profile:
        ring = []
        for j in range(seg):
            a = j / seg * math.tau; k = r * (wob(a, h) if wob else 1); ring.append(bm.verts.new(B(at + m @ Vector((k * math.cos(a), h, k * math.sin(a))))))
        rings.append(ring)
    for a, b in zip(rings, rings[1:]):
        for j in range(seg): bm.faces.new((a[j], a[(j+1) % seg], b[(j+1) % seg], b[j]))
    bm.faces.new(rings[0]); bm.faces.new(rings[-1]); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); _outward(bm); return Shape(bm, color, hard)

def box(c, size, color, m=None, bevel=0.0, taper=1.0, hard=30):
    bm = _bm(); bmesh.ops.create_cube(bm, size=1); m = m or Matrix.Identity(3); c = Vector(c)
    if bevel: bmesh.ops.bevel(bm, geom=list(bm.edges), offset=bevel / max(size), segments=1, affect='EDGES')
    def f(v): k = 1 + (taper - 1) * (v.y + .5); return c + m @ Vector((v.x * size[0] * k, v.y * size[1], v.z * size[2] * k))
    _place(bm, f); return Shape(bm, color, hard)

def rock(c, size, color, seed=0, n=16, m=None, hard=12):
    rnd = random.Random(seed); bm = _bm(); m = m or Matrix.Identity(3); c = Vector(c)
    for _ in range(n):
        v = Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, 1))); k = max(abs(v.x), abs(v.y), abs(v.z)); v = v / k * rnd.uniform(.82, 1); L = v.length; v *= min(1, 1.35 / L)
        bm.verts.new(B(c + m @ Vector((v.x * size[0] / 2, v.y * size[1] / 2, v.z * size[2] / 2))))
    r = bmesh.ops.convex_hull(bm, input=bm.verts); bmesh.ops.delete(bm, geom=[g for g in set(r['geom_interior'] + r['geom_unused']) if isinstance(g, bmesh.types.BMVert)], context='VERTS')
    _outward(bm); return Shape(bm, color, hard)

def plate(outline, thick, color, m=None, at=(0, 0, 0), ridge=0.0, hard=20, center=None):
    """Flat outline in x/y with thickness in z; ridge > 0 lifts the middle into a blade-like spine."""
    bm = _bm(); m = m or Matrix.Identity(3); at = Vector(at); n = len(outline); cx = center or (sum(p[0] for p in outline) / n, sum(p[1] for p in outline) / n)
    e = thick / 2 if not ridge else thick * .12; top = [bm.verts.new(B(at + m @ Vector((x, y, e)))) for x, y in outline]; bot = [bm.verts.new(B(at + m @ Vector((x, y, -e)))) for x, y in outline]
    for i in range(n): bm.faces.new((top[i], top[(i+1) % n], bot[(i+1) % n], bot[i]))
    if ridge:
        for ring, s in ((top, 1), (bot, -1)):
            inner = [bm.verts.new(B(at + m @ Vector((x + (cx[0] - x) * ridge, y + (cx[1] - y) * ridge, s * thick / 2)))) for x, y in outline]
            for i in range(n): bm.faces.new((ring[i], ring[(i+1) % n], inner[(i+1) % n], inner[i]))
            bm.faces.new(inner)
    else: bm.faces.new(top); bm.faces.new(bot)
    bmesh.ops.triangulate(bm, faces=bm.faces); _outward(bm); return Shape(bm, color, hard)

def ring(R_, r, color, at=(0, 0, 0), m=None, seg=20, rs=5, hard=70, squash=1):
    bm = _bm(); m = m or Matrix.Identity(3); at = Vector(at); G = []
    for i in range(seg):
        a = i / seg * math.tau; row = []
        for j in range(rs):
            b = j / rs * math.tau; k = R_ + r * math.cos(b); row.append(bm.verts.new(B(at + m @ Vector((k * math.cos(a), r * math.sin(b) * squash, k * math.sin(a))))))
        G.append(row)
    for i in range(seg):
        for j in range(rs): bm.faces.new((G[i][j], G[(i+1) % seg][j], G[(i+1) % seg][(j+1) % rs], G[i][(j+1) % rs]))
    _outward(bm); return Shape(bm, color, hard)

def _obj(bm, name='t'):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o
def _apply(o, *mods):
    for kind, kw in mods:
        md = o.modifiers.new(kind, kind)
        for k, v in kw.items(): setattr(md, k, v)
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bm = _bm(); bm.from_mesh(me); bpy.data.objects.remove(o); bpy.data.meshes.remove(me); return bm

def blob(shapes, voxel=0.18, tris=900, relax=6, soft=0.35, hard=70):
    """Fuse shapes into one skin; every point takes the colour of the nearest source shape, blended over `soft` studs."""
    joined = _bm(); trees = []
    for s in shapes:
        me = bpy.data.meshes.new('x'); s.bm.to_mesh(me); joined.from_mesh(me); bpy.data.meshes.remove(me); trees.append((BVHTree.FromBMesh(s.bm), s.color))
    bm = _apply(_obj(joined), ('REMESH', dict(mode='VOXEL', voxel_size=voxel)), ('SMOOTH', dict(factor=.5, iterations=relax)))
    cnt = sum(len(f.verts) - 2 for f in bm.faces); bm = _apply(_obj(bm), ('DECIMATE', dict(ratio=min(1, tris / cnt))))
    def color(p, n):
        q = B(p); ds = [(t.find_nearest(q)[3], c) for t, c in trees]; near = min(d for d, _ in ds); w = [max(0, 1 - (d - near) / soft) ** 2 for d, _ in ds]; T = sum(w); out = [0, 0, 0]
        for k, (_, c) in zip(w, ds):
            if k > 0:
                v = c(p, n)
                for i in range(3): out[i] += v[i] * k / T
        return tuple(out)
    return Shape(bm, color, hard)

def mirror(shape):
    bm = shape.bm.copy(); f = shape.color
    for v in bm.verts: v.co.x = -v.co.x
    bmesh.ops.reverse_faces(bm, faces=bm.faces); out = Shape(bm, lambda p, n: f((-p[0], p[1], p[2]), (-n[0], n[1], n[2])), shape.hard); out.pal = shape.pal; return out

class Asset:
    def __init__(s, name): s.name, s.segs, s.order = name, {}, []
    def seg(s, name, pivot, parent=None): s.segs[name] = dict(pivot=pivot, parent=parent, mats={}); s.order.append(name); return s
    def add(s, seg, shape, mat='m'): s.segs[seg]['mats'].setdefault(mat, []).append(shape); return s
    def add2(s, seg, shape, mat='m'):
        """Left and right copies into <seg>L and <seg>R (author the right side, x > 0)."""
        s.add(seg + 'R', shape, mat); s.add(seg + 'L', mirror(shape), mat); return s
    def seg2(s, name, pivot, parent=None):
        pr = parent + 'R' if parent and parent.endswith('*') is False and (parent + 'R') in s.segs else parent
        pl = parent + 'L' if parent and (parent + 'L') in s.segs else parent
        s.seg(name + 'R', pivot, pr); s.seg(name + 'L', (-pivot[0], pivot[1], pivot[2]), pl); return s
    def bake(s, ao=True):
        s.meshes = []
        for sn in s.order:
            for mat, shapes in s.segs[sn]['mats'].items():
                V, F, Q = [], [], []
                for sh in shapes:
                    bm = sh.bm.copy(); bmesh.ops.triangulate(bm, faces=bm.faces); bm.normal_update()
                    sharp = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > math.radians(sh.hard)]
                    if sharp: bmesh.ops.split_edges(bm, edges=sharp)
                    bm.normal_update(); base = len(V); bm.verts.index_update()
                    for v in bm.verts: V.append(R(v.co))
                    fl, kl = (bm.faces.layers.int['c'], bm.verts.layers.float['k']) if sh.pal else (None, None)
                    for f in bm.faces:
                        ids, cols = [], []
                        for v in f.verts:
                            p, n = R(v.co), R(v.normal); c = sh.pal[f[fl]](p, n, v[kl]) if sh.pal else sh.color(p, n)
                            if ao and mat == 'm': k = .80 + .20 * smooth(-.9, .7, n[1]); c = tuple(x * k for x in c)
                            ids.append(base + v.index); cols.append(tuple(int(round(max(0, min(1, x)) * 63)) for x in c))
                        F.append(ids); Q.append(cols)
                    bm.free()
                # A mesh holds 255 colours. With more, all of them get a little coarser, so that a small red strap on a
                # large furry body stays red.
                step = 1
                while len(near := {q: tuple(min(63, int(round(x / step) * step)) for x in q) for f in Q for q in f}) and len(set(near.values())) > 255: step += .5
                pal = sorted(set(near.values())); palI = {q: i for i, q in enumerate(pal)}; C = [[palI[near[q]] for q in f] for f in Q]
                P = np.array(V); lo, hi = P.min(0), P.max(0); s.meshes.append(dict(seg=sn, mat=mat, V=P, F=F, C=C, pal=pal, c=(lo + hi) / 2, size=np.maximum(hi - lo, .02)))
        return s
    def tris(s): return sum(len(m['F']) for m in s.meshes)
    def export(s):
        out = ['return {', '\tsegs = {']
        for n in s.order:
            g = s.segs[n]; out.append('\t\t{ "%s", %s, %.3f, %.3f, %.3f },' % (n, '"%s"' % g['parent'] if g['parent'] else 'false', *g['pivot']))
        out += ['\t},', '\tmeshes = {']; rows = []
        for m in s.meshes:
            q = np.round((m['V'] - m['c']) / (m['size'] / 2) * 32000).astype('<i2').tobytes(); f = np.array(m['F'], '<u2').tobytes(); c = np.array(m['C'], 'u1').tobytes(); p = bytes(x * 4 + 1 if x else 0 for t in m['pal'] for x in t)
            assert len(m['V']) < 65535
            blobd = struct.pack('<HHH', len(m['V']), len(m['F']), len(m['pal'])) + p + q + f + c
            rows.append('\t\t{ "%s", "%s", %.4f, %.4f, %.4f, %.4f, %.4f, %.4f, "%s" },' % (m['seg'], m['mat'], *m['c'], *m['size'], base64.b64encode(blobd).decode()))
        d = ROOT / 'src/client/fx/meshes'
        # not name*: exporting Scarab would delete ScarabSickle
        for old in [d / (s.name + '.luau'), *d.glob(s.name + '_[0-9].luau')]: old.unlink(missing_ok=True)
        files = [[]]
        for r in rows:
            if sum(map(len, files[-1])) + len(r) > 170000: files.append([])
            files[-1].append(r)
        assert len(files) < 10, f'{s.name} needs {len(files)} files; the tools read nine. Make it lighter.'
        (d / (s.name + '.luau')).write_text('\n'.join(out + files[0] + ['\t},', '\tparts = %d,' % len(files), '}', '']))
        for i, fr in enumerate(files[1:], 2): (d / f'{s.name}_{i}.luau').write_text('\n'.join(['return {', '\tmeshes = {'] + fr + ['\t},', '}', '']))
        print(f'{s.name}: {s.tris()} tris, {len(s.meshes)} meshes, {sum(map(len, rows))//1024} KB in {len(files)} file(s)'); return s
    def to_scene(s, at=(0, 0, 0), scale=1, pose=None):
        objs = []
        for m in s.meshes:
            me = bpy.data.meshes.new(s.name); me.from_pydata([tuple(B(np.array(v) * scale + np.array(at))) for v in m['V']], [], m['F']); at_ = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER'); i = 0
            lin = lambda x: x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4
            for cs in m['C']:
                for c in cs: at_.data[i].color = (*[lin(x / 63) for x in m['pal'][c]], 1); i += 1
            for p in me.polygons: p.use_smooth = True
            mt = MATS(m['mat']); me.materials.append(mt); o = bpy.data.objects.new(s.name, me); bpy.context.scene.collection.objects.link(o); objs.append(o)
        return objs

_m = {}
def MATS(k):
    if k in _m: return _m[k]
    mt = bpy.data.materials.new(k); mt.use_nodes = True; mt.use_backface_culling = True; nt = mt.node_tree; b = nt.nodes['Principled BSDF']; a = nt.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; nt.links.new(a.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .55
    if k == 'g': nt.links.new(a.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 2.2
    if k == 'c': b.inputs['Roughness'].default_value = .12
    _m[k] = mt; return mt

def fresh(): bpy.ops.wm.read_factory_settings(use_empty=True); _m.clear()
def render(path, cam, look, ortho=None, lens=50, size=(1400, 900), bg=(.10, .11, .18), ground=True):
    sc = bpy.context.scene; sc.render.engine = 'BLENDER_EEVEE'; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (*bg, 1); w.node_tree.nodes['Background'].inputs[1].default_value = 1.6
    for d, e, col in (((-.5, .9, -.7), 3.2, (1, .95, .88)), ((.9, .3, .5), 1.6, (.5, .65, 1))):
        L = bpy.data.lights.new('s', 'SUN'); L.energy = e; L.color = col; o = bpy.data.objects.new('s', L); sc.collection.objects.link(o); o.rotation_euler = B(d).to_track_quat('Z', 'Y').to_euler()
    if ground:
        bm = _bm(); bmesh.ops.create_grid(bm, size=300); g = _obj(bm, 'g'); mt = bpy.data.materials.new('gr'); mt.use_nodes = True; mt.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.05, .055, .09, 1); g.data.materials.append(mt); g.location.z = -.02
    C = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', C); sc.collection.objects.link(co); sc.camera = co; co.location = B(cam); co.rotation_euler = (B(look) - B(cam)).to_track_quat('-Z', 'Y').to_euler(); C.lens = lens; C.clip_end = 6000
    if ortho: C.type = 'ORTHO'; C.ortho_scale = ortho
    sc.render.resolution_x, sc.render.resolution_y = size; sc.view_settings.view_transform = 'Standard'; sc.render.filepath = str(path); bpy.ops.render.render(write_still=True)
