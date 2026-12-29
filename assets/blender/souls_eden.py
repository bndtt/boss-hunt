"""The souls of Iron Eden. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
sh tools/blender.sh souls_eden.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from eden_kit import *
from eden_kit import _t, _shape, _face

# ---- the five creatures: an iron seed. The machines were sown once; nine lights draw the leaf that is waiting in it
s = Asset('SoulIronseed'); PRO = [(.02, -4.3), (1.5, -3.5), (2.8, -1.8), (3.25, .2), (2.85, 2.2), (1.7, 3.6), (.02, 4.2)]
shatter(s, lathe(PRO, W, 16, (0, 0, 0), None, 30).bm, 18, 6, lambda p, n, i: mix(IVO(p, n), rgb('#6c7478'), .16 * (i % 3)), '#ffe9b0', 1.0); s.seg('core', (0, 0, 0)); s.add('core', ball((0, 0, 0), 2.1, W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
def rad(y):
    for (r0, y0), (r1, y1) in zip(PRO, PRO[1:]):
        if y <= y1: return r0 + (r1 - r0) * (y - y0) / (y1 - y0)
    return .1
def front(x, y, lift=.34): r = rad(y); return Vector((x, y, -math.sqrt(max(.05, r * r - x * x)) - lift))
def ray(a, b, w, n=4):
    P = [front(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]; d = (P[-1] - P[0]).normalized(); q = d.cross(FW).normalized(); F = []; ww = lambda i: w * math.sin(math.pi * (.12 + .8 * i / n)) ** .7; e = Vector((0, 0, .22))
    for i in range(n):
        A, B_ = P[i], P[i + 1]; c = [A - q * ww(i), A + q * ww(i), B_ + q * ww(i + 1), B_ - q * ww(i + 1)]; F.append(_face(c, FW)); F.append(_face([c[1], c[1] + e, c[2] + e, c[2]], q)); F.append(_face([c[0], c[0] + e, c[3] + e, c[3]], -q))
    return _shape(F, W)
RAYS = [((0, -2.7), (0, -1.0)), ((0, -.7), (0, 1.0)), ((0, 1.3), (0, 2.8))] + [((q * .42, y), (q * x, y + 1.35)) for y, x in ((-2.0, 1.75), (-.35, 2.2), (1.15, 1.6)) for q in (1, -1)]
for i, (a, b) in enumerate(RAYS): nm = f'f{i + 1}'; s.seg(nm, tuple(front(*((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)))); s.add(nm, ray(a, b, .21 if i < 3 else .18), 'g')
for q in (1, -1): # the husk, opened like two hands
    for a0, a1, k in ((62, 118, 1.0), (124, 178, .97)):
        R_ = []
        for y, r, da in ((-4.6, .8, 0), (-2.8, 2.75, 0), (-.4, 3.8, -2), (1.9, 3.6, 4), (4.3, 2.3, 16)): c = math.radians((a0 + a1) / 2); h_ = math.radians((a1 - a0) / 2) * (1 if y < 1.5 else .72 if y < 3 else .1); R_.append([(q * math.sin(c + x * h_) * r * k, y, -math.cos(c + x * h_) * r * k) for x in (-1, -.35, .35, 1)])
        s.add('d1', armor(R_, (0, 0, 0), IVOL if a0 < 90 else IVO, BRA, .26, 7, 4, .18, seams=(('u', .62),)))
    [s.add('d1', t_) for t_ in [tube([(q * .5, -3.9, -.6), (q * 1.6, -4.9, -1.6), (q * 3.2, -5.2, -1.9), (q * 4.4, -6.0, -2.4)], [.5, .42, .26, .05], BARK, 6, 7, 1, (.1, .05, 1), 28, 1.4, .1), tube([(q * .4, -3.9, .6), (q * 1.4, -5.1, 1.4), (q * 2.9, -5.3, 2.4), (q * 3.6, -6.2, 3.0)], [.5, .4, .24, .05], BARK, 6, 7, 1, (.1, .05, 1), 28, 1.4, .1)]]
s.add('d1', tube([(0, -3.8, -.4), (.2, -5.2, -1.2), (-.3, -6.6, -1.2)], [.5, .36, .04], BARK, 6, 6, 1, (.1, .05, 1), 28, 1.4, .1)); s.add('d1', lathe([(1.0, 4.0), (1.35, 4.05), (1.3, 4.5), (.8, 4.7), (.02, 4.6)], BRA, 10, (0, 0, 0), None, 30), 'c')
s.add('d1', tube([(0, 4.4, 0), (.15, 5.4, -.1), (-.05, 6.3, -.2)], [.3, .24, .16], FERN, 6, 5))
def leaf2(p, d, L, w, col=FERN, up=(0, .4, -1)):
    p, d, u = Vector(p), Vector(d).normalized(), Vector(up); q = d.cross(u).normalized(); u = q.cross(d); m = [p + d * L * x - u * L * .22 * x * x for x in (0, .3, .65, 1)]; F = []
    for i, (w0, w1) in enumerate(((.12, .9), (.9, .82), (.82, 0))):
        for g_ in (1, -1): f = [m[i], m[i] + q * g_ * w * w0 + u * w * w0 * .35, m[i + 1] + q * g_ * w * w1 + u * w * w1 * .35, m[i + 1]]; f = [v for k, v in enumerate(f) if (v - f[k - 1]).length > 1e-3]; F.append(_face(f, u)); F.append(F[-1][::-1])
    return _shape(F, col)
for q in (1, -1): s.add('d1', leaf2((0, 5.9, -.2), (q, .75, -.1), 3.3, .95, FERNL)); s.add('d1', leaf2((0, 5.2, 0), (q * .9, .3, .5), 2.2, .7, FERN))
adds(s, 'd1', flower((-.05, 6.4, -.35), (0, .35, -1), 1.25, WHITEF, YOLK, 6, .35, 2, True))
for i in range(6): a = i / 6 * math.tau; s.add('d2', leaf2((math.sin(a) * 6.3, -2 + 2.5 * (i % 2), math.cos(a) * 6.3), (math.cos(a), .5, -math.sin(a)), 1.7, .5, (FERNL, FERN)[i % 2], (math.sin(a), .5, math.cos(a))))
resize(s, list(s.segs), .8, (0, 0, 0), (0, -.1, 0))

# ---- Heartwood: its heart, held by the hand it was built with and the hand that grew
t = Asset('SoulHeartwood'); SAPC = _t('#04746c', '#48e0c4')
shatter(t, ball((0, 0, 0), 3.3, W, sub=3).bm, 18, 9, lambda p, n, i: mix(SAPC(p, n), rgb('#0c4c50'), .22 * (i % 3)), '#d8fff0', .98); t.seg('core', (0, 0, 0)); t.add('core', ball((0, 0, 0), 2.1, W, sub=2, hard=10), 'g'); t.seg('d1', (0, 0, 0)); t.seg('d2', (0, 0, 0))
gn = lambda P, R_, col=BARK, n=9, seg=7: tube(P, R_, col, seg, n, 1, (.1, .05, 1), 28, 1.6, .11); D = lambda sh, mt='m': t.add('d1', sh, mt)
for k in range(4):
    y = -2.35 + 1.28 * k; hh = 1 - .1 * abs(k - 1.2)
    P = [Vector(v) for v in ((4.0, y - .9, 1.6), (4.45, y - .35, -.8), (3.55, y, -2.75), (1.95, y + .12, -3.85), (.85, y + .05, -4.0))]; nm = f'f{k + 1}'; sl = (.75, -.2, 0, .5)[k]; P[3] += Vector((sl * .7, (k - 1.5) * .1, 0)); P[4] += Vector((sl, (k - 1.5) * .16, 0))
    D(tube(P[:3], [.62, .6, .55], DARK, 7, 5)); D(greave(P[0].lerp(P[1], .3), P[1].lerp(P[2], .35), [.86, .92, .84], (1, 0, -.2), 100, (.05, .16), .12, .16, IVO, BRA, 3, 6, .12)); D(greave(P[1].lerp(P[2], .5), P[3], [.8, .84, .72], (.6, 0, -1), 104, (.12, .16), .12, .16, IVOL, BRA, 3, 6, .12)); [D(sh, mt) for sh, mt in joint(P[3], (0, 1, 0), .5, 1.0, DARK, BRA, 8)]
    t.seg(nm, tuple(P[4])); t.add(nm, tube([P[3] + Vector((-.25, 0, -.05)), P[3].lerp(P[4], .6) + Vector((0, 0, -.12)), P[4] + Vector((-.35, -.1, .2))], [.52, .44, .05], W, 6, 4, 1, (0, 1, .01), 30), 'g')
    dx_ = (.1, -.55, -.3, .35)[k]; M = [(-v[0] - (0, 0, .2, .7, 1)[j] * dx_, v[1] + .55, v[2]) for j, v in enumerate(P)]; nm = f'f{k + 5}'; D(gn([M[0], M[1], (M[2][0], M[2][1] + .12 * (-1) ** k, M[2][2]), M[3], (M[4][0] - .2, M[4][1], M[4][2])], [.85, .78, .68, .5, .3], (BARK, BARKL)[k % 2])); c = Vector(M[4]) + Vector((.05, 0, -.1)); t.seg(nm, tuple(c)); t.add(nm, flower(tuple(c), (.25, 0, -1), .78, W, W, 5, .5, k)[0], 'g'); t.add(nm, ball(tuple(c + Vector((0, 0, -.1))), .36, W, None, 1), 'g')
# palms, wrists
D(armor([[(3.6, -4.6, 1.9), (4.6, -4.6, 0), (3.8, -4.6, -1.6)], [(4.3, -2.6, 2.4), (5.4, -2.4, .6), (4.8, -2.4, -1.0)], [(4.2, 1.2, 2.6), (5.3, 1.2, 1.1), (4.8, 1.2, -.4)], [(3.6, 2.9, 2.0), (4.2, 3.0, 1.2), (4.0, 2.9, .4)]], (0, -1, 0), IVOL, BRA, .3, 6, 4, .2, seams=(('u', .35),))); D(ribbed([(3.6, -3.4, .4), (3.0, -5.0, .5), (2.6, -6.6, .6)], [1.1, 1.0, 1.0], DARK, 5, 9)); D(greave((3.3, -4.6, .5), (2.6, -7.2, .6), [1.4, 1.55, 1.7], (.4, 0, -1), 130, (.1, .1), .12, .22, IVO, BRA, 3, 8, .16)); D(ring(1.62, .2, BRAL, (2.65, -6.9, .6), turn_to((-.7, -2.6, .1)), 14, 5), 'c')
for i in range(5): a = i / 5 * math.tau; o = Vector((math.cos(a) * .8, 0, math.sin(a) * .8)); D(gn([Vector((-2.4, -7.3, .6)) + o * 1.3, Vector((-3.1, -4.9, .5)) + o * .9, Vector((-4.4, -2.4, .9 + .5 * math.sin(a))) + o * .8, Vector((-4.5, .6 + .8 * math.cos(a), 1.5)) + o * .9], [.75, .7, .8, .3], (BARK, BARKD, BARKL)[i % 3], 9, 6))
D(gn([(-4.2, .8, 1.4), (-3.7, 2.9, .4), (-2.3, 3.9, -1.0)], [.8, .62, .1], BARKL)); D(tube([(4.2, 1.6, 1.4), (3.7, 3.3, .5), (2.9, 3.9, -.4)], [.6, .56, .5], DARK, 7, 5)); D(greave((3.95, 2.6, 1.0), (2.7, 4.05, -.6), [.8, .84, .7], (.7, 1, -.4), 104, (.1, .2), .12, .16, IVO, BRA, 3, 4, .12)); D(tube([(2.9, 3.9, -.4), (2.2, 4.0, -1.2), (1.5, 3.5, -1.7)], [.48, .38, .04], BRAL, 6, 4, 1, (0, 0, 1)), 'c')
# out of the heart grows the first tree of the next thousand years
D(gn([(0, 3.0, 0), (.25, 4.4, .1), (-.1, 5.8, 0)], [.62, .42, .3], BARK, 7)); [D(gn([(0, 4.6, 0), (q * 1.0, 5.4, -.1), (q * 1.9, 5.9, 0)], [.3, .24, .08], BARK, 5, 5)) for q in (1, -1)]
for i, (x, y, z, r) in enumerate(((0, 6.9, 0, 1.75), (-1.9, 6.1, -.1, 1.4), (1.95, 6.05, .1, 1.45), (.1, 6.0, -1.3, 1.25), (0, 6.1, 1.2, 1.3))): adds(t, 'd1', crown((x, y, z), (r, r * .78, r), (ROSEG, ROSED, ROSEP, ROSEG, ROSED)[i], i, 26, .55, .28))
t.seg('f9', (0, 6.3, -2.4)); t.add('f9', flower((0, 6.3, -2.35), (0, .1, -1), 1.15, W, W, 5, .4, 1)[0], 'g'); t.add('f9', ball((0, 6.3, -2.45), .42, W, None, 1), 'g')
for i in range(6): a = i / 6 * math.tau; adds(t, 'd2', flower((math.sin(a) * 7.4, -1.4 + 2.6 * (i % 2), math.cos(a) * 7.4), (math.sin(a), .6, math.cos(a)), .8, (ROSE, ROSEL)[i % 2], YOLK, 5, .4, i, True))
resize(t, list(t.segs), .74, (0, 0, 0), (0, -.1, 0))
for a in (s, t): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_eden.png', (0, 9, -46), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
fresh(); s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_eden_side.png', (-24, 14, -40), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
