"""Helpers for the world bosses: jagged fur bands, marks painted onto a curved surface, shrine rope and paper streamers."""
from kit import *

def shade(lo, hi, k=.5): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .5 + k * n[1] - .12 * n[2])
def _finish(bm, color, hard): bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return Shape(bm, color, hard)

class Limb:
    """A smooth path with a thickness; u runs from 0 to 1. Pieces cut from the same limb always fit together."""
    def __init__(s, pts, radii, up=(0, 0, 1), flat=1.0, seg=10):
        s.path, s.radii, s.up, s.flat, s.seg = catmull(pts, 96), radii, Vector(up), flat, seg
    def pos(s, u): x = max(0, min(1, u)) * 96; i = min(int(x), 95); return s.path[i].lerp(s.path[i + 1], x - i)
    def r(s, u): return max(lerp_list(s.radii, max(0, min(1, u))), .02)
    def frame(s, u):
        t = (s.pos(u + .02) - s.pos(u - .02)).normalized(); side = t.cross(s.up).normalized(); return t, side, side.cross(t).normalized()
    def at(s, u, j, k):
        _, side, o = s.frame(u); a = (j + .5) / s.seg * math.tau; r = s.r(u) * k; return s.pos(u) + side * math.cos(a) * r + o * math.sin(a) * r * s.flat
    def band(s, u0, u1, color, n=5, zig=0.0, lip=1.07, start=False, hard=60):
        """The stretch u0..u1. zig > 0 starts it with pointed teeth that lie over the piece before."""
        rows = []; z = lambda j: zig if (j // 1) % 2 else -zig
        if zig: rows += [[s.at(u0 + z(j), j, .82) for j in range(s.seg)], [s.at(u0 + z(j), j, lip) for j in range(s.seg)]]; a = u0 + zig * 1.25
        elif start: rows += [[s.at(u0, j, 1) for j in range(s.seg)]]; a = u0
        else: rows += [[s.at(u0, j, .55) for j in range(s.seg)], [s.at(u0 + .012, j, .86) for j in range(s.seg)]]; a = u0 + .04
        for i in range(n + 1): u = a + (u1 - a) * i / n; rows.append([s.at(u, j, 1 + (lip - 1) * (1 - i / n) * (zig > 0)) for j in range(s.seg)])
        if u1 < 1: rows.append([s.at(u1 + .015, j, .7) for j in range(s.seg)])
        bm = bmesh.new(); V = [[bm.verts.new(B(p)) for p in row] for row in rows]
        for a_, b_ in zip(V, V[1:]):
            for j in range(s.seg): bm.faces.new((a_[j], a_[(j + 1) % s.seg], b_[(j + 1) % s.seg], b_[j]))
        bm.faces.new(V[0]); bm.faces.new(V[-1]); return _finish(bm, color, hard)
    def tuft(s, u, sgn, reach, out, r, color, z=0.0):
        """A lock of fur that leaves the limb at u and ends `out` studs outside it."""
        t, side, o = s.frame(u); t2, side2, _ = s.frame(min(1, u + reach)); p0 = s.pos(u) + side * sgn * s.r(u) * .55 + o * z; p1 = s.pos(u + reach) + side2 * sgn * (s.r(u + reach) + out) + o * z
        return tube([p0, (p0 + p1) / 2 + side * sgn * out * .35, p1], [r, r * .8, .02], color, 6, 5, .6, tuple(s.up), 55)

def tree_of(*shapes):
    bm = bmesh.new()
    for sh in shapes: me = bpy.data.meshes.new('x'); sh.bm.to_mesh(me); bm.from_mesh(me); bpy.data.meshes.remove(me)
    return BVHTree.FromBMesh(bm)

class Look:
    """A direction to paint from: yaw turns to the side (positive = the x > 0 cheek), pitch looks from above."""
    def __init__(s, at, yaw=0, pitch=0):
        y, p = math.radians(yaw), math.radians(pitch); s.at = Vector(at); s.d = -Vector((math.sin(y) * math.cos(p), math.sin(p), -math.cos(y) * math.cos(p))); s.u = Vector((math.cos(y), 0, math.sin(y))); s.v = s.u.cross(s.d).normalized()
        if s.v.y < 0: s.v = -s.v
    def hit(s, tree, a, b):
        o = s.at + s.u * a + s.v * b; h = tree.ray_cast(B(o - s.d * 40), B(s.d).normalized(), 80)
        return Vector(R(h[0])) if h[0] else Vector(R(tree.find_nearest(B(o))[0]))

def _paint(bm, flat, look, tree, lift, color):
    """Lay a flat sheet (x, y = look axes) onto the surface, with a skirt that sinks into it."""
    top = {}
    for v in flat.verts: top[v] = bm.verts.new(B(look.hit(tree, v.co.x, v.co.y) - look.d * lift))
    low = {}
    for f in flat.faces:
        w = [top[v] for v in f.verts]; nf = bm.faces.new(w); nf.normal_update()
        if nf.normal.dot(B(look.d)) > 0: nf.normal_flip()
    for e in flat.edges:
        if len(e.link_faces) == 1:
            for v in e.verts:
                if v not in low: low[v] = bm.verts.new(top[v].co + B(look.d) * (lift + .3))
            a, b = e.verts; nf = bm.faces.new((top[a], top[b], low[b], low[a])); nf.normal_update(); mid = e.link_faces[0].calc_center_median(); m2 = (a.co + b.co) / 2 - mid
            if nf.normal.dot(B(look.u * m2.x + look.v * m2.y)) < 0: nf.normal_flip()
    return Shape(bm, color, 45)
def paint(outline, look, tree, color, lift=.12, fine=1.0):
    flat = bmesh.new(); flat.faces.new([flat.verts.new((x, y, 0)) for x, y in outline]); bmesh.ops.triangulate(flat, faces=flat.faces)
    for _ in range(4):
        long_ = [e for e in flat.edges if e.calc_length() > fine]
        if not long_: break
        bmesh.ops.subdivide_edges(flat, edges=long_, cuts=1); bmesh.ops.triangulate(flat, faces=flat.faces)
    return _paint(bmesh.new(), flat, look, tree, lift, color)
def stroke(pts, widths, look, tree, color, lift=.12, n=10):
    """A brush stroke through look-space points."""
    P = catmull([(x, y, 0) for x, y in pts], n); flat = bmesh.new(); rows = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, n)] - P[max(i - 1, 0)]).normalized(); w = max(lerp_list(widths, i / n), .015); sd = Vector((-t.y, t.x, 0)); rows.append([flat.verts.new(p + sd * w * k) for k in (-1, 0, 1)])
    for a, b in zip(rows, rows[1:]):
        for j in range(2): flat.faces.new((a[j], a[j + 1], b[j + 1], b[j]))
    return _paint(bmesh.new(), flat, look, tree, lift, color)

def rope(R_, r, color, at, m, seg=40, rs=9, turns=9, squash=(1, 1)):
    """A closed three-strand rope."""
    bm = bmesh.new(); at = Vector(at); G = []
    for i in range(seg):
        a = i / seg * math.tau; row = []
        for j in range(rs): b = j / rs * math.tau; q = r * (1 + .3 * math.cos(3 * b + turns * a)); k = R_ + q * math.cos(b); row.append(bm.verts.new(B(at + m @ Vector((k * math.cos(a) * squash[0], q * math.sin(b), k * math.sin(a) * squash[1])))))
        G.append(row)
    for i in range(seg):
        for j in range(rs): bm.faces.new((G[i][j], G[(i + 1) % seg][j], G[(i + 1) % seg][(j + 1) % rs], G[i][(j + 1) % rs]))
    return _finish(bm, color, 80)
def shide(at, w, h, n, color, m=None, thick=.12, side=1):
    """Folded shrine paper: n slanted squares, each hanging from the corner of the one above."""
    out = []; m = m or Matrix.Identity(3); at = Vector(at); x = 0
    for i in range(n):
        y = -i * h * .72; o = [(x - w / 2, y), (x + w / 2, y + side * h * .0), (x + w / 2 - side * w * .3, y - h), (x - w / 2 - side * w * .3, y - h)]; out.append(plate(o, thick, color, m, tuple(at + m @ Vector((0, 0, .08 * (i % 2)))))); x += side * w * .12
    return out
def bell(at, r, gold_, dark='#3a1408', m=None):
    at = Vector(at); out = [ball(at, r, gold_, m, sub=2), ring(r * 1.0, r * .13, gold_, tuple(at), None, 16, 5), ring(r * .3, r * .1, gold_, tuple(at + Vector((0, r * 1.18, 0))), rot(90, 0, 0), 10, 5)]
    return out, [box(at + Vector((0, -r * .52, -r * .78)), (r * .9, r * .16, r * .3), dark, rot(28, 0, 0)), ball(at + Vector((0, -r * .32, -r * .92)), r * .17, dark, sub=1)]
def fire(at, h, w, lean, col, seg=8):
    """A spirit flame standing on `at`: a drop with a curling tip and two licks."""
    at = Vector(at); L = lean
    return [tube([at, at + Vector((-L * .25 * w, h * .28, 0)), at + Vector((L * .15 * w, h * .62, 0)), at + Vector((L * .75 * w, h, 0))], [w * .25, w * .98, w * .62, .02], col, seg, 7, .85, (0, 0, 1)), tube([at + Vector((L * w * .35, h * .16, 0)), at + Vector((L * w * 1.05, h * .38, 0)), at + Vector((L * w * 1.25, h * .68, 0))], [w * .45, w * .4, .02], col, 6, 5, .8, (0, 0, 1)), tube([at + Vector((-L * w * .4, h * .2, 0)), at + Vector((-L * w * 1.0, h * .4, 0)), at + Vector((-L * w * .85, h * .6, 0))], [w * .4, w * .3, .02], col, 6, 5, .8, (0, 0, 1))]
def sheet_black():
    mt = bpy.data.materials.new('black'); mt.use_nodes = True; b = mt.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Specular IOR Level'].default_value = 0; bpy.context.view_layer.material_override = mt
