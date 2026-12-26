"""Mirror Flats scenery and its boss gate: salt shore, cactus island, open lake, village, first light; at the end the sun comes up, and its reflection is the moon.
Above the water it is morning, in the reflection it is still night. blender -b --factory-startup --python-exit-code 1 -P assets/blender/scenery_mirror.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from region_kit import *
from mirror_kit import *
from mirror_kit import _t, _shape
from circus_kit import resize
import region_kit
fresh()
S = Asset('MirrorScenery'); I3 = Matrix.Identity(3)
def seg(n): S.seg(n, (0, 0, 0)); return n
def A_(nm, shapes, mt='m'): [S.add(nm, s, mt) for s in shapes]
ROCKL, ROCKW, SNOW, LEAFC = _t('#7c6cac', '#c8a4c4'), _t('#a87098', '#f4b8a4'), _t('#c4b0d4', '#fff4ea'), _t('#3a6c7c', '#a4d4c0')
def flat(pts, col, y=.2): # a sheet on the ground
    f = [Vector((x, y, z)) for x, z in pts]; return _shape([f if (f[1] - f[0]).cross(f[2] - f[0]).y > 0 else f[::-1]], col)
def puddle(r, seed=1, n=13, rz=None, at=(0, 0), wet=True):
    """A hole in the morning: night sky, with a pale crust round it."""
    q = random.Random(seed); R_ = [q.uniform(.8, 1.12) for _ in range(n)]; P = lambda i, k: Vector((at[0] + math.cos(i / n * math.tau) * r * R_[i % n] * k, 0, at[1] + math.sin(i / n * math.tau) * (rz or r) * R_[i % n] * k)); c = Vector((at[0], .2, at[1])); up = Vector((0, 1, 0)); F_, G_, H_ = [], [], []
    for i in range(n): F_.append([c, P(i + 1, .5) + up * .2, P(i, .5) + up * .2]); F_.append([P(i, .5) + up * .2, P(i + 1, .5) + up * .2, P(i + 1, 1) + up * .2, P(i, 1) + up * .2]); G_ += [[P(i, 1) + up * .2, P(i + 1, 1) + up * .2, P(i + 1, 1.04) + up * .42, P(i, 1.04) + up * .42], [P(i, 1.04) + up * .42, P(i + 1, 1.04) + up * .42, P(i + 1, 1.22), P(i, 1.22)]]
    o = lambda L: [f if (f[1] - f[0]).cross(f[2] - f[0]).y > 0 else f[::-1] for f in L]
    return [surf(o(F_), lambda p, n: mix(rgb('#10123c'), rgb('#3c489c'), smooth(.1, 1.1, math.hypot((p[0] - at[0]) / r, (p[2] - at[1]) / (rz or r)))), 80), surf(o(G_), SNOW, 50)]
def pstars(r, n, seed=1, at=(0, 0), k=.2, y=.3): q = random.Random(seed); return [octa((at[0] + math.cos(i * 2.4 + seed) * r * math.sqrt((i + .6) / n) * .82, y, at[1] + math.sin(i * 2.4 + seed) * r * math.sqrt((i + .6) / n) * .82), k * q.uniform(.7, 1.5), STARM, .5) for i in range(n)]
def ground_moon(x, z, r, a=0): return moon((x, .3, z), r, rot(0, a, 0) @ rot(90, 0, 0), MOONM, .12)
def twin(nm, shapes, y, lo='#12143c', hi='#8494e4', k=1.0):
    """The shapes above the pane, and what the water makes of them."""
    for sh, mt in shapes:
        S.add(nm, sh, mt)
        if k: S.add(nm, flipy(sh, y, nightly(sh.color, lo, hi)) if mt == 'm' else flipy(sh, y), mt)
M_ = lambda L: [(s, 'm') for s in L]
def tree(at, h, crown, r=1.0, seed=1, pads=6):
    """Bent by the wind, with its leaves in flat clouds."""
    q = random.Random(seed); at = Vector(at); T_ = [at, at + Vector((h * .05, h * .3, 0)), at + Vector((-h * .06, h * .58, h * .03)), at + Vector((h * .02, h * .84, 0))]; P = catmull(T_, 12); o = [tube(T_, [.07 * h, .045 * h, .034 * h, .018 * h], WOODM, 6, 7, 1, V3)]; B_ = []
    for i in range(pads):
        a = i * 2.4 + seed; u = .5 + .5 * i / pads; b = P[int(u * 12)]; L = h * (.44 - .26 * i / pads) * q.uniform(.85, 1.1); e = b + Vector((math.cos(a) * L, h * .12, math.sin(a) * L)); o.append(tube([b, (b + e) / 2 + Vector((0, -.02 * h, 0)), e], [.02 * h, .016 * h, .01 * h], WOODM, 4, 3, 1, V3)); k = h * .2 * r * q.uniform(.85, 1.15); B_.append(ball(tuple(e + Vector((0, .04 * h, 0))), (k * 1.25, k * .5, k * 1.1), crown)); B_.append(ball(tuple(e + Vector((.05 * h, .1 * h, .02 * h))), (k * .7, k * .5, k * .7), crown))
    B_.append(ball(tuple(P[-1] + Vector((0, .08 * h, 0))), (h * .2 * r, h * .1, h * .18 * r), crown)); return o + [blob(B_, .034 * h, 420, 1, .1)]
BLOSS = lambda p, n: mix(rgb('#c0547c'), rgb('#ffbcb0'), .5 + .5 * n[1])
def grassy(at, h, n, seed, spread=.5): # feather grass
    q = random.Random(seed); at = Vector(at); o = []
    for i in range(n): a = i * 2.4 + seed; k = h * q.uniform(.72, 1.05); d = Vector((math.cos(a), 0, math.sin(a))); b = at + d * spread * .4 * (i % 3); t = b + d * k * .16 + Vector((0, k, 0)); m1 = b + d * k * .03 + Vector((0, k * .55, 0)); o.append(tube([b, m1, t - Vector((0, k * .18, 0))], [.02 * h * .5, .016 * h * .5, .008 * h], _t('#78729c', '#d8c8dc'), 3, 3, 1, V3)); o.append(tube([m1.lerp(t, .35), m1.lerp(t, .7), t + d * k * .05], [.012 * h, .045 * h, .004 * h], _t('#c88868', '#ffe4b8') if i % 3 else _t('#b87490', '#ffccc4'), 5, 4, .7, V3))
    return o
def crystals(L, col=SNOW): return [box((x, y, z), (a, a * t, a), col, rot(rx, ry, rz), a * .05) for x, y, z, a, t, rx, ry, rz in L]

# ---- step 1, the salt shore
nm = seg('reedT'); A_(nm, grassy((0, 0, 0), 17, 11, 3, 2.2)); A_(nm, puddle(4.0, 4)); A_(nm, pstars(3.6, 6, 2), 'g')
nm = seg('spireT'); A_(nm, crystals([(0, 3.0, 0, 6.0, 1.0, 8, 20, 5), (1.0, 8.4, .4, 4.6, 1.1, -10, 52, 9), (-.6, 12.8, 0, 3.5, 1.2, 14, 15, -12), (.5, 16.4, .2, 2.3, 1.3, -12, 40, 14), (-3.6, 2.0, -2.0, 3.4, 1.0, 20, 8, 24), (3.8, 1.6, -1.6, 3.0, 1.0, -16, 60, -20), (-2.8, 6.8, 1.2, 2.2, 1.0, 30, 30, 10), (3.0, 5.6, -1.6, 1.9, 1.0, 12, 75, 30)], lambda p, n: mix(SNOW(p, n), ROCKW(p, n), .55 * smooth(.2, .9, -n[1] + .5 * n[0]))))
nm = seg('conesB') # what was raked together yesterday
for x, z, r, h in ((-3.6, 1.6, 5.6, 8.0), (4.4, .6, 4.6, 6.4), (.6, -4.2, 3.4, 4.6)): A_(nm, [lathe([(r, 0), (r * .8, h * .22), (r * .42, h * .62), (r * .1, h * .96), (.02, h)], SNOW, 14, (x, 0, z), None, 60, lambda a, y, s=x: 1 + .05 * math.sin(a * 3 + s) + .04 * math.sin(a * 7))])
A_(nm, [rod((7.6, .4, -3.2), (4.6, 9.4, -1.0), .22, WOODM, 5), box((7.9, .6, -3.5), (2.0, 2.6, .3), STONEM, rot(-16, 40, 18)), rod((4.1, 9.2, -.7), (5.1, 9.6, -1.3), .22, WOODM, 5)]); A_(nm, puddle(3.6, 7, at=(-6.2, -5.4))); A_(nm, pstars(3.2, 5, 5, (-6.2, -5.4)), 'g')
nm = seg('boatB') # a boat that has not noticed yet that there is no water under the water
Y = 10.0; HL = [(-6.4, 2.6, .1), (-5.0, 1.9, 1.3), (-2, 1.5, 2.1), (1.6, 1.5, 2.1), (4.6, 1.9, 1.5), (5.8, 2.4, .9)]; RS = [[(x, Y + h, -w), (x, Y + h * .5, -w * .85), (x, Y + .1, -w * .3), (x, Y + .1, w * .3), (x, Y + h * .5, w * .85), (x, Y + h, w)] for x, h, w in HL]
bm = bmesh.new(); G_ = [[bm.verts.new(B(p)) for p in r] for r in RS]
for a, b in zip(G_, G_[1:]):
    for j in range(6): bm.faces.new((a[j], a[(j + 1) % 6], b[(j + 1) % 6], b[j]))
bm.faces.new(G_[0]); bm.faces.new(G_[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
def sail(x0, y0, x1, y1, bulge, SAIL, n=6):
    F_ = []; P = lambda i, j: Vector((x0 + (x1 - x0) * i / n * (1 - j / n) + .0, y0 + (y1 - y0) * j / n, -bulge * math.sin(math.pi * i / n) * (1 - j / n) * math.sin(math.pi * min(.95, .15 + j / n * .8)))); R_ = []
    for j in range(n):
        for i in range(n): f = [P(i, j), P(i + 1, j), P(i + 1, j + 1), P(i, j + 1)]; f = [v for k, v in enumerate(f) if (v - f[k - 1]).length > 1e-3]; R_ += [f] if len(f) > 2 else []
    s = 1 if (R_[0][1] - R_[0][0]).cross(R_[0][2] - R_[0][0]).z < 0 else -1; return [surf([f[::s] for f in R_], SAIL, 60), surf([f[::-s] for f in R_], SAIL, 60)]
twin(nm, M_([Shape(bm, _t('#7c4460', '#e8a09c'), 40), tube([(-6.4, Y + 2.7, 0), (-3, Y + 1.8, 0), (2, Y + 1.8, 0), (5.8, Y + 2.5, 0)], [.16] * 4, GOLDM, 4, 4), rod((-.4, Y + 1.2, 0), (-.4, Y + 13.6, 0), .24, WOODM, 6), rod((-.4, Y + 3.2, 0), (5.4, Y + 3.0, 0), .16, WOODM, 5)] + sail(-.2, Y + 3.3, 5.2, Y + 13.2, 1.3, ROSEC) + sail(-.7, Y + 3.0, -5.4, Y + 11.4, 1.0, SNOW)), Y); S.add(nm, octa((-.4, Y - 13.9, 0), .55, WINM), 'g'); A_(nm, pane((0, Y, 0), 9.4, 6.4, .34, 30, waves=3)); A_(nm, [octa((x, Y - 2.2, -2.2), .34, WINM) for x in (-2.6, 0, 2.6)], 'g')
nm = seg('crustL'); HX = [(0, 0), (0, 5.2), (4.5, 2.6)]; E_ = {} # the lake dries in hexagons
for cx, cz in HX:
    for k in range(6): p, q = [(round(cx + math.sin(math.radians(60 * (k + d) + 30)) * 3.0, 2), round(cz + math.cos(math.radians(60 * (k + d) + 30)) * 3.0, 2)) for d in (0, 1)]; E_[tuple(sorted((p, q)))] = 1
F_ = []
for (p, q) in E_:
    a, b = Vector((p[0] - 1.5, 0, p[1] - 2.6)), Vector((q[0] - 1.5, 0, q[1] - 2.6)); d = (b - a).normalized(); s = Vector((-d.z, 0, d.x)) * .42; a, b = a - d * .15, b + d * .15; u = Vector((0, .5, 0)); F_ += [[a + s, b + s, b + u, a + u], [b - s, a - s, a + u, b + u]]
A_(nm, [_shape([f if (f[1] - f[0]).cross(f[2] - f[0]).y > 0 else f[::-1] for f in F_], SNOW)])
nm = seg('wortL'); q_ = random.Random(4) # glasswort: the only thing here that likes salt
for i in range(13): a = i * 2.4; r = .3 + .13 * i; h = q_.uniform(1.2, 2.5); b = Vector((math.cos(a) * r, 0, math.sin(a) * r)); A_(nm, [tube([b, b + Vector((math.cos(a) * .2, h * .5, math.sin(a) * .2)), b + Vector((math.cos(a) * .5, h, math.sin(a) * .5))], [.16, .24, .1], (_t('#a8344c', '#ff8c78'), _t('#b85c34', '#ffbc74'), _t('#8c3468', '#f088a8'))[i % 3], 5, 4)])
nm = seg('puddleL'); A_(nm, puddle(3.4, 11)); A_(nm, pstars(3.2, 8, 3), 'g')
nm = seg('cairnL'); A_(nm, [ball((x, y, z), (r, h, r * .85), c, rot(rz, i * 40, rz * .6), 2) for i, (x, y, z, r, h, rz, c) in enumerate(((0, .5, 0, 1.7, .62, 3, ROCKL), (.15, 1.5, .1, 1.3, .5, -5, SNOW), (-.1, 2.35, 0, 1.0, .42, 6, STONEM), (.1, 3.05, 0, .7, .34, -4, ROCKW), (0, 3.6, 0, .42, .26, 0, SNOW)))])

# ---- step 2, the island of the old cactuses
nm = seg('cactusT'); RB = lambda p, n: mix(LEAFC(p, n), rgb('#fff0dc'), .0)
def column(pts, r): return [tube(pts, [r * .86, r, r, r * .92, r * .5], RB, 14, 11, 1, V3, 20, 0, .1), ball(tuple(Vector(pts[-1]) - Vector((0, r * .1, 0))), r * .52, RB, None, 1)]
def bloom(at, k, col=ROSEC): at = Vector(at); return [tube([at, at + Vector((math.cos(a) * .5 * k, .5 * k, math.sin(a) * .5 * k)), at + Vector((math.cos(a) * 1.0 * k, .62 * k, math.sin(a) * 1.0 * k))], [.1 * k, .3 * k, .04 * k], col, 4, 3, .4) for a in [j / 6 * math.tau for j in range(6)]] + [ball(tuple(at + Vector((0, .35 * k, 0))), .24 * k, DAWN, None, 1)]
A_(nm, column([(0, 0, 0), (.1, 5, 0), (0, 10, 0), (-.1, 14, 0), (0, 17.4, 0)], 1.7) + column([(0, 5.6, 0), (3.2, 5.6, .2), (4.6, 7.6, .3), (4.6, 10.6, .3), (4.5, 13.2, .3)], 1.1) + column([(0, 7.6, 0), (-3.0, 7.4, -.3), (-4.2, 9.2, -.4), (-4.2, 11.6, -.4), (-4.1, 14.4, -.4)], 1.05) + column([(0, 4.2, 0), (-.6, 4.0, -2.8), (-.8, 5.6, -3.8), (-.8, 7.6, -3.8), (-.7, 9.0, -3.8)], .95)); [A_(nm, bloom(p, k)) for p, k in (((0, 17.3, 0), 1.7), ((4.5, 13.2, .3), 1.3), ((-4.1, 14.4, -.4), 1.3), ((-.7, 9.0, -3.8), 1.2))]; A_(nm, puddle(3.6, 6, at=(3.4, -4.4))); A_(nm, pstars(3.2, 5, 9, (3.4, -4.4)), 'g')
nm = seg('archB'); Y = 10.5 # half an arch, half a memory of one
q_ = random.Random(8); PA = [(math.cos(a) * 8.0, Y + math.sin(a) * 9.4, .5 * math.sin(a * 5)) for a in [math.pi * k / 8 for k in range(9)]]; twin(nm, M_([tube(PA, [2.6, 2.3, 1.9, 1.6, 1.7, 1.5, 1.8, 2.2, 2.7], lambda p, n: mix(ROCKW(p, n), SNOW(p, n), smooth(.1, .5, n[1])), 8, 18, 1.15, V3, 16)] + [rock((x, Y + .8, z), s, ROCKL, i, 12) for i, (x, z, s) in enumerate(((-5.6, -2.6, (3, 2.4, 2.6)), (9.6, -2.0, (2.6, 2.0, 2.4))))]), Y); A_(nm, pane((0, Y, 0), 11.6, 5.8, .36, 32, waves=3)); A_(nm, stars([(x, Y - y, -.4) for x, y in ((-3.6, 2.6), (-.6, 5.0), (2.8, 3.2), (4.0, 5.6), (-2.6, 6.2), (.9, 2.0))], .3), 'g'); S.add(nm, moon((1.2, Y - 4.4, 0), 1.5, rot(0, 0, 160), MOONM, .3), 'g')
nm = seg('ballL'); A_(nm, [lathe([(.4, 0), (1.5, .4), (1.9, 1.5), (1.5, 2.6), (.6, 3.0), (.02, 2.9)], LEAFC, 16, hard=20, wob=lambda a, h: 1 + .09 * math.cos(a * 8))] + bloom((0, 2.8, 0), 1.2) + [ball((1.9, .7, -.9), (.9, .8, .9), LEAFC, None, 1)] + bloom((1.9, 1.4, -.9), .7, DAWN))
nm = seg('cubesL'); A_(nm, crystals([(0, .9, 0, 2.2, 1, 10, 20, 8), (1.9, .6, -.8, 1.5, 1, -14, 50, 16), (-1.5, .5, -1.0, 1.2, 1, 24, 5, -10), (.6, 2.4, .2, 1.2, 1, 16, 60, 20)], lambda p, n: mix(SNOW(p, n), ROCKW(p, n), .5 * smooth(.2, .9, -n[1] + .5 * n[0]))))

# ---- step 3, the open lake: sheets of water hang in the air, and nobody has told them
nm = seg('treeT'); Y = 14.0; TR = tree((0, Y, 0), 12.0, BLOSS, 1.15, 2); twin(nm, M_(TR), Y); A_(nm, pane((0, Y, 0), 6.2, None, .36, 28, waves=3)); A_(nm, [octa((math.cos(i * 2.4) * (1.4 + .42 * i), Y - 7.0 - .55 * (i % 5), math.sin(i * 2.4) * (1.4 + .42 * i)), .34, WINM) for i in range(9)], 'g')
nm = seg('doorB'); F_ = [(-3.4, 12.6), (-3.4, 1.2), (3.4, 1.2), (3.4, 12.6)] # nobody knows whose it is. On the other side it is night
A_(nm, [box((0, .4, -.6), (11, .8, 6.4), SNOW, None, .1), box((0, 1.0, -.2), (9, .5, 4.6), SNOW, None, .1)] + [box((q * 4.0, 7.2, 0), (1.4, 12.6, 1.6), SALT, None, .12) for q in (1, -1)] + [box((0, 14.0, 0), (10.6, 1.5, 2.2), SALT, None, .12), box((0, 15.0, 0), (11.4, .5, 2.6), GOLDM), box((0, 7.3, .5), (6.7, 12.2, .3), lambda p, n: mix(rgb('#3a3c90'), rgb('#0e103a'), smooth(1.5, 12, p[1])))]); A_(nm, [turned(box((0, 0, 0), (6.4, 12.0, .5), _t('#944c70', '#f0a4a4'), None, .06), (6.2, 7.3, -2.2), rot(0, 122, 0))]); A_(nm, stars([(x, y, .2) for x, y in ((-2.2, 10.8), (.4, 11.6), (2.2, 9.6), (-1.0, 8.2), (1.2, 6.6), (-2.4, 5.4), (2.4, 4.4), (.2, 3.6), (-1.4, 2.8))], .3), 'g'); S.add(nm, moon((.6, 9.0, .1), 1.3, rot(0, 0, 200), MOONM, .3), 'g'); A_(nm, puddle(3.4, 14, at=(-.4, -6.4))); A_(nm, pstars(3.0, 5, 8, (-.4, -6.4)), 'g')
nm = seg('moonL'); A_(nm, puddle(4.0, 5)); A_(nm, pstars(3.8, 6, 6), 'g'); S.add(nm, ground_moon(.3, .2, 1.6, 30), 'g')
nm = seg('cloudL'); CL = [ball((x, 2.7 + y, z), (r * 1.2, r * .72, r), _t('#c0acd4', '#fffaf4'), None, 2) for x, y, z, r in ((0, .2, 0, 1.6), (1.8, -.1, .2, 1.1), (-1.9, -.1, 0, 1.2), (.7, .8, .1, 1.1), (-3.1, -.3, .1, .7), (3.0, -.3, 0, .7))]; A_(nm, [blob(CL, .28, 260, 1, .2)]); A_(nm, [flat([(math.cos(a) * 4.0 * (1 + .1 * math.sin(a * 5)), math.sin(a) * 1.9 * (1 + .12 * math.cos(a * 5))) for a in [j / 16 * math.tau for j in range(16)]], NIGHTM)]); A_(nm, [octa((x, .3, z), .2, STARM, .5) for x, z in ((-2, .4), (.6, -.6), (2.4, .5))], 'g')
nm = seg('stepL'); A_(nm, [ball((x, .25, z), (r, .42, r * .8), c, rot(0, 30 * i, 0), 2) for i, (x, z, r, c) in enumerate(((-3.2, .5, 1.5, SNOW), (0, -.4, 1.3, STONEM), (2.8, .4, 1.1, ROCKL)))]); A_(nm, [ring(r, .12, AQUA, (x, .14, z), None, 14, 3) for x, z, r in ((-3.2, .5, 2.1), (0, -.4, 1.8), (2.8, .4, 1.5))])

# ---- step 4, the village: up here everybody is still asleep; down there nobody ever sleeps
nm = seg('hutB'); Y = 9.6; WALL = _t('#b498bc', '#fff0e4'); ROOF = _t('#8c4c74', '#f0a09c')
def hut(x, z, w, d, h, r, a=0): # walls, roof, chimney
    m = rot(0, a, 0); C = Vector((x, Y, z)); V = lambda p: tuple(C + m @ Vector(p)); rf = [[V((s * (w / 2 + .6), h - .3, -d / 2 - .6)), V((s * (w / 2 + .6), h - .3, d / 2 + .6)), V((0, h + r, d / 2 + .6)), V((0, h + r, -d / 2 - .6))] for s in (1, -1)]
    return [box(V((0, h / 2, 0)), (w, h, d), WALL, m), _shape(outward([[V((-w / 2, h, s * d / 2)), V((w / 2, h, s * d / 2)), V((0, h + r - .3, s * d / 2))] for s in (1, -1)], V((0, h, 0))), WALL), _shape(outward([[Vector(p) for p in f] for f in rf], V((0, h - 2, 0))), ROOF), _shape([[Vector(p) for p in f][::-1] for f in outward([[Vector(p) for p in f] for f in rf], V((0, h - 2, 0)))], NIGHTC), box(V((w * .24, h + r * .8, d * .2)), (1.0, 2.6, 1.0), WALL, m)], m, V
for x, z, w, d, h, r, a in ((-3.4, 1.0, 6.4, 5.4, 4.6, 2.8, 12), (4.6, .4, 5.0, 4.6, 6.4, 2.6, -16)):
    L_, m, V = hut(x, z, w, d, h, r, a); twin(nm, M_(L_), Y); D_ = [((-w * .22, 1.3, -d / 2 - .06), (1.5, 2.6, .2)), ((w * .24, h * .56, -d / 2 - .06), (1.3, 1.5, .2))]; A_(nm, [box(V(p), s, NIGHTM, m) for p, s in D_]); A_(nm, [flipy(box(V(p), s, WINM, m), Y) for p, s in D_ + [((w / 2 + .06, h * .56, 0), (.2, 1.5, 1.3)), ((-w / 2 - .06, h * .5, .4), (.2, 1.5, 1.3)), ((0, h + .5, -d / 2 - .06), (.9, 1.0, .2))]], 'g')
A_(nm, pane((0, Y, 0), 9.6, 6.4, .36, 32, waves=3)); A_(nm, stars([(math.cos(a) * 8, Y - .5, math.sin(a) * 5) for a in [j * 2.4 for j in range(7)]], .2), 'g')
nm = seg('millT'); MW = Vector((0, 15.2, -2.4)) # its shadow on the salt has already lit the lamp
A_(nm, [lathe([(3.4, 0), (3.2, .6), (2.1, 13.4), (2.4, 13.8), (.02, 17.2)], lambda p, n: WALL(p, n) if p[1] < 13.6 else ROOF(p, n), 8, hard=20), box((0, 2.0, -2.9), (1.7, 3.4, .5), NIGHTM), box((0, 8.2, -2.55), (1.1, 1.6, .4), NIGHTM), rod((0, 15.2, 0), tuple(MW), .3, WOODM, 6), ball(tuple(MW), .55, GOLDM, None, 1)])
for k in range(4):
    m = rot(0, 0, 45 + 90 * k + 12); V = lambda x, y, z: tuple(MW + m @ Vector((x, y, z))); A_(nm, [bar(V(0, 0, 0), V(0, 9.4, 0), .26, WOODM)]); A_(nm, [plate([(.14, 2.0), (2.3, 2.0), (2.3, 9.2), (.14, 9.2)], .1, (SNOW, ROSEC)[k % 2], m, tuple(MW))]); A_(nm, [bar(V(.1, y, -.12), V(2.4, y, -.12), .13, WOODM) for y in (2.0, 4.4, 6.8, 9.2)])
FM = lambda P: [(x, -3.6 - y * .62) for x, y in P]; A_(nm, [flat(FM([(-3.4, 0), (3.4, 0), (2.1, 13.4), (-2.1, 13.4)]), NIGHTC, .2), flat(FM([(-2.4, 13.4), (2.4, 13.4), (0, 17.2)]), NIGHTM, .2)])
for k in range(4): a = math.radians(45 + 90 * k - 22); d, s = Vector((math.sin(a), math.cos(a))), Vector((math.cos(a), -math.sin(a))); C2 = Vector((0, 15.2)); A_(nm, [flat(FM([tuple(C2 + d * 1.6), tuple(C2 + d * 1.6 + s * 2.2), tuple(C2 + d * 9.2 + s * 2.2), tuple(C2 + d * 9.2)]), NIGHTM, .24)])
A_(nm, [octa((0, .34, -3.6 - 8.2 * .62), .7, WINM, .3), octa((0, .34, -3.6 - 2.4 * .62), .7, WINM, .3)], 'g')
nm = seg('bucketL'); A_(nm, [lathe([(.9, 0), (1.25, 1.9), (1.05, 1.9), (.02, 1.6)], WOODM, 10, hard=30), lathe([(1.05, 1.7), (.6, 2.3), (.02, 2.6)], SNOW, 9, hard=50), ring(1.14, .1, GOLDM, (0, 1.2, 0), None, 10, 3), tube([(-1.2, 1.9, 0), (0, 3.4, 0), (1.2, 1.9, 0)], [.08] * 3, GOLDM, 4, 6), lathe([(1.7, 0), (.9, .8), (.02, 1.3)], SNOW, 9, (2.3, 0, .8), None, 50)])
nm = seg('fenceL'); A_(nm, [box((x, 1.3, 0), (.36, 2.8, .36), WOODM, rot(0, 0, z)) for x, z in ((-3.4, 3), (0, -4), (3.4, 5))] + [tube([(-3.4, 2.3, 0), (-1.7, 1.8, 0), (0, 2.4, 0), (1.7, 1.8, 0), (3.4, 2.3, 0)], [.1] * 5, SNOW, 4, 8)] + [plate([(x - .5, 1.9), (x, .6), (x + .5, 1.9)], .08, c) for x, c in ((-1.7, ROSEC), (1.7, DAWN))])

# ---- step 5, first light
nm = seg('sunT'); SB = [('#e87048', '#ff9c5c'), ('#f09028', '#ffb848'), ('#f8b840', '#ffe07c')] # the same clock for both of them
A_(nm, [lathe([(1.7, 0), (1.5, .5), (.6, 1.0), (.4, 2.0), (.36, 9.6), (.9, 10.2), (.02, 10.4)], SALT, 10, hard=30)]); C = (0, 16.4, 0); R0 = 5.6
def half_disc(c, r, y0, y1, col, th, n=18): # a slab of a disc between two heights
    c = Vector(c); X = lambda y: math.sqrt(max(0, r * r - y * y)); Y_ = [y0 + (y1 - y0) * k / n for k in range(n + 1)]; P = [(X(y), y) for y in Y_] + [(-X(y), y) for y in Y_[::-1]]; P = [p for i, p in enumerate(P) if math.hypot(p[0] - P[i - 1][0], p[1] - P[i - 1][1]) > 1e-3]; return plate(P[::-1], th, col, None, tuple(c), 0, 30)
A_(nm, [half_disc(C, R0, R0 * a + .1, R0 * b, (lambda c: lambda p, n: mix(rgb(c[0]), rgb(c[1]), .5 + .3 * n[1] - .3 * n[2]))(SB[i]), .8, 5) for i, (a, b) in enumerate(((.0, .3), (.34, .64), (.68, 1.0)))] + [half_disc(C, R0, -R0, -.1, _t('#8c94c8', '#eef0ff'), .8, 10)] + [lathe([(.02, 0), (r, 0), (r * .8, .14), (.02, .08)], _t('#7078b0', '#c4cbf0'), 8, (x, 16.4 + y, s * .42), rot(-90 * s, 0, 0) if s < 0 else rot(90, 0, 0), 50) for x, y, r in ((-2.0, -1.7, 1.0), (1.6, -2.6, .8), (2.6, -1.0, .6), (-.3, -4.1, .7)) for s in (-1, 1)]); A_(nm, pane((0, 16.4, 0), 7.2, 2.2, .3, 24, waves=2)); A_(nm, puddle(3.0, 3)); A_(nm, pstars(2.8, 5, 4), 'g')
nm = seg('dropL'); A_(nm, puddle(2.2, 9)); A_(nm, [lathe([(.5, .3), (.7, .5), (.5, .8), (.02, .8)], GOLDM, 8, hard=30), ring(.62, .1, GOLDM, (0, 1.7, 0), None, 9, 3)]); S.add(nm, lathe([(.3, .8), (.85, 1.4), (.92, 1.9), (.6, 2.8), (.2, 3.7), (.02, 4.2)], '#e07c14', 9, hard=60), 'g'); A_(nm, pstars(2.0, 4, 5), 'g')
nm = seg('gullL') # paper-white birds, asleep on one leg
for x, z, a in ((-1.3, 0, 20), (1.2, .8, -30), (.3, -1.5, 80)): m = rot(0, a, 0); V = lambda *p: tuple(Vector((x, 0, z)) + m @ Vector(p)); A_(nm, [rod(V(0, 0, 0), V(0, 1.4, 0), .07, DAWN, 3), blob([ball(V(0, 1.9, .1), (.55, .55, .9), SNOW, m), ball(V(0, 2.45, -.6), (.36, .36, .4), SNOW, m)], .13, 110, 1), plate([(-.45, 0), (.45, 0), (0, 1.3)], .16, STONEM, m @ rot(98, 0, 0), V(0, 2.15, .5)), tube([V(0, 2.4, -.9), V(0, 2.3, -1.4)], [.12, .03], DAWN, 4, 1)])

# ---- the two sides of the road: one mountain range, and under it the same one at night
def peak(x, w, h, z, d, y0, lean=0, snow=.42, seed=1):
    """A mountain for some twenty triangles: [(faces, 'rock' or 'snow')]."""
    q = random.Random(seed); T_ = Vector((x + lean, y0 + h, z)); K = [Vector((x - w, y0, z + 1)), Vector((x - w * q.uniform(.35, .55), y0, z - d * .7)), Vector((x + w * q.uniform(-.1, .15), y0, z - d)), Vector((x + w * q.uniform(.5, .65), y0, z - d * .6)), Vector((x + w, y0, z + 1))]; R_, N_ = [], []
    cut = [T_.lerp(k, snow * q.uniform(.75, 1.25)) for k in K]
    for i in range(4): m = T_.lerp((K[i] + K[i + 1]) / 2, snow * q.uniform(.5, .72)); N_ += [[T_, cut[i], m], [T_, m, cut[i + 1]]]; R_ += [[cut[i], K[i], m], [K[i], K[i + 1], m], [m, K[i + 1], cut[i + 1]]]
    c = Vector((x, y0 + h * .3, z + 6)); return outward(R_, c), outward(N_, c)
DAYR = lambda p, n: mix(mix(rgb('#54488c'), rgb('#a084bc'), .5 + .5 * n[1] - .1 * n[2]), rgb('#f09c84'), .85 * smooth(.05, .75, n[0])); DAYS = lambda p, n: mix(mix(rgb('#b0a0d0'), rgb('#e8dcf0'), .5 + .4 * n[1] - .2 * n[2]), rgb('#ffe8cc'), .95 * smooth(0, .5, n[0]))
def under(sh, y0, k, col): # reflected, and shorter
    bm = sh.bm.copy(); 
    for v in bm.verts: v.co.z = y0 - (v.co.z - y0) * k
    bmesh.ops.reverse_faces(bm, faces=bm.faces); return Shape(bm, col, sh.hard)
NR1, NR2 = lambda p, n: mix(rgb('#1a1e5c'), rgb('#5460b8'), .45 - .3 * n[1] - .2 * n[2] + .3 * n[0]), lambda p, n: mix(rgb('#3c4694'), rgb('#98a4ec'), .4 - .3 * n[1] - .2 * n[2] + .3 * n[0])
def cliff(nm, peaks, town, Y=13.6, k=.56, W2=26.7, seed=1, base=True):
    q = random.Random(seed)
    for i, (x, w, h, z, d, lean) in enumerate(peaks): R_, N_ = peak(x, w, h, z, d, Y, lean, .36 + .12 * (h > 17), seed * 10 + i); a, b = _shape(R_, DAYR), _shape(N_, DAYS); A_(nm, [a, b, under(a, Y, k, NR1), under(b, Y, k, NR2)])
    sky_ = lambda p, n: mix(rgb('#4c4a9c'), rgb('#101238'), smooth(Y, Y * .3, p[1])); X = [-W2 + 2 * W2 * j / 4 for j in range(5)]; H_ = [-.8, 4, 9, Y]; A_(nm, [_shape([[Vector((a, u, 6.4)), Vector((b, u, 6.4)), Vector((b, v, 6.4)), Vector((a, v, 6.4))][::-1] for a, b in zip(X, X[1:]) for u, v in zip(H_, H_[1:])], sky_)])
    A_(nm, [box((0, Y, 1.6), (2 * W2, .5, 10.4), lambda p, n: rgb('#ffe0a8') if n[2] < -.5 else mix(rgb('#5cb0c4'), rgb('#d8f8f0'), .6))])
    for x, h, w in town: # towers that only stand in the water
        z = -3.0 + .3 * math.sin(x); A_(nm, [lathe([(w, 0), (w * .94, -h), (w * 1.3, -h - .1), (.03, -h - w * 2.6)][::-1], (NIGHTL, NIGHTM, DUSK)[int(x * 7) % 3], 4, (x, Y - .2, z), rot(0, 45 + 8 * math.sin(x * 3), 0), 20)]); A_(nm, [_shape([[Vector((x + dx - .34, y, z - w * .82)), Vector((x + dx + .34, y, z - w * .82)), Vector((x + dx + .34, y - 1.0, z - w * .82)), Vector((x + dx - .34, y - 1.0, z - w * .82))]], WINM) for dx, y in ((-.3, Y - .3 * h), (.42, Y - .62 * h), (-.2, Y - .86 * h))], 'g')
    A_(nm, [octa((q.uniform(-25, 25), q.uniform(.8, Y * .55), 5.6), q.uniform(.22, .42), STARM, 1.3) for _ in range(9)], 'g')
    A_(nm, [_shape([[Vector((x - w, y, -4.4)), Vector((x, y - .16, -4.4)), Vector((x + w, y, -4.4)), Vector((x, y + .16, -4.4))][::-1]], '#a8c8f0') for x, y, w in [(q.uniform(-22, 22), Y - q.uniform(1.2, 6.5), q.uniform(1.6, 4)) for _ in range(6)]])
    A_(nm, [_shape(outward([[Vector((-W2, -.8, -5.4)), Vector((W2, -.8, -5.4)), Vector((W2, 1.0, -3.6)), Vector((-W2, 1.0, -3.6))], [Vector((-W2, 1.0, -3.6)), Vector((W2, 1.0, -3.6)), Vector((W2, .6, 6)), Vector((-W2, .6, 6))]], (0, -4, 4)), SNOW)] if base else [])
seg('cliffM'); cliff('cliffM', [(-20, 9.5, 14, 4, 5, -1), (-7, 13, 25, 5, 7, 1.5), (9, 11, 17, 4.5, 6, -1), (21, 9, 13, 4, 5, 1), (-14, 6.5, 7.5, 1, 3.5, 0), (2, 7, 8.5, .6, 3.5, .5), (15.5, 6, 6.5, 1, 3, 0), (-24.6, 5, 5, .6, 3, 0), (25, 4.4, 5, .6, 3, 0)], ((-10.4, 5.4, 1.0), (-7.6, 7.4, 1.2), (-4.8, 4.8, .9), (9.6, 5.0, 1.0), (12.2, 3.6, .8)), seed=2)
seg('cliffN'); cliff('cliffN', [(-21, 9, 12, 4, 5, 1), (-10, 10, 17, 4.5, 6, -1), (5, 13, 21, 5, 7, -2), (19.5, 10, 15, 4, 5, 0), (-3.6, 7.5, 8, .8, 3.5, 0), (12.5, 7, 9, .8, 3.5, 1), (-16, 6, 6, 1, 3, 0), (-24.8, 4.4, 5, .6, 3, 0), (24.8, 4.6, 5, .6, 3, 0)], ((-17.4, 4.2, .9), (-14.8, 6.0, 1.1), (4.0, 7.6, 1.2), (6.9, 5.4, 1.0), (1.2, 4.4, .9), (20.6, 4.6, .9)), seed=5)
nm = seg('ledgeM'); X = [-13.4 + 26.8 * j / 12 for j in range(13)]; q_ = random.Random(6); LW = [q_.uniform(3.6, 4.9) for _ in X]; LW[0] = LW[-1] = 4.2 # a thick crust, and the night looks out from under it
A_(nm, [_shape(outward([[Vector((a, 6.3, 2.0)), Vector((b, 6.3, 2.0)), Vector((b, 6.3, -1.2)), Vector((a, 6.3, -1.2))] for a, b in zip(X, X[1:])] + [[Vector((a, 6.3, -1.2)), Vector((b, 6.3, -1.2)), Vector((b, lb, -.9)), Vector((a, la, -.9))] for a, b, la, lb in zip(X, X[1:], LW, LW[1:])] + [[Vector((a, la, -.9)), Vector((b, lb, -.9)), Vector((b, lb + .3, .8)), Vector((a, la + .3, .8))] for a, b, la, lb in zip(X, X[1:], LW, LW[1:])], (0, 5.6, .8)), SNOW), _shape([[Vector((a, u, .3)), Vector((a, v, .3)), Vector((b, v, .3)), Vector((b, u, .3))] for a, b in zip(X[::3], X[3::3]) for u, v in ((-.7, 2.2), (2.2, 5.4))], lambda p, n: mix(rgb('#141644'), rgb('#4c50a4'), smooth(-.7, 5, p[1])))])
A_(nm, [octa((-11.6 + 4.6 * i + q_.uniform(-1, 1), q_.uniform(.8, 3.4), .1), q_.uniform(.2, .34), STARM, 1.3) for i in range(6)], 'g')
nm = seg('lampM'); A_(nm, [lathe([(1.0, 0), (.9, .4), (.34, .8), (.22, 1.4), (.2, 7.0), (.5, 7.3), (.02, 7.4)], SALT, 7, hard=35), tube([(0, 7.0, 0), (0, 9.4, 0), (0, 10.6, -1.0), (0, 10.0, -2.0)], [.2, .18, .16, .12], GOLDM, 5, 7, 1, (1, 0, 0)), lathe([(.02, 9.9), (.5, 9.6), (.72, 9.2), (.02, 9.2)], GOLDM, 7, (0, 0, -2.0), None, 30)]); S.add(nm, lathe([(.02, 6.8), (.5, 7.2), (.74, 7.9), (.6, 8.7), (.4, 9.2)], '#e07c14', 8, (0, 0, -2.0), None, 60), 'g'); A_(nm, puddle(1.7, 2, 9, at=(0, -2.0))); S.add(nm, octa((0, .32, -2.0), .5, WINM, .4), 'g')
def rail(x, tilt):
    for q in (1, -1):
        S.add('stairs', box((x * q, 2.4, -8), (1.5, 1.4, 17.4), SALT, rot(tilt, 0, 0)))
        for z in (.2, -8.0, -16.2): y = -z * 6 / 16; S.add('stairs', lathe([(1.0, 0), (.9, .5), (.55, .9), (.5, 3.2), (.8, 3.5), (.02, 3.7)], SALT, 8, (x * q, y, z), None, 35)); S.add('stairs', lathe([(.3, 0), (.72, .6), (.6, 1.4), (.02, 2.6)], '#e07c14', 7, (x * q, y + 3.7, z), None, 60), 'g')
region_kit.stairs(S, ('#28307c', '#5a68b8'), ('#94602a', '#d0a058'), ('#7c6c98', '#b8a8bc'), rail)

# ---- far off: mountains that float, as they do above every hot lake
FDR, FDS, FNR = _t('#7c70b0', '#c8a8c8'), _t('#c8b8dc', '#fff0e4'), lambda p, n: mix(rgb('#34387c'), rgb('#7c84cc'), .45 - .4 * n[1] - .12 * n[2])
def isle(nm, Y, R_, H, seed, side=()):
    q = random.Random(seed)
    for x, r, h in ((0, R_, H),) + side: a = lathe([(r, 0), (r * .62, h * .3), (r * .3, h * .64), (.03, h)], lambda p, n, h=h: mix(FDR(p, n), FDS(p, n), smooth(h * .42, h * .56, p[1] - Y + 2 * math.sin(p[0] * 1.7 + p[2]))), 9, (x, Y, 0), None, 12, lambda a, y: 1 + .13 * math.sin(3 * a + seed) + .1 * math.sin(5 * a)); A_(nm, [a, under(a, Y, .8, FNR)])
    A_(nm, [lathe([(.02, .4), (R_ * 1.22, .4), (R_ * 1.22, -.4), (.02, -.4)], AQUA, 20, (0, Y, 0), Matrix.Diagonal((1, 1, .8)), 30), ring(R_ * 1.22, .5, GOLDM, (0, Y, 0), Matrix.Diagonal((1, 1, .8)), 20, 3)]); A_(nm, [octa((math.cos(i * 2.4) * R_ * .42, Y - H * (.18 + .07 * i), math.sin(i * 2.4) * R_ * .42 - 0), 1.0, WINM, 1.2) for i in range(6)], 'g')
seg('farisle'); isle('farisle', 52, 11, 32, 2, ((8.6, 6, 15),)); seg('farisle2'); isle('farisle2', 74, 9, 22, 5, ((-7.2, 5, 11),))
nm = seg('farcloud'); CC = lambda p, n: mix(rgb('#c89cb8'), rgb('#fff6ee'), .5 + .5 * n[1]); A_(nm, [blob([ball((x, y, z), (rx, ry, 4.2), CC) for x, y, z, rx, ry in ((0, 64, 0, 13, 2.4), (6, 66.2, .6, 7, 2.6), (-7, 65.6, -.6, 6, 2.0), (15, 63.8, 0, 8, 1.4), (-17, 63.4, 0, 8, 1.2), (1, 67.4, 0, 4, 1.8))], .9, 260, 2, .3)])

# ---- behind the arena: sunrise. In the water the sun is still the moon
nm = seg('daybreak'); W_ = lambda *a, **k: S.add(nm, *a, **k); Y = 50.0; RS = 44.0
SUNB = [(0, .13, '#d8587c', '#f8808c'), (.155, .3, '#e8683c', '#ff9458'), (.32, .48, '#f08828', '#ffb04c'), (.495, .68, '#f4a834', '#ffcc60'), (.69, .86, '#f8c048', '#ffde84'), (.865, 1.0, '#f8d070', '#fff0b0')]
for a, b, lo, hi in SUNB: W_(half_disc((0, Y, 0), RS, RS * a, RS * b, (lambda lo, hi: lambda p, n: mix(rgb(lo), rgb(hi), .75 - .25 * n[2] * -1))(lo, hi), 3.0, 8))
MO = lambda p, n: mix(rgb('#7880bc'), rgb('#e8ecff'), smooth(Y - RS * 1.2, Y - 4, p[1] + .35 * p[0])); W_(half_disc((0, Y, 0), RS, -RS, -.6, MO, 3.0, 22)); A_(nm, [lathe([(.02, 0), (r * .8, .1), (r, .5), (r * .86, .7), (.02, .3)], _t('#6870ac', '#b8c0ec'), 14, (x, Y + y, -1.5), rot(-90, 0, 0), 50) for x, y, r in ((-18, -14, 6.4), (12, -24, 5.0), (24, -10, 4.0), (-6, -32, 4.2), (3, -11, 3.0), (-29, -20, 3.4))])
A_(nm, [box((0, Y, -6), (176, 1.5, 62), lambda p, n: rgb('#ffd898') if n[2] < -.5 else mix(rgb('#1c2060'), rgb('#4450a0'), .5) if n[1] < -.5 else mix(rgb('#5cb0c4'), rgb('#dcf8f0'), .6))]); A_(nm, [box((0, Y + .9, z), (w, .3, .9), '#fff0c0') for z, w in ((-33, 30), (-28, 44), (-23, 26), (-18, 52), (-12, 36))])
for i, (x, w, h, z, d, lean) in enumerate(((-66, 22, 34, 2, 14, 3), (-46, 16, 20, -6, 10, -2), (-80, 13, 18, -8, 9, 0), (64, 21, 30, 2, 14, -3), (45, 15, 17, -7, 10, 2), (80, 13, 21, -6, 9, 0), (-30, 11, 9, -12, 7, 0), (29, 10, 8, -12, 7, 0))): R_, N_ = peak(x, w, h, z, d, Y + .7, lean, .44, 40 + i); a, b = _shape(R_, DAYR), _shape(N_, DAYS); A_(nm, [a, b, under(a, Y, 1.1, NR1), under(b, Y, 1.1, NR2)])
q_ = random.Random(21) # a town that hangs from the horizon, in front of the moon
for i in range(27):
    x = -52 + 104 * i / 26 + q_.uniform(-1.2, 1.2); h = q_.uniform(6, 13) + 12 * math.exp(-(x / 17) ** 2); w = q_.uniform(1.7, 2.9); z = -20 + q_.uniform(-5, 5); W_(lathe([(w, 0), (w * .94, -h), (w * 1.35, -h - .2), (w * 1.3, -h - .9), (.03, -h - w * (3.2 if i % 3 else 1.6))][::-1], (NIGHTL, NIGHTM, DUSK, NIGHTC)[i % 4], 4 if i % 3 else 8, (x, Y - .6, z), rot(0, 45, 0) if i % 3 else None, 20)); fz = z - w * (.74 if i % 3 else .98)
    [W_(_shape([[Vector((x + dx - .5, y, fz)), Vector((x + dx + .5, y, fz)), Vector((x + dx + .5, y - 1.7, fz)), Vector((x + dx - .5, y - 1.7, fz))]], WINM), 'g') for dx, y in [(q_.choice((-.7, 0, .7)), Y - 2.4 - 3.0 * k) for k in range(int(h / 3.4))]]
A_(nm, [tree((x, Y + .7, z), h, BLOSS, 1.1, i, 5)[j] for i, (x, z, h) in enumerate(((-22, -20, 13), (26, -22, 10))) for j in range(7)]); A_(nm, [flipy(sh, Y, nightly(sh.color)) for i, (x, z, h) in enumerate(((-22, -20, 13), (26, -22, 10))) for sh in tree((x, Y + .7, z), h, BLOSS, 1.1, i, 5)])
A_(nm, stars([(q_.uniform(-80, 80), q_.uniform(2, 36), -6) for _ in range(26)], .9, seed=3), 'g'); A_(nm, [rock((x, -1 + h / 2, z), (w, h, 14), lambda p, n: mix(NIGHTM(p, n), SNOW(p, n), smooth(.2, .7, n[1])), i, 14) for i, (x, z, w, h) in enumerate(((-70, -4, 30, 9), (-42, -10, 24, 6), (68, -4, 32, 10), (44, -10, 22, 6)))])

# ---- the gate: a mirror as high as a house. It does not show you, it shows the night
g = Asset('MirrorGate').seg('frame', (0, 0, 0)).seg('doorR', (13, 0, 0)).seg('doorL', (-13, 0, 0)); G = lambda sg, *sh, mt='m': [g.add(sg, s, mt) for s in sh]
def bead(p, r=.55): return lathe([(.02, -r), (r * .8, -r * .5), (r, 0), (r * .8, r * .5), (.02, r)], GOLDM, 7, tuple(p), None, 60)
G('frame', box((0, 28.8, -1.0), (31, 7.6, 3.4), SALT, None, .2), box((0, 25.2, -1.2), (31.6, .8, 4.4), GOLDM), box((0, 32.6, -1.2), (33, 1.0, 4.8), GOLDM))
for q in (1, -1):
    G('frame', box((15.4 * q, 14.6, .3), (4.4, 29.4, 4.2), SALT, None, .2), box((13.4 * q, 15, -1.2), (.7, 30, 2.2), GOLDM), box((17.4 * q, 15, -1.2), (.7, 30, 2.2), GOLDM), box((15.5 * q, .9, -.2), (6.4, 2.2, 6.6), GOLDM, None, .2), box((15.5 * q, 2.6, -.2), (5.4, 1.4, 5.6), SALT, None, .15), box((15.6 * q, 33.6, -.4), (5.8, 1.4, 5.6), GOLDM, None, .2)); G('frame', *[bead((15.4 * q, y, -2.2), .7) for y in (6, 10, 14, 18, 22)])
    # a scroll on top of each side, as on the mirrors of grandmothers
    G('frame', tube([(16.8 * q, 34, -.4), (18.6 * q, 38.5, -.4), (14.6 * q, 41.6, -.4), (11.6 * q, 38.8, -.4), (13.6 * q, 36.6, -.4), (15.0 * q, 38.2, -.4)], [1.3, 1.25, 1.1, .85, .6, .35], GOLDM, 8, 22, 1.2, V3), tube([(12.0 * q, 34, -.4), (9.6 * q, 38, -.4), (9.4 * q, 42, -.4)], [1.0, .9, .3], GOLDM, 7, 8, 1.2, V3))
C = (0, 45.0, -.4); R0 = 10.2 # sun above, moon below
G('frame', *[half_disc(C, R0, R0 * a + .06, R0 * b, (lambda lo, hi: lambda p, n: mix(rgb(lo), rgb(hi), .75 + .25 * n[1]))(lo, hi), 1.6, 5) for a, b, lo, hi in ((0, .22, '#d8587c', '#f8808c'), (.26, .5, '#e8683c', '#ff9458'), (.54, .76, '#f4a834', '#ffcc60'), (.8, 1.0, '#f8c860', '#ffe8a0'))], half_disc(C, R0, -R0, -.1, lambda p, n: mix(rgb('#7c84c0'), rgb('#e8ecff'), smooth(34, 45, p[1] + .3 * p[0])), 1.6, 12), *[lathe([(.02, 0), (r, 0), (r * .8, .2), (.02, .1)], _t('#6870ac', '#b8c0ec'), 9, (x, 45 + y, -1.2), rot(-90, 0, 0), 50) for x, y, r in ((-4.2, -3.6, 1.7), (3.0, -5.4, 1.3), (5.8, -2.0, 1.0), (-.6, -7.8, 1.1))], ring(R0 + .5, 1.0, GOLDM, C, rot(90, 0, 0), 36, 7), *pane(C, 15.0, 3.4, .7, 36, waves=3, lip=.3))
G('frame', *[bead((math.sin(a) * (R0 + .6), 45 + math.cos(a) * (R0 + .6), -1.2), .8) for a in [math.radians(d) for d in (-60, -30, 0, 30, 60, 120, 150, 180, 210, 240)]], tube([(0, 56.4, -.4), (0, 59.4, -.4), (0, 62.8, -.4)], [1.1, 1.0, .06], GOLDM, 8, 5), *[tube([(q * (.8 + 1.2 * j), 56.0 - .5 * j, -.4), (q * (2.6 + 1.5 * j), 58.6 - .9 * j, -.4), (q * (3.0 + 2.0 * j), 61.0 - 1.9 * j, -.4)], [1.0, .85, .06], GOLDM, 7, 6, 1.1, V3) for q in (1, -1) for j in (0, 1)])
for q in (1, -1): # on both sides the lake begins
    m = lambda sh, q=q: turned(sh, (31.6 * q, 0, 2.2), rot(0, 0, 0))
    for i, (x, w, h, z, d, lean) in enumerate(((-3.4 * q, 8, 17, 2, 4, .5), (6 * q, 8, 11, 1.4, 3.6, -.5), (-8.6 * q, 5, 7, .4, 2.6, 0), (1.6 * q, 5, 6, -.2, 2.6, 0))): R_, N_ = peak(x, w, h, z, d, 11, lean, .44, 60 + i); a, b = _shape(R_, DAYR), _shape(N_, DAYS); G('frame', *[m(s) for s in (a, b)]); G('frame', *[m(s) for s in (under(a, 11, .54, NR1), under(b, 11, .54, NR2))])
    G('frame', box((31.6 * q, 5.2, 5.6), (26, 11.6, .6), lambda p, n: mix(rgb('#101238'), rgb('#4c4a9c'), smooth(2, 11, p[1]))), box((31.6 * q, 11, 2.6), (27.4, .6, 7.0), lambda p, n: rgb('#ffe0a8') if n[2] < -.5 else rgb('#a8e0dc')), box((31.6 * q, .2, 1.4), (27, 1.2, 6), SNOW))
    for x, h, w in ((-5.6, 3.8, .8), (-3.6, 5.2, 1.0), (-1.4, 3.6, .8), (6.0, 3.4, .8)): X = 31.6 * q + x * q; G('frame', lathe([(w, 0), (w * .94, -h), (w * 1.3, -h - .1), (.03, -h - w * 2.4)][::-1], (NIGHTL, DUSK)[int(h * 10) % 2], 4, (X, 10.8, -1.0), rot(0, 45, 0), 20)); G('frame', *[_shape([[Vector((X + dx - .26, y, -1.0 - w * .74)), Vector((X + dx + .26, y, -1.0 - w * .74)), Vector((X + dx + .26, y - .8, -1.0 - w * .74)), Vector((X + dx - .26, y - .8, -1.0 - w * .74))]], WINM) for dx, y in ((-.2, 10.0), (.25, 8.6))], mt='g')
    G('frame', *[octa((31.6 * q + x, y, 5.1), .3, STARM, 1.3) for x, y in ((-10, 3), (-6, 1.8), (3, 2.4), (9.5, 4.6), (11, 2))], mt='g')
    sg = 'doorR' if q > 0 else 'doorL'; X0, X1 = sorted((q * .1, q * 13.0)); XS = [X0 + (X1 - X0) * k / 4 for k in range(5)]; YS = [.2, 6, 12, 18, 24, 30]
    glass = lambda p, n: mix(mix(rgb('#6c5cac'), rgb('#2c3488'), smooth(2, 13, p[1])), rgb('#0e1036'), smooth(12, 28, p[1])); G(sg, _shape([[Vector((a, u, .9)), Vector((b, u, .9)), Vector((b, v, .9)), Vector((a, v, .9))][::-1] for a, b in zip(XS, XS[1:]) for u, v in zip(YS, YS[1:])], glass), _shape([[Vector((a, u, 1.7)), Vector((b, u, 1.7)), Vector((b, v, 1.7)), Vector((a, v, 1.7))] for a, b in ((X0, X1),) for u, v in ((.2, 30),)], NIGHTC), *[box((q * 6.55, y, 1.2), (12.9, .7, 1.2), GOLDM) for y in (.4, 29.7)], box((q * .5, 15, 1.1), (.7, 29.6, 1.2), GOLDM), box((q * 12.7, 15, 1.1), (.6, 29.6, 1.2), GOLDM))
    sil = lambda x: 5.4 + 3.6 * abs(math.sin(x * .33 + 1.1)) + 1.4 * abs(math.sin(x * .8)); sl2 = lambda x: 3.0 + 2.2 * abs(math.sin(x * .5 + .4)); XX = [X0 + (X1 - X0) * k / 14 for k in range(15)]
    for f_, z, c in ((sil, .75, '#3c3c8c'), (sl2, .6, '#181a4c')): G(sg, _shape([[Vector((a, .7, z)), Vector((b, .7, z)), Vector((b, f_(b), z)), Vector((a, f_(a), z))][::-1] for a, b in zip(XX, XX[1:])], rgb(c)))
    G(sg, *[_shape([[Vector((q * x - .3, y, .5)), Vector((q * x + .3, y, .5)), Vector((q * x + .3, y + .8, .5)), Vector((q * x - .3, y + .8, .5))][::-1]], WINM) for x, y in ((2.2, 1.8), (4.6, 2.6), (6.0, 1.5), (8.4, 2.4), (10.6, 1.6), (9.4, 3.2))], *[octa((q * x, y, .6), r, STARM, 1.4) for x, y, r in ((2.4, 22.4, .34), (5.2, 18.0, .26), (8.2, 23.6, .3), (10.8, 19.2, .36), (3.4, 13.4, .24), (7.2, 14.2, .3), (11.0, 13.0, .24), (5.8, 11.0, .2), (9.4, 16.6, .2))], mt='g')
g.add('doorR', moon((6.6, 19.6, .55), 2.3, rot(0, 0, 200), MOONM, .3), 'g')
region_kit.sockets(g, STONEM)
resize(S, [n for n in S.segs if n.endswith('L')], 1.35, (0, 0, 0), (0, 0, 0)) # small things look smaller in the game than here
V_ = (0, 24, -.95)
region_kit.finish(S, g, [(['reedT', 'spireT', 'conesB', 'boatB', 'crustL', 'wortL', 'puddleL', 'cairnL'], 2, V_, 8), (['cactusT', 'archB', 'ballL', 'cubesL', 'treeT', 'doorB', 'moonL', 'cloudL', 'stepL'], 2, V_, 9), (['hutB', 'millT', 'bucketL', 'fenceL', 'sunT', 'dropL', 'gullL', 'lampM'], 2, V_, 8), (['stairs', 'ledgeM'], 2, V_, 6), (['cliffM', 'cliffN', 'farisle', 'farisle2', 'farcloud'], 4, (0, 40, -1.0), 40), (['daybreak'], 0, (0, 60, -1.2), 50)], 'mirror', (.66, .60, .78), sys.argv)
