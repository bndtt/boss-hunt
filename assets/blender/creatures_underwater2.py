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
