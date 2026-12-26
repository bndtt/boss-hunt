"""The souls of the Marble Run. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
sh tools/blender.sh souls_marble.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from marble_kit import *
from marble_kit import _t, _shape

# ---- the five creatures: a bag of marbles on the board it is played on. Nine hollows, and every one wants its marble back
FELT, FELTD = _t('#1c4ca4', '#5c9cf4'), _t('#143878', '#3870c4')
s = Asset('SoulPouch')
def sack(a, h): return 1 + .05 * math.sin(a * 5 + h) + (.09 * math.sin(a * 9) if h > 2.6 else 0) * smooth(2.6, 3.4, h)
PRO = [(.02, -2.7), (1.9, -2.7), (2.9, -2.1), (3.5, -.8), (3.45, .5), (2.8, 1.9), (1.75, 2.9), (1.35, 3.4), (1.5, 3.7), (.02, 3.75)]
shatter(s, lathe(PRO, W, 20, (0, 0, 0), None, 60, sack).bm, 18, 5, lambda p, n, i: mix(FELT(p, n), rgb('#0c2c68'), .13 * (i % 3)), '#ffe8a0', 1.0); s.seg('core', (0, 0, 0)); s.add('core', ball((0, -.2, 0), 2.1, W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
s.add('d1', lathe([(1.3, 3.3), (1.45, 3.9), (2.5, 5.0), (2.75, 5.15), (2.4, 5.0), (1.2, 3.95), (.02, 3.8)], lambda p, n: FELT(p, n) if n[1] < .3 else FELTD(p, n), 24, (0, 0, 0), None, 70, lambda a, h: 1 + .1 * math.sin(a * 8) * smooth(3.4, 5, h)))
s.add('d1', ring(1.56, .24, SUNY, (0, 3.45, 0), None, 18, 6)); s.add('d1', ball((.1, 3.3, -1.75), .5, SUNY, None, 2))
for q in (1, -1): s.add('d1', tube([(q * .15, 3.3, -1.8), (q * .9, 2.95, -2.55), (q * 1.75, 2.3, -2.95), (q * 2.05, 1.5, -3.2)], [.17, .17, .16, .16], SUNY, 6, 8)); s.add('d1', ball((q * 2.08, 1.3, -3.25), .36, TOM, None, 2)); s.add('d1', lathe([(.02, 0), (.3, 0), (.42, -.95), (.02, -.95)], SUNY, 8, (q * 2.08, 1.1, -3.25), None, 40))
for i, (x, z, r, k) in enumerate(((-.9, -.5, 1.05, 'red'), (.95, -.35, .95, 'green'), (.05, .9, 1.1, 'violet'))): put(s, 'd1', marble((x, 4.75, z), r, k, rot(30 * i, 0, 40 - 30 * i), i == 2, shine=i < 2))
# a swirl of felt, sewn on the front
CREAMF = _t('#c4a47c', '#fbeccc', .3); SW = [spiral((0, 0, 0), .16, 1.5, 1.6, a0, ((1, 0, 0), (0, 1, 0)), 16) for a0 in (0, math.pi)]
def onsack(x, y):
    h = -.35 + y; r = lerp_list([1.9, 2.9, 3.5, 3.45, 2.8], max(0, min(1, (h + 2.7) / 4.6))); return Vector((x, h, -math.sqrt(max(.1, (r * 1.06) ** 2 - x * x)) - .3))
for k, S_ in enumerate(SW): s.add('d1', tube([onsack(p.x * 1.12, p.y * 1.12) for p in S_], [.12, .24, .29, .29, .24], CREAMF if k == 0 else TOM, 6, 18, .5, (0, 1, 0)))
# the board
adds(s, 'd1', turned([(.02, -4.2), (4.6, -4.2), (5.5, -3.9), (5.7, -3.4), (5.5, -2.95), (5.1, -2.85), (2.6, -2.75), (.02, -2.75)], [(0, WALNUT), (2, TOM), (4, BEECH)], 30))
for i, (a, r, y) in enumerate([(-60, 4.35, 0), (60, 4.35, 0), (-30, 4.5, 0), (30, 4.5, 0), (0, 4.5, 0), (-88, 4.1, 0), (88, 4.1, 0), (-118, 4.2, 0), (118, 4.2, 0)]):
    c = Vector((math.sin(math.radians(a)) * r, -2.35, -math.cos(math.radians(a)) * r)); nm = f'f{i + 1}'; s.seg(nm, tuple(c)); s.add(nm, ball(tuple(c), .66, W, None, 2), 'g'); s.add('d1', ring(.62, .13, BELLB, (c.x, -2.8, c.z), None, 12, 4), 'c')
for i in range(6): a = i / 6 * math.tau; put(s, 'd2', marble((math.sin(a) * 6.8, -1.2 + 2.6 * (i % 2), math.cos(a) * 6.8), .6, KINDS[i], rot(20, i * 50, -40), True, shine=False))
resize(s, list(s.segs), .9, (0, 0, 0), (0, 0, 0))

# ---- the Rampage: its bell. Whoever rings it should be standing somewhere else
t = Asset('SoulRambell'); BRZ = _t('#8c4c08', '#ffd05c', .5)
PB = [(.02, -3.0), (3.9, -3.2), (3.95, -2.8), (3.3, -1.6), (2.85, .4), (2.5, 1.7), (1.5, 2.5), (.02, 2.7)]
shatter(t, lathe(PB, W, 22, (0, 0, 0), None, 60).bm, 18, 9, lambda p, n, i: mix(BRZ(p, n), rgb('#7c3c08'), .16 * (i % 3)), '#ffe8a0', 1.0); t.seg('core', (0, 0, 0)); t.add('core', ball((0, -.6, 0), 2.1, W, sub=2, hard=10), 'g'); t.seg('d1', (0, 0, 0)); t.seg('d2', (0, 0, 0))
t.add('d1', ring(3.98, .3, TOM, (0, -2.95, 0), None, 24, 6)); t.add('d1', ring(2.98, .22, TOM, (0, .5, 0), None, 22, 5)); t.add('d1', rod((0, -3, 0), (0, -4.3, 0), .3, WALNUT, 8)); t.add('d1', ball((0, -4.6, 0), .95, WALNUT, None, 2))
t.add('d1', blob([ball((0, 3.2, 0), (2.3, 1.15, 1.6), WALNUT), ball((1.7, 3.7, 0), (1.0, 1.0, 1.1), WALNUT), ball((-1.7, 3.7, 0), (1.0, 1.0, 1.1), WALNUT)], .22, 420, 2))
k = 0
for q in (1, -1):
    A, E1, C = Vector((.42 * q, 0, -.9)).normalized(), Vector((.9 * q, 0, .42)).normalized(), Vector((q * 5.0, 3.1, .9)); f0, tr, N = math.radians(18), 1.5, 34; P, U = [], []
    for i in range(N + 1): u = i / N; f = f0 + u * tr * math.tau; r = 3.5 - 1.3 * u; o_ = -E1 * math.cos(f) + Vector((0, 1, 0)) * math.sin(f); P.append(C + o_ * r + A * (3.4 * u)); U.append(-o_)
    t.add('d1', gutter(P, 1.7, .6, BEECH, SUNY, n=N, th=.26, ups=U, deep=.5, under=TOM)); t0 = (P[1] - P[0]).normalized(); adds(t, 'd1', turned([(.9, -.8), (1.25, -.7), (1.4, .3), (1.2, .5), (.02, .3)], [(0, SUNY)], 14, tuple(P[0] + U[0] * .25), turn_to(t0), 30)); t1 = (P[-1] - P[-3]).normalized(); adds(t, 'd1', funnel(tuple(P[-1] - t1 * .3 + U[-1] * .45), 1.05, 1.5, SUNY, TOM, BEECHD, 12, .62, turn_to(t1)))
    for u in (.16, .42, .66, .88): k += 1; i = int(u * N); c = P[i] + U[i] * .85; nm = f'f{k}'; t.seg(nm, tuple(c)); t.add(nm, ball(tuple(c), .62, W, None, 2), 'g')
t.seg('f9', (0, 4.6, -.9)); t.add('f9', ball((0, 4.55, -.7), .95, W, None, 2), 'g'); t.add('d1', ring(.98, .24, BELLB, (0, 4.45, -.62), rot(-68, 0, 0), 16, 5), 'c')
for i in range(6): a = i / 6 * math.tau + .3; t.add('d2', curl((math.sin(a) * 7.4, -2.6 + 1.4 * (i % 2), math.cos(a) * 7.4), .85, .8, (math.sin(a), .4, math.cos(a)), th=.2))
resize(t, list(t.segs), .8, (0, 0, 0), (0, .1, 0))
for a in (s, t): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((8.5, 5, 0)); t.to_scene((-7, 5, 0)); render(ROOT / 'assets/preview/souls_marble.png', (0, 8, -46), (0, 5, 0), lens=46, size=(1300, 760), ground=False)
fresh(); s.to_scene((8.5, 5, 0)); t.to_scene((-7, 5, 0)); render(ROOT / 'assets/preview/souls_marble_back.png', (-14, 14, 42), (0, 5, 0), lens=46, size=(1300, 760), ground=False)
