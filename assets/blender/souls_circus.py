"""The souls of the Velvet Circus. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_circus.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from circus_kit import *
from circus_kit import _t
def rings(prof, n=24, cuts=1): sh = lathe(prof, W, n, (0, 0, 0), None, 40); bmesh.ops.subdivide_edges(sh.bm, edges=sh.bm.edges[:], cuts=cuts, use_grid_fill=True); return sh

# ---- the five creatures: the drum they all had to stand on. Nine things are still in the air above it
s = Asset('SoulPodium'); shatter(s, rings([(.02, -2.6), (2.9, -2.6), (2.75, -1.4), (2.6, -.2), (2.45, .9), (.02, .9)]).bm, 16, 21, lambda p, n, i: mix(rgb('#a81c2c'), rgb('#ff6a58'), .5 + .4 * n[1] - .16 * n[2]), '#ffc070', .98)
s.seg('core', (0, 0, 0)); s.add('core', ball((0, -.9, 0), (1.9, 1.3, 1.9), W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
adds(s, 'd1', [lathe([(2.6, -2.95), (3.15, -2.9), (3.15, -2.4), (2.9, -2.3), (2.6, -2.95)], BRASS, 24, hard=30), lathe([(2.3, .75), (2.7, .8), (2.75, 1.2), (2.5, 1.35), (.02, 1.3), (.02, 1.0)], lambda p, n: CREAMC(p, n) if math.hypot(p[0], p[2]) < 2.46 and p[1] > 1.2 else BRASS(p, n), 24, hard=30)])
for i in range(6): a = i / 6 * math.tau; s.add('d1', star5((math.sin(a) * 2.78, -.75, -math.cos(a) * 2.78), .86, rot(5, -math.degrees(a), 0), .24)); a += math.pi / 6; s.add('d1', tube([(math.sin(a) * 2.93, -2.4, -math.cos(a) * 2.93), (math.sin(a) * 2.55, .8, -math.cos(a) * 2.55)], [.13, .13], BRASS, 5, 1, 1, V3))
for i in range(9): # an arc of juggling balls
    a = math.radians(-112 + 28 * i); c = Vector((math.sin(a) * 4.7, .7 + math.cos(a) * 4.3, .15)); nm = f'f{i + 1}'; s.seg(nm, tuple(c)); s.add(nm, ball(tuple(c), .56 + .1 * (i % 2), W, None, 2), 'g')
for i in range(8): a = i / 8 * math.tau; s.add('d2', star5((math.cos(a) * 4.5, 2.0 * math.sin(i * 2.1), math.sin(a) * 4.5), .42, rot(0, 45 * i, 0), .3))

# ---- the Wandering Big Top: what is left when it folds itself up. Wind it, and it all begins again
PR = [(.02, 3.0), (.9, 2.8), (2.0, 2.2), (3.0, 1.2), (3.35, .3), (3.1, -.6), (2.2, -1.7), (1.1, -2.7), (.4, -3.4), (.02, -3.6)]
f = Asset('SoulSpinningTop'); shatter(f, rings(PR[::-1], 24, 1).bm, 17, 4, lambda p, n, i: mix(rgb('#b08850'), rgb('#f4dcac'), .52 + .4 * n[1] - .16 * n[2]), '#ffb060', .98); f.seg('core', (0, 0, 0)); f.add('core', ball((0, .1, 0), (2.1, 1.7, 2.1), W, sub=2, hard=10), 'g'); f.seg('d1', (0, 0, 0)); f.seg('d2', (0, 0, 0))
adds(f, 'd1', gores([(r + .26, y) for r, y in PR[1:-1]], 12, (SCAR,), sub=2, only=range(0, 12, 2), span=.8, lining=SCARD) + [ring(3.04, .19, BRASS, (0, 1.5, 0), None, 26, 5), ring(2.62, .19, BRASS, (0, -1.5, 0), None, 26, 5), lathe([(.02, -3.4), (.5, -3.3), (.42, -3.8), (.02, -5.0)], BRASS, 10, hard=40), lathe([(.02, 2.7), (1.0, 2.75), (.9, 3.2), (.34, 3.5), (.28, 4.6), (.7, 4.8), (.7, 5.2), (.02, 5.4)], BRASS, 12, hard=40)])
for i in range(12): a = (i + .5) / 12 * math.tau; f.add('d1', octa((math.sin(a) * 3.28, 1.5, -math.cos(a) * 3.28), .19, CREAMC, 1))
for i in range(9): # nine pennants
    a = math.radians(-120 + 30 * i); d = Vector((math.sin(a), math.cos(a), 0)); x = Vector((d.y, -d.x, 0)); c = d * (4.7 if abs(a) > .3 else 6.3) + Vector((0, .2, .1)); L = 1.7 + .35 * (i % 3); nm = f'f{i + 1}'; f.seg(nm, tuple(c)); f.add(nm, plate([(-.5, 0), (.5, 0), (.12, L), (-.12, L)], .3, W, Matrix((x, d, Vector((0, 0, 1)))).transposed(), tuple(c), .3), 'g')
for i in range(8): a = i / 8 * math.tau; f.add('d2', puff((math.cos(a) * 4.3, -2.4 + .5 * math.sin(i * 2.4), math.sin(a) * 4.3), .4, 5, i, .7, 60, .14))
for a in (s, f): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((6.5, 5, 0)); f.to_scene((-5.5, 5, 0)); render(ROOT / 'assets/preview/souls_circus.png', (0, 8, -40), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
fresh(); s.to_scene((6.5, 5, 0)); f.to_scene((-5.5, 5, 0)); render(ROOT / 'assets/preview/souls_circus_back.png', (4, 14, 38), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
