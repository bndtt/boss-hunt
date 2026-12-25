"""The Underwater Palace's boss and its two strongest creatures.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_underwater2.py [-- look SharkGuard]
   With "look" as the first name, only pictures are made and no game file is touched."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'creatures.py').read_text(); exec(compile(_src[:_src.index('out = {}')], 'creatures.py', 'exec'))
from world_kit import Limb, Look, paint, tree_of, shade, _finish
out = {}
def both(a, seg, sh, mat='m'): a.add(seg, sh, mat); a.add(seg, mirror(sh), mat)
def moved(sh, at, k=1.0, m=None):
    """A shape made around the origin, scaled and put in place together with its colours."""
    at = Vector(at); m = m or Matrix.Identity(3); inv = m.inverted(); f = sh.color
    for v in sh.bm.verts: v.co = B(at + m @ (Vector(R(v.co)) * k))
    return Shape(sh.bm, lambda p, n: f(tuple((inv @ (Vector(p) - at)) / k), tuple(inv @ Vector(n))), sh.hard)
GOLD = lambda p, n: mix(rgb('#b0620c'), rgb('#ffdc62'), .5 + .5 * n[1] + .22 * n[0] - .12 * n[2]); PEARL = shade('#b9a4d8', '#fffaf2'); TOOTH = '#fffdf0'
AQUA, SEA, FOAM = '#58fff0', '#19c6ff', '#d8fbff'

class Snake(Limb):
    """A limb that winds around the y axis: its back points outward and up along the coils, then to the rear along the neck."""
    def __init__(s, pts, radii, turn, seg=12): super().__init__(pts, radii, seg=seg); s.turn = turn
    def frame(s, u):
        t = (s.pos(u + .012) - s.pos(u - .012)).normalized(); p = s.pos(u); w = smooth(*s.turn, u); q = Vector((p.x, 0, p.z)); q = q.normalized() if q.length > .1 else Vector((0, 0, 1))
        ref = (q * .8 + Vector((0, .6, 0))) * (1 - w) + Vector((0, 0, 1)) * w; side = t.cross(ref).normalized(); return t, side, side.cross(t).normalized()
    def near(s, p): p = Vector(p); return min(range(97), key=lambda i: (s.path[i] - p).length_squared) / 96
    def point(s, u, a, k=1.0): _, side, o = s.frame(u); a = math.radians(a); return s.pos(u) + (side * math.sin(a) + o * math.cos(a)) * s.r(u) * k
    def fin(s, u0, u1, h, color, n, lean=.02, thick=.16, sink=.8):
        """A scalloped sail along the back."""
        bm = bmesh.new(); rows = []
        for i in range(n + 1):
            u = u0 + (u1 - u0) * i / n; _, side, o = s.frame(u); p = s.pos(u); r = s.r(u); k = h * (1 if i % 2 else .52) * (.45 + .55 * math.sin(math.pi * min(1, max(0, .12 + .76 * i / n)))); b = p + o * r * sink; tip = s.pos(u - lean) + s.frame(u - lean)[2] * (r + k)
            rows.append([bm.verts.new(B(q)) for q in (b + side * thick * 1.6, tip + side * thick * .3, tip - side * thick * .3, b - side * thick * 1.6)])
        for a, b in zip(rows, rows[1:]):
            for j in range(4): bm.faces.new((a[j], a[(j + 1) % 4], b[(j + 1) % 4], b[j]))
        bm.faces.new(rows[0]); bm.faces.new(rows[-1]); return _finish(bm, color, 30)
    def cuff(s, u, w, color, k=1.14):
        rows = [[s.at(q, j, m_) for j in range(s.seg)] for q, m_ in ((u - w, .9), (u - w, k), (u + w, k), (u + w, .9))]; bm = bmesh.new(); V = [[bm.verts.new(B(p)) for p in row] for row in rows]
        for a_, b_ in zip(V, V[1:]):
            for j in range(s.seg): bm.faces.new((a_[j], a_[(j + 1) % s.seg], b_[(j + 1) % s.seg], b_[j]))
        return _finish(bm, color, 30)

# ------------------------------------------------------------------ Sea Dragon King (boss): a crowned serpent wound around the pearl that makes the tides
d = Asset('SeaDragonKing').seg('pool', (0, 0, 0)).seg('waves', (0, 0, 0)).seg('pearl', (0, 11, -1)).seg('coilA', (0, 4, 0)).seg('tail', (3, 3, 10.5), 'coilA').seg('coilB', (0, 9, 0), 'coilA').seg('coilC', (0, 15, 0), 'coilB').seg('chest', (6.5, 22.5, 5), 'coilC').seg('neck', (0, 32, 5.6), 'chest').seg('head', (0, 41, -3), 'neck').seg('jaw', (0, 40.4, -5.2), 'head').seg('mane', (0, 43, -3), 'head').seg('horns', (0, 45, -4), 'head')
d.seg2('whisk', (2.0, 41.4, -14), 'head').seg2('ear', (4.2, 42.2, -3), 'head').seg2('arm', (3.0, 30.4, 5.6), 'chest').seg2('fore', (8.6, 27.4, 3.0), 'arm')
def helix(a): t = math.radians(a); y = 2.9 + (a + 180) / 180 * 1.7 if a < 0 else 4.6 + a / 360 * 12.2; q = 10.6 - max(0, a) / 450 * 2.6; return (math.sin(t) * q, y, -math.cos(t) * q)
pts = [(11.2, 14.5, 7.6), (12, 9.5, 9), (10, 5, 10.5), (5.5, 3, 11)] + [helix(-180 + 45 * i) for i in range(15)] + [(6.5, 23.2, 5.4), (2.6, 26.8, 7.4), (0, 30.8, 6.4), (0, 35, 3.6), (0, 39, .4), (0, 42, -4)]
K = len(pts) - 1; S = Snake(pts, [.7, 1.2, 1.7, 2.1, 2.4, 2.6, 2.75] + [2.9] * 6 + [3.0] * 6 + [3.2, 3.5, 3.6, 3.0, 2.6, 2.5], (17.5 / K, 21 / K), 12)
def skin(p, n):
    u = S.near(p); o = S.frame(u)[2]; f = Vector(n).dot(o); c = mix(rgb('#0c4f8f'), rgb('#35d6cf'), .5 + .5 * n[1] + .15 * n[0]); c = mix(c, rgb('#a6fff0'), .55 * smooth(.35, .95, f) * (.5 + .5 * math.sin(u * K * 9)))
    return mix(c, mix(rgb('#ffbe6a'), rgb('#fff3cf'), .5 + .5 * math.sin(u * K * 12)), smooth(-.3, -.62, f))
CORAL = lambda p, n: mix(rgb('#d92f6b'), rgb('#ff9fae'), .5 + .5 * n[1] + .2 * n[0])
def sail(p, n): u = S.near(p); e = (Vector(p) - S.pos(u)).length - S.r(u); return mix(rgb('#c4286a'), rgb('#ffc0b4'), smooth(0, 3.6, e))
for sg, a, b in (('tail', 0, 4), ('coilA', 4, 9), ('coilB', 9, 14), ('coilC', 14, 18.7), ('chest', 18.7, 22), ('neck', 22, 24)):
    d.add(sg, S.band(a / K, b / K, skin, int((b - a) * 3)))
    if a: d.add(sg, S.cuff(a / K + .004, .0075, GOLD, 1.12), 'c')
    for i in range(int((b - a) * 2)):
        u = (a + .35 + i * .5) / K
        if u * K > 2:
            for w in (72, -72): d.add(sg, ball(S.point(u, w, .98), .34 + .12 * (i % 2), AQUA, sub=1), 'g')
for sg, a, b, h_ in (('coilA', 4.2, 9, 2.6), ('coilB', 9, 14, 2.8), ('coilC', 14, 18.6, 3.0), ('chest', 18.8, 22, 3.6), ('neck', 22, 23.7, 3.2)): d.add(sg, S.fin(a / K, b / K, h_, sail, int((b - a) * 4)))
# tail: a fan like a goldfish's
tp = Vector(pts[0])
for i in range(5):
    a = math.radians(-64 + 32 * i); L = 8.6 if i in (1, 3) else 7.2; v = Vector((math.sin(a) * .55, math.cos(a), math.sin(a) * -.75)); d.add('tail', tube([tp - Vector((0, 1.0, 0)), tp + v * L * .55 + Vector((0, .4, 0)), tp + v * L], [.6, 1.9, .04], lambda p, n: mix(rgb('#c4286a'), rgb('#ffd0c0'), smooth(1, 7, (Vector(p) - tp).length)), 6, 7, .22, (.8, 0, .6), 40)); d.add('tail', tube([tp, tp + v * L * .5 + Vector((.12, .4, .1)), tp + v * L * .86], [.1, .2, .02], AQUA, 5, 6), 'g')
# the pearl
d.add('pearl', ball((0, 11, -1), 4.5, lambda p, n: mix(rgb('#12a4ff'), rgb('#a8fbff'), .5 + .5 * n[1] - .15 * n[2]), sub=3), 'g')
for i, (rx, rz) in enumerate(((18, 10), (-24, 34))): d.add('pearl', ring(5.35, .2, GOLD, (0, 11, -1), rot(rx, 0, rz), 30, 5), 'c')
# whirlpool and the waves that circle it
water = lambda p, n: mix(rgb('#0a3f9c'), rgb('#27b8e8'), smooth(2, 15, math.hypot(p[0], p[2])) * .7 + .3 * n[1])
d.add('pool', lathe([(15.2, 0), (14.6, 1.1), (12.4, 1.5), (9, 1.0), (5, .5), (.02, .2)], water, 28, wob=lambda a, h: 1 + .035 * math.sin(a * 7)))
for i in range(5):
    q = [(math.cos(i / 5 * math.tau + t * .5) * (14.4 - t * 2.6), 1.45 - .22 * t, math.sin(i / 5 * math.tau + t * .5) * (14.4 - t * 2.6)) for t in range(5)]; d.add('pool', tube(q, [.1, .55, .6, .45, .08], FOAM if i % 2 else AQUA, 6, 14, .4), 'g')
wave = lambda p, n: mix(rgb('#0b46a8'), rgb('#5fe6f2'), smooth(0, 6.5, p[1] + .8 * n[1]))
for i in range(6):
    a = i / 6 * math.tau + .3; m = Matrix.Rotation(-a, 3, 'Y'); H_ = (6.6, 4.9)[i % 2]; T = lambda v: tuple(m @ Vector((v[0], v[1] * H_ / 6.6, v[2])))
    # each crest leans the way the pool turns and curls over at the top
    d.add('waves', tube([T((12.7, 0, 3.4)), T((12.7, 2.8, 2.2)), T((12.7, 5.4, .2)), T((12.7, 6.6, -2.4)), T((12.7, 5.6, -4.2)), T((12.7, 4.5, -3.9))], [2.5, 2.0, 1.5, 1.05, .6, .08], wave, 9, 15, .55, T((1, 0, 0)), 60))
    d.add('waves', tube([T((12.7, 3.8, 3.1)), T((12.7, 6.3, 1.0)), T((12.7, 7.5, -2.3)), T((12.7, 6.3, -4.9)), T((12.7, 4.7, -4.9))], [.12, .5, .62, .5, .06], '#f4ffff', 6, 12, .8))
    for v, r_ in (((12.9, 7.9, -4.4), .5), ((12.2, 6.9, -6.0), .36), ((13.6, 5.6, -6.2), .28)): d.add('waves', ball(T(v), r_, FOAM, sub=1), 'g')
# royal collar
cu = 22.55 / K; ct, cs, co = S.frame(cu); cp = S.pos(cu)
for i in range(12):
    a = i / 12 * math.tau; w = cs * math.sin(a) + co * math.cos(a); base = cp + w * S.r(cu) * .95; tip = cp + w * (S.r(cu) + 2.1) - ct * 2.5
    d.add('neck', tube([base, (base + tip) / 2 + w * .55, tip], [.75, 1.0, .05], GOLD if i % 2 else CORAL, 6, 5, .35, tuple(w), 40), 'c' if i % 2 else 'm')
d.add('neck', S.cuff(cu, .009, GOLD, 1.2), 'c'); [d.add('neck', ball(cp + (cs * math.sin(a) + co * math.cos(a)) * S.r(cu) * 1.24, .5, FOAM, sub=1), 'g') for a in [i / 8 * math.tau for i in range(8)]]
# head, made around the origin
HA, HK = (0, 42.4, -5.0), 1.22
def H_(seg, sh, mat='m', two_=False): [d.add(seg + (('R', 'L')[i] if two_ and seg in ('whisk', 'ear') else ''), moved(q, HA, HK), mat) for i, q in enumerate((sh, mirror(sh)) if two_ else (sh,))]
hs = lambda p, n: mix(mix(rgb('#0c4f8f'), rgb('#3fe0d4'), .5 + .5 * n[1] + .12 * n[0]), rgb('#c4fff2'), .7 * smooth(.6, 1, n[1]) * smooth(-1, -6, p[2])); lip = lambda p, n: mix(rgb('#ffc070'), rgb('#fff3d0'), .5 + .5 * n[1])
skull = blob([ball((0, .1, 0), (3.0, 2.7, 3.1), hs), tube([(0, .1, -1.8), (0, -.35, -5), (0, -.2, -8.2)], [2.7, 2.15, 1.95], hs, 12, 7, .72), ball((1.1, .45, -8.7), (.95, .7, .85), hs), ball((-1.1, .45, -8.7), (.95, .7, .85), hs), ball((2.4, -.7, -1.8), (1.2, 1.3, 1.9), hs), ball((-2.4, -.7, -1.8), (1.2, 1.3, 1.9), hs)], .27, 1700, soft=.35); st = tree_of(skull); H_('head', skull)
H_('head', tube([(-2.35, -1.25, -4.2), (-1.95, -1.35, -7.2), (0, -1.2, -9.7), (1.95, -1.35, -7.2), (2.35, -1.25, -4.2)], [.28, .42, .48, .42, .28], lip, 7, 18))
el = Look((2.2, .55, -6), 50, 6)
for o, cl, up_, sg, mt in (([(-1.55, -.75), (-1.0, .1), (.1, .75), (1.9, 1.75), (1.75, .5), (.95, -.55), (-.2, -.95)], '#0a1c40', .1, 'horns', 'm'), ([(-1.2, -.55), (-.7, .05), (.2, .5), (1.5, 1.2), (1.4, .4), (.75, -.32), (-.15, -.66)], '#fff27a', .2, 'head', 'g'), ([(.1, .42), (.42, .1), (.3, -.5), (.02, -.55), (-.12, 0)], '#1a1038', .3, 'horns', 'm')): H_(sg, paint([(x * 1.25, y * 1.2) for x, y in o], el, st, cl, up_, .9), mt, True)
H_('head', ball((1.35, .4, -9.45), (.3, .2, .16), '#0a4a78', sub=1), 'm', True)
for i, (x, z, L) in enumerate(((1.0, -9.0, 1.2), (1.75, -7.9, 2.3), (2.0, -6.4, 1.1), (2.1, -5.2, 1.3))): H_('horns', tube([(x, -1.2, z), (x * 1.02, -1.3 - L * .6, z - .1), (x * .98, -1.3 - L, z + .15)], [.36, .27, .02], TOOTH, 6, 4, 1, (0, 0, 1)), 'm', True)
H_('jaw', blob([tube([(0, -1.9, -.3), (0, -3.3, -3.4), (0, -3.7, -7.0)], [2.1, 1.75, 1.2], hs, 10, 7, .5), ball((0, -3.65, -7.2), (1.2, .7, .9), lip)], .24, 420, soft=.4)); H_('jaw', tube([(0, -1.5, -1.0), (0, -2.75, -3.6), (0, -3.15, -6.6)], [1.6, 1.4, .8], '#ff5c86', 8, 7, .35), 'g')
for x, z, L in ((.85, -7.5, 1.4), (1.15, -6.0, .9), (1.3, -4.6, .9)): H_('jaw', tube([(x, -3.3 + (z + 7) * -.18, z), (x * 1.05, -3.2 + L + (z + 7) * -.18, z)], [.28, .02], TOOTH, 6, 3, 1, (0, 0, 1)), 'm', True)
mane = lambda p, n: mix(mix(rgb('#8f7cf0'), rgb('#f4f0ff'), .5 + .5 * n[1] + .1 * n[0]), rgb('#ff9fc0'), .85 * smooth(5.2, 9.6, Vector(p).length))
for i in range(5): x = (i - 2) * .62; H_('jaw', tube([(x, -4.0, -6.6 + abs(i - 2) * .5), (x * 1.5, -6.4, -7.0 + abs(i - 2) * .6), (x * 1.2 + .3 * math.sin(i * 2), -8.6 + abs(i - 2) * .9, -5.6 + abs(i - 2) * .5)], [.62, .55, .02], mane, 7, 7, .7, (0, 0, 1)))
for z_, L in ((0, 1.0), (.5, .72)): H_('mane', tube([(.75, 1.15 + z_, -6.0 + z_ * .6), (1.9, 1.9 + z_ * 1.2, -4.9 + z_), (3.1, 2.7 + z_ * 1.6, -3.3 + z_), (3.1 + 1.8 * L, 4.3 + z_ * 1.6, -1.6 + z_)], [.3, .62, .6, .03], mane, 7, 10, .75), 'm', True)
for r_ in range(2):
    for i in range(9 - r_ * 2):
        n_ = 8 - r_ * 2; a = (i / n_ - .5) * math.radians(300 - r_ * 40); L = 1.0 + .22 * (i % 2) - r_ * .1; c, s_ = math.cos(a), math.sin(a); z = 1.0 + r_ * 1.5
        H_('mane', tube([(s_ * 2.0, c * 1.9, z), (s_ * 3.9 * L, c * 3.4 * L + .5, z + 3.0), (s_ * 5.0 * L, c * 4.4 * L + .2, z + 5.6), (s_ * 5.6 * L, c * 4.4 * L + 1.6, z + 8.0)], [1.25, 1.35, .9, .03], mane, 7, 9, .6, (s_, c, 0)))
# coral antlers with lit buds
def ant(p0, *r): H_('horns', tube(p0, r, lambda p, n: mix(CORAL(p, n), rgb('#ffe0d8'), .8 * smooth(6, 11.5, p[1])), 8, 4 * len(p0)), 'm', True)
ant([(1.5, 2.0, .6), (2.7, 4.6, 1.8), (4.6, 7.4, 2.0), (4.7, 11.0, .6)], .8, .72, .55, .3); ant([(2.5, 4.2, 1.6), (4.6, 5.2, .4), (6.6, 6.9, -.2)], .55, .45, .26); ant([(4.3, 6.8, 2.0), (6.4, 8.2, 2.8), (7.3, 10.2, 2.6)], .5, .4, .24); ant([(4.5, 8.4, 1.6), (3.5, 9.6, .4), (3.2, 11.0, -.4)], .42, .34, .2)
for q, r_ in (((4.7, 11.2, .55), .55), ((6.75, 7.05, -.25), .5), ((7.35, 10.4, 2.6), .48), ((3.18, 11.2, -.45), .42)): H_('horns', ball(q, r_, '#ff7fa4', sub=2), 'g', True)
# crown
cm = rot(-9, 0, 0); cc = Vector((0, 2.45, -.7)); H_('head', lathe([(2.5, 0), (2.72, .1), (2.6, 1.0), (2.3, 1.0), (2.2, .1)], GOLD, 16, cc, cm), 'c')
for i in range(7):
    a = i / 7 * math.tau; b0 = cc + cm @ Vector((math.sin(a) * 2.45, .8, -math.cos(a) * 2.45)); h_ = 3.6 if i == 0 else 2.3; o = [(-.8, 0), (.8, 0), (.95, h_ * .35), (.35, h_ * .55), (0, h_), (-.35, h_ * .55), (-.95, h_ * .35)]; H_('head', plate(o, .42, GOLD, cm @ Matrix.Rotation(-a, 3, 'Y') @ rot(-14, 0, 0), tuple(b0), .5), 'c')
    if i: H_('head', ball(b0 + cm @ Vector((math.sin(a) * .5, 2.5, -math.cos(a) * .5)), .34, FOAM, sub=1), 'g')
H_('head', ball(cc + cm @ Vector((0, 1.75, -2.85)), (.62, .8, .4), AQUA, sub=2), 'g')
# ears like fins, whiskers like currents
for i in range(4):
    a = math.radians(-34 + i * 30); v = Vector((math.cos(a), math.sin(a), .55)); L = (3.6, 4.7, 4.9, 3.9)[i]; b0 = Vector((2.7, .2, .4)); H_('ear', tube([b0, b0 + v * L * .5, b0 + v * L], [.5, 1.05, .04], lambda p, n: mix(rgb('#c4286a'), rgb('#ffc9bd'), smooth(3, 7.4, p[0] + .3 * p[1])), 6, 6, .2, (-.4, 0, 1), 40), 'm', True)
wh = [(1.7, -.2, -8.6), (4.2, -.5, -10.4), (7.2, -2.2, -10.2), (9.6, -4.2, -8.6), (11.8, -3.6, -6.6), (12.9, -.6, -5.6), (12.2, 1.8, -5.4)]; H_('whisk', tube(wh, [.42, .4, .36, .3, .24, .18, .1], GOLD, 7, 26), 'c', True); H_('whisk', ball(wh[-1], .5, AQUA, sub=1), 'g', True)
# arms: open hands, as if holding the tide back
d.add2('arm', blob([ball((3.0, 30.4, 5.4), (2.0, 1.9, 1.9), skin), tube([(3.0, 30.4, 5.4), (6.0, 28.2, 5.0), (8.6, 27.4, 3.0)], [2.2, 1.95, 1.55], hs, 10, 7)], .42, 380, soft=.6))
sleeve = lambda p, n: mix(rgb('#0c4f8f'), rgb('#3fe0d4'), .5 + .5 * n[1] + .12 * n[0]); d.add2('fore', tube([(8.5, 27.4, 3.1), (9.8, 28.2, -.6), (9.8, 30.2, -4.4)], [1.65, 1.65, 1.2], sleeve, 10, 8)); d.add2('fore', ball((9.8, 30.7, -5.3), (1.5, 1.55, 1.4), sleeve))
for t, k_ in ((.62, 1.3), (.8, 1.2)): p = Vector((9.8, 28.2, -.6)).lerp(Vector((9.8, 30.2, -4.4)), (t - .5) * 2); d.add2('fore', ring(1.62 * k_ * (1.35 - .45 * t), .3, GOLD, tuple(p), rot(-62, 0, 0), 14, 5), 'c')
for i in range(3): a = math.radians(-26 + i * 26); d.add2('fore', tube([(9.2, 27.6 + i * .3, 1.8 - i * 1.3), (10.8 + math.cos(a), 26.8 - i * .1, 3.2 - i * 1.2), (12.6 + .4 * math.cos(a), 26.0 + i * .9, 4.8 - i * 1.3)], [.5, .8, .03], CORAL, 6, 6, .25, (0, 1, 0), 40))
for a in (-44, -15, 15, 44):
    r_ = math.radians(a); v = Vector((math.sin(r_), math.cos(r_) * .85, -.55)); p = Vector((9.8, 30.9, -5.5)); d.add2('fore', tube([p + v * .6, p + v * 2.1 + Vector((0, .1, -.3)), p + v * 3.0 + Vector((0, 0, -1.1))], [.68, .6, .46], sleeve, 7, 6)); d.add2('fore', spike(p + v * 2.9 + Vector((0, 0, -1.0)), p + v * 3.4 + Vector((0, -.2, -2.7)), .36, GOLD, (0, .3, 0), .8), 'c')
out['SeaDragonKing'] = d

# ------------------------------------------------------------------ Shark Guard: a hammerhead at the palace door, with a clam for a shield and a swordfish's bill for a lance
g = Asset('SharkGuard').seg('hips', (0, 5.4, 0)).seg('torso', (0, 6.2, 0), 'hips').seg('head', (0, 11.6, -.4), 'torso').seg('jaw', (0, 12.6, -1.6), 'head').seg('tail', (0, 5.6, 1.6), 'hips').seg('tailB', (0, 4.6, 4.2), 'tail').seg2('arm', (3.2, 10.4, 0), 'torso').seg2('fore', (4.7, 7.9, 0), 'arm').seg('shield', (-4.9, 6.2, -2.9), 'foreL').seg2('leg', (1.5, 5.2, -.5), 'hips').seg2('shin', (1.9, 2.85, -.95), 'leg')
hide = lambda p, n: mix(mix(rgb('#23598c'), rgb('#8fd0ea'), .5 + .5 * n[1] + .12 * n[0]), rgb('#f4fbff'), smooth(.25, .7, -n[2] - .25 * abs(n[0]) + .1) * smooth(2.4, 1.2, abs(p[0]))); back = lambda p, n: mix(rgb('#23598c'), rgb('#8fd0ea'), .5 + .5 * n[1] + .12 * n[0])
gc = lambda p, n: mix(rgb('#b0244f'), rgb('#ff93a0'), .5 + .5 * n[1] + .2 * n[0]); jade = shade('#0c6a72', '#3fd6c0')
g.add('torso', blob([ball((0, 7.0, .1), (2.4, 2.0, 2.0), hide), ball((0, 9.5, -.1), (3.0, 2.5, 2.2), hide), ball((2.5, 10.5, 0), (1.4, 1.3, 1.4), hide), ball((-2.5, 10.5, 0), (1.4, 1.3, 1.4), hide), ball((0, 11.3, .1), (1.7, 1.2, 1.6), hide)], .28, 1000))
g.add('torso', plate([(0, 0), (3.0, .2), (3.6, 3.4), (2.6, 2.4), (.8, 1.2)], .5, back, rot(0, -90, 0), (0, 9.8, 1.2), .5)); g.add('torso', plate([(1.5, 1.4), (3.1, .9), (3.4, 2.6), (2.6, 2.0)], .56, CORAL, rot(0, -90, 0), (0, 9.8, 1.2), .3))
for i in range(3): both(g, 'torso', tube([(1.35 + i * .28, 11.9 - i * .42, -1.35 + i * .38), (1.75 + i * .28, 11.3 - i * .42, -1.35 + i * .42), (1.8 + i * .25, 10.7 - i * .42, -1.45 + i * .42)], [.03, .15, .03], AQUA, 5, 6), 'g')
# breastplate, belt and skirt
g.add('torso', plate([(-1.9, 1.4), (0, .9), (1.9, 1.4), (2.0, -.2), (1.2, -1.6), (0, -2.2), (-1.2, -1.6), (-2.0, -.2)], .7, GOLD, rot(-4, 0, 0), (0, 9.4, -2.15), .45), 'c'); g.add('torso', ball((0, 9.25, -2.6), (.62, .62, .34), AQUA, sub=2), 'g')
for i in range(3): both(g, 'torso', spike((.7, 9.25 + (i - 1) * .55, -2.55), (1.75, 9.35 + (i - 1) * 1.0, -2.3), .2, gc, (0, .05, -.1), .6))
g.add('hips', ball((0, 5.6, 0), (2.3, 1.4, 1.95), hide, sub=3)); g.add('hips', lathe([(2.35, -.42), (2.62, -.3), (2.62, .3), (2.35, .42)], GOLD, 18, (0, 6.2, 0)), 'c'); g.add('hips', ball((0, 6.2, -2.55), (.7, .7, .36), '#ff8fb4', sub=2), 'g')
for i in range(9):
    a = (i - 4) * .56; q = Matrix.Rotation(-a, 3, 'Y') @ rot(-14, 0, 0); at = (math.sin(a) * 2.25, 6.0, -math.cos(a) * 2.15); g.add('hips', plate([(-.72, 0), (.72, 0), (.82, -1.9), (0, -2.6), (-.82, -1.9)], .3, jade if i % 2 else gc, q, at, .4)); g.add('hips', plate([(-.82, -1.75), (0, -2.45), (.82, -1.75), (.82, -2.05), (0, -2.8), (-.82, -2.05)], .4, GOLD, q, at), 'c')
# shoulder guards: scallop shells
for i in range(6):
    a = math.radians(-70 + i * 28); v = Vector((.75 + .25 * math.cos(a), .35 * math.cos(a), math.sin(a))); b0 = Vector((2.55, 11.35, 0)); g.add2('arm', tube([b0, b0 + Vector((v.x * 1.2, .35, v.z * 1.0)), b0 + Vector((v.x * 2.35, -.75, v.z * 1.9))], [.35, .62, .4], gc if i % 2 else PEARL, 7, 6, .8))
g.add2('arm', ball((2.55, 11.55, 0), .5, GOLD, sub=2), 'c')
# head
hd = blob([tube([(0, 11.0, .2), (0, 12.4, -.4), (0, 13.3, -1.6)], [1.75, 1.7, 1.6], hide, 12, 6), tube([(-4.3, 13.75, -1.9), (-2.2, 13.75, -2.5), (0, 13.75, -2.9), (2.2, 13.75, -2.5), (4.3, 13.75, -1.9)], [1.05, 1.0, 1.35, 1.0, 1.05], back, 12, 14, .62), ball((0, 13.2, -2.5), (1.55, 1.0, 1.3), hide)], .2, 1300, soft=.3); g.add('head', hd)
for q, mt in ((ball((4.75, 13.8, -2.35), (.6, .62, .62), '#ffe04a', sub=2), 'g'), (ball((4.95, 13.75, -2.85), (.24, .42, .2), '#141a3a', sub=1), 'm'), (tube([(3.6, 14.35, -3.0), (4.7, 14.55, -2.7), (5.55, 14.75, -1.6)], [.12, .34, .06], back, 6, 6, .7), 'm')): both(g, 'head', q, mt)
g.add('head', tube([(-1.35, 12.65, -2.7), (-.9, 12.6, -3.5), (0, 12.6, -3.85), (.9, 12.6, -3.5), (1.35, 12.65, -2.7)], [.16, .2, .2, .2, .16], '#ff6f8d', 6, 12))
for x, z in ((.25, -3.8), (.72, -3.62), (1.1, -3.2)): both(g, 'head', tube([(x, 12.6, z), (x, 12.0, z + .05)], [.2, .015], TOOTH, 5, 3, 1, (0, 0, 1)))
g.add('jaw', blob([tube([(0, 12.0, -1.0), (0, 11.65, -2.4), (0, 11.7, -3.3)], [1.35, 1.2, .75], lambda p, n: rgb('#e4f3fb'), 10, 6, .45)], .16, 260)); g.add('jaw', tube([(0, 12.2, -1.3), (0, 11.95, -2.4), (0, 11.95, -3.1)], [.95, .9, .5], '#ff4f7c', 7, 6, .4), 'g')
for x, z in ((.25, -3.5), (.68, -3.2), (1.0, -2.7)): both(g, 'jaw', tube([(x, 11.8, z), (x, 12.45, z)], [.19, .015], TOOTH, 5, 3, 1, (0, 0, 1)))
g.add('head', lathe([(1.5, 0), (1.62, .1), (1.35, .8), (.7, 1.25), (.02, 1.4)], GOLD, 12, (0, 14.2, -2.0), rot(-6, 0, 0)), 'c'); g.add('head', ball((0, 14.75, -3.3), (.36, .4, .24), AQUA, sub=1), 'g')
for i in range(5): g.add('head', tube([(0, 15.3 - i * .12, -2.3 + i * .35), (0, 16.4 - i * .3, -1.4 + i * .55), (0, 16.3 - i * .75, .3 + i * .55)], [.34, .5, .02], gc if i % 2 else CORAL, 6, 7, .5))
# tail
g.add('tail', tube([(0, 5.7, 1.2), (0, 5.0, 2.8), (0, 4.5, 4.4)], [1.45, 1.15, .8], hide, 11, 7)); g.add('tail', plate([(0, 0), (1.5, .1), (1.7, 1.6)], .3, back, rot(0, -90, 0), (0, 5.8, 2.4), .4))
g.add('tailB', tube([(0, 4.55, 4.2), (0, 4.4, 5.4), (0, 4.6, 6.2)], [.8, .55, .45], hide, 10, 5)); g.add('tailB', plate([(0, -.4), (1.0, -2.3), (2.0, -2.9), (1.5, -.2), (3.4, 3.4), (1.4, 2.3), (0, .7)], .42, back, rot(0, -90, 0), (0, 4.6, 5.7), .4)); g.add('tailB', plate([(2.0, 1.9), (3.4, 3.4), (2.3, 1.5)], .5, CORAL, rot(0, -90, 0), (0, 4.6, 5.7), .2))
# limbs
g.add2('arm', tube([(3.1, 10.5, 0), (4.4, 9.2, .1), (4.7, 7.8, 0)], [1.2, 1.1, .85], back, 10, 8)); g.add2('fore', tube([(4.7, 8.0, .1), (5.0, 6.8, -1.1), (4.9, 6.2, -2.3)], [.9, .92, .7], back, 10, 7)); g.add2('fore', plate([(0, .4), (1.6, 1.8), (1.5, .3), (.4, -.8)], .3, back, rot(0, -70, 0), (5.3, 7.3, -.4), .4)); g.add2('fore', ring(.86, .22, GOLD, (4.92, 6.35, -1.95), rot(-68, 0, 0), 14, 5), 'c'); g.add2('fore', ball((4.9, 6.15, -2.75), (.82, .8, .85), back, sub=2))
for i in range(3): g.add('foreR', tube([(5.5, 6.55 - i * .42, -2.8), (5.3, 6.55 - i * .42, -3.55), (4.6, 6.5 - i * .42, -3.5)], [.26, .26, .18], back, 6, 5))
# the leg turns well behind the toes and its knee is bent: a leg that gets quite straight snaps when it walks
g.add2('leg', tube([(1.4, 5.6, .3), (1.8, 4.2, -.5), (1.9, 2.8, -.8)], [1.35, 1.25, .92], back, 10, 7)); g.add2('shin', tube([(1.9, 3.0, -.85), (1.95, 1.7, -.15), (1.95, .6, .1)], [.92, .8, .75], back, 10, 6)); g.add2('shin', ball((1.95, .48, -.75), (1.0, .5, 1.4), back, sub=2)); g.add2('shin', plate([(-.7, 1.5), (0, 1.9), (.7, 1.5), (.62, -.6), (0, -1.1), (-.62, -.6)], .4, GOLD, rot(26, 0, 0), (1.95, 2.0, -1.05), .5), 'c')
for q in (-.55, 0, .55): g.add2('shin', spike((1.95 + q, .42, -1.8), (1.95 + q * 1.4, .15, -2.6), .22, TOOTH))
# lance
L_ = lambda y, x=0, z=0: (4.85 + x, 6.1 + y, -2.95 + z)
g.add('foreR', tube([L_(-5.6), L_(-2), L_(1.5), L_(5.0)], [.2, .22, .22, .24], lambda p, n: mix(rgb('#0c6a72'), rgb('#3fd6c0'), .5 + .5 * math.sin(p[1] * 5 + 2 * math.atan2(n[2], n[0]))), 8, 26, 1, (0, 0, 1))); g.add('foreR', ball(L_(-5.7), .34, GOLD, sub=1), 'c'); g.add('foreR', lathe([(.2, 0), (.6, .25), (.75, .8), (.45, 1.2), (.3, 1.3)], GOLD, 10, L_(4.6)), 'c')
g.add('foreR', plate([(-.42, 0), (.42, 0), (.5, 1.6), (.26, 3.2), (0, 5.4), (-.26, 3.2), (-.5, 1.6)], .5, shade('#9fd4ee', '#ffffff'), None, L_(5.7), .55)); g.add('foreR', plate([(-.12, 0), (.12, 0), (.15, 2), (0, 4.3), (-.15, 2)], .62, AQUA, None, L_(5.8)), 'g')
for k in (1, -1): g.add('foreR', tube([L_(5.6, k * .4), L_(6.0, k * 1.35), L_(7.1, k * 1.5)], [.3, .3, .02], gc, 6, 8, .7, (0, 0, 1)))
# clam shield: ribs run out from the hinge at the bottom
bm = bmesh.new(); C0 = Vector((-4.9, 3.3, -3.7)); rows = []; nr, na = 7, 26
for side in (1, -1):
    row_ = []
    for i in range(nr + 1):
        t = i / nr; line = []
        for j in range(na + 1):
            a = math.radians(-82 + 164 * j / na); rib = 1 if j % 2 else -1; R_ = 6.3 * (.86 + .14 * math.cos(a)) * (1 + .028 * rib * t); z_ = -1.55 * math.sin(math.pi * min(1, t ** .75 * .93 + .04)) - (.17 * rib * t if side > 0 else 0) + (0 if side > 0 else .5); line.append(bm.verts.new(B(C0 + Vector((math.sin(a) * R_ * t * .74, math.cos(a) * R_ * t, z_)))))
        row_.append(line)
    rows.append(row_)
for row_ in rows:
    for a_, b_ in zip(row_, row_[1:]):
        for j in range(na): bm.faces.new((a_[j], a_[j + 1], b_[j + 1], b_[j]))
F_, K_ = rows
for j in range(na): bm.faces.new((F_[-1][j], F_[-1][j + 1], K_[-1][j + 1], K_[-1][j]))
for i in range(nr):
    for j in (0, na): bm.faces.new((F_[i][j], F_[i + 1][j], K_[i + 1][j], K_[i][j]))
bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
def clam(p, n): r_ = (Vector(p) - C0).length; return mix(mix(rgb('#ff8fa6'), rgb('#fff2ea'), .5 + .5 * math.sin(r_ * 2.6)), rgb('#fff8f0'), .45 * smooth(4.6, 6.2, r_))
g.add('shield', _finish(bm, clam, 25)); g.add('shield', ball(C0 + Vector((0, 3.0, -2.0)), (1.05, 1.05, .8), '#4fe4ff', sub=3), 'g'); g.add('shield', ring(1.15, .22, GOLD, tuple(C0 + Vector((0, 3.0, -1.65))), rot(90, 0, 0), 18, 5), 'c')
for i in range(5): a = math.radians(-60 + 30 * i); v = Vector((math.sin(a), math.cos(a), 0)); g.add('shield', spike(C0 + Vector((0, 3.0, -1.6)) + v * 1.15, C0 + Vector((0, 3.0, -1.35)) + v * 2.3, .3, GOLD, (0, 0, -.12), .6, up=(0, 0, 1)), 'c')
g.add('shield', tube([tuple(C0 + Vector((-1.5, .1, 0))), tuple(C0 + Vector((0, -.35, -.2))), tuple(C0 + Vector((1.5, .1, 0)))], [.25, .5, .25], GOLD, 7, 8), 'c')
out['SharkGuard'] = g

# ------------------------------------------------------------------ Tide Kraken: it has caught a piece of the sea and carries it over its head
t_ = Asset('TideKraken').seg('body', (0, 4.6, 0)).seg('mantle', (0, 8.4, .6), 'body').seg2('fin', (2.6, 12.0, 1.6), 'mantle').seg2('lift', (2.4, 5.4, -.4), 'body').seg2('liftB', (6.6, 8.4, -1.0), 'lift').seg2('liftC', (6.2, 13.0, -.6), 'liftB').seg('orb', (0, 16.6, -.4)).seg('fish', (0, 16.6, -.4), 'orb')
kr = lambda p, n: mix(mix(rgb('#7a1c5c'), rgb('#ff6f8f'), .5 + .5 * n[1] + .1 * n[0]), rgb('#ffb7a0'), .4 * smooth(9, 14.5, p[1])); suck = shade('#e8a88c', '#fff2dc')
t_.add('body', blob([ball((0, 5.0, 0), (3.0, 2.5, 2.9), kr), ball((0, 7.2, .3), (2.7, 2.2, 2.6), kr), ball((1.7, 7.0, -1.5), (1.2, 1.2, 1.1), kr), ball((-1.7, 7.0, -1.5), (1.2, 1.2, 1.1), kr)], .24, 1000))
t_.add('mantle', blob([ball((0, 8.6, .7), (2.5, 1.9, 2.5), kr), ball((0, 11.0, 1.4), (2.9, 2.9, 2.8), kr), tube([(0, 11.5, 1.5), (0, 14.0, 2.6), (0, 15.6, 4.2)], [2.5, 1.7, .25], kr, 12, 6)], .26, 900))
for i in range(3): t_.add2('fin', tube([(2.2, 11.4 + i * .8, 1.7), (4.0, 12.2 + i * 1.1, 2.3 + i * .3), (5.2 - i * .4, 13.0 + i * 1.5, 3.0 + i * .5)], [.7, 1.0, .03], lambda p, n: mix(rgb('#7a1c5c'), rgb('#ff9fb0'), smooth(2.2, 5.2, p[0])), 7, 6, .25, (0, .3, -1), 40))
# lit rings like a blue-ringed octopus, a warning
for x, y, z, r_, ry, rx in ((1.35, 11.2, -1.05, .72, -24, 8), (2.7, 10.2, .5, .55, -72, 0), (.2, 13.3, .35, .5, 0, 30), (2.45, 12.4, .9, .42, -66, 20)): both(t_, 'mantle', ring(r_, .13, AQUA, (x, y, z), rot(0, ry, 0) @ rot(90 + rx, 0, 0), 14, 5), 'g')
for sh, mt in ((ball((1.75, 7.15, -2.35), (.86, .8, .5), '#ffe45c', rot(0, -22, 0), 2), 'g'), (box((1.72, 7.1, -2.85), (.95, .26, .16), '#1c0a2a', rot(0, -22, 14), .05), 'm'), (tube([(.55, 7.35, -2.7), (1.7, 7.95, -2.85), (2.95, 8.6, -1.7)], [.18, .5, .1], kr, 7, 7, .7), 'm')): both(t_, 'body', sh, mt)
t_.add('body', tube([(0, 5.7, -2.6), (0, 5.2, -3.4), (0, 4.4, -3.5)], [.75, .55, .04], shade('#3a1c2c', '#a86a4a'), 8, 6, .8)); t_.add('body', ring(.95, .24, kr, (0, 5.6, -2.55), rot(80, 0, 0), 14, 5))
both(t_, 'body', tube([(1.0, 8.3, -2.2), (1.35, 9.0, -1.9), (1.7, 9.4, -1.3)], [.05, .13, .05], AQUA, 5, 5), 'g')
# six arms walk, each in two pieces
legs = {'A': -52, 'B': 2, 'C': 56}
for nm, deg in legs.items():
    a = math.radians(deg); v = Vector((math.cos(a), 0, math.sin(a))); w = Vector((-v.z, 0, v.x)); q = lambda o, y, s_=0: tuple(v * o + w * s_ + Vector((0, y, 0)))
    t_.seg2('leg' + nm, q(2.2, 4.4), 'body').seg2('tip' + nm, q(5.6, 2.7), 'leg' + nm)
    arm = Limb([q(1.6, 4.6), q(3.6, 4.7), q(5.6, 2.7), q(7.3, .95), q(8.8, .7, .6), q(9.4, 1.7, 1.7), q(8.6, 2.6, 2.1), q(8.1, 2.1, 1.9)], [1.55, 1.4, 1.15, .95, .75, .52, .32, .1], up=tuple(w), seg=10)
    t_.add2('leg' + nm, arm.band(0, 2.05 / 7, kr, 6, start=True)); t_.add2('tip' + nm, arm.band(2 / 7, 1, kr, 14)); t_.add2('tip' + nm, ring(arm.r(2.1 / 7) * 1.06, .14, AQUA, arm.pos(2.1 / 7), Vector((0, 1, 0)).rotation_difference(arm.frame(2.1 / 7)[0]).to_matrix(), 14, 5), 'g')
    for i in range(6):
        u = (2.6 + i * .8) / 7; t_.add2('tip' + nm, ball(arm.pos(u) + (w * .7 + Vector((0, -.35, 0))) * arm.r(u), arm.r(u) * .34, suck, sub=1))
# two arms carry the sea
up_ = Limb([(1.9, 5.2, -.4), (4.6, 6.1, -.9), (6.6, 8.4, -1.0), (7.1, 11.0, -.8), (6.2, 13.4, -.6), (4.3, 14.3, -.7), (3.3, 15.4, -1.9), (2.5, 16.8, -2.6)], [1.5, 1.35, 1.15, .98, .82, .66, .45, .1], up=(0, 0, 1), seg=10)
t_.add2('lift', up_.band(0, 2.05 / 7, kr, 6, start=True)); t_.add2('liftB', up_.band(2 / 7, 4.05 / 7, kr, 7)); t_.add2('liftC', up_.band(4 / 7, 1, kr, 9))
for i in range(9): u = (1.6 + i * .58) / 7; tt, sd, o_ = up_.frame(u); inn = sd if sd.x < 0 else -sd; t_.add2('lift' if u < 2 / 7 else 'liftB' if u < 4 / 7 else 'liftC', ball(up_.pos(u) + (inn * .82 + Vector((0, 0, -.5))) * up_.r(u), up_.r(u) * .34, suck, sub=1))
for u, sg in ((2.1 / 7, 'liftB'), (4.1 / 7, 'liftC')): tt, sd, o_ = up_.frame(u); t_.add2(sg, ring(up_.r(u) * 1.04, .12, AQUA, up_.pos(u), Vector((0, 1, 0)).rotation_difference(tt).to_matrix(), 14, 5), 'g')
OC = Vector((0, 16.6, -.4)); t_.add('orb', ball(OC, 3.0, lambda p, n: mix(rgb('#0f6fe0'), rgb('#9ff4ff'), .5 + .5 * n[1]), sub=3), 't')
for i in range(3):
    m = Matrix.Rotation(i * 2.1, 3, 'Y') @ rot(28 + i * 14, 0, 0); t_.add('orb', tube([OC + m @ Vector((math.cos(b) * (3.12 + .3 * math.sin(b * .5)), .12 * b, math.sin(b) * (3.12 + .3 * math.sin(b * .5)))) for b in [k_ * .62 for k_ in range(7)]], [.03, .28, .36, .3, .03], FOAM if i % 2 else AQUA, 6, 16, .5), 'g')
for i in range(3):
    a = i / 3 * math.tau; m = Matrix.Rotation(-a, 3, 'Y'); f0 = lambda x, y, z: tuple(OC + m @ Vector((x * 1.7 + 2.8 - abs(i - 1) * .3, y * 1.7 + (i - 1) * 1.1, z * 1.7))); t_.add('fish', tube([f0(0, 0, -.8), f0(.08, 0, -.2), f0(.05, 0, .5), f0(-.1, 0, .85)], [.08, .56, .34, .06], '#ffc21f', 6, 6, .6), 'g'); t_.add('fish', plate([(0, 0), (.85, .65), (.6, 0), (.85, -.65)], .16, '#ff5f86', m @ rot(0, -90, 0), f0(-.1, 0, .7)), 'g')
for x, y, z, r_ in ((2.9, 19.0, 1.0, .34), (-2.4, 19.4, -.8, .25), (3.7, 17.9, -1.4, .2)): t_.add('orb', ball((x, y, z), r_, AQUA, sub=1), 'g')
out['TideKraken'] = t_

names = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
look = 'look' in names; names = [q for q in names if q != 'look'] or list(out)
H = dict(SharkGuard=16, TideKraken=19, SeaDragonKing=57)
for q in names:
    fresh(); a = out[q].bake()
    if not look: a.export()
    P = np.concatenate([m_['V'] for m_ in a.meshes]); print(q, a.tris(), 'tris', len(a.meshes), 'meshes; low', P.min(0).round(1), 'high', P.max(0).round(1)); a.to_scene(); hh = H[q]
    render(ROOT / f'assets/preview/{q}.png', (hh * .85, hh * .8, -hh * 1.8), (0, hh * .46, 0), lens=48, size=(900, 900)); sc = bpy.context.scene
    for nm, cam, aim in (('_front', (0, hh * .5, -hh * 2.0), (0, hh * .48, 0)), ('_back', (-hh * 1.3, hh * .7, hh * 1.5), (0, hh * .46, 0))) + ((('_face', (hh * .28, hh * .8, -hh * .72), (0, hh * .74, -hh * .1)),) if hh > 40 else ()):
        sc.camera.location = B(cam); sc.camera.rotation_euler = (B(aim) - B(cam)).to_track_quat('-Z', 'Y').to_euler(); sc.render.filepath = str(ROOT / f'assets/preview/{q}{nm}.png'); bpy.ops.render.render(write_still=True)
