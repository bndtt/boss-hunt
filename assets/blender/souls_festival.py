"""The souls of the Spirit Festival. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_festival.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from festival_kit import *
V3 = (0, 0, 1)

# ---- the five creatures: a painted festival ball (temari) wound with gold thread, on a little stand with bells
s = Asset('SoulTemari')
def thread(p, n, i):
    a = math.atan2(p[2], p[0]); u = abs(math.sin(a * 4 + p[1] * 1.6)); v = abs(math.sin(a * 4 - p[1] * 1.6)); c = mix(rgb('#c8204a'), rgb('#ff8a7a'), .5 + .4 * n[1]) if u > v else mix(rgb('#5a2a9a'), rgb('#b88af8'), .5 + .4 * n[1]); return mix(c, rgb('#ffd94a'), smooth(.14, .06, abs(u - v)) * .9)
shatter(s, ball((0, .2, 0), 2.15, W, sub=3).bm, 16, 21, thread, '#ffe0a0', .92); s.seg('core', (0, 0, 0)); s.add('core', ball((0, .2, 0), 1.5, W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
s.add('d1', lathe([(1.2, -1.7), (1.9, -1.9), (1.7, -2.3), (2.3, -2.7), (2.4, -3.0), (.02, -3.05)], LACQ, 16, hard=22)); [s.add('d1', ring(r, .11, GOLD, (0, y, 0), None, 22, 5)) for r, y in ((1.86, -2.0), (2.36, -2.84))]
s.add('d1', lathe([(.7, 2.25), (.55, 2.5), (.2, 2.6), (.02, 2.62)], GOLD, 10)); [s.add('d1', tube([(0, 2.5, 0), (q * .8, 3.2, -.1), (q * 1.5, 2.9, -.1), (q * .7, 2.5, -.1), (0, 2.5, 0)], [.1, .17, .2, .16, .1], LACQ, 6, 12, .6)) for q in (1, -1)]; [s.add('d1', tube([(q * .1, 2.4, -.5), (q * 1.4, 1.6, -2.2), (q * 1.7, -.4, -2.5), (q * 1.5, -1.3, -2.4)], [.09, .1, .1, .22], LACQ, 5, 10)) for q in (1, -1)]
for i in range(6):
    a = i / 6 * math.tau; at = (math.cos(a) * 3.8, .2 + 1.5 * math.sin(i * 2.3), math.sin(a) * 3.8)
    if i % 2: s.add('d2', star4(at, .5, W, rot(0, 90 - math.degrees(a), 0), 5, .5, .3), 'g')
    else: bell(s, 'd2', at, .36)

# ---- Fortune Cat (boss only): his bell. Nine little lanterns hang round it and light up one by one
f = Asset('SoulFortune'); bl = ball((0, 0, 0), 2.3, W, sub=3).bm; shatter(f, bl, 15, 9, lambda p, n, i: mix(rgb('#b06414'), rgb('#ffe48a'), .5 + .42 * n[1] - .2 * n[2] + .05 * (i % 3)), '#fff0b0', .95); f.seg('core', (0, 0, 0)); f.add('core', ball((0, 0, 0), 1.65, W, sub=2, hard=10), 'g'); f.seg('d1', (0, 0, 0)); f.seg('d2', (0, 0, 0))
f.add('d1', ring(2.42, .24, LACQ, (0, .1, 0), None, 34, 6)); f.add('d1', ring(.6, .2, GOLD, (0, 2.8, 0), rot(90, 0, 0), 16, 6)); f.add('d1', box((0, -1.25, -2.05), (2.2, .34, .5), '#3a1c18', rot(-32, 0, 0), .05)); f.add('d1', ball((0, -1.3, -2.1), .42, '#3a1c18', sub=2))
for q in (1, -1):
    f.add('d1', tube([(0, 2.9, 0), (q * 1.4, 4.2, -.1), (q * 2.7, 3.6, -.1), (q * 1.3, 2.7, -.1), (0, 2.9, 0)], [.16, .34, .42, .3, .16], LACQ, 7, 14, .6)); f.add('d1', plate([(-.62, -.3), (.62, -.3), (.5, .5), (.14, 1.5), (-.3, .8)], .4, PAPER, rot(0, 0, -q * 24) @ Matrix.Diagonal((q, 1, 1)), (q * 1.75, 1.95, -.2), .4)); f.add('d1', tube([(q * .3, 2.4, .2), (q * .7, 1.2, 2.4), (q * 1.6, -1.6, 2.9), (q * 2.4, -3.0, 2.2)], [.14, .3, .4, .06], LACQ, 6, 11, .4))
for i in range(9): a = math.radians(-120 + 30 * i); c = Vector((math.sin(a) * 4.5, math.cos(a) * 4.3 - .1, 0)); nm = f'f{i + 1}'; f.seg(nm, tuple(c)); f.add(nm, lathe([(.26, -.52), (.48, -.26), (.52, 0), (.48, .26), (.26, .52)], W, 9, tuple(c), hard=60), 'g')
f.add('d1', tube([(math.sin(math.radians(a)) * 4.5, math.cos(math.radians(a)) * 4.3 + .75, .1) for a in range(-126, 127, 21)], [.07] * 13, INK, 4, 30, 1, V3)); [f.add('d1', lathe([(.24, y - .06), (.24, y + .06)], INK, 7, (math.sin(math.radians(-120 + 30 * i)) * 4.5, math.cos(math.radians(-120 + 30 * i)) * 4.3 - .1, 0))) for i in range(9) for y in (.56, -.56)]
for i in range(6): a = i / 6 * math.tau; f.add('d2', lathe([(.6, -.09), (.6, .09), (.46, .12), (.02, .07)], GOLD, 10, (math.cos(a) * 3.7, 1.5 * math.sin(i * 1.9), math.sin(a) * 3.7), rot(0, 90 - math.degrees(a), 0) @ rot(90, 0, 0) @ Matrix.Diagonal((.72, 1, 1)), 25))
for a in (s, f): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((6.5, 5, 0)); f.to_scene((-5.5, 5, 0)); render(ROOT / 'assets/preview/souls_festival.png', (0, 8, -40), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
