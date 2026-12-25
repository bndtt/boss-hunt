import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import *
from parts import *
# Moving water for the Underwater weapons' finishing scenes (fx/strikes/Underwater.luau). Every piece is 1 unit big and scaled there.
fresh(); rnd = random.Random(7)
DEEP, SEA, TEAL, PALE, FOAM = (rgb(c) for c in ('#0a2f78', '#1267b8', '#1fb4cf', '#a9f1f7', '#f6feff'))
sea = Asset('SeaFx')
def one(n, *sh, mat='m'):
    sea.seg(n, (0, 0, 0))
    for s_ in sh: sea.add(n, s_, mat)
def ramp(t):
    t = max(0, min(1, t)) * 3; return mix(DEEP, SEA, t) if t < 1 else mix(SEA, TEAL, t - 1) if t < 2 else mix(TEAL, PALE, t - 2)
def grid(rows, closed=False):
    bm = bmesh.new(); G = [[bm.verts.new(B(p)) for p in r] for r in rows]
    for a, b in zip(G, G[1:]):
        for i in range(len(a) - (0 if closed else 1)): bm.faces.new((a[i], a[(i+1) % len(a)], b[(i+1) % len(a)], b[i]))
    return bm

# The great wave: 1 high, 1 to each side, rolling towards -z. Its foot reaches below the ground, for sloping places.
P2 = [(-.35, .8), (0, .62), (.35, .42), (.7, .27), (.93, .14), (1.0, -.04), (.95, -.22), (.83, -.36), (.7, -.4), (.76, -.3), (.79, -.16), (.68, -.03), (.45, .04), (.2, -.03), (0, -.2), (-.35, -.3)]
path = catmull([(0, y, z) for y, z in P2], 44); N = 40
def bend(x, y, z):
    k = 1 - .5 * abs(x) ** 2.4 + .035 * math.sin(x * 9 + 1) + .02 * math.sin(x * 23); return (x, y * k if y > 0 else y, z * (.55 + .45 * k) - .3 * x * x)
bm = grid([[bend(-1 + 2 * i / N, p[1], p[2]) for i in range(N + 1)] for p in path])
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
def wave_col(p, n):
    s = math.sin(p[0] * 31 + math.sin(p[1] * 5) * 1.5); t = .12 + .72 * p[1] + .16 * s * smooth(.1, .6, p[1]); return mix(ramp(t), FOAM, .85 * smooth(.86, 1.0, s) * smooth(.15, .5, p[1]))
one('tsunami', Shape(bm, wave_col, 80))
F = []
for i in range(46):
    x = -.97 + 1.94 * i / 45; y, z = rnd.choice([(.7, -.4), (.8, -.38), (.95, -.24)]); q = bend(x, y + rnd.uniform(-.04, .05), z + rnd.uniform(-.05, .03)); F.append(ball(q, rnd.uniform(.03, .075) * (1 - .4 * abs(x)), lambda p, n: mix(TEAL, FOAM, .75 + .4 * n[1]), sub=1))
one('tsunamiFoam', *F)

# A column of water twisting upwards: radius 1, height 1.
prf = [(1.7, -.02), (1.22, .05), (.95, .18), (.84, .4), (.82, .62), (.92, .82), (1.15, .94), (1.0, 1.0), (.5, .97), (.02, .93)]
S = 30; rows = []
hs = [i / 26 for i in range(27)]
def rad(h):
    for (r0, h0), (r1, h1) in zip(prf[:7], prf[1:8]):
        if h0 <= h <= h1: return r0 + (r1 - r0) * (h - h0) / (h1 - h0)
    return 1
def flute(a, h): return math.cos(5 * (a - h * 4.4))
for h in hs: rows.append([(rad(h) * (1 + .13 * flute(j / S * math.tau, h)) * math.cos(j / S * math.tau), h, rad(h) * (1 + .13 * flute(j / S * math.tau, h)) * math.sin(j / S * math.tau)) for j in range(S)])
rows.append([(.5 * math.cos(j / S * math.tau), .97, .5 * math.sin(j / S * math.tau)) for j in range(S)]); rows.append([(.02 * math.cos(j / S * math.tau), .94, .02 * math.sin(j / S * math.tau)) for j in range(S)])
bm = grid(rows, True); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
def col_col(p, n):
    f = flute(math.atan2(p[2], p[0]), p[1]); return mix(ramp(.38 + .34 * f + .22 * p[1]), FOAM, .9 * smooth(.72, .98, f) + .6 * smooth(.9, 1, p[1]))
one('pillar', Shape(bm, col_col, 80))
one('pillarFoam', *[ball((math.cos(a) * r_, y + rnd.uniform(-.015, .025), math.sin(a) * r_), (q, q * .22, q), lambda p, n: mix(TEAL, FOAM, .8 + .3 * n[1]), sub=1) for i in range(34) for a in [i / 17 * math.tau + rnd.uniform(-.15, .15)] for r_, y, q in [((1.45, .02, rnd.uniform(.25, .5)) if i < 17 else (rnd.uniform(.8, 1.15), .97, rnd.uniform(.2, .36)))]])

# A whirlpool lying on the ground: the ground can't open, so its rim stands up instead. Radius 1.
rs_ = [.03, .1, .18, .27, .37, .48, .59, .7, .8, .88, .94, 1.0, 1.1, 1.24]; H = [.0, .01, .02, .036, .055, .078, .1, .124, .145, .16, .165, .14, .06, -.03]; S = 80
def arm(a, r): return math.cos(4 * (a + 2.3 * math.log(max(r, .03))))
bm = grid([[(r * math.cos(j / S * math.tau), h + .018 * r * arm(j / S * math.tau, r), r * math.sin(j / S * math.tau)) for j in range(S)] for r, h in zip(rs_, H)], True); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
if sum(f.normal.z for f in bm.faces) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
def whirl_col(p, n):
    r = math.hypot(p[0], p[2]); f = arm(math.atan2(p[2], p[0]), r); return mix(ramp(-.05 + .62 * r + .2 * f), FOAM, .9 * smooth(.6, .97, f) * smooth(.05, .4, r) * smooth(1.2, .95, r) + .75 * smooth(.84, .92, r) * smooth(1.04, .96, r))
one('whirl', Shape(bm, whirl_col, 80))

# A crown of water: radius 1, height 1.
T = []
for i in range(20):
    a = i / 20 * math.tau; h = (1, .62, .85, .5)[i % 4] * rnd.uniform(.9, 1.05); o = 1.18 + .3 * h; d = Vector((math.cos(a), 0, math.sin(a)))
    T.append(tube([d * .92 + Vector((0, -.05, 0)), d * 1.0 + Vector((0, .45 * h, 0)), d * o + Vector((0, h, 0))], [.2, .13, .02], lambda p, n: ramp(.45 + .6 * p[1]), 6, 6, .6)); T.append(ball(tuple(d * (o + .05) + Vector((0, h + .04, 0))), .05, FOAM))
one('splash', *T)
one('drop', lathe([(.01, -.5), (.24, -.42), (.36, -.2), (.33, .02), (.17, .32), (.01, .75)], lambda p, n: mix(TEAL, FOAM, .55 + .5 * n[1]), 8, hard=80))

# One chain link, lying along z: 2 long.
def stadium(t):
    t = t % 1 * 4; R0 = .5
    if t < 1: return Vector((R0, 0, -.5 + t))
    if t < 2: a = (t - 1) * math.pi; return Vector((R0 * math.cos(a), 0, .5 + R0 * math.sin(a)))
    if t < 3: return Vector((-R0, 0, .5 - (t - 2)))
    a = math.pi + (t - 3) * math.pi; return Vector((R0 * math.cos(a), 0, -.5 + R0 * math.sin(a)))
rows = []
for i in range(20):
    p, q = stadium(i / 20), stadium(i / 20 + .01); t = (q - p).normalized(); s_ = t.cross(Vector((0, 1, 0))); rows.append([tuple(p + s_ * math.cos(j / 7 * math.tau) * .19 + Vector((0, math.sin(j / 7 * math.tau) * .19, 0))) for j in range(7)])
rows.append(rows[0]); bm = grid(rows, True); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); one('link', Shape(bm, two('#7d8796', '#ffffff'), 60), mat='c')

sea.bake(ao=False).export()
for seg, at, k in (('tsunami', (-9, 0, 6), 9), ('tsunamiFoam', (-9, 0, 6), 9), ('pillar', (6, 0, 6), 1), ('pillarFoam', (6, 0, 6), 1), ('whirl', (12.5, 0, 0), 5), ('splash', (0, 0, -5), 2.4), ('drop', (5, 1, -5), 1.6), ('link', (8, 1.2, -7), 1.3)):
    a = Asset('x'); a.meshes = [dict(m) for m in sea.meshes if m['seg'] == seg]
    if seg.startswith('pillar'):
        for m in a.meshes: m['V'] = m['V'] * np.array([2.6, 13, 2.6])
    a.to_scene(at, k)
render(ROOT / 'assets/preview/fx_sea.png', (2, 14, -34), (1, 4.5, 0), lens=40, size=(1500, 900))
