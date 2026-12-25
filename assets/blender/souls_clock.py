"""The souls of the Clockwork City. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_clock.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from clock_kit import *
from cosmos_kit import star4
V3 = (0, 0, 1); HAIR = lambda p, n: mix(rgb('#1a1438'), rgb('#6a58b0'), .5 + .45 * n[1])
def adds(a, sg, shapes, mt='m'): [a.add(sg, s, mt) for s in shapes]

# ---- the five creatures: an enamelled egg that is wound up from the side
s = Asset('SoulWindup')
def enamel(p, n, i): u = abs(p[1] - .2); c = mix(rgb('#0f6b70'), rgb('#5ee6d0'), .5 + .42 * n[1]) if u > .62 else mix(rgb('#c0382e'), rgb('#ff8f70'), .5 + .42 * n[1]); return mix(c, rgb('#ffd96a'), smooth(.16, .06, abs(u - .62)))
eg = ball((0, .2, 0), (2.05, 2.45, 2.05), W, sub=3); shatter(s, eg.bm, 16, 27, enamel, '#ffe6b0', .92); s.seg('core', (0, 0, 0)); s.add('core', ball((0, .2, 0), (1.45, 1.75, 1.45), W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
adds(s, 'd1', gear((0, .2, 0), 3.0, .3, 22, BRASS, rot(90, 0, 0), .8, 0)[:1]); adds(s, 'd1', windkey((2.5, .2, 0), 1.0, BRASS, rot(0, 90, 0))); adds(s, 'd1', [lathe([(1.0, -1.95), (1.7, -2.3), (1.5, -2.6), (2.2, -3.0), (2.3, -3.3), (.02, -3.35)], BRASS, 18, hard=22), lathe([(.9, 2.35), (.7, 2.65), (.3, 2.8), (.02, 3.3)], BRASS, 10, hard=22)]); [s.add('d1', ball((math.cos(a) * 1.9, -3.0, math.sin(a) * 1.9), .2, CORAL, sub=1)) for a in [i / 8 * math.tau for i in range(8)]]
for i in range(5): a = i / 5 * math.tau; adds(s, 'd2', gear((math.cos(a) * 4.0, .2 + 1.3 * math.sin(i * 2.3), math.sin(a) * 4.0), .62, .2, 8, (BRASS, COPPER, CORAL)[i % 3], rot(0, 90 - math.degrees(a), 0), 0))

# ---- Clockwork Empress (boss only): her crown without her. A porcelain orb in an armillary, nine clock hands behind it, a lamp on the tip of each
f = Asset('SoulEmpress'); f.seg('core', (0, 0, 0)); shatter(f, ball((0, 0, 0), 2.15, W, sub=3).bm, 15, 12, lambda p, n, i: mix(mix(rgb('#dcc6cc'), rgb('#ffffff'), .5 + .45 * n[1]), rgb('#ff8f8a'), .75 * smooth(1.1, .2, math.hypot(abs(p[0]) - 1.15, p[1] + .35)) * (1 if p[2] < 0 else .0)), '#ffb09a', .95); f.add('core', ball((0, 0, 0), 1.55, W, sub=2, hard=10), 'g'); f.seg('d1', (0, 0, 0)); f.seg('d2', (0, 0, 0))
adds(f, 'd1', [ring(2.75, .15, BRASS, (0, 0, 0), rot(90, 0, 0), 32, 5), ring(2.62, .12, COPPER, (0, 0, 0), rot(0, 0, 24), 32, 5), lathe([(.5, -2.7), (1.2, -3.0), (1.0, -3.3), (1.9, -3.7), (.02, -3.75)], BRASS, 16, hard=22)]); adds(f, 'd1', gear((0, 0, .7), 3.3, .3, 20, CORAL, None, .82, 0)[:1])
for i in range(9): a = math.radians(-116 + 29 * i); M_ = Matrix.Rotation(-a, 3, 'Z'); L = 4.7 if i % 2 == 0 else 4.2; f.add('d1', plate([(-.12, 3.0), (.12, 3.0), (.09, L - 1.0), (.34, L - .75), (0, L - .2), (-.34, L - .75), (-.09, L - 1.0)], .16, (BRASS, COPPER)[i % 2], M_, (0, 0, .5))); c = M_ @ Vector((0, L + .1, 0)) + Vector((0, 0, .5)); nm = f'f{i + 1}'; f.seg(nm, tuple(c)); f.add(nm, ball(tuple(c), .36, W, sub=2), 'g')
for q in (1, -1): f.add('d1', tube([(q * .4, 2.6, .2), (q * 1.5, 3.4, .3), (q * 2.3, 2.7, .3), (q * 1.5, 2.1, .2), (q * .7, 2.4, .1)], [.22, .34, .36, .3, .2], HAIR, 7, 12))
for i in range(6): a = i / 6 * math.tau; f.add('d2', star4((math.cos(a) * 3.7, 1.3 * math.sin(i * 1.9), math.sin(a) * 3.7), .42, W, rot(0, 90 - math.degrees(a), 0), 4, .35, .3), 'g')
for a in (s, f): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((6.5, 5, 0)); f.to_scene((-5.5, 5, 0)); render(ROOT / 'assets/preview/souls_clock.png', (0, 8, -40), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
