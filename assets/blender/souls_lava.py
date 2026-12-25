"""Lava's soul shells. Segment names as in souls.py.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_lava.py"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
glass = lambda p, n: mix(mix(rgb('#120d1e'), rgb('#4a3a78'), .5 + .5 * n[1] + .3 * n[0]), rgb('#b99cff'), .8 * smooth(.72, .95, n[1] * .6 + n[0] * .5 + .3))

# ---- Fire Lizard, Lava Hound: a flame frozen into a shell
e = Asset('SoulEmber'); fl = [ball((0, -.7, 0), (1.75, 1.6, 1.6), W), tube([(0, -.2, 0), (.7, 1.3, 0), (.1, 2.5, 0), (.7, 3.5, 0)], [1.4, 1.05, .55, .03], W, 10, 14), tube([(-1.0, -.4, 0), (-1.7, .9, 0), (-1.35, 2.0, 0)], [.85, .5, .03], W, 8, 10), tube([(1.1, -.6, 0), (2.0, .4, 0), (1.8, 1.4, 0)], [.75, .4, .03], W, 8, 10)]
def flame(p, n, i): return mix(mix(rgb('#7a0f1c'), rgb('#ff5a1c'), smooth(-2.2, 1.2, p[1]) + .12 * (i % 3)), rgb('#ffd24a'), .8 * smooth(.8, 3.4, p[1]))
shatter(e, skin(fl, .17, 420, 2), 17, 6, flame, '#4a0a14', .8); e.seg('core', (0, 0, 0)); e.add('core', blob([ball((0, -.7, 0), (1.25, 1.15, 1.1), W), tube([(0, -.3, 0), (.5, 1.0, 0), (.1, 2.0, 0)], [.95, .65, .04], W, 9, 8)], .15, 260, 3), 'g'); e.seg('d1', (0, 0, 0)); e.seg('d2', (0, 0, 0))
e.add('d1', lathe([(1.6, 0), (1.9, .35), (2.3, .5), (1.5, -.2), (.6, -.7), (1.2, -1.2), (.02, -1.25)], gold, 14, (0, -2.0, 0), hard=20))
for i in range(4): a = i / 4 * math.tau + .4; e.add('d1', spike((math.cos(a) * 2.0, -1.7, math.sin(a) * 2.0), (math.cos(a) * 3.0, -.6, math.sin(a) * 3.0), .3, gold, (0, -.2, 0), .5))
for i in range(9): a = i / 9 * math.tau; e.add('d2', lathe([(.02, -.3), (.2, 0), (.02, .45)], W, 5, (math.cos(a) * (3.0 + .4 * (i % 2)), -.6 + (i * 5 % 9) * .4, math.sin(a) * (3.0 + .4 * (i % 2))), hard=10), 'g')

# ---- Magma Turtle, Obsidian Knight: black glass bound in iron
o = Asset('SoulObsidian'); oc = lathe([(.02, -2.6), (1.5, -1.0), (1.95, .1), (1.5, 1.1), (.02, 2.6)], W, 6).bm; bmesh.ops.subdivide_edges(oc, edges=oc.edges[:], cuts=1, use_grid_fill=True)
def black(p, n, i): return mix(glass(p, n), rgb('#7a3aa8'), .3 * (i % 3 == 0))
shatter(o, oc, 15, 3, black, '#ff6a1c', .85); o.seg('core', (0, 0, 0)); o.add('core', lathe([(.02, -1.9), (1.2, -.5), (1.35, .2), (1.0, 1.0), (.02, 1.9)], W, 6, hard=10), 'g'); o.seg('d1', (0, 0, 0)); o.seg('d2', (0, 0, 0))
for t_ in (0, 90): o.add('d1', ring(2.35, .2, two('#3a2a3c', '#a08a9c'), (0, 0, 0), rot(90, t_, 0), 24, 5, 30))
for y_ in (2.4, -2.4): o.add('d1', ball((0, y_, 0), .5, gold, hard=15, sub=1))
for i in range(8): a = i / 8 * math.tau; o.add('d2', ring(.4, .11, two('#4a3a4c', '#c8b0bc'), (math.cos(a) * 3.2, .15 * math.sin(i * 2), math.sin(a) * 3.2), rot(90 * (i % 2), -math.degrees(a), 0), 10, 5))

# ---- Volcano Dragon (boss only): fangs clenched round a molten heart, opening like jaws
f = Asset('SoulFangs')
for li, (n, r0, H, w_, c0, c1) in enumerate(((5, 1.05, 3.1, .62, '#8a1420', '#ff8a3c'), (6, 1.5, 4.0, .74, '#2a1230', '#a04a6a'), (7, 2.0, 5.0, .86, '#15101f', '#6a5a8a'))):
    for i in range(n):
        t = (i + .5 * (li % 2)) / n * math.tau + li * .25; d = Vector((math.cos(t), 0, math.sin(t))); nm = f'p{2 - li}_{i}'; f.seg(nm, tuple(d * r0 + Vector((0, -2.0, 0)))); P_ = [d * r0 * .8 + Vector((0, -2.3, 0)), d * r0 * 1.35 + Vector((0, -2.0 + H * .34, 0)), d * r0 * 1.12 + Vector((0, -2.0 + H * .7, 0)), d * r0 * .18 + Vector((0, -2.0 + H, 0))]
        f.add(nm, tube(P_, [w_, w_ * 1.05, w_ * .7, .02], (lambda a_, b_, h_: lambda p, nn: mix(mix(rgb(a_), rgb(b_), .5 + .5 * nn[1]), rgb('#fff0c8'), smooth(h_ - 3.4, h_ - 2.0, p[1])))(c0, c1, H), 7, 11, .7, hard=30))
f.seg('core', (0, 0, 0)); f.add('core', ball((0, -.2, 0), (1.0, 1.35, 1.0), W, sub=2, hard=10), 'g'); f.seg('d1', (0, 0, 0)); f.seg('d2', (0, 0, 0))
f.add('d1', lathe([(2.6, 0), (2.9, -.4), (2.1, -1.0), (.02, -1.2)], two('#241a2c', '#7a6680'), 9, (0, -2.1, 0), hard=12)); hr = lambda p, n: mix(rgb('#1c1424'), rgb('#ffcf6a'), smooth(1.5, 4.6, p[1]))
for q in (1, -1):
    for sh in (tube([(2.2, -2.2, 0), (3.7, -.8, .3), (3.9, 1.8, .4), (2.9, 4.6, .1)], [.55, .5, .36, .01], hr, 8, 14, up=(0, 0, 1)), tube([(3.75, -.2, .3), (4.8, .6, .2), (5.1, 1.8, 0)], [.3, .22, .01], hr, 7, 8, up=(0, 0, 1))): f.add('d1', sh if q > 0 else mirror(sh))
for i in range(8): a = i / 8 * math.tau; f.add('d2', ball((math.cos(a) * 3.5, -1.2 + .7 * math.sin(i * 1.9), math.sin(a) * 3.5), .2, W, sub=1), 'g')

A = [e, o, f]
for a in A: a.bake().export()
for i, a in enumerate(A): a.to_scene(((1 - i) * 10, 4.4, 0))
render(ROOT / 'assets/preview/souls_lava.png', (6, 9, -46), (0, 4.6, 0), lens=48, size=(1700, 800), ground=False)
