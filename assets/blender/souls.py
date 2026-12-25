"""Soul shells. Segment names tell the opening how each piece moves:
core = the light inside, s* = shell shard pushed outward, p* = petal that folds open around its base, d* = ornament that turns around the soul."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import *
from parts import *
fresh(); W = '#ffffff'

def shatter(a, bm, n, seed, col, inside, gap=.8):
    """Cut a closed shell into n shards around random seeds near its surface."""
    rnd = random.Random(seed); tree = BVHTree.FromBMesh(bm); pts = [Vector(R(v.co)) for v in bm.verts]; seeds = []; tries = 0
    while len(seeds) < n and tries < 9000:
        tries += 1; c = rnd.choice(pts) * rnd.uniform(.72, .9)
        if all((c - s).length > gap for s in seeds): seeds.append(c)
    k = 0
    for i, c in enumerate(seeds):
        b = bm.copy()
        for j, o in enumerate(seeds):
            if i == j or not b.verts: continue
            bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], plane_co=B((c + o) / 2), plane_no=B(o - c), clear_outer=True)
            open_ = [e for e in b.edges if len(e.link_faces) < 2]
            if open_: bmesh.ops.holes_fill(b, edges=open_, sides=0)
        if len(b.verts) < 4: continue
        bmesh.ops.recalc_face_normals(b, faces=b.faces); vs = [Vector(R(v.co)) for v in b.verts]; m = sum(vs, Vector()) / len(vs)
        def f(p, nn, ii=i): d = tree.find_nearest(B(p))[3]; return mix(rgb(inside), col(p, nn, ii), smooth(.22, .04, d))
        a.seg(f's{k}', tuple(m)); a.add(f's{k}', Shape(b, f, 10), 'c'); k += 1
def skin(shapes, voxel, tris, relax=3): return blob(shapes, voxel, tris, relax).bm

# ---- Moon Wolf: a cracked full moon held by a turning crescent
m = Asset('SoulMoon'); ball_ = ball((0, 0, 0), 1.95, W, sub=3)
rnd = random.Random(5); craters = []
while len(craters) < 13:
    c = Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, 1))).normalized() * 1.95
    if all((c - q).length > .85 for q in craters): craters.append(c)
for v in ball_.bm.verts: v.co *= 1 - .17 * smooth(.52, .2, min((Vector(R(v.co)) - c).length for c in craters))
def moon(p, n, i): d = min((Vector(p) - c).length for c in craters); return mix(rgb('#2a2f6b'), mix(rgb('#7f8edb'), rgb('#f4f6ff'), .5 + .4 * n[1] + .06 * (i % 3)), smooth(.26, .5, d))
shatter(m, ball_.bm, 16, 3, moon, '#5b62a8', .85); m.seg('core', (0, 0, 0)); m.add('core', ball((0, 0, 0), 1.4, W, sub=2, hard=10), 'g')
m.seg('d1', (0, 0, 0)); m.seg('d2', (0, 0, 0)); cr = []
for i in range(25): t = math.radians(-128 + 256 * i / 24); cr.append((math.cos(t) * 3.05, math.sin(t) * 3.05))
for i in range(1, 24): t = math.radians(128 - 256 * i / 24); cr.append((math.cos(t) * 2.42 + .42 * 1, math.sin(t) * 2.62))
bm = bmesh.new(); O = [Vector((x, y, 0)) for x, y in cr[:25]]; I = [O[0]] + [Vector((x, y, 0)) for x, y in reversed(cr[25:])] + [O[24]]; rows = []
for o, q in zip(O, I): mid = (o + q) / 2; w = min(.34, (o - q).length * .42); rows.append([bm.verts.new(B(v)) for v in (o, mid + Vector((0, 0, w)), q + (mid - q) * .01, mid - Vector((0, 0, w)))])
for a, b in zip(rows, rows[1:]):
    for j in range(4): bm.faces.new((a[j], a[(j+1) % 4], b[(j+1) % 4], b[j]))
bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-3); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); m.add('d1', Shape(bm, two('#b88a2c', '#ffe9a0'), 20))
for i in range(3): t = i / 3 * math.tau; c = Vector((math.cos(t) * 3.7, .5 * math.sin(i * 2.2), math.sin(t) * 3.7)); m.add('d2', plate([(.42 * math.sin(k / 8 * math.tau) * (1 if k % 2 == 0 else .3), .42 * math.cos(k / 8 * math.tau) * (1 if k % 2 == 0 else .3)) for k in range(8)], .14, W, at=tuple(c), ridge=.5), 'g')

# ---- Jade Golem: a star geode, every spike a separate crystal
s = Asset('SoulStar'); rnd = random.Random(8); dirs = []; gr = (1 + 5 ** .5) / 2
for a in (-1, 1):
    for b in (-gr, gr): dirs += [Vector((0, a, b)), Vector((a, b, 0)), Vector((b, 0, a))]
for a in (-1, 1):
    for b in (-1, 1):
        for c in (-1, 1): dirs.append(Vector((a, b, c)) * 1.05)
for i, d in enumerate(dirs):
    d = d.normalized(); L = (3.1 if i < 12 else 2.2) * rnd.uniform(.88, 1.12); r = .62 if i < 12 else .5; q = Vector((0, 1, 0)).rotation_difference(d).to_matrix(); s.seg(f's{i}', tuple(d * 1.2))
    s.add(f's{i}', lathe([(.04, .25), (r * .8, .95), (r, L * .55), (r * .72, L * .78), (.02, L)], (lambda k: lambda p, n: mix(mix(rgb('#0c4f4a'), rgb('#2fc49a'), .5 + .5 * n[1] + .08 * (k % 3)), rgb('#dcfff2'), smooth(1.5, 3.1, Vector(p).length)))(i), 5, (0, 0, 0), q, hard=10), 'c')
s.seg('core', (0, 0, 0)); s.add('core', ball((0, 0, 0), 1.12, W, sub=1, hard=10), 'g'); s.seg('d2', (0, 0, 0))
for i in range(7): t = i / 7 * math.tau; s.add('d2', rock((math.cos(t) * 3.9, .35 * math.sin(i * 2.6), math.sin(t) * 3.9), (.5, .62, .5), two('#3d4a5c', '#94a7b8'), 70 + i, 9))

# ---- Bull Demon: a horned heart in broken armour
h = Asset('SoulHeart'); hs = skin([ball((.82, .75, 0), (1.15, 1.1, .98), W), ball((-.82, .75, 0), (1.15, 1.1, .98), W), ball((0, -.1, 0), (1.45, 1.25, 1.0), W), tube([(0, -.4, 0), (0, -1.5, 0), (0, -2.5, 0)], [1.25, .72, .03], W, 10, 6)], .17, 300, 2)
def armour(p, n, i): return mix(mix(rgb('#3a0a1c'), rgb('#c2243a'), .5 + .45 * n[1] - .25 * n[2]), rgb('#241a38'), .75 * (i % 3 == 0))
shatter(h, hs, 17, 6, armour, '#7a1026', .8); h.seg('core', (0, 0, 0)); h.add('core', blob([ball((.7, .7, 0), (.85, .8, .7), W), ball((-.7, .7, 0), (.85, .8, .7), W), ball((0, -.1, 0), (1.1, .95, .72), W), tube([(0, -.4, 0), (0, -1.9, 0)], [.9, .05], W, 9, 4)], .16, 260, 3), 'g')
h.seg('d1', (0, 0, 0)); h.seg('d2', (0, 0, 0))
for q in (1, -1):
    for sh in (tube([(1.05, 1.5, 0), (2.3, 1.75, -.1), (3.1, 2.6, -.4), (3.0, 3.9, -.9)], [.5, .46, .32, .01], lambda p, n: mix(rgb('#1b1424'), rgb('#ffc23d'), smooth(2.3, 3.4, p[1])), 8, 12), tube([(1.62, 1.6, -.03), (1.9, 1.66, -.06)], [.6, .6], gold, 10, 2)): h.add('d1', sh if q > 0 else mirror(sh))
for i in range(9): t = i / 9 * math.tau; h.add('d2', ring(.42, .1, two('#4a3a24', '#e0a63a') , (math.cos(t) * 3.05, -.35 + .12 * math.sin(i * 2), math.sin(t) * 3.05), rot(90 * (i % 2), -math.degrees(t), 0), 10, 5))

# ---- Forest King (boss only): a lotus that opens a layer at a time, crowned with his antlers
l = Asset('SoulLotus'); layers = ((5, .95, 3.3, .92, '#0f6a45', '#7fe07a'), (6, 1.12, 3.0, .98, '#8a1f6a', '#ff8ad0'), (7, 1.28, 2.6, 1.0, '#c04a9a', '#ffe0f4'))
for li, (n, r0, H, wd, c0, c1) in enumerate(layers):
    for i in range(n):
        t = (i + .5 * (li % 2)) / n * math.tau + li * .3; out = Vector((math.cos(t), 0, math.sin(t))); side = Vector((-math.sin(t), 0, math.cos(t))); bm = bmesh.new(); rows = []
        for j in range(8):
            u = j / 7; w = wd * math.sin(min(1, u * .93 + .09) * math.pi) ** .75 * (1.02 if u < .98 else .1); rad = r0 * (.45 + 1.0 * math.sin(u * math.pi * .86) ** .8) * (1 if u < .9 else .55); base = Vector((0, -2.1 + H * u * 1.22, 0))
            rows.append([bm.verts.new(B(base + out * (rad - .3 * abs(x) ** 2 * w) + side * x * w)) for x in (-1, -.5, 0, .5, 1)])
        for a, b in zip(rows, rows[1:]):
            for j in range(4): bm.faces.new((a[j], a[j+1], b[j+1], b[j]))
        bm.normal_update(); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.09); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        nm = f'p{2 - li}_{i}'; l.seg(nm, tuple(Vector((0, -2.0, 0)) + out * r0 * .45)); l.add(nm, Shape(bm, (lambda a_, b_: lambda p, nn: mix(rgb(a_), rgb(b_), smooth(-1.9, 1.5, p[1]) * (.82 + .18 * nn[1])))(c0, c1), 40), 'm')
l.seg('core', (0, 0, 0)); l.add('core', lathe([(.02, -1.5), (.75, -1.0), (.95, -.2), (.7, .7), (.3, 1.3), (.02, 1.9)], W, 9, hard=10), 'g'); l.seg('d1', (0, 0, 0)); l.seg('d2', (0, 0, 0))
ant = lambda p, n: mix(rgb('#5a3a22'), rgb('#ffe7a8'), smooth(.8, 4, p[1]))
for q in (1, -1):
    for sh in [tube(P, R_, ant, 7, 10) for P, R_ in (([(.9, -2.2, .3), (2.5, -1.3, .5), (3.1, .8, .4), (2.7, 3.2, .1)], [.34, .3, .22, .01]), ([(2.95, .1, .45), (3.9, 1.0, .3), (4.1, 2.3, .1)], [.2, .16, .01]), ([(3.1, 1.2, .35), (2.5, 2.0, -.3), (2.2, 2.9, -.6)], [.17, .13, .01]))]: l.add('d1', sh if q > 0 else mirror(sh))
for i in range(6): t = i / 6 * math.tau; c = (math.cos(t) * 3.6, -.9 + .5 * math.sin(i * 2.1), math.sin(t) * 3.6); l.add('d2', ball(c, .2, W, sub=1), 'g')
for i in range(5): t = i / 5 * math.tau + .3; l.add('d1', tube([(math.cos(t) * .3, -2.0, math.sin(t) * .3), (math.cos(t) * 1.1, -2.7, math.sin(t) * 1.1), (math.cos(t + .5) * 1.5, -3.5, math.sin(t + .5) * 1.5)], [.24, .17, .01], '#5a3a22', 6, 6))

# ---- Bamboo Bear: a tied bundle of bamboo that splits stave by stave
b = Asset('SoulBamboo'); rnd = random.Random(4); cane = lambda p, n: mix(rgb('#1f6a3c'), rgb('#c2ea74'), .42 + .3 * n[1] + .3 * n[0] + (.45 if abs(abs(p[1]) % 1.5 - .75) < .1 else 0)); k = 0
for i in range(9):
    t = i / 9 * math.tau; c, s_ = math.cos(t), math.sin(t)
    for up in (1, -1): L = 2.6 + .45 * ((i * 2 + up) % 3) / 2; b.seg(f's{k}', (c * 1.35, up * 1.3, s_ * 1.35)); b.add(f's{k}', tube([(c * 1.42, up * .04, s_ * 1.42), (c * 1.5, up * L * .5, s_ * 1.5), (c * 1.12, up * L, s_ * 1.12)], [.52, .52, .4], cane, 7, 6), 'c'); k += 1
b.seg('core', (0, 0, 0)); b.add('core', ball((0, 0, 0), (1.15, 2.2, 1.15), W, sub=2, hard=10), 'g'); b.seg('d1', (0, 0, 0)); b.seg('d2', (0, 0, 0))
for y in (1.55, -1.55): b.add('d1', ring(2.02, .2, two('#8e1f2c', '#ff6a55'), (0, y, 0), None, 22, 6)); b.add('d1', ball((0, y, -2.1), (.36, .36, .2), gold, sub=2))
for i in range(6): t = i / 6 * math.tau; c, s_ = math.cos(t), math.sin(t); b.add('d2', tube([(c * 3.1, .3 * math.sin(i * 2.3), s_ * 3.1), (c * 3.6 - s_ * .5, .5, s_ * 3.6 + c * .5), (c * 3.7 - s_ * 1.3, .1, s_ * 3.7 + c * 1.3)], [.06, .36, .02], two('#2f8a48', '#d6f28a'), 4, 4, .2))

A = [m, s, h, l, b]
for a in A: a.bake().export()
for i, a in enumerate(A): a.to_scene(((2 - i) * 9.4 * .92, 4.4, 0))
render(ROOT / 'assets/preview/souls.png', (0, 7, -56), (0, 4.4, 0), lens=48, size=(2000, 760), ground=False)
