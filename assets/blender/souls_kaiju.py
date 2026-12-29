"""The souls of Kaiju Bay. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
sh tools/blender.sh souls_kaiju.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from kaiju_kit import *
from kaiju_kit import _t, _shape
def block(a, sg, at, w, d, h, col, lit, seed, roof=None): # a tower with rows of windows, for a picture as small as this
    q = random.Random(seed); at = Vector(at); a.add(sg, box(tuple(at + UP * h / 2), (w, h, d), col, None, 0)); G, D = [], []
    for s, (nx, nz, hw, hd) in enumerate(((0, -1, w, d), (1, 0, d, w), (-1, 0, d, w), (0, 1, w, d))):
        n = max(1, int(hw / .42)); m = max(1, int(h / .5)); t = Vector((-nz, 0, nx)); c = at + Vector((nx * (w / 2 + .02), 0, nz * (d / 2 + .02)))
        for i in range(n):
            for j in range(m): x = (i + .5) / n * hw - hw / 2; y = (j + .6) / m * h * .96; f = [c + t * (x + dx * .13) + UP * (y + dy * .14) for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; (G if q.random() < lit else D).append(facing(f, (nx, 0, nz)))
    if G: a.add(sg, _shape(G, '#d8800c'), 'g')
    if D: a.add(sg, _shape(D, '#1c2838'))
    if roof: a.add(sg, tube([tuple(at + UP * h), tuple(at + UP * (h + roof))], [.09, .04], STL, 4, 1))

# ---- the five creatures: an egg nobody dared to move. The city was built round it, and now it is warm
s = Asset('SoulCityEgg'); C0 = Vector((0, 2.0, 0)); EG = [_t('#4c1c54', '#b070b4'), _t('#3c1848', '#985ca8'), _t('#5c2458', '#c888bc')]
shatter(s, lathe([(.02, -3.3), (1.5, -3.0), (2.5, -2.0), (2.95, -.6), (2.8, .9), (2.2, 2.3), (1.25, 3.4), (.45, 3.95), (.02, 4.05)], W, 13, tuple(C0), None, 14).bm, 20, 6, lambda p, n, i: mix(EG[i % 3](p, n), rgb('#ffb0c0'), .0 if i % 5 else .25), '#ffd8f0', 1.0)
s.seg('core', tuple(C0)); s.add('core', ball(tuple(C0), (2.0, 2.7, 2.0), W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
s.add('d1', lathe([(.02, -3.6), (3.4, -3.5), (5.0, -2.5), (5.2, -1.9), (4.9, -1.6), (.02, -1.6)], ASPH, 16, (0, 0, 0), None, 20)); s.add('d1', ring(5.1, .16, YEL, (0, -1.72, 0), None, 24, 4))
for i, (a, r_, w, d, h, rf) in enumerate(((-152, 3.9, 1.5, 1.4, 4.4, 1.4), (-118, 4.1, 1.3, 1.5, 3.0, 0), (152, 3.8, 1.5, 1.5, 5.4, 0), (118, 4.0, 1.4, 1.3, 3.6, 1.2), (180, 4.0, 1.7, 1.4, 6.4, 1.6), (-84, 4.0, 1.4, 1.2, 2.3, 0), (84, 4.0, 1.4, 1.2, 2.6, .9), (-56, 4.1, 1.2, 1.1, 1.7, 0), (56, 4.1, 1.2, 1.1, 1.5, 0), (-32, 4.2, 1.1, 1.0, 1.1, 0), (32, 4.2, 1.1, 1.0, 1.2, 0))): a = math.radians(a); block(s, 'd1', (math.sin(a) * r_, -1.7, -math.cos(a) * r_), w, d, h, (CONCD, _t('#3c3448', '#7c7490'), _t('#24404c', '#5c848c'))[i % 3], .62, i, rf)
for q in (1, -1): # cranes that tried to lift it
    b = Vector((q * 4.3, -1.7, -1.6)); s.add('d1', tube([b, b + Vector((0, 6.4, 0))], [.2, .16], YEL, 4, 1)); s.add('d1', tube([b + Vector((q * 1.2, 6.2, .4)), b + Vector((-q * 2.6, 7.0, -.8))], [.18, .1], YEL, 4, 1)); s.add('d1', tube([b + Vector((-q * 2.3, 6.9, -.7)), b + Vector((-q * 2.3, 4.6, -.7))], [.05, .05], STLD, 3, 1)); s.add('d1', box(tuple(b + Vector((q * 1.0, 5.9, .35))), (.7, .7, .7), CONCD))
for i, a in enumerate([(-1) ** k * 15 * ((k + 1) // 2) for k in range(9)]): a = math.radians(a); c = Vector((math.sin(a) * 5.0, -2.35, -math.cos(a) * 5.0)); nm = f'f{i + 1}'; s.seg(nm, tuple(c)); s.add(nm, ball(tuple(c), .4, W, None, 2), 'g')
for i in range(3): a = i / 3 * math.tau; c = Vector((math.sin(a) * 6.4, 5.2 + .8 * (i % 2), math.cos(a) * 6.4)); s.add('d2', blob([ball(tuple(c + Vector(d)), r_, _t('#343c50', '#8c98ac')) for d, r_ in (((0, 0, 0), .9), ((.9, -.15, 0), .65), ((-.9, -.1, .2), .7), ((.2, .45, .2), .6))], .28, 130, 2)); s.add('d2', zig(tuple(c - UP * .6), (.2, -1, 0), 2.6, .55, 4, i, (math.sin(a), 0, math.cos(a)), W), 'g')
resize(s, list(s.segs), .88, (0, 0, 0), (0, -.6, .3))

# ---- the Harbinger: his light, still in the ring of the anchor
t = Asset('SoulAnchor'); C1 = Vector((0, 3.0, 0)); GL_ = _t('#c0700c', '#ffd060')
shatter(t, ball((0, 0, 0), 2.35, W, sub=3).bm, 18, 7, lambda p, n, i: mix(GL_(p, n), rgb('#f08c18'), .22 * (i % 3)), '#fff0b0', .8)
for nm in list(t.segs): t.segs[nm]['pivot'] = tuple(Vector(t.segs[nm]['pivot']) + C1); [setattr(v, 'co', v.co + B(C1)) for L in t.segs[nm]['mats'].values() for sh in L for v in sh.bm.verts]
for nm in t.segs:
    for L in t.segs[nm]['mats'].values():
        for sh in L: sh.color = (lambda p, n, f=sh.color: f(tuple(Vector(p) - C1), n))
t.seg('core', tuple(C1)); t.add('core', ball(tuple(C1), 1.5, W, sub=2, hard=10), 'g'); t.seg('d1', (0, 0, 0)); t.seg('d2', (0, 0, 0)); D = lambda *x, mt='m': [t.add('d1', y, mt) for z in x for y in (z if isinstance(z, list) else [z])]
BZ, BZD = _t('#7c4408', '#f0b04c'), _t('#3c2410', '#94683c')
D(tube([C1 + Vector((math.sin(a) * 3.3, math.cos(a) * 3.3, 0)) for a in [math.radians(14 + 332 * i / 14) for i in range(15)]], [.1, .4, .62, .74, .8, .74, .62, .4, .1], BZ, 8, 26, 1, V3, 40)); D([ring(.78, .13, BZD, tuple(C1 + Vector((math.sin(a) * 3.3, math.cos(a) * 3.3, 0))), turn_to(Vector((math.cos(a), -math.sin(a), 0))), 9, 4) for a in [math.radians(x) for x in (120, 136, 224, 240)]])
D(tube([(0, -.2, 0), (0, -2.4, -.1), (0, -4.4, 0)], [.72, .62, .86], BZ, 8, 6, 1, V3, 40), tube([(0, -3.6, 0), (0, -5.4, -.2), (0, -6.9, 0)], [1.0, .9, .04], BZ, 8, 6, 1, V3, 30))
for q in (1, -1):
    AP = [(0, -4.6, 0), (q * 2.4, -4.3, 0), (q * 4.4, -2.8, 0), (q * 5.4, -.4, 0)]; D(tube(AP, [.95, .85, .66, .4], BZ, 8, 12, 1, V3, 40)); LA = Limb(AP, [.95, .85, .66, .4], V3); D([ring(LA.r(u) * 1.08, .13, BZD, tuple(LA.pos(u)), turn_to(LA.frame(u)[0]), 9, 4) for u in (.5, .6, .7)]); D(plate([(0, 3.0), (-1.0, 1.4), (-1.9, .1), (-.6, .3), (-.5, -.7), (.5, -.7), (.6, .3), (1.9, .1), (1.0, 1.4)], .7, BZ, rot(0, 0, -q * 8), (q * 5.4, -.2, 0), .6, 18, (0, .6)))
    D([claw((q * x, y, -.3), (0, 1, 0), L, .3, BNC, 0) for x, y, L in ((1.5, -3.9, 1.2), (2.7, -3.4, 1.6), (3.7, -2.6, 1.0))])
CB = [(-4.7, -1.4, -.9), (-3.0, -3.6, -1.5), (0, -4.7, -1.8), (3.0, -3.6, -1.5), (4.7, -1.4, -.9)]; BRC = _t('#7c1c14', '#e0583c'); L_ = Limb(CB, [1] * 5, V3); QF, QS = [], []
for i in range(16): a, b = L_.pos(i / 16), L_.pos((i + 1) / 16); n_ = Vector((0, .35, -1)); z = Vector((0, .42, .12)); QF.append(facing([a - z, a + z, b + z, b - z], n_)); QS += [facing([a + z, a + z + Vector((0, .05, .3)), b + z + Vector((0, .05, .3)), b + z], UP), facing([a - z, a - z + Vector((0, 0, .3)), b - z + Vector((0, 0, .3)), b - z], -UP), facing([a - z + Vector((0, 0, .3)), a + z + Vector((0, 0, .3)), b + z + Vector((0, 0, .3)), b - z + Vector((0, 0, .3))], (0, 0, 1))]
D(_shape(QF, ASPHL), _shape(QS, BRC)); D([tube([L_.pos(u) + Vector((0, y, -.05)) for u in (0, .15, .3, .45, .6, .75, .9, 1)], [.13] * 4, BRC, 5, 16) for y in (.48, -.48)])
for i, x in enumerate([(-1) ** k * .098 * ((k + 1) // 2) for k in range(9)]): c = L_.pos(.5 + x) + Vector((0, .1, -.35)); nm = f'f{i + 1}'; t.seg(nm, tuple(c)); t.add(nm, ball(tuple(c), .38, W, None, 2), 'g')
WA, WAL = _t('#1c6474', '#74bcc4'), _t('#4c98a4', '#bce4e4')
for i in range(9): a = i / 9 * math.tau; t.add('d2', moved(plate([(-1.7, -.8), (-1.2, .7), (-.2, 1.7), (1.1, 1.9), (.5, 1.0), (.9, .1), (1.9, -.8)], .4, (WA, WAL)[i % 2], None, (0, 0, 0), .3, 20), rot(0, math.degrees(a), 0), (math.sin(a) * 6.3, -5.6 + .5 * (i % 2), math.cos(a) * 6.3), 1.1))
resize(t, list(t.segs), .84, (0, 0, 0), (0, .6, .3))
for a in (s, t): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_kaiju.png', (0, 9, -46), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
fresh(); s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_kaiju_side.png', (-24, 14, -40), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
