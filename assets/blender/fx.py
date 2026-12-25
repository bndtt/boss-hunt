import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import *
from parts import *
fresh(); W = '#ffffff'
def star(n, R1, R2, off=0): return [((R1 if i % 2 == 0 else R2) * math.sin(i / (2 * n) * math.tau + off), (R1 if i % 2 == 0 else R2) * math.cos(i / (2 * n) * math.tau + off)) for i in range(2 * n)]

# Soul crystal: a flame-shaped gem cut into shards. Each shard is its own piece, so gaps can open and let the core light leak out.
soul = Asset('Soul'); rnd = random.Random(12); prof = [(.02, -2.35), (.95, -1.75), (1.75, -.75), (1.95, .15), (1.62, 1.15), (1.0, 2.1), (.42, 2.95), (.02, 3.75)]
seeds = []
while len(seeds) < 20:
    c = Vector((rnd.uniform(-1.9, 1.9), rnd.uniform(-2.1, 3.1), rnd.uniform(-1.9, 1.9))); R0 = np.interp(c.y, [h for _, h in prof], [r for r, _ in prof])
    if .55 * R0 < math.hypot(c.x, c.z) < .98 * R0 and all((c - s).length > .85 for s in seeds): seeds.append(c)
for i, c in enumerate(seeds):
    bm = lathe(prof, W, 9, hard=10).bm
    for j, o in enumerate(seeds):
        if i == j: continue
        r = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=B((c + o) / 2), plane_no=B(o - c), clear_outer=True)
        ed = [e for e in r['geom_cut'] if isinstance(e, bmesh.types.BMEdge)]
        if ed: bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if len(e.link_faces) < 2], sides=0)
    if len(bm.verts) < 4: continue
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); vs = [Vector(R(v.co)) for v in bm.verts]; m = sum(vs, Vector()) / len(vs); n = f's{i}'; soul.seg(n, tuple(m))
    def col(p, nn, ii=i): out = math.hypot(p[0], p[2]) / max(.1, np.interp(p[1], [h for _, h in prof], [r for r, _ in prof])); return mix(rgb('#8e93c9'), mix(rgb('#1a1a3a'), rgb('#474c86'), .5 + .5 * nn[1] + .1 * (ii % 3)), smooth(.55, .95, out))
    soul.add(n, Shape(bm, col, 10), 'c')
soul.seg('core', (0, 0, 0)); soul.add('core', lathe([(r * .8, h * .8) for r, h in prof], W, 9, hard=10), 'g')

fx = Asset('Fx')
def one(n, *sh, mat='g'):
    fx.seg(n, (0, 0, 0))
    for s_ in sh: fx.add(n, s_, mat)
def crescent(n, span, thick, seg=40):
    bm = bmesh.new(); A, Bb = [], []
    for i in range(seg + 1):
        u = i / seg; a = math.radians(-span / 2 + span * u); w = math.sin(u * math.pi) ** .75; A.append(bm.verts.new(B((math.sin(a), 0, -math.cos(a))))); k = 1 - thick * w; Bb.append(bm.verts.new(B((math.sin(a) * k, .012 * w, -math.cos(a) * k))))
    for i in range(seg): bm.faces.new((A[i], A[i+1], Bb[i+1], Bb[i]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); g = bmesh.ops.extrude_face_region(bm, geom=bm.faces[:]); bmesh.ops.translate(bm, verts=[v for v in g['geom'] if isinstance(v, bmesh.types.BMVert)], vec=(0, 0, .015)); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); one(n, Shape(bm, W, 30))
crescent('slash', 200, .3); crescent('slashThin', 230, .11); crescent('slashWide', 160, .5)
one('ring', ring(1, .035, W, seg=48, rs=5)); one('ringFat', ring(.88, .12, W, seg=48, rs=4, squash=.12)); 
bm = bmesh.new(); G = []
for r_, y in ((1, 0), (.93, .35), (1.0, .7), (1.25, 1.0)): G.append([bm.verts.new(B((r_ * (1 + .05 * (i % 2)) * math.cos(i / 32 * math.tau), y, r_ * (1 + .05 * (i % 2)) * math.sin(i / 32 * math.tau)))) for i in range(32)])
for a, b in zip(G, G[1:]):
    for i in range(32): bm.faces.new((a[i], a[(i+1) % 32], b[(i+1) % 32], b[i]))
g = bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.02); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); one('wave', Shape(bm, W, 40))
one('shard', lathe([(.01, -1), (.28, -.15), (.2, .2), (.01, 1)], W, 4, hard=10)); one('petal', plate([(0, -.5), (.28, -.1), (.3, .25), (.1, .5), (0, .4), (-.1, .5), (-.3, .25), (-.28, -.1)], .05, W, ridge=.3)); one('star4', plate(star(4, 1, .1), .05, W, ridge=.5)); one('star8', plate(star(8, 1, .16), .05, W, ridge=.5)); one('spark', lathe([(.005, -1), (.035, 0), (.005, 1)], W, 4))
one('rays', *[plate([(math.sin(a) * .06, math.cos(a) * .06), (math.sin(a - w) , math.cos(a - w)), (math.sin(a + w), math.cos(a + w))], .004, W) for i in range(18) for a, w in [(i / 18 * math.tau, .05 + .05 * (i % 3) / 2)]])
one('sheet', box((0, 0, 0), (1, .02, 1), W)); one('beam', lathe([(1, 0), (1, 1)], W, 24)); one('cone', lathe([(1, 0), (.02, 1)], W, 20))
rn = rot(90, 0, 0); circ = [ring(1, .012, W, seg=56, rs=4), ring(.9, .006, W, seg=56, rs=4), ring(.58, .01, W, seg=40, rs=4), ring(.2, .012, W, seg=24, rs=4)]
for k in range(2):
    P = [Vector((math.sin(i / 3 * math.tau + k * math.pi / 3) * .9, 0, math.cos(i / 3 * math.tau + k * math.pi / 3) * .9)) for i in range(3)]
    for a, b in zip(P, P[1:] + P[:1]): circ.append(tube([a, b], [.008, .008], W, 4, 1))
rnd = random.Random(5)
for i in range(24):
    a = i / 24 * math.tau; c = Vector((math.sin(a), 0, math.cos(a))); t = Vector((math.cos(a), 0, -math.sin(a)))
    for q in range(3): u = c * (.925 + .025 * q) + t * rnd.uniform(-.02, .02); v = c * (.925 + .025 * rnd.randint(0, 2)) + t * rnd.uniform(-.05, .05); circ.append(tube([u, v + Vector((0, 1e-4, 0))], [.006, .006], W, 3, 1))
for i in range(6): a = i / 6 * math.tau; circ.append(ring(.09, .008, W, (math.sin(a) * .74, 0, math.cos(a) * .74), seg=14, rs=3))
one('circle', *circ)
one('rockA', rock((0, .5, 0), (1, 1.3, .9), two('#2b2a44', '#7d7fb0'), 3), mat='m'); one('rockB', rock((0, .3, 0), (1.2, .8, 1), two('#2b2a44', '#7d7fb0'), 8), mat='m'); one('fang', lathe([(.5, 0), (.36, .5), (.02, 1.7)], two('#24233c', '#6f72a6'), 5, hard=12), mat='m')
bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1); bmesh.ops.reverse_faces(bm, faces=bm.faces); one('dome', Shape(bm, lambda p, n: mix(rgb('#1b1440'), rgb('#04030c'), smooth(-.5, .6, abs(p[1]))), 80), mat='m')
bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1); bmesh.ops.reverse_faces(bm, faces=bm.faces); one('night', Shape(bm, lambda p, n: mix(mix(rgb('#b9a4dc'), rgb('#5a4a92'), smooth(-.02, .2, p[1])), rgb('#1a1438'), smooth(.12, .7, p[1])), 80), mat='m')
rs = random.Random(3); st_ = []
for i in range(150):
    d = Vector((rs.gauss(0, 1), abs(rs.gauss(0, 1)) + .12, rs.gauss(0, 1))).normalized(); st_.append(ball(tuple(d * .97), rs.uniform(.0016, .0045), W, sub=1))
one('stars', *st_)
cl_ = [ball((x, y, z), r_, lambda p, n: mix(rgb('#2a2550'), rgb('#8f8bd0'), .5 + .5 * n[1])) for x, y, z, r_ in ((0, 0, 0, .55), (.55, -.05, .1, .42), (-.55, -.08, -.05, .44), (.2, .22, -.2, .4), (-.25, .2, .22, .38), (.95, -.12, 0, .26), (-.95, -.14, .05, .27))]; one('cloud', blob(cl_, .09, 420), mat='m')

# Spirits: they are drawn as pure light in the game, so only the silhouette matters.
dr = Asset('DragonSpirit').seg('head', (0, 0, 0)).seg('body', (0, 0, 0)).seg('leg', (0, 0, 0)).seg('tail', (0, 0, 0)); gj = two('#0f9e74', '#c8ffe8')
dragon_head(dr, 'head', (0, 0, 0), rot(-90, 0, 0) @ rot(0, 180, 0), 1.6, gj, '#f4fff0', '#58ffc0', '#ffffff')
dr.add('body', tube([(0, 0, 1.0), (0, .06, 0), (0, 0, -1.0)], [.92, 1.0, .92], gj, 9, 4)); dr.add('body', plate([(-.8, 0), (.0, 1.15), (.35, .5), (.8, 0)], .22, '#58ffc0', m_z := rot(0, 90, 0), (0, .85, 0), .5)); dr.add('body', plate([(-.7, .1), (.7, .1), (.5, -.12), (-.5, -.12)], .9, '#fff3c0', rot(0, 90, 0), (0, -.88, 0)))
dr.add2('leg', tube([(.7, -.3, 0), (1.6, -.9, .3), (1.9, -1.7, -.5)], [.38, .3, .2], gj, 7, 6)) if False else [dr.add('leg', q_) for s_ in (0, 1) for t_ in [[tube([(.7, -.3, 0), (1.6, -.9, .3), (1.9, -1.7, -.5)], [.38, .3, .2], gj, 7, 6)] + [tube([(1.9, -1.6, -.5), (1.9 + d_, -2.0, -1.0), (1.9 + d_ * 1.6, -2.4, -1.1)], [.16, .13, .01], '#f4fff0', 5, 4) for d_ in (-.35, 0, .35)]] for q_ in [(mirror(z_) if s_ else z_) for z_ in t_]]
for i in range(5): t = (i - 2) * .42; dr.add('tail', spike((0, 0, 0), (math.sin(t) * 1.6, .9 * math.cos(t * 1.3), 3.2 - abs(t)), .5, '#8dffd6', (math.sin(t) * .5, .3, 0), .5))
sb = Asset('SunBird').seg('body', (0, 0, 0)).seg2('wing', (.7, .3, 0), 'body').seg('tail', (0, 0, 1.6), 'body'); og = lambda p, n: mix(rgb('#ff7a1c'), rgb('#fff2b0'), .5 + .5 * n[1])
sb.add('body', blob([ball((0, 0, 0), (.9, .85, 1.7), og), tube([(0, .2, -1.2), (0, .9, -2.1), (0, 1.35, -2.8)], [.62, .42, .4], og, 9, 6), ball((0, 1.4, -2.95), (.42, .4, .5), og)], .13, 700)); sb.add('body', tube([(0, 1.4, -3.35), (0, 1.15, -4.1)], [.22, .01], '#ffffff', 6, 4))
for i in range(3): sb.add('body', spike((0, 1.7, -2.9 + .15 * i), ((i - 1) * .5, 2.9, -2.2 + .3 * i), .16, '#fff2b0', (0, .2, -.1), .4))
for i in range(11):
    u = i / 10; tip = Vector((2.4 + 5.2 * math.sin(u * 1.75), 1.5 - .6 * u, -1.6 + 4.6 * u ** 1.4)) if u < .75 else Vector((7.2 - 9 * (u - .75), 1.05 - .4 * (u - .75), 1.5 + 4.5 * (u - .75))); b0 = Vector((.6 + .8 * u * (1 - u) * 4, .4, -.5 + 1.3 * u)); sb.add2('wing', tube([b0, (b0 + tip) / 2 + Vector((.2, .75, -.35)), tip], [.3, .42, .01], lambda p, n: mix(rgb('#ff8a1c'), rgb('#fff6cc'), smooth(1, 6.5, abs(p[0]))), 5, 7, .22))
for i in range(5): t = (i - 2) * .3; sb.add('tail', tube([(0, 0, 1.4), (t * 1.6, .5 + .2 * abs(t), 3.8), (t * 3.4, -.1, 6.4 - 1.5 * abs(t)), (t * 4.4, .7, 8.4 - 2.4 * abs(t))], [.3, .3, .34, .02], og, 5, 12, .3))
for a in (soul, fx, dr, sb): a.bake().export()
soul.to_scene((-9, 4, 0), 1.3)
for i in range(9): 
    o = dr.meshes; t = i / 9
for m in dr.meshes:
    k = Asset('x'); k.meshes = [m]; k.to_scene({'head': (-1.5, 3, -2), 'body': (-1.5, 3, 2), 'leg': (-1.5, 3, 2), 'tail': (-1.5, 3, 4)}[m['seg']], .9)
sb.to_scene((9, 3.4, 0), .9)
for m in fx.meshes:
    if m['seg'] in ('circle', 'cloud', 'slash'): k = Asset('x'); k.meshes = [m]; k.to_scene({'circle': (0, 8.6, 4), 'cloud': (-8, 11, 3), 'slash': (6, 9, 3)}[m['seg']], 3)
render(ROOT / 'assets/preview/fx.png', (3, 12, -30), (0, 5, 0), lens=42, size=(1700, 1000))
