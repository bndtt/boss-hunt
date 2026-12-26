"""What everything in the Hedge Fund is made of: clipped hedges with leaves on their edges, roses, marble, gilded garden tools, clay pots, water. Use after `from kit import *`."""
from kit import *
from rail_kit import _t, grain, turn_to, rod, bar, faced, eye, put, adds
from origami_kit import _shape, outward
from circus_kit import surf, octa
from chart_kit import resize
from moor_kit import skin, lock, tartan, on_lathe, on_quad, on_limb
from weather_kit import puffs, drop
from dig_kit import place, strut
from world_kit import Limb, tree_of, Look, paint, stroke
V3 = (0, 0, 1); I3 = Matrix.Identity(3)

def leafy(lo, hi, f=.9, amp=.3, k=.34):
    """The skin of a clipped hedge: never one green, but thousands of leaves that each stand a little differently."""
    lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .46 + k * n[1] - .1 * n[2] + amp * noise.noise(Vector(p) * f) + amp * .7 * noise.noise(Vector(p) * f * 2.7))
class Green: # base = skin of the hedge, tips = its single leaves
    def __init__(s, lo, hi, tips, f=.9): s.lo, s.hi = lo, hi; s.base = leafy(lo, hi, f); s.tips = [_t(a, b, .3) for a, b in tips]
BOXG = Green('#3a6c10', '#a4d03c', (('#447814', '#a8d440'), ('#5c901c', '#c0e254'), ('#305c10', '#84b830')))
YEW = Green('#0a4844', '#3a9c80', (('#105650', '#48ac8c'), ('#1c7060', '#6cc8a4'), ('#083c3c', '#28806c')))
MAZE = Green('#1a5420', '#5cac3c', (('#246424', '#6cb848'), ('#347c28', '#90d05c'), ('#16481c', '#48983c')))
IVY = Green('#0e3c24', '#348844', (('#124828', '#40984c'), ('#24683c', '#70bc60'), ('#0c3420', '#287038')))
PRIV = Green('#2a6030', '#7cb456', (('#30703a', '#80b858'), ('#48843c', '#a0cc6c'), ('#24542c', '#5c9c48')))
LAWNL, LAWND = Green('#4c8c14', '#b8e04c', (('#5c9c1c', '#c4e858'), ('#74ac24', '#dcf47c'), ('#448014', '#a4d040')), 1.6), Green('#1c641c', '#5cac34', (('#247420', '#68b83c'), ('#348828', '#84cc50'), ('#18581c', '#4c9830')), 1.6)
GRASS, GRASSD, GRASSG = _t('#b47420', '#fcdc80', .34), _t('#8c5418', '#dca848', .34), _t('#5c7c1c', '#c0cc58', .34)
CORAL, CORALD, LEMON, LEMOND, ROSEW, ROSEWD = _t('#d03c40', '#ff9880', .3), _t('#a4243c', '#e85c58', .3), _t('#d8980c', '#fff074', .3), _t('#b86c08', '#f0c038', .3), _t('#d0a898', '#fff6ea', .3), _t('#c08888', '#f8d0c4', .3)
BLUEF, BLUEFD = _t('#2c50b8', '#84b0ff', .3), _t('#203890', '#5c80e0', .3)
MARB, MARBD, MARBL = _t('#9c8c84', '#dccebe'), _t('#746c7c', '#b4a8a4'), _t('#b0a090', '#ece0d0') # a shade darker than it should look: the evening sun burns white out
GILD, GILDD = _t('#a8620c', '#ffdc64'), _t('#7c4408', '#d89c30')
CLAYP, CLAYPD = _t('#a4441c', '#f09058'), _t('#742c18', '#c06038')
BARK, BARKD, WOOD = grain('#583c2c', '#b08860', 1.4), grain('#3c2824', '#805c44', 1.4), grain('#8c4c20', '#e0a060', 1.2)
ENAM, ENAMD, CREAM, CREAMD, INKG = _t('#a41c24', '#ff6854'), _t('#6c1020', '#c43840'), _t('#c4ac88', '#fff4dc'), _t('#94806c', '#d8c4a0'), '#141c24'
WATER, WATERL, SOIL = _t('#2484b4', '#90e0f4'), _t('#70c4e0', '#e4fcff'), _t('#4c2c20', '#94603c')
def IRON(p, n): # polished blades: sky above, a dark hedge at eye level, gravel below
    y = n[1] + .16 * n[0]; S = [(-1, '#a08c74'), (-.45, '#d8c8a8'), (-.14, '#5c7468'), (0, '#30504c'), (.2, '#b0ccd8'), (.6, '#88a8bc'), (1, '#e4f0f4')]
    for (a, c), (b, d) in zip(S, S[1:]):
        if y <= b: return mix(rgb(c), rgb(d), (y - a) / (b - a))
    return rgb(S[-1][1])

def leaves(sh, n, size, green=BOXG, seed=1, rim=.35, tilt=(25, 60), w=.34, keep=None, sharp=32):
    """n single leaves on a closed shape, `rim` of them along its sharp edges, for that clipped but living outline. Two triangles each."""
    q = random.Random(seed); bm = sh.bm.copy(); bmesh.ops.triangulate(bm, faces=bm.faces); bm.normal_update(); F = list(bm.faces); W = [f.calc_area() for f in F]
    E = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > math.radians(sharp)]; WE = [e.calc_length() for e in E]
    out = _bm_(); lay_ = out.faces.layers.int.new('c'); out.verts.layers.float.new('k'); done = 0; tries = 0
    while done < n and tries < n * (90 if keep else 6):
        tries += 1
        if E and q.random() < rim: e = q.choices(E, WE)[0]; u = q.random(); p = e.verts[0].co.lerp(e.verts[1].co, u); nr = (e.link_faces[0].normal + e.link_faces[1].normal).normalized()
        else:
            f = q.choices(F, W)[0]; a, b = q.random(), q.random(); a, b = (1 - a, 1 - b) if a + b > 1 else (a, b); v = f.verts; p = v[0].co + (v[1].co - v[0].co) * a + (v[2].co - v[0].co) * b; nr = f.normal.copy()
        if keep and not keep(R(p)): continue
        t = Vector((q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1) + .5)); t = t - nr * t.dot(nr)
        if t.length < 1e-3: continue
        t.normalize(); th = math.radians(q.uniform(*tilt)); d = t * math.cos(th) + nr * math.sin(th); s = d.cross(nr).normalized(); L = size * q.uniform(.75, 1.25); b0 = p - nr * L * .12; tip = b0 + d * L; o = nr * math.cos(th) - t * math.sin(th); mid = b0 + d * L * .48
        A, B_, C, D = [out.verts.new(x) for x in (b0, mid + s * L * w + o * L * .1, tip, mid - s * L * w + o * L * .1)]; c = q.choice((0, 0, 1, 2))
        for tri in ((A, B_, C), (A, C, D)):
            fc = out.faces.new(tri); fc.normal_update(); fc[lay_] = c
            if fc.normal.dot(o) < 0: fc.normal_flip()
        done += 1
    bm.free(); out.normal_update(); r = Shape(out, green.tips[0], 80); r.pal = [lambda p, n, k, f=f: f(p, n) for f in green.tips]; return r
def _bm_(): return bmesh.new()
def clip(sh, green=BOXG, n=120, size=.7, seed=1, **kw):
    """A shape turned into a hedge: [its skin, its leaves]."""
    sh.color = green.base; return [sh, leaves(sh, n, size, green, seed, **kw)]
def slab(c, size, m=None, cuts=3, rough=.05, round_=.0, seed=1, taper=1.0, top=None):
    """A clipped block, cut up so that the green can change over it."""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); L = max(size)
    for ax in range(3): # Blender axes of the unit cube are used as x, y, z of the game
        k = max(1, round(size[ax] / L * cuts)); 
        for i in range(1, k): r = bmesh.ops.bisect_plane(bm, geom=list(bm.verts) + list(bm.edges) + list(bm.faces), plane_co=[(-.5 + i / k) if a == ax else 0 for a in range(3)], plane_no=[1 if a == ax else 0 for a in range(3)])
    q = random.Random(seed); m = m or I3; c = Vector(c)
    for v in bm.verts:
        x, y, z = v.co; k = 1 + (taper - 1) * (y + .5); X = Vector((x * size[0] * k, y * size[1], z * size[2] * k))
        if round_: d = Vector((x * 2, y * 2, z * 2)); f = 1 - round_ * max(0, d.length - 1) ; X *= f
        v.co = B(c + m @ (X + Vector([q.uniform(-rough, rough) for _ in range(3)])))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bm.calc_volume(signed=True) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    return Shape(bm, BOXG.base, 32)
def cone_(prof, at=(0, 0, 0), m=None, seg=12, hard=38): return lathe(prof, BOXG.base, seg, at, m, hard)

def rose(at, r, d=(0, 0, -1), col=(CORAL, CORALD), layers=4, turn=0.0, seg=5):
    """A rose opening towards d: cups inside each other, each turned by half a petal. 60 triangles with four layers, 26 with two."""
    at, m = Vector(at), turn_to(d); P, F = [], []; R_ = [1, .74, .5, .28][:layers] if layers > 2 else [1, .52]; H = [.0, .2, .36, .5][:layers] if layers > 2 else [0, .34]
    for i, (k, h) in enumerate(zip(R_, H)):
        a0 = turn + i * math.pi / seg; b = len(P)
        for rr, y, off in ((k * .55, h - .42, 0), (k, h, 0)): P += [at + m @ Vector((math.cos(a0 + j / seg * math.tau) * rr * r, y * r, math.sin(a0 + j / seg * math.tau) * rr * r)) for j in range(seg)]
        P.append(at + m @ Vector((0, (h - .1) * r, 0)))
        for j in range(seg): j2 = (j + 1) % seg; F.append(([b + j, b + seg + j, b + seg + j2, b + j2], 0)); F.append(([b + 2 * seg, b + seg + j2, b + seg + j], 1 if i < len(R_) - 1 else 0))
    # each side of a cup looks outwards and its inside up
    s = skin(P, F, [lambda p, n, k, f=f: f(p, n) for f in col], None, 30); s.bm.faces.ensure_lookup_table(); ax = B(m @ Vector((0, 1, 0))); c0 = B(at - m @ Vector((0, r, 0)))
    for f in s.bm.faces:
        if f.normal.dot(f.calc_center_median() - c0) < 0: f.normal_flip()
    s.bm.normal_update(); return s
def rosebush(sh, n, r, cols, seed=1, layers=2, keep=None, gap=1.5):
    """Roses spread over a shape, none in another one's face."""
    q = random.Random(seed); bm = sh.bm; bm.normal_update(); bm.faces.ensure_lookup_table(); F = list(bm.faces); W = [f.calc_area() for f in F]; o, at = [], []
    for _ in range(n * 30):
        if len(o) >= n: break
        f = q.choices(F, W)[0]; p = Vector(R(f.calc_center_median())); v = q.choice(f.verts); p = p.lerp(Vector(R(v.co)), q.uniform(0, .6)); nr = Vector(R(f.normal))
        if (keep and not keep(p, nr)) or any((p - x).length < r * gap for x in at): continue
        at.append(p); o.append(rose(p + nr * r * .1, r * q.uniform(.85, 1.15), nr + Vector((0, .15, 0)), cols[len(o) % len(cols)], layers, q.uniform(0, 6)))
    return o
ROSC, ROSL, ROSW, ROSB = (CORAL, CORALD), (LEMON, LEMOND), (ROSEW, ROSEWD), (BLUEF, BLUEFD)
def pot(at, r, h, col=CLAYP, m=None, seg=12, rim=True, soil=True): # a clay pot standing on `at`
    P = [(r * .02, 0), (r * .68, 0), (r * .92, h * .74)] + ([(r * 1.1, h * .76), (r * 1.12, h), (r * .92, h), (r * .88, h * .84)] if rim else [(r, h)]) + [(.02, h * .84)]
    return lathe(P, (lambda p, n, a=Vector(at), mi=(m or I3).inverted(): SOIL(p, n) if (mi @ (Vector(p) - a)).y > h * .8 and Vector((mi @ (Vector(p) - a)).xz).length < r * .87 else col(p, n)) if soil else col, seg, at, m, 28)
def shears(at, L, m=None, open_=0.0, blade=IRON, grip=GILD, part=None, w=.12, g=1.0):
    """Garden shears: both blades along m's +y, their bows behind. One half (part = 1 or -1) or both: [(shape, material)...]."""
    at, m = Vector(at), m or I3; o = []
    for q in ((1, -1) if part is None else (part,)):
        t = m @ rot(0, 0, q * open_); P = lambda x, y, z=0: tuple(at + t @ Vector((x * L, y * L, z * L)))
        o.append((plate([(x * L, y * L) for x, y in [(0, -.06), (q * w, -.04), (q * w * 1.15, .16), (q * w * .8, .42), (0, .64), (-q * w * .12, .3)][::q]], .05 * L, blade, t, tuple(at + t @ Vector((0, 0, q * .028 * L))), .45), 'm'))
        o.append((tube([P(q * .02, .04, q * .03), P(-q * .07 * g, -.12 * g, q * .02), P(-q * .16 * g, -.26 * g)], [.05 * L * g, .045 * L * g, .04 * L * g], grip, 6, 5, 1, tuple(t @ Vector((0, 0, 1)))), 'm')); o.append((ring(.115 * L * g, .036 * L * g, grip, P(-q * .2 * g, -.37 * g), t @ rot(90, 0, 0), 14, 5, squash=1.0), 'm'))
    return o + ([(ball(tuple(at + m @ Vector((0, .02 * L, 0))), .06 * L, GILD, None, 1), 'm')])

# ---- mazes: flat, in a plane of their own
def wall(M, pts, w, z0, z1, green=MAZE, taper=.82, loop=False):
    """A clipped hedge along a line of (x, y) points: from z0 (its foot) to z1 (its top). M(x, y, z) -> point. Open underneath."""
    P = [Vector((x, y, 0)) for x, y in pts]; n = len(P); bm = bmesh.new(); V = []
    for i, p in enumerate(P):
        a, b = P[(i - 1) % n] if loop or i else p, P[(i + 1) % n] if loop or i < n - 1 else p; t = (b - a).normalized(); s = Vector((-t.y, t.x, 0)) * w / 2; V.append([bm.verts.new(B(M(*(p + s * k).xy, z))) for k, z in ((1, z0), (taper, z1), (-taper, z1), (-1, z0))])
    mid = [sum((R_v(v) for v in r), Vector()) / 4 for r in V]
    def f(vs, c): q = bm.faces.new(vs); q.normal_update(); (q.normal.dot(q.calc_center_median() - B(c)) < 0) and q.normal_flip()
    for i in range(n if loop else n - 1):
        j = (i + 1) % n; c = (mid[i] + mid[j]) / 2
        for k in range(3): f((V[i][k], V[j][k], V[j][k + 1], V[i][k + 1]), c)
    if not loop: f(V[0], mid[1]); f(V[-1], mid[-2])
    bm.normal_update(); return Shape(bm, green.base, 40)
def R_v(v): return Vector(R(v.co))
def carve_maze(cells, links, start, seed):
    """Passages of a maze without a loop: the set of links that are open."""
    q = random.Random(seed); seen, st, op = {start}, [start], set()
    while st:
        c = st[-1]; nb = [d for d in links[c] if d not in seen]
        if not nb: st.pop(); continue
        d = q.choice(nb); seen.add(d); st.append(d); op.add(frozenset((c, d)))
    return op
def figure(O, thick, green=BOXG, at=(0, 0, 0)):
    """A flat figure clipped from a hedge, legs, ears and all: plate() fills every hollow of such an outline."""
    from mathutils.geometry import tessellate_polygon
    at = Vector(at); T = tessellate_polygon([[Vector((x, y, 0)) for x, y in O]]); bm = bmesh.new(); V = [[bm.verts.new(B(at + Vector((x, y, z)))) for x, y in O] for z in (-thick / 2, thick / 2)]; n = len(O)
    area = sum(O[i - 1][0] * O[i][1] - O[i][0] * O[i - 1][1] for i in range(n))
    for s, r in ((-1, V[0]), (1, V[1])):
        for t in T:
            f = bm.faces.new([r[i] for i in t]); f.normal_update()
            if R(f.normal)[2] * s < 0: f.normal_flip()
    for i in range(n):
        a, b = O[i - 1], O[i]; f = bm.faces.new((V[0][i - 1], V[0][i], V[1][i], V[1][i - 1])); f.normal_update(); o = Vector((b[1] - a[1], a[0] - b[0], 0)) * (1 if area > 0 else -1)
        if Vector(R(f.normal)).dot(o) < 0: f.normal_flip()
    bm.normal_update(); return Shape(bm, green.base, 40)
