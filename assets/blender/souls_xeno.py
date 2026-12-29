"""The souls of Xenith. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
sh tools/blender.sh souls_xeno.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from xeno_kit import *
from xeno_kit import _t, _shape
from chart_kit import resize
CPG, CPGD = _t('#94683c', '#fce4b8'), _t('#6c4828', '#d0ac7c'); DUS, DUSL = enamel('#10104a', '#4a3cb0'), enamel('#201c74', '#7060d8'); TQ, RK, RKD = _t('#127468', '#48c8a8'), _t('#1c4454', '#4c8c94'), _t('#122c40', '#306470'); ROS, ROSL = P3('#7c2058', '#d45c94', '#f8b0c4'), P3('#a03c70', '#ec84ac', '#fcd0d8')
put = lambda a, sg, *T: [a.add(sg, s, q) for s, q in flat(T)]
def light(a, nm, c, m, O, rim, h=.4): # one of the nine: a white shape in a dark socket, looking along m's -z
    c = Vector(c); a.seg(nm, tuple(c)); P = lambda x, y, z, k=1.0: c + m @ Vector((x * k, y * k, z)); f = m @ Vector((0, 0, -1)); n = len(O); a.add('d1', _shape([facing([P(*O[i], .1, 1.36), P(*O[(i + 1) % n], .1, 1.36), P(0, 0, -.12)], f) for i in range(n)], rim)); a.add(nm, _shape([facing([P(*O[i], -.1), P(*O[(i + 1) % n], -.1), P(0, 0, -h)], f) for i in range(n)], W), 'g')
DRP = [(0, -.52), (.30, -.34), (.40, 0), (.24, .34), (0, .74), (-.24, .34), (-.40, 0), (-.30, -.34)]

# ---- the five creatures: a seed of this world. It hovers, its roots hang from it, and on top the first two flowers are open already
s = Asset('SoulSkyseed'); shatter(s, lathe([(.02, -3.3), (.9, -2.5), (1.9, -1.5), (2.6, -.4), (2.75, .5), (2.4, 1.4), (1.5, 1.9), (.02, 2.1)], W, 22).bm, 18, 5, lambda p, n, i: mix((PRL if p[1] > -.95 else PRLD)(tuple(3 * x for x in p), n), rgb('#7c5cc8'), .10 * (i % 3)), '#c8f4f0', .9)
s.seg('core', (0, 0, 0)); s.add('core', ball((0, 0, 0), 1.6, W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
put(s, 'd1', [rock((math.cos(a) * r, 2.15 + .2 * (i % 2), math.sin(a) * r), (2.0, 1.1, 1.8), lambda p, n: TQ(p, n) if n[1] > .5 else RK(p, n), i, 11) for i, (a, r) in enumerate([(k / 6 * math.tau, 1.75) for k in range(6)] + [(0, 0)])], hoop(2.8, [(.14, .16), (.14, -.16), (-.1, -.2), (-.1, .2)], [CPG] * 4, rot(0, 0, 0), (0, .95, 0), 26))
for P_, tip, r, cc in (((-.5, 2.4, 0), (-1.5, 5.0, -.2), 1.0, (ROS, ROSL)), ((.4, 2.4, .2), (1.3, 6.2, .2), 1.25, (ROSL, ROS))):
    p0, p1 = Vector(P_), Vector(tip); D = Vector(((p1 - p0).x * .15, 1, -.35)).normalized(); M = turn_to(D); put(s, 'd1', tube([p0, (p0 + p1) / 2 + Vector(((p1 - p0).x * .4, .2, 0)), p1], [.24, .2, .15], PRLL, 6, 7, 1, V3), locks([(p1 + M @ Vector((math.cos(a) * .2 * r, 0, math.sin(a) * .2 * r)), M @ Vector((math.cos(a) * .85, 1, math.sin(a) * .85)), M @ Vector((-math.cos(a), .6, -math.sin(a))), r * 1.7, r * 1.05, .22, i % 2, .16) for i, a in enumerate([k / 7 * math.tau for k in range(7)])], list(cc), 50), ball(tuple(p1 + D * .35 * r), .32 * r, GOLD, None, 1))
for i in range(9): a = i / 9 * math.tau + .3; r = .5 + 1.2 * ((i * 5) % 9) / 9; y = -3.0 + r * .95; put(s, 'd1', tube([(math.cos(a) * r, y + .4, math.sin(a) * r), (math.cos(a) * r * 1.25, y - .9, math.sin(a) * r * 1.25), (math.cos(a + .5) * r * 1.2, y - 2.0 - .5 * (i % 3), math.sin(a + .5) * r * 1.2)], [.24, .17, .02], PRLL if i % 2 else PRLD, 5, 6))
for q in (1, -1): put(s, 'd1', scythe([(q * 1.0, -3.6, .3), (q * 3.2, -2.6, .1), (q * 4.2, .2, -.1), (q * 3.5, 3.0, -.2), (q * 2.7, 4.3, -.2)], [.4, .95, 1.0, .7, .04], (0, 0, -1), .34, (DUSL, PRL, CPG), q, 10), [spike((q * (3.9 + .1 * i), -1.4 + 1.5 * i, 0), (q, .7, 0), 1.0, .22, CPG, 4) for i in range(3)])
for i in range(9): # one large in the middle, eight round it like the petals of a flower; two straight rows were a set of teeth
    b = (i - 1) / 8 * math.tau; a, y, k = (0, -.42, 1.35) if i == 0 else (math.sin(b) * .62, -.42 + math.cos(b) * 1.18, .82); r_ = lerp_list([1.55, 1.9, 2.3, 2.6, 2.72], max(0, min(1, (y + 2.0) / 2.4))) + .22; light(s, f'f{i + 1}', (math.sin(a) * r_, y, -math.cos(a) * r_), rot(0, -math.degrees(a), 0) @ rot(10 - 16 * (y - .2), 0, 0) @ rot(0, 0, -math.degrees(b) if i else 0), [(x * k, v * k) for x, v in DRP], INK)
for i in range(6): a = i / 6 * math.tau; c = Vector((math.sin(a) * 5.6, .8 + 1.8 * math.sin(i * 2.2), math.cos(a) * 5.6)); s.add('d2', lathe([(b * .62, h * .62) for b, h in ((.02, 1.9), (.18, 1.45), (.52, .9), (.86, .35), (1.0, -.15), (.92, -.52), (.32, -.98), (.02, -1.0))], CHR, 11, tuple(c), None, 60), 'c')
resize(s, list(s.segs), .84, (0, 0, 0), (0, -.35, 0))

# ---- Axiom: its first thought, still between the horns that thought it
t = Asset('SoulFirstThought'); shatter(t, lathe([(.02, -3.5), (1.5, -1.5), (2.45, .2), (1.6, 1.7), (.02, 4.0)], W, 8).bm, 18, 7, lambda p, n, i: mix(mix(rgb('#2c1c8c'), rgb('#9c74f0'), .5 + .5 * n[1]), rgb(('#d060c0', '#4cb4dc', '#8c60e8')[i % 3]), .34), '#ffffff', .9)
t.seg('core', (0, 0, 0)); t.add('core', ball((0, 0, 0), 1.5, W, sub=2, hard=10), 'g'); t.seg('d1', (0, 0, 0)); t.seg('d2', (0, 0, 0))
HS = Limb([(.6, -4.4, .5), (2.4, -4.5, .3), (4.4, -3.0, 0), (5.3, -.2, -.2), (4.9, 3.0, -.5), (3.6, 5.6, -.9)], [.95, 1.15, 1.05, .85, .55, .04], (0, 0, 1), .9, 12); both_ = lambda *T: [(x, m_) for q_, m_ in flat(T) for x in (q_, mirror(q_))]
put(t, 'd1', both_((skin_(HS, 0, 1, 16, DUS, 12), 'c'), [plate_(HS, .05 + .125 * i, .05 + .125 * i + .145, 112, 1.05, .16, (PRL, PRLL)[i % 2], CPG, 8, .16, at=8, saw=.12) for i in range(6)], [spike(ring_at(HS, u, 0, .9), out_at(HS, u, 0) + UP * .7, 1.5, .3, CPG, 4) for u in (.4, .55, .7)]))
put(t, 'd1', ball((0, -4.5, .4), (1.5, 1.3, 1.2), DUS, None, 2), plate([(-1.0, -.9), (0, -1.9), (1.0, -.9), (.8, .5), (0, 1.1), (-.8, .5)], 1.0, PRLL, None, (0, -4.4, -.6), .4), [gnarl([(math.cos(a) * .6, -5.0, .4 + math.sin(a) * .5), (math.cos(a) * 1.3, -6.1, .4 + math.sin(a) * 1.1), (math.cos(a) * 1.6, -7.2 - .5 * (i % 2), .4 + math.sin(a) * 1.5)], [.42, .28, .03], DUSL if i % 2 else DUS, 6, 7) for i, a in enumerate([k / 7 * math.tau for k in range(7)])], ring(2.85, .16, CPG, (0, .2, 0), rot(12, 0, 0), 28, 5), [spike((0, 4.3 + .1 * i, 0), (d, 1, 0), 1.9 - .7 * abs(d) * 2, .34, PRLL, 5) for i, d in enumerate((0, .5, -.5))])
light(t, 'f1', (0, .35, -2.72), rot(0, 0, 0), [(0, -1.0), (.36, -.4), (.42, 0), (.36, .4), (0, 1.25), (-.36, .4), (-.42, 0), (-.36, -.4)], INK, .42)
for i in range(8): # four along the inside of each horn, from the bottom up
    q = 1 if i % 2 else -1; u = .26 + .17 * (i // 2); p = ring_at(HS, u, math.radians(222), 1.1); n_ = out_at(HS, u, math.radians(222)); T_ = HS.frame(u)[0]; p, n_, T_ = [Vector((v.x * q, v.y, v.z)) for v in (p, n_, T_)]; k = 1.18 - .12 * (i // 2); M = Matrix((T_.cross(-n_), T_, -n_)).transposed(); light(t, f'f{i + 2}', p, M, [(math.cos(j / 6 * math.tau + .52) * .40 * k, math.sin(j / 6 * math.tau + .52) * .56 * k) for j in range(6)], INK)
for i in range(5): a = i / 5 * math.tau; c = Vector((math.sin(a) * 6.3, 1.2 + 1.8 * math.sin(i * 2.4), math.cos(a) * 6.3)); put(t, 'd2', lathe([(.02, .95), (.5, .1), (.02, -.95)], _t(*((LIM, LIML), (CYA, CYAL), (VIO, VIOL), (MAG, MAGL), (GLO, GLOL))[i]), 4, tuple(c), None, 20), ring(.95, .1, CPG, tuple(c), rot(20 + 20 * i, 0, 24), 14, 4))
resize(t, list(t.segs), .74, (0, 0, 0), (0, .5, 0))
for a in (s, t): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_xeno.png', (0, 9, -46), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
fresh(); s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_xeno_side.png', (-24, 14, -40), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
