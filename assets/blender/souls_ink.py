"""The souls of the Ink Scroll. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_ink.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from ink_kit import *
def adds(a, sg, shapes, mt='m'): [a.add(sg, s, mt) for s in shapes]

# ---- the five creatures: a drop of ink that never fell, held between the two rods of a scroll
s = Asset('SoulInkdrop'); drop = lathe([(.02, -2.1), (1.1, -1.9), (1.85, -1.1), (2.1, -.1), (1.8, .9), (1.15, 1.7), (.5, 2.5), (.02, 3.0)], W, 20, hard=80)
shatter(s, drop.bm, 15, 33, lambda p, n, i: mix(rgb('#0a0910'), rgb('#6a6676'), .38 + .42 * n[1] - .16 * n[2] + .04 * (i % 3)), '#f4ead6', .95); s.seg('core', (0, 0, 0)); s.add('core', lathe([(.02, -1.5), (.9, -1.3), (1.4, -.5), (1.3, .4), (.7, 1.3), (.02, 2.0)], W, 12, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
adds(s, 'd1', roller((0, -3.1, 0), 4.4, .5)); adds(s, 'd1', roller((0, 3.5, .3), 3.6, .3)); s.add('d1', sheet([(0, 3.4, .45), (0, 1.6, 2.6), (0, -1.0, 2.7), (0, -2.9, .5)], 3.2, lambda u, v, n: mix(rgb('#cbbfa8'), rgb('#fffaf0'), .6 + .36 * abs(n[1])) if .08 < u < .92 else rgb('#c8281a'), 8, 12, .12)); adds(s, 'd1', chop((2.3, -2.2, -.7), .9, rot(0, 0, 8), 0))
for i in range(6): a = i / 6 * math.tau; s.add('d2', ball((math.cos(a) * 3.7, 1.4 * math.sin(i * 2.3), math.sin(a) * 3.7), (.2 + .06 * (i % 3), .3 + .1 * (i % 3), .2 + .06 * (i % 3)), RED if i % 3 == 0 else INK, sub=1))

# ---- Ink Qilin (boss only): a blank page rolled into a ball, waiting. Nine plum blossoms on two black branches open one by one
f = Asset('SoulQilin'); f.seg('core', (0, 0, 0)); shatter(f, ball((0, 0, 0), 2.2, W, sub=3).bm, 16, 5, lambda p, n, i: mix(mix(rgb('#cfc3ae'), rgb('#fffaf0'), .5 + .45 * n[1]), rgb('#14131b'), .9 * smooth(.35 + .5 * math.sin(p[0] * 2.1 + 1) * math.cos(p[2] * 1.7), -.9, p[1]) * smooth(-2.1, -1.0, p[1])), '#c8281a', .95); f.add('core', ball((0, 0, 0), 1.6, W, sub=2, hard=10), 'g'); f.seg('d1', (0, 0, 0)); f.seg('d2', (0, 0, 0))
for q in (1, -1): f.add('d1', tube([(q * .4, -3.3, .4), (q * 2.6, -2.4, .3), (q * 3.2, .2, .2), (q * 2.7, 2.4, .1), (q * 1.4, 4.2, 0)], [.5, .38, .3, .2, .04], INK, 7, 14, 1, V3)); [f.add('d1', tube([a, b], [.16, .05], INK, 5, 1)) for a, b in (((q * 3.15, -.4, .2), (q * 4.4, .6, 0)), ((q * 3.0, 1.6, .1), (q * 4.0, 2.9, 0)), ((q * 2.9, -1.7, .3), (q * 4.2, -1.5, .1)))]
f.add('d1', lathe([(.6, -3.0), (1.9, -3.3), (1.7, -3.7), (.02, -3.75)], INK, 14, hard=25)); adds(f, 'd1', chop((0, -3.5, -1.75), 1.0, None, 0))
PL = [(4.3, -1.5, 0), (4.6, .7, 0), (4.1, 3.0, 0), (2.5, 3.0, -.1), (0, 4.3, 0), (-2.5, 3.0, -.1), (-4.1, 3.0, 0), (-4.6, .7, 0), (-4.3, -1.5, 0)]
for i, c in enumerate(PL):
    nm = f'f{i + 1}'; f.seg(nm, c); m = rot(0, 0, 17 * i)
    for j in range(5): f.add(nm, plate([(0, .04), (.3, .3), (.24, .66), (-.24, .66), (-.3, .3)], .16, W, m @ rot(0, 0, 72 * j) @ rot(-16, 0, 0), (c[0], c[1], c[2] - .3)), 'g')
for i in range(6): a = i / 6 * math.tau; f.add('d2', ball((math.cos(a) * 3.6, 1.6 * math.sin(i * 1.9), math.sin(a) * 3.6), (.18, .28, .18), INK if i % 2 else RED, sub=1))
for a in (s, f): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((6.5, 5, 0)); f.to_scene((-5.5, 5, 0)); render(ROOT / 'assets/preview/souls_ink.png', (0, 8, -40), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
