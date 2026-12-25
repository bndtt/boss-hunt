"""World-boss souls. Segment names as in souls.py, plus this soul's own: maskL/maskR, grin, f1..f9.
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_world.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from parts import *
from world_kit import *
fresh(); W = '#ffffff'

# ---- Nine-Tailed Fox: a white mask on a red paper lantern, nine tails of fire behind it
s = Asset('SoulFox').seg('core', (0, 0, 0)).seg('d1', (0, 0, 0)).seg('d2', (0, 0, 0)).seg('grin', (0, 0, -2.0)).seg('maskR', (0, 0, -2.3)).seg('maskL', (0, 0, -2.3))
s.add('core', ball((0, 0, 0), (1.15, 1.2, 1.15), W, sub=2, hard=10), 'g')
H = 1.85; rad = lambda y, k=1.0: k * 2.15 * max(.0, 1 - (abs(y) / 2.35) ** 2.4) ** .5
paper = lambda p, n: mix(mix(rgb('#9c0f1e'), rgb('#ff4a2a'), .5 + .4 * n[1] + .1 * n[0]), rgb('#ffb04a'), .55 * smooth(1.2, 0, abs(p[1]))); inner = lambda p, n: mix(rgb('#ff9a2c'), rgb('#fff0b8'), .5 + .5 * n[1])
def gore(t, half, k, col, rows=9, bulge=.13):
    """One paper panel between two ribs, puffed out between the hoops."""
    bm = bmesh.new(); G = []
    for lay in (1, .93):
        for i in range(rows):
            y = -H + 2 * H * i / (rows - 1); r = rad(y, k) * (1 - (.05 if i % 2 == 0 else 0)) * lay; G.append([bm.verts.new(B((math.cos(t + a * half) * r * (1 + bulge * .35 * (1 - a * a)), y, math.sin(t + a * half) * r * (1 + bulge * .35 * (1 - a * a))))) for a in (-1, 0, 1)])
    O, I = G[:rows], G[rows:]
    for L_ in (O, I):
        for a, b in zip(L_, L_[1:]):
            for j in range(2): bm.faces.new((a[j], a[j + 1], b[j + 1], b[j]))
    rim = lambda L_: [q[0] for q in L_] + [L_[-1][1]] + [q[2] for q in reversed(L_)] + [L_[0][1]]; a, b = rim(O), rim(I)
    for j in range(len(a)): bm.faces.new((a[j], a[(j + 1) % len(a)], b[(j + 1) % len(a)], b[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return Shape(bm, col, 25)
for li, (n, k, col) in enumerate(((8, 1.0, paper), (6, .74, inner))):
    for i in range(n):
        t = -math.pi / 2 + i / n * math.tau; nm = f'p{li}_{i}' if 1 < i < n - 1 else 'front'; r = rad(-H, k)
        if nm not in s.segs: s.seg(nm, (math.cos(t) * r, -H, math.sin(t) * r))
        s.add(nm, gore(t, math.pi / n * .97, k, col))

# The front stays shut: the grin sits on it and the mask in front of it. The sides and back fold open.

# Lantern fittings
for q in (1, -1): s.add('d1', lathe([(.02, 0), (1.45, 0), (1.5, .16), (1.2, .4), (.8, .52), (.02, .52)], gold, 16, (0, q * 1.78, 0), rot(0 if q > 0 else 180, 0, 0), 30))
s.add('d1', ring(.42, .11, gold, (0, 2.62, 0), rot(90, 0, 0), 14, 5)); s.add('d1', ball((0, -2.5, 0), .34, two('#8e1f2c', '#ff6a55'), sub=2)); s.add('d1', lathe([(.16, 0), (.3, -.2), (.42, -1.3), (.02, -1.25)], two('#8e1f2c', '#ff5a3c'), 9, (0, -2.72, 0), hard=20)); s.add('d1', ring(.27, .08, gold, (0, -2.9, 0), None, 10, 5))

# The mask, split down a jagged line
E_ = [(0, 1.35), (.55, 1.42), (.95, 1.75), (1.5, 3.15), (1.95, 2.95), (2.1, 1.6), (1.98, .55), (1.72, -.25), (1.15, -1.0), (.62, -1.72), (.28, -2.0), (0, -2.04)]
face = lambda x, y: -2.42 - .95 * math.exp(-((x / .75) ** 2 + ((y + .95) / .95) ** 2)) - .22 * math.exp(-((x / 1.3) ** 2 + ((y - .7) / .8) ** 2)) + .17 * x * x + .05 * max(0, y - 1.3) ** 2
JAG = [(0, 1.35), (.2, .95), (-.2, .5), (.22, .02), (-.18, -.45), (.2, -.95), (-.16, -1.45), (0, -2.04)]
def sheet(outline, col, lift, thick, hard=35, fine=.42):
    flat = bmesh.new(); flat.faces.new([flat.verts.new((x, y, 0)) for x, y in outline]); bmesh.ops.triangulate(flat, faces=flat.faces)
    for _ in range(5):
        L_ = [e for e in flat.edges if e.calc_length() > fine]
        if not L_: break
        bmesh.ops.subdivide_edges(flat, edges=L_, cuts=1); bmesh.ops.triangulate(flat, faces=flat.faces, quad_method='BEAUTY', ngon_method='BEAUTY')
    bm = bmesh.new(); T = {v: bm.verts.new(B((v.co.x, v.co.y, face(v.co.x, v.co.y) - lift))) for v in flat.verts}; U = {v: bm.verts.new(B((v.co.x, v.co.y, face(v.co.x, v.co.y) - lift + thick))) for v in flat.verts}
    for f_ in flat.faces: bm.faces.new([T[v] for v in f_.verts]); bm.faces.new([U[v] for v in reversed(f_.verts)])
    for e in flat.edges:
        if len(e.link_faces) == 1: a, b = e.verts; bm.faces.new((T[a], T[b], U[b], U[a]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return Shape(bm, col, hard)
china = lambda p, n: mix(rgb('#cdbde8'), rgb('#fffdf6'), .5 + .5 * n[1] - .35 * n[2]); red = two('#b3122a', '#ff4a30'); dark = '#4a0a1c'
ears = lambda p, n: mix(china(p, n), red(p, n), smooth(2.35, 2.45, p[1]))
right = E_ + [(x, y) for x, y in reversed(JAG[1:-1])]; left = [(-x, y) for x, y in E_] + [(x, y) for x, y in reversed(JAG[1:-1])]
s.add('maskR', sheet(right, ears, 0, .16)); s.add('maskL', sheet(left, ears, 0, .16))
for sg in (1, -1):
    seg = 'maskR' if sg > 0 else 'maskL'
    for o, c, up, mt in (([(1.2, 1.62), (1.52, 2.4), (1.78, 2.35), (1.8, 1.6), (1.5, 1.35)], '#a3142c', .05, 'm'), ([(.3, .28), (.55, .62), (1.05, .92), (1.85, 1.35), (1.5, .72), (1.1, .34), (.65, .2)], dark, .05, 'm'), ([(.45, .36), (.72, .6), (1.15, .78), (1.5, .98), (1.25, .6), (.95, .4), (.65, .32)], W, .1, 'g'),
        ([(.32, 1.0), (.5, 1.3), (.85, 1.3), (.6, 1.05)], red, .05, 'm'), ([(.98, -.25), (1.35, -.12), (1.72, .16), (1.35, -.28)], red, .05, 'm'), ([(.9, -.55), (1.2, -.5), (1.5, -.32), (1.2, -.66)], red, .05, 'm'), ([(.12, -1.5), (.42, -1.42), (.72, -1.1), (.45, -1.56), (.16, -1.64)], dark, .05, 'm')):
        s.add(seg, sheet([(x * sg, y) for x, y in o], c, up, .12, fine=.6), mt)
s.add('maskR', ball((.02, -1.0, face(0, -1.0) - .03), (.24, .17, .14), '#1a0d18', sub=2), 'c')

# What the mask was hiding: a delighted grin of light
gz = lambda x, y: -rad(y) * 1.05 * math.cos(math.asin(max(-.95, min(.95, x / 2.2)))) - .02
def glow(outline, fine=.4):
    global face; keep = face; face = gz; q = sheet(outline, W, .04, .12, fine=fine); face = keep; return q
arc = lambda cx, cy, r, w, a0, a1, n=8: [(cx + math.cos(math.radians(a0 + (a1 - a0) * i / n)) * r, cy + math.sin(math.radians(a0 + (a1 - a0) * i / n)) * r) for i in range(n + 1)] + [(cx + math.cos(math.radians(a1 + (a0 - a1) * i / n)) * (r - w * math.sin(math.pi * i / n) - .02), cy + math.sin(math.radians(a1 + (a0 - a1) * i / n)) * (r - w * math.sin(math.pi * i / n) - .02)) for i in range(n + 1)]
for q in (1, -1): s.add('grin', glow(arc(q * .78, .35, .46, .24, 10, 170)), 'g')
top = lambda x: -.3 - .12 * math.cos(x * 1.2); bot = lambda x: -.35 - .95 * max(0, 1 - (x / 1.35) ** 2) ** .7; X = [-1.35 + 2.7 * i / 12 for i in range(13)]
s.add('grin', glow([(x, top(x) - (.34 if i in (3, 9) else 0)) for i, x in enumerate(X)] + [(x, bot(x)) for x in reversed(X[1:-1])], .5), 'g')

# Nine tails of fire, first at the lower left, over the top, to the lower right
for i in range(9):
    a = math.radians(-116 + 29 * i); sg = 1 if i >= 4 else -1; d = lambda r, da=0.0: Vector((math.sin(a + da) * r, math.cos(a + da) * r + .05, .75)); nm = f'f{i + 1}'; s.seg(nm, tuple(d(2.2)))
    s.add(nm, tube([d(2.2), d(2.75, .07 * sg), d(3.5, .06 * sg), d(4.1, -.05 * sg), d(4.6, -.13 * sg)], [.1, .2, .36, .48, .52, .44, .28, .13, .01], W, 8, 12, .75, (0, 0, 1)), 'g')
# Paper streamers and little bells drift round it
for i in range(4):
    t = i / 4 * math.tau + .4; c = Vector((math.cos(t) * 3.0, -2.75 + .3 * math.sin(i * 2.2), math.sin(t) * 3.0))
    if i % 2: g_, d_ = bell(tuple(c), .36, gold); [s.add('d2', q) for q in g_ + d_]
    else: [s.add('d2', q) for q in shide(tuple(c), .46, .55, 3, two('#d8cdf0', '#ffffff'), rot(0, -math.degrees(t) + 90, 0), .07)]

if __name__ == '__main__':
    look = 'look' in sys.argv; fresh(); s.bake()
    if not look: s.export()
    P = np.concatenate([m['V'] for m in s.meshes]); print('SoulFox', s.tris(), 'tris', len(s.meshes), 'meshes; low', P.min(0).round(1), 'high', P.max(0).round(1))
    for n in s.order: print('  %-6s %s' % (n, tuple(round(x, 2) for x in s.segs[n]['pivot'])))
    # Whole, from the side, and with the mask cracked apart
    def moved(seg):
        if seg[0] == 'p': v = Vector(s.segs[seg]['pivot']); ax = Vector((0, 1, 0)).cross(Vector((v.x, 0, v.z)).normalized()); return Matrix.Translation(v) @ Matrix.Rotation(.5 if seg[1] == '0' else .35, 4, ax) @ Matrix.Translation(-v)
        if seg in ('maskL', 'maskR'): q = 1 if seg == 'maskR' else -1; return Matrix.Translation((q * 1.7, .25, -.7)) @ rot(0, -q * 28, -q * 16).to_4x4()
        return Matrix.Identity(4)
    whole = s.meshes; s.to_scene((7.6, 4.6, 0)); turn = rot(0, 38, 0)
    s.meshes = [dict(m, V=np.array([turn @ Vector(v) for v in m['V']])) for m in whole]; s.to_scene((-3.2, 4.6, 0))
    s.meshes = [dict(m, V=np.array([moved(m['seg']) @ Vector(v) for v in m['V']])) for m in whole]; s.to_scene((-13.6, 4.6, 0))
    render(ROOT / 'assets/preview/soul_fox.png', (-3, 6.5, -46), (-3, 4.6, 0), lens=50, size=(900, 400), ground=False)
