"""The Underwater Palace's soul shells. Segment names as in souls.py, plus the boss soul's own: c1..c6 = talons in the
order they let go, pearl = the pearl's skin.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_underwater.py"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
pearl = lambda p, n: mix(mix(rgb('#a48fd8'), rgb('#fff4e6'), .5 + .5 * n[1]), rgb('#8ef0ea'), .6 * smooth(.25, .95, abs(n[0])))
coral = two('#e8406a', '#ffc0ae')
def twig(a, seg, p, d, L, r, k, rnd):
    p, d = Vector(p), Vector(d).normalized(); e = p + d * L; a.add(seg, tube([p, p + d * L * .5 + Vector((rnd.uniform(-.1, .1), .06, rnd.uniform(-.1, .1))), e], [r, r * .85, r * .7], coral, 6, 4)); a.add(seg, ball(tuple(e), r * .78, '#ffe9d6', sub=1))
    if k: [twig(a, seg, e, Matrix.Rotation(q * math.radians(34), 3, Vector((.3, .1, 1))) @ d, L * .75, r * .72, k - 1, rnd) for q in (1, -1)]

# ---- Pearl Crab, Sea Horse: a scallop standing on its hinge, ajar over a glowing pearl. Every rib is a shard
c = Asset('SoulClam'); rnd = random.Random(4); H = Vector((0, -2.35, 0)); k = 0
for q in (1, -1):
    for i in range(7):
        t = (i - 3) / 3; g = math.radians(66 * t); d = Vector((math.sin(g), math.cos(g), 0)); L = 4.9 - .95 * abs(t) ** 1.6
        P_ = [H + d * .25 + Vector((0, 0, .12 * q)), H + d * L * .3 + Vector((0, 0, 1.35 * q)), H + d * L * .65 + Vector((0, 0, 1.75 * q)), H + d * L + Vector((0, 0, .95 * q))]
        col = (lambda i_, L_: lambda p, n: mix(mix(rgb('#d9486f') if i_ % 2 else rgb('#f08a86'), rgb('#ffe3d0'), smooth(.9, 4.6, (Vector(p) - H).length) * .85 + .15 * n[1]), rgb('#fff8ee'), .8 * (math.sin((Vector(p) - H).length * 4.2) > .72)))(i, L)
        R_ = lambda f: math.tan(math.radians(10.4)) * L * f; a_ = tube(P_, [.12, R_(.36), R_(.72), R_(.93)], col, 8, 11, .5, up=(0, 0, 1), hard=40); m = P_[2] * .5 + P_[1] * .5; c.seg(f's{k}', tuple(m)); c.add(f's{k}', a_)
        c.add(f's{k}', ball(tuple(P_[3]), (R_(.93), .34, R_(.47)), '#fff6ea', rot(0, 0, -math.degrees(g)), sub=2)); k += 1
c.seg('core', (0, 0, 0)); c.add('core', ball((0, .1, 0), 1.2, W, sub=2), 'g'); c.seg('d1', (0, 0, 0)); c.seg('d2', (0, 0, 0))
c.add('d1', lathe([(.3, -.5), (1.0, -.35), (1.25, 0), (.8, .3), (.2, .35)], gold, 10, (0, -2.6, 0), hard=20))
for q in (1, -1): c.add('d1', plate([(0, -.45), (1.5, -.3), (1.75, .5), (.3, .7)] if q > 0 else [(0, -.45), (-1.5, -.3), (-1.75, .5), (-.3, .7)], .5, gold, at=(0, -2.45, 0), ridge=.4)); twig(c, 'd1', (.9 * q, -2.6, .3 * q), (q * 1.4, .8, .3 * q), 1.0, .2, 2, rnd); twig(c, 'd1', (.5 * q, -2.7, -.6 * q), (q * .7, .5, -1 * q), .7, .17, 1, rnd)
for i in range(8): t = i / 8 * math.tau; r = 3.5 + .35 * (i % 2); c.add('d2', ball((math.cos(t) * r, -.6 + (i * 3 % 8) * .32, math.sin(t) * r), .16 + .06 * (i % 3), W, sub=1), 'g')

# ---- Lantern Fish, Shark Guard, Tide Kraken: a lantern of sea glass in the jaws of something from the deep
l = Asset('SoulLantern'); glass = lathe([(.02, -2.0), (1.0, -1.85), (1.75, -.95), (1.95, .1), (1.6, 1.15), (.95, 1.8), (.02, 1.95)], W, 10).bm; bmesh.ops.subdivide_edges(glass, edges=glass.edges[:], cuts=1, use_grid_fill=True)
def sea(p, n, i): return mix(mix(rgb('#06264e'), rgb('#1f9fc0'), .45 + .4 * n[1] + .1 * (i % 3)), rgb('#a8fff0'), .75 * smooth(.6, .95, n[1] * .6 + n[0] * .55 + .25))
shatter(l, glass, 15, 9, sea, '#7dfff0', .85); l.seg('core', (0, 0, 0)); l.add('core', ball((0, 0, 0), (1.3, 1.45, 1.3), W, sub=2, hard=10), 'g'); l.seg('d1', (0, 0, 0)); l.seg('d2', (0, 0, 0))
abyss, bronze = two('#160f38', '#5a4bb0'), two('#7a4410', '#ffc860')
l.add('d1', lathe([(1.5, 0), (1.25, .28), (.75, .5), (.5, .95), (.02, 1.0)], bronze, 10, (0, 1.6, 0), hard=20)); l.add('d1', ring(1.45, .15, bronze, (0, 1.62, 0), None, 20, 5))
for i in range(4): t = i / 4 * math.tau + .78; l.add('d1', tube([(math.cos(t) * r, y, math.sin(t) * r) for r, y in ((1.35, 1.65), (2.12, .75), (2.2, -.5), (1.6, -1.7))], [.11, .14, .14, .11], bronze, 5, 10))
l.add('d1', lathe([(.02, -1.4), (1.1, -1.25), (2.0, -.6), (2.35, .15), (2.05, .25), (1.6, -.3), (.02, -.6)], abyss, 14, (0, -1.9, 0), hard=35))
for i in range(11): t = i / 11 * math.tau; b_ = Vector((math.cos(t), 0, math.sin(t))); h_ = 1.35 if i % 2 else .85; l.add('d1', tube([b_ * 2.18 + Vector((0, -1.75, 0)), b_ * 2.5 + Vector((0, -1.75 + h_ * .55, 0)), b_ * 2.28 + Vector((0, -1.75 + h_, 0))], [.26, .17, .01], '#f4fff2', 6, 5, up=(-b_.z, 0, b_.x), hard=60))
for q in (1, -1):
    l.add('d1', plate([(0, .2), (1.1, .95), (.95, .2), (1.45, -.1), (.8, -.45), (.9, -1.1), (0, -.7)] if q > 0 else [(0, .2), (-1.1, .95), (-.95, .2), (-1.45, -.1), (-.8, -.45), (-.9, -1.1), (0, -.7)], .22, two('#2a1c6a', '#28d0d8'), rot(0, 0, 8 * q), (2.05 * q, -2.4, 0), .5)); l.add('d1', ball((.95 * q, -2.45, -1.75), .3, '#ffe66a', sub=2)); l.add('d1', ball((.98 * q, -2.43, -2.0), .14, '#120a24', sub=1))
l.add('d1', tube([(0, 2.4, 0), (.15, 3.5, .1), (1.3, 4.35, 0), (2.7, 3.9, -.1), (3.05, 2.75, 0)], [.3, .22, .17, .13, .1], abyss, 7, 18, up=(0, 0, 1))); l.add('d1', ball((3.05, 2.35, 0), .46, W, sub=2, hard=20), 'g')
for (x, y), (u, v) in (((.12, 3.3), (-.75, 4.0)), ((.6, 4.0), (.15, 5.0)), ((1.4, 4.25), (1.35, 5.2))): l.add('d1', spike((x, y, 0), (u, v, 0), .3, two('#2a1c6a', '#28d0d8'), flat=.4, n=3, seg=5, up=(0, 0, 1)))
for i in range(7): t = i / 7 * math.tau; l.add('d2', ball((math.cos(t) * 3.4, -.9 + .85 * math.sin(i * 2.3), math.sin(t) * 3.4), .13 + .07 * (i % 3), W, sub=1), 'g')

# ---- Sea Dragon King (boss only): a pearl in his fist. One talon lets go with every rarity
D = Asset('SoulClaw'); scale_ = lambda p, n: mix(mix(rgb('#0a2a52'), rgb('#1fa8b4'), .5 + .45 * n[1] - .2 * n[2]), rgb('#bff8e8'), .4 * smooth(.6, .95, n[1]) + .3 * (math.sin(p[1] * 7 + 3 * math.atan2(p[2], p[0])) > .8)); PR = 2.0
D.seg('core', (0, 0, 0)); D.add('core', ball((0, 0, 0), PR * .93, W, sub=3), 'g'); D.seg('pearl', (0, 0, 0)); D.seg('d1', (0, 0, 0)); D.seg('d2', (0, 0, 0))
# the pearl's skin is three spiral bands, so the light inside shows between them
for g in range(3):
    bm = bmesh.new(); rows = []
    for i in range(23):
        v = i / 22; la = (v - .5) * math.pi * .985; row = []
        for j, (u, r) in enumerate([(-1, .95), (-.92, 1.0), (-.45, 1.03), (0, 1.04), (.45, 1.03), (.92, 1.0), (1, .95)]):
            lo = g / 3 * math.tau + 2.3 * math.sin(la) + u * math.pi / 3 * (.70 + .12 * math.sin(v * 9 + g * 2)); row.append(bm.verts.new(B((math.cos(la) * math.cos(lo) * PR * r, math.sin(la) * PR * r, math.cos(la) * math.sin(lo) * PR * r))))
        rows.append(row)
    for a, b in zip(rows, rows[1:]):
        for j in range(6): bm.faces.new((a[j], a[j + 1], b[j + 1], b[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); s_ = Shape(bm, pearl, 60)
    if sum(f.normal.dot(f.calc_center_median()) for f in bm.faces) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    D.add('pearl', s_, 'c')
D.add('d1', blob([ball((0, -2.75, 0), (1.75, .75, 1.65), scale_), tube([(0, -2.9, 0), (0, -4.2, .15), (0, -5.6, .5)], [1.35, 1.1, 1.3], scale_, 12, 8)], .16, 800, 4, .2))
D.add('d1', ring(1.28, .24, gold, (0, -4.15, .12), rot(4, 0, 0), 24, 6, 30)); D.add('d1', ball((0, -4.15, -1.25), .42, '#ff6a6e', sub=2, hard=15), 'c')
for i in range(9): t = i / 9 * math.tau; d = Vector((math.cos(t), 0, math.sin(t))); D.add('d1', spike(d * 1.05 + Vector((0, -4.5, .2)), d * (2.5 + .4 * (i % 2)) + Vector((0, -5.3 + .5 * (i % 2), .3)), .42, two('#1390a8', '#d8fff4'), (0, .35, 0), .35))
for i, deg in enumerate((32, -32, 92, -92, 150, -150)):
    t = math.radians(deg); o = Vector((math.sin(t), 0, -math.cos(t))); nm = f'c{i + 1}'; Y = lambda y: Vector((0, y, 0)); D.seg(nm, tuple(o * 1.35 + Y(-2.65)), 'd1'); up_ = tuple(Vector((0, 1, 0)).cross(o)); side = Vector(up_)
    D.add(nm, tube([o * 1.2 + Y(-2.75), o * 2.35 + Y(-2.0), o * 2.85 + Y(-.5), o * 2.62 + Y(.75)], [.62, .60, .52, .46], scale_, 9, 12, .9, up=up_)); D.add(nm, ball(tuple(o * 2.8 + Y(-.55)), (.62, .6, .62), scale_)); D.add(nm, ball(tuple(o * 2.6 + Y(.8)), (.54, .5, .54), scale_)); D.add(nm, ring(.5, .13, gold, tuple(o * 2.5 + Y(1.02)), Matrix.Rotation(math.radians(32), 3, side) @ Matrix.Identity(3), 12, 5, 30))
    D.add(nm, tube([o * 2.55 + Y(.9), o * 2.35 + Y(1.75), o * 1.55 + Y(2.5), o * .55 + Y(2.62)], [.44, .37, .24, .01], lambda p, n: mix(mix(rgb('#a86a10'), rgb('#ffdc74'), .5 + .5 * n[1]), rgb('#fffbe6'), smooth(1.9, .7, math.hypot(p[0], p[2]))), 8, 12, .8, up=up_, hard=40))
    for y, r, L in ((-1.55, 2.95, 1.0), (-.35, 3.25, 1.1), (.65, 3.0, .8)): D.add(nm, spike(o * (r - .3) + Y(y), o * (r + L * .75) + Y(y + L * .75), .26, two('#1390a8', '#ffb09a'), flat=.4, n=3, seg=5, up=up_))
for i in range(9): t = i / 9 * math.tau; D.add('d2', lathe([(.02, -.2), (.2, 0), (.13, .2), (.02, .5)], W, 6, (math.cos(t) * 4.5, -.8 + (i * 4 % 9) * .36, math.sin(t) * 4.5), hard=40), 'g')

A = [c, l, D]
for a in A: a.bake().export()
fresh()
for i, a in enumerate(A): a.to_scene(((1 - i) * 10.5, 5.6 if a is D else 4.8, 0))
render(ROOT / 'assets/preview/souls_underwater.png', (6, 9, -46), (0, 4.8, 0), lens=48, size=(1700, 850), ground=False)
