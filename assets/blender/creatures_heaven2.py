"""Heaven's boss and its two strongest creatures.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_heaven2.py [-- look StarEmperor]
   With "look" as the first name, only pictures are made and no game file is touched. "back" adds a picture from behind."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'creatures.py').read_text(); exec(compile(_src[:_src.index('out = {}')], 'creatures.py', 'exec'))
out = {}
def both(a, seg, sh, mat='m'): a.add(seg, sh, mat); a.add(seg, mirror(sh), mat)
def turned(ry, rx=0): return rot(0, ry, 0) @ rot(rx, 0, 0)
def star(at, r, color, m=None, points=4, inner=.3, thick=.16):
    return plate([(math.sin(i * math.pi / points) * r * (inner if i % 2 else 1), math.cos(i * math.pi / points) * r * (inner if i % 2 else 1)) for i in range(points * 2)], thick, color, m, at)
def table(tab, y):
    """Radius of a (radius, height) profile at height y."""
    for (r0, y0), (r1, y1) in zip(tab, tab[1:]):
        if y0 <= y <= y1: return r0 + (r1 - r0) * (y - y0) / (y1 - y0)
    return tab[-1][0] if y > tab[-1][1] else tab[0][0]
def loft(rings, color, hard=50, cap0=True, cap1=True):
    bm = bmesh.new(); G = [[bm.verts.new(B(p)) for p in r] for r in rings]; n = len(G[0])
    for a, b in zip(G, G[1:]):
        for j in range(n): bm.faces.new((a[j], a[(j + 1) % n], b[(j + 1) % n], b[j]))
    if cap0: bm.faces.new(G[0])
    if cap1: bm.faces.new(G[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return Shape(bm, color, hard)
def strip(path, widths, thick, color, side=(1, 0, 0), n=14, hard=40):
    """A cloth band along a path, `side` wide and `thick` deep."""
    P = catmull(path, n); s = Vector(side).normalized(); R_ = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, n)] - P[max(i - 1, 0)]).normalized(); o = t.cross(s).normalized() * thick / 2; w = max(lerp_list(widths, i / n), .02) / 2
        R_.append([p - s * w - o, p + s * w - o, p + s * w + o, p - s * w + o])
    return loft(R_, color, hard)

# ------------------------------------------------------------------ Star Emperor (boss): his robe is the night sky, and the stars in it keep moving
e = Asset('StarEmperor').seg('robe', (0, 14, 0)).seg('starsA', (0, 14, 0), 'robe').seg('starsB', (0, 14, 0), 'robe').seg('tabard', (0, 24.5, -4.8), 'robe').seg('torso', (0, 25, 0), 'robe').seg('ringA', (0, 45, 4.2), 'torso').seg('ringB', (0, 45, 4.2), 'torso').seg('head', (0, 39.5, -.4), 'torso').seg('beard', (0, 41.2, -3.2), 'head').seg('crown', (0, 47, 0), 'head').seg('crownStar', (0, 55, -.3), 'crown')
e.seg2('arm', (6.0, 36.2, 0), 'torso').seg2('hand', (11.3, 31.2, -6.6), 'arm').seg('galaxy', (11.1, 37.0, -8.6), 'handR').seg('moons', (-11.4, 35.0, -8.2), 'handL').seg2('sash', (4.0, 25, 3.4), 'robe').seg2('leg', (3.3, 19, -1), 'robe')
def night(p, n):
    v = noise.noise(Vector((p[0] * .16, p[1] * .13, p[2] * .16 + 3))) + .5 * noise.noise(Vector((p[0] * .34, p[1] * .3, p[2] * .34)))
    c = mix(rgb('#0d1046'), rgb('#27208a'), smooth(-.3, .5, v)); c = mix(c, rgb('#8a3fd0'), .85 * smooth(.16, .62, v)); c = mix(c, rgb('#2f8fe0'), .7 * smooth(.2, .7, -v)); return mix(c, rgb('#fff'+'fff'), .10 * max(0, n[1]))
goldE = lambda p, n: mix(rgb('#b06a14'), rgb('#ffdc68'), .55 + .45 * n[1] - .15 * n[2]); ivory = lambda p, n: mix(rgb('#b9b6e6'), rgb('#ffffff'), .62 + .38 * n[1]); PALE, CYAN, SUN = '#cfeaff', '#7fd8ff', '#ffe27a'
R0 = [(11.6, 2.5), (10.5, 4.2), (8.8, 8), (7.3, 12.5), (6.0, 17.5), (5.1, 21.5), (4.7, 25)]
prof = [(.5, 3.2)] + [(10.6, 3.0)] + [(table(R0, 2.5 + i * 1.5), 2.5 + i * 1.5) for i in range(16)] + [(.4, 25.4)]
e.add('robe', lathe([(10.9, 2.1), (11.9, 2.0), (11.8, 3.0), (11.0, 3.8), (10.6, 3.7)], goldE, 36))
# after the gold hem: a mesh keeps 255 colours, first come first served, and the sky alone uses them all
e.add('robe', lathe(prof, night, 36))
rnd = random.Random(12)
for sg, n_, sz in (('starsA', 34, .62), ('starsB', 26, .4)):
    for i in range(n_):
        y = 4.8 + 18.5 * ((i * .618) % 1); a = i / n_ * math.tau * 5 + rnd.uniform(-.1, .1); r = table(R0, y) + (.2 if sg == 'starsA' else .13); s = sz * rnd.uniform(.7, 1.6)
        e.add(sg, star((math.cos(a) * r, y, math.sin(a) * r), s, [PALE, SUN, '#ffffff'][i % 3], turned(90 - math.degrees(a), -13) @ rot(0, 0, rnd.uniform(-20, 20))), 'g')
fr = lambda y, d: (0, y, -table(R0, y) - d)
e.add('tabard', strip([fr(24.6, .5), fr(18, .75), fr(11, .9), fr(5.2, 1.1)], [2.8, 4.0, 5.0, 5.4], .34, goldE)); e.add('tabard', strip([fr(24.4, .8), fr(18, 1.0), fr(11, 1.15), fr(5.9, 1.35)], [2.0, 3.1, 4.0, 4.3], .3, lambda p, n: mix(rgb('#ffffff'), rgb('#9db4ff'), smooth(17, 5, p[1]))))
dots = [(-.3, 21.6), (.7, 18.9), (-.9, 16.4), (.2, 13.8), (1.2, 11.2), (-.8, 9.0), (.3, 7.0)]; D = [(x, y, -table(R0, y) - 1.42) for x, y in dots]
for q in D: e.add('tabard', star(q, .74, '#5a4bff', rot(12, 180, 0), 4, .34, .2), 'g')
for q, q2 in zip(D, D[1:]): e.add('tabard', tube([q, tuple((Vector(q) + Vector(q2)) / 2), q2], [.09, .09, .09], '#5a4bff', 4, 2), 'g')
e.add('torso', blob([ball((0, 27.2, 0), (4.7, 3.6, 3.9), night), ball((0, 32.6, 0), (5.7, 4.6, 3.9), night), ball((4.4, 35.4, 0), (2.8, 2.5, 2.7), night), ball((-4.4, 35.4, 0), (2.8, 2.5, 2.7), night)], .5, 1300))
e.add('torso', lathe([(4.9, 24.0), (5.35, 24.4), (5.35, 26.2), (4.9, 26.6)], goldE, 28)); e.add('torso', star((0, 25.3, -5.6), 2.2, goldE, None, 8, .62, .7)); e.add('torso', star((0, 25.3, -6.05), 1.45, CYAN, None, 4, .36, .5), 'g')
for q in (1, -1): e.add('torso', strip([(q * 3.4, 37.6, -2.4), (q * 1.9, 33.4, -4.2), (-q * .6, 28.6, -4.4), (-q * 1.4, 26.4, -4.5)], [1.3, 1.5, 1.3, 1.1], .5, ivory if q > 0 else goldE, (1, 0, 0), 10))
squash = Matrix(((1, 0, 0), (0, 1, 0), (0, 0, .62)))
lobe = lambda a, h: 1 + (.13 * abs(math.cos(a * 4)) - .04) * smooth(38.4, 35.6, h)
e.add('torso', lathe([(2.6, 39.6), (4.4, 38.9), (6.6, 37.6), (8.4, 35.8), (8.6, 35.2), (7.6, 35.6), (2.4, 37.4)], lambda p, n: goldE(p, n) if math.hypot(p[0], p[2] / .62) > 7.9 or math.hypot(p[0], p[2] / .62) < 3.3 else ivory(p, n), 48, (0, 0, 0), squash, wob=lobe))
for i, (x, y, L, w_, z) in enumerate(((6.4, 36.6, 6.6, 2.2, .9), (7.0, 35.6, 6.0, 2.0, -.6), (7.2, 34.6, 4.8, 1.7, -2.0))):
    P_ = [(x - 1.6, y - .6, z), (x + L * .42, y + .5, z), (x + L * .78, y + L * .42, z + .2), (x + L * .74, y + L * .95, z + .4)]
    both(e, 'torso', tube(P_, [w_ * .75, w_, w_ * .62, .03], goldE, 8, 12, .34, (0, 0, 1))); both(e, 'torso', tube([(a, b + .12, c - .5) for a, b, c in P_], [w_ * .5, w_ * .74, w_ * .4, .03], night, 8, 12, .3, (0, 0, 1)))
for x, z in ((3.0, -3.9), (5.9, -2.6)): both(e, 'torso', ball((x, 37.0 if x < 4 else 36.6, z * .92), (.55, .55, .4), CYAN, sub=2), 'g')
# the face is a calm porcelain mask
face = lambda p, n: mix(rgb('#b49ad8'), rgb('#fff1de'), smooth(-.9, .5, n[1] * .5 - n[2] * .75)); hair = lambda p, n: mix(rgb('#141247'), rgb('#4b3fb8'), .5 + .5 * n[1])
e.add('head', tube([(0, 37.6, 0), (0, 40.6, -.4)], [1.9, 1.7], face, 10, 3)); e.add('head', blob([ball((0, 44.6, -.9), (2.9, 3.3, 2.8), face), ball((0, 42.6, -1.8), (2.0, 1.9, 1.9), face), ball((1.5, 43.6, -2.0), (1.1, 1.0, 1.2), face), ball((-1.5, 43.6, -2.0), (1.1, 1.0, 1.2), face), tube([(0, 45.4, -3.4), (0, 43.9, -4.15), (0, 43.4, -3.5)], [.3, .55, .4], face, 8, 5)], .26, 1100))
e.add('head', blob([ball((0, 45.6, .7), (3.5, 3.5, 3.1), hair), ball((0, 41.8, 1.9), (3.0, 4.2, 1.9), hair)], .4, 500))
for q in (1, -1):
    for sh, mt in ((eye(1.32, 44.6, -3.62, 2.35, 1.6, 12, '#141247', -22), 'm'), (eye(1.32, 44.55, -3.8, 1.8, 1.1, 12, '#5fd2ff', -22), 'g'), (tube([(.35, 45.35, -3.85), (1.4, 45.95, -3.65), (2.6, 46.5, -2.5)], [.12, .34, .04], hair, 6, 8), 'm'), (tube([(2.7, 45, -1.6), (3.5, 41.5, -2.0), (3.3, 37.4, -3.0), (3.9, 33.2, -4.3)], [.8, .8, .62, .03], hair, 8, 14), 'm'), (tube([(.25, 42.75, -3.95), (1.5, 42.3, -4.3), (2.7, 40.6, -4.3), (3.0, 38.6, -4.4)], [.2, .46, .34, .02], '#7fd0ff', 6, 10), 'g')): e.add('head', sh if q > 0 else mirror(sh), mt)
e.add('head', star((0, 46.75, -3.65), .95, SUN, rot(16, 0, 0), 4, .34, .4), 'g')
# crown: a gold ring carrying a lying crescent, with a star floating between its horns
e.add('crown', lathe([(3.35, 47.0), (3.75, 47.3), (3.6, 48.6), (3.2, 48.7), (2.6, 49.4), (.3, 49.8)], goldE, 24, (0, 0, .1)))
for i in range(9): a = i / 9 * math.tau; e.add('crown', ball((math.sin(a) * 3.72, 47.95, -math.cos(a) * 3.72 + .1), (.38, .45, .38), CYAN if i % 2 == 0 else '#c58bff', sub=1), 'g')
c1 = [(math.sin(t) * 6.6, -math.cos(t) * 6.6) for t in [math.radians(-130.5 + 261 * i / 20) for i in range(21)]]; c2 = [(math.sin(t) * 5.6, -math.cos(t) * 5.6 + 1.8) for t in [math.radians(116.4 - 232.8 * i / 20) for i in range(21)]]
def crescent(k, th, col, z):
    P1 = [Vector((x * k, y * k + 55.6, z)) for x, y in c1]; P2 = [Vector((x * k, y * k + 55.6, z)) for x, y in reversed(c2)]; d = Vector((0, 0, th / 2)); return loft([[a - d, b - d, b + d, a + d] for a, b in zip(P1, P2)], col, 30)
e.add('crown', crescent(1, 1.3, goldE, -.1))
for q in (1, -1): both(e, 'crown', spike((2.6 + (q > 0) * 1.4, 48.2, .3), (3.8 + (q > 0) * 2.2, 51.4 - (q > 0) * 1.0, .9), .6, goldE, (.3, 0, 0), .6)) if q > 0 else None
e.add('crownStar', star((0, 55, -.3), 3.0, SUN, None, 4, .3, .95), 'g'); e.add('crownStar', star((0, 55, -.3), 1.75, '#ffffff', rot(0, 0, 45), 4, .36, 1.15), 'g')
for x, L, z in ((0, 13.5, 0), (.9, 10.6, .15), (-.9, 11.4, .15), (1.6, 7.4, .45), (-1.6, 6.8, .45)): e.add('beard', tube([(x * .7, 41.7, -3.3 + z), (x * 1.15, 41.4 - L * .4, -4.9 + z), (x * 1.0, 41.4 - L * .75, -5.6 + z), (x * 1.5, 41.4 - L, -6.6 + z)], [.62, .85, .6, .02], lambda p, n: mix(rgb('#6a4bff'), rgb('#7fd0ff'), smooth(29, 40.5, p[1])), 7, 12, .7, (0, 0, 1)), 'g')
# armillary rings behind the head; each turns in its own plane and carries its planets with it
for sg, R_, r, tilt, cols in (('ringA', 13.2, .42, 0, (SUN, '#ff8fd0', CYAN)), ('ringB', 10.0, .3, 24, ('#c58bff', PALE))):
    M_ = rot(0, tilt, 0) @ rot(90, 0, 0); c = Vector((0, 45, 4.2)); e.add(sg, ring(R_, r, goldE, tuple(c), M_, 56, 6))
    for i, col in enumerate(cols):
        a = i / len(cols) * math.tau + .5; p = c + M_ @ Vector((math.cos(a) * R_, 0, math.sin(a) * R_)); e.add(sg, ball(tuple(p), 1.25 - .2 * i, col, sub=2), 'g'); e.add(sg, ring(1.75 - .2 * i, .14, goldE, tuple(p), M_ @ rot(30, 0, 0), 18, 4))
    for i in range(24 if sg == 'ringA' else 0): a = i / 24 * math.tau; d = M_ @ Vector((math.cos(a), 0, math.sin(a))); e.add(sg, tube([tuple(c + d * (R_ - .2)), tuple(c + d * (R_ - (1.5 if i % 3 == 0 else .9)))], [.16, .1], goldE, 4, 1))
# wide hanging sleeves
path = catmull([(5.2, 36.4, 0), (8.6, 34.2, -1.4), (10.9, 31.6, -4.4), (11.5, 31.2, -7.0)], 12); SL = []
for i, p in enumerate(path):
    t = i / 12; tan = (path[min(i + 1, 12)] - path[max(i - 1, 0)]).normalized(); tan.y *= .25; tan.normalize(); sd = tan.cross(Vector((0, 1, 0))).normalized(); w = 2.3 + .5 * t; top = 2.2 - .3 * t; drop = 2.4 + 12.2 * t ** 1.6; row = []
    for j in range(20): a = j / 20 * math.tau; h_ = math.sin(a); row.append(p + sd * math.cos(a) * w * (1 - .45 * max(0, -h_) * t) + Vector((0, 1, 0)) * h_ * (top if h_ > 0 else drop) + tan * (max(0, -h_) * -2.2 * t))
    SL.append(row)
cuff = SL[-1]; cc = sum((Vector(v) for v in cuff), Vector()) / 20; inner = [[cc + (v - cc) * .86 + Vector((0, 0, -.12)) for v in cuff], [cc + (v - cc) * .1 + Vector((0, 0, 1.4)) for v in cuff]]
e.add2('arm', loft(SL, night, 60, cap1=False)); e.add2('arm', loft(inner, lambda p, n: mix(rgb('#ff9ae8'), rgb('#6a4bff'), smooth(18, 31, p[1])), 60, cap0=False)); e.add2('arm', tube([tuple(v) for v in cuff] + [tuple(cuff[0])], [.42, .42], goldE, 6, 44))
con = [(3, 2), (5, 3), (7, 2), (8, 4), (10, 3), (11, 5)]
for sgn in (0, 1):
    pts = []
    for i, j in con: v = SL[i][(20 - j if sgn == 0 else 10 + j) % 20]; o = (v - (path[i] - Vector((0, 3 * i / 12, 0)))); o.y *= .1; o.normalize(); pts.append((v + o * .22, o))
    for (q, o), (q2, _) in zip(pts, pts[1:]): e.add2('arm', tube([tuple(q), tuple((q + q2) / 2 + o * .15), tuple(q2)], [.08, .08, .08], CYAN, 4, 3), 'g')
    for k_, (q, o) in enumerate(pts): e.add2('arm', star(tuple(q), .75 if k_ % 2 else 1.05, PALE, turned(math.degrees(math.atan2(o.x, o.z))), 4, .3, .3), 'g')
e.add2('hand', tube([(11.4, 31.0, -5.6), (11.4, 31.2, -8.0)], [1.0, .95], face, 9, 3)); e.add2('hand', ring(1.15, .3, goldE, (11.4, 31.1, -7.2), rot(90, 0, 0), 16, 5)); e.add2('hand', ball((11.4, 31.5, -9.0), (1.45, .75, 1.5), face, sub=2))
for i in range(4): x = 10.3 + i * .72; e.add2('hand', tube([(x, 31.5, -9.9), (x + (i - 1.5) * .22, 31.9, -11.5), (x + (i - 1.5) * .34, 33.2, -12.4)], [.42, .36, .1], face, 7, 6))
e.add2('hand', tube([(10.2, 31.6, -8.6), (9.0, 32.3, -9.4), (8.7, 33.4, -9.9)], [.44, .36, .1], face, 7, 6))
# a small galaxy turns over one palm, two moons over the other
G0 = Vector((11.1, 37.0, -8.6)); e.add('galaxy', ball(tuple(G0), (1.05, .8, 1.05), SUN, sub=2), 'g')
for arm_ in range(3):
    pts = []
    for i in range(10): t = i / 9; a = arm_ / 3 * math.tau + t * 3.6; r = .7 + t * 3.3; pts.append(tuple(G0 + rot(-50, 0, 0) @ Vector((math.cos(a) * r, 0, math.sin(a) * r))))
    e.add('galaxy', tube(pts, [.5, .6, .42, .02], lambda p, n: mix(rgb('#ffd1f4'), rgb('#7a5cff'), smooth(.8, 3.6, (Vector(p) - G0).length)), 6, 20, .55), 'g')
M0 = Vector((-11.4, 35.0, -8.2)); e.add('moons', ball(tuple(M0), 1.5, lambda p, n: mix(rgb('#3f7fe0'), rgb('#d9f4ff'), .5 + .5 * n[1]), sub=2), 'g'); e.add('moons', ring(2.5, .16, goldE, tuple(M0), rot(18, 0, 12), 28, 5)); e.add('moons', ball(tuple(M0 + rot(18, 0, 12) @ Vector((2.5, 0, 0))), .55, SUN, sub=1), 'g'); e.add('moons', ball(tuple(M0 + rot(18, 0, 12) @ Vector((-2.5, 0, 0))), .42, '#ff8fd0', sub=1), 'g')
silk = lambda p, n: mix(rgb('#4fc8ff'), rgb('#c9a0ff'), smooth(6, 30, p[1])); e.add2('sash', strip([(3.8, 25.4, 4.0), (8.4, 24.0, 7.6), (10.6, 17.0, 9.4), (8.6, 10, 11.0), (11.4, 4.6, 11.4)], [1.0, 2.2, 2.8, 2.6, .3], .3, silk, (.8, .1, -.6), 18))
e.add2('leg', tube([(3.3, 19, -1), (3.4, 10, -3.6), (3.4, 2.4, -6.2)], [1.9, 1.7, 1.5], hair, 9, 6)); e.add2('leg', blob([ball((3.5, 1.35, -7.6), (1.7, 1.35, 2.4), hair), tube([(3.5, 1.2, -9), (3.6, 1.2, -11), (3.7, 2.7, -12.3)], [1.35, 1.0, .3], hair, 9, 6)], .25, 320)); e.add2('leg', strip([(3.5, .3, -5.4), (3.5, .25, -8.6), (3.6, .35, -11.2)], [3.0, 3.3, 1.7], .55, goldE)); e.add2('leg', ball((3.75, 3.1, -12.4), .55, SUN, sub=1), 'g')
out['StarEmperor'] = e

names = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
look, back = 'look' in names, 'back' in names; names = [q for q in names if q not in ('look', 'back')] or list(out)
H = dict(StarEmperor=60, LionDog=17, HeavenGuard=21)
for q in names:
    fresh(); a = out[q].bake()
    if not look: a.export()
    P = np.concatenate([m_['V'] for m_ in a.meshes]); print(q, a.tris(), 'tris', len(a.meshes), 'meshes; low', P.min(0).round(1), 'high', P.max(0).round(1)); a.to_scene(); hh = H[q]
    # the light sky of the region, so a model that melts into the clouds shows up here
    render(ROOT / f'assets/preview/{q}.png', (hh * .7, hh * .7, -hh * 1.75), (0, hh * .48, 0), lens=46, size=(900, 900), bg=(.20, .30, .48))
    if back:
        for ob_ in [o for o in bpy.data.objects if o.type in ('LIGHT', 'CAMERA') or o.name.startswith('g')]: bpy.data.objects.remove(ob_)
        render(ROOT / f'assets/preview/{q}_back.png', (-hh * 1.1, hh * .6, hh * 1.5), (0, hh * .48, 0), lens=46, size=(900, 900), bg=(.20, .30, .48))
