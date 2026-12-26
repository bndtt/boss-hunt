"""The souls of Kintsugi Valley. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_porcelain.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from porcelain_kit import *
from porcelain_kit import _t
def adds(a, sg, shapes, mt='m'): [a.add(sg, s, mt) for s in shapes]
def china_(p, n, blue): return mix(rgb('#0e1f66'), rgb('#5c8cff'), .5 + .4 * n[1]) if blue else mix(rgb('#a0b0d0'), rgb('#ffffff'), .56 + .42 * n[1] - .1 * n[2])

# ---- the five creatures: a tea bowl that has been broken before. It knows how this goes
s = Asset('SoulTeabowl'); BW = lathe([(.02, -2.0), (1.0, -2.0), (1.1, -1.7), (1.9, -1.2), (2.28, -.61), (2.29, -.59), (2.37, -.41), (2.38, -.39), (2.6, .29), (2.61, .31), (2.71, .79), (2.72, .81), (2.78, 1.39), (2.79, 1.41), (2.8, 1.7), (2.5, 1.7), (1.4, 1.3), (.02, 1.2)], W, 30, hard=60)
def bowlp(p, n, i): y = p[1]; return china_(p, n, y > 1.4 or .3 < y < .8 or -.6 < y < -.4 or y < -1.69)
shatter(s, BW.bm, 17, 9, bowlp, '#ffcf5a', .98); s.seg('core', (0, 0, 0)); s.add('core', lathe([(.02, -1.4), (1.2, -1.0), (1.9, .2), (2.0, 1.0), (.02, 1.1)], W, 14, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
adds(s, 'd1', [lathe([(1.0, 1.75), (2.2, 1.72), (.02, 1.9)], TEAC, 20), saucer((0, -2.5, 0), 3.0, None, 22), ring(2.95, .1, GOLDK, (0, -1.9, 0), None, 24, 4), tube([(-1.4, 2.2, .3), (-1.0, 3.0, .3), (-1.7, 3.8, .3), (-1.2, 4.6, .3)], [.05, .26, .2, .02], STEAMK, 6, 7, 1, V3), tube([(1.0, 2.2, -.3), (1.5, 3.2, -.3), (.8, 4.2, -.3), (1.2, 5.0, -.3)], [.05, .28, .2, .02], STEAMK, 6, 7, 1, V3)])
for i in range(9): # plum blossoms, one for every time it was mended
    a = math.radians(-128 + 32 * i); d = Vector((math.sin(a), math.cos(a), 0)); nm = f'f{i + 1}'; c = d * (4.7 if abs(a) > .4 else 5.9) + Vector((0, .1, .3)); k_ = .62 + .1 * (i % 3); s.seg(nm, tuple(c)); [s.add(nm, ball(tuple(c + Vector((math.sin(b), math.cos(b), 0)) * k_ * .72), (k_ * .46, k_ * .46, k_ * .2), W, None, 1), 'g') for b in [j / 5 * math.tau + .2 * i for j in range(5)]]; s.add(nm, ball(tuple(c + Vector((0, 0, -.16))), k_ * .24, GOLDK, sub=1))
for i in range(8): a = i / 8 * math.tau; adds(s, 'd2', [plate([(0, -.34), (.24, -.05), (.14, .3), (0, .22), (-.14, .3), (-.24, -.05)], .06, PLUM, rot(47 * i, 60 * i, 0), (math.cos(a) * 3.7, 1.6 * math.sin(i * 2.1) - .3, math.sin(a) * 3.7))])

# ---- the Thousand-Year Teapot: the jar where it keeps the last leaves
f = Asset('SoulGingerjar'); GJ = lathe([(.02, -2.8), (1.3, -2.8), (1.4, -2.5), (2.1, -1.71), (2.11, -1.69), (2.22, -1.51), (2.23, -1.49), (2.6, .0), (2.42, .79), (2.41, .81), (2.3, 1.19), (2.29, 1.21), (1.4, 1.9), (1.5, 2.2), (1.7, 2.35), (1.69, 2.44), (1.67, 2.46), (1.6, 3.0), (.9, 3.6), (.02, 3.7)], W, 30, hard=60)
def jarp(p, n, i): y = p[1]; return china_(p, n, 2.1 < y < 2.45 or .8 < y < 1.2 or -1.7 < y < -1.5 or y < -2.49)
shatter(f, GJ.bm, 18, 6, jarp, '#ffcf5a', .98); f.seg('core', (0, 0, 0)); f.add('core', lathe([(.02, -2.0), (1.3, -1.6), (1.9, 0), (1.4, 1.3), (.8, 2.6), (.02, 3.0)], W, 14, hard=10), 'g'); f.seg('d1', (0, 0, 0)); f.seg('d2', (0, 0, 0))
f.add('d1', ball((0, 4.0, 0), .42, GOLDK, sub=2)); DP = catmull([(math.cos(a + 3.0) * r, y, math.sin(a + 3.0) * r) for a, r, y in ((0, 2.0, -3.4), (1.2, 3.1, -3.2), (2.6, 3.4, -2.6), (4.0, 3.4, -1.9), (5.3, 3.3, -1.0), (6.5, 3.1, .1), (7.5, 2.9, 1.2), (8.1, 2.9, 2.0))], 44); adds(f, 'd1', [tube(DP[::4], [.06, .3, .4, .46, .48, .46, .42, .4, .38, .36, .3], COB, 8, 34, 1, (0, 1, .01))]); [f.add('d1', lathe([(.17, 0), (.01, .5)], (CORALK, GOLDK)[i % 2], 4, tuple(DP[i * 2 + 4] + Vector((0, .36, 0))), None, 30)) for i in range(19)]
hp = DP[-1]; hd = (DP[-1] - DP[-3]).normalized(); mm = turn_to(hd, (0, 1, 0)); adds(f, 'd1', [ball(tuple(hp + hd * .2), (.5, .46, .5), COB, None, 2), tube([hp + hd * .3, hp + hd * .9, hp + hd * 1.3], [.4, .32, .26], COB, 8, 3), *[tube([hp + Vector((0, .3, 0)) + mm @ Vector((q * .2, 0, 0)), hp + Vector((0, .9, 0)) + mm @ Vector((q * .4, -.4, 0)), hp + Vector((0, 1.3, 0)) + mm @ Vector((q * .3, -.9, 0))], [.1, .08, .02], GOLDK, 5, 4) for q in (1, -1)]]); [f.add('d1', ball(tuple(hp + hd * .5 + Vector((0, .3, 0)) + mm @ Vector((q * .26, 0, 0))), .11, '#ffffff', sub=1)) for q in (1, -1)]
for i in range(9): # nine curls of steam
    a = math.radians(-120 + 30 * i); d = Vector((math.sin(a), math.cos(a), 0)); nm = f'f{i + 1}'; c = d * (5.0 if abs(a) > .4 else 5.7) + Vector((0, .3, .3)); k_ = .72 + .1 * (i % 3); q = 1 if i % 2 else -1; f.seg(nm, tuple(c)); f.add(nm, tube([tuple(c + Vector((q * math.cos(b) * r, math.sin(b) * r, 0)) * k_) for b, r in ((4.4, 1.9), (3.7, 1.2), (2.4, .95), (1.0, .8), (-.4, .62), (-1.9, .4), (-3.0, .2))], [.04, .2, .24, .22, .19, .15, .07], W, 6, 16, .8, V3), 'g')
for i in range(7): a = i / 7 * math.tau; put(f, 'd2', cup((math.cos(a) * 4.2, 1.6 * math.sin(i * 1.9), math.sin(a) * 4.2), .42, .5, rot(14 * math.sin(i), 50 * i, 0), 9, *((CHINA, COB), (CELA, GOLDK), (CORALK, GOLDK))[i % 3], False, True, ()))
for a in (s, f): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((6.5, 5, 0)); f.to_scene((-5.5, 5, 0)); render(ROOT / 'assets/preview/souls_porcelain.png', (0, 8, -40), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
