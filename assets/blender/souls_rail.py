"""The souls of the Last Stop. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_rail.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from rail_kit import *
from rail_kit import _t

# ---- the five creatures: a guard's whistle. One more breath, and everything leaves
s = Asset('SoulWhistle'); WH = blob([lathe([(.02, -1.5), (2.3, -1.5), (2.55, -1.2), (2.55, 1.2), (2.3, 1.5), (.02, 1.5)], W, 24, (.7, -.3, 0), rot(90, 0, 0), 40), box((-2.2, 1.15, 0), (3.9, 1.5, 2.3), W, rot(0, 0, 4), .2)], .16, 1500, 1, .2)
def whistle_c(p, n, i):
    return mix(rgb('#a05e14'), rgb('#ffe08a'), .5 + .4 * n[1] - .16 * n[2])
shatter(s, WH.bm, 16, 21, whistle_c, '#ffe6a0', .98); s.seg('core', (0, 0, 0)); s.add('core', ball((.7, -.3, 0), 1.5, W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
[adds(s, 'd1', [faced((.7, -.3, -1.5 * q), 1.5, VELVET, rot(0, 0 if q > 0 else 180, 0), 24, .1), plate([(math.sin(i * math.pi / 5) * (1.1 if i % 2 == 0 else .46), math.cos(i * math.pi / 5) * (1.1 if i % 2 == 0 else .46)) for i in range(10)], .14, BRASS, None, (.7, -.3, -1.64 * q))]) for q in (1, -1)]
adds(s, 'd1', [ring(2.5, .16, NICKEL, (.7, -.3, z), rot(90, 0, 0), 24, 4) for z in (-1.4, 1.4)] + [box((-1.5, 2.02, 0), (1.5, .14, 1.7), INKR, rot(0, 0, 4)), box((-3.9, 1.03, 0), (.5, 1.0, 1.9), NICKEL, rot(0, 0, 4), .1), ring(.62, .15, BRASS, (3.5, .9, 0), rot(90, 0, 0), 12, 4)] + [tube([(3.9, 1.0, 0), (4.6, .0, .3), (4.2, -2.0, .4), (2.2, -3.6, .3), (-.6, -3.9, 0), (-2.8, -3.0, -.3), (-3.6, -1.6, -.3)], [.17] * 7, VELVET, 6, 22), lathe([(.02, .3), (.34, .2), (.3, -.2), (.5, -1.2), (.02, -1.2)], BRASS, 8, (-3.7, -1.6, -.3), None, 40)])
for i in range(9): # nine blasts of it
    a = math.radians(-124 + 31 * i); d = Vector((math.sin(a), math.cos(a), 0)); nm = f'f{i + 1}'; c = d * 4.3 + Vector((0, .2, .3)); L, w = 1.5 + .5 * (i % 3), .3 + .06 * (i % 3); x = Vector((d.y, -d.x, 0)); s.seg(nm, tuple(c)); s.add(nm, plate([(-w * .5, 0), (w * .5, 0), (w * 1.3, L * .8), (0, L), (-w * 1.3, L * .8)], .32, W, Matrix((x, d, Vector((0, 0, 1)))).transposed(), tuple(c), .4), 'g')
for i in range(8): a = i / 8 * math.tau; s.add('d2', star4((math.cos(a) * 4.4, 1.8 * math.sin(i * 2.1), math.sin(a) * 4.4), .5, rot(0, 45 * i, 0)))

# ---- the Iron Horse: its first boiler. It still ticks when it cools down
f = Asset('SoulBoiler'); BO = lathe([(.02, -2.9), (1.4, -2.8), (2.1, -2.3), (2.3, -1.4), (2.3, 1.2), (2.1, 2.1), (1.4, 2.7), (.02, 2.9)], W, 24, (0, 0, 0), None, 40); bmesh.ops.subdivide_edges(BO.bm, edges=BO.bm.edges[:], cuts=1, use_grid_fill=True)
shatter(f, BO.bm, 17, 4, lambda p, n, i: mix(rgb('#a88c68'), rgb('#fff2d4'), .52 + .4 * n[1] - .16 * n[2]), '#ffb060', .98); f.seg('core', (0, 0, 0)); f.add('core', ball((0, 0, 0), (1.5, 2.0, 1.5), W, sub=2, hard=10), 'g'); f.seg('d1', (0, 0, 0)); f.seg('d2', (0, 0, 0))
adds(f, 'd1', [ring(2.36, .2, BRASS, (0, y, 0), None, 24, 5) for y in (-1.5, 1.4)] + [lathe([(2.3, -.62), (2.42, -.62), (2.42, .52), (2.3, .52), (2.3, -.62)], VELVET, 24, hard=30), lathe([(.02, -4.2), (2.5, -4.2), (2.6, -3.9), (1.5, -3.5), (1.4, -2.7), (.02, -2.7)], IRONR, 18, hard=30), lathe([(.02, 2.7), (.7, 2.7), (.6, 3.4), (.9, 4.2), (1.1, 4.3), (.8, 4.3), (.02, 4.0)], IRONR, 12, hard=35), faced((0, 0, -2.5), 1.25, BRASS, None, 18, .24), faced((0, 0, -2.76), 1.02, CREAMR, None, 18, .1), plate([(-.09, -.2), (.09, -.2), (0, .86)], .1, RED, rot(0, 0, -52), (0, 0, -2.92))] + [box((math.sin(a) * .8, math.cos(a) * .8, -2.88), (.09, .2, .06), INKR, rot(0, 0, math.degrees(-a))) for a in [math.radians(-120 + 40 * j) for j in range(7)]] + [tube([(q * 2.2, 1.6, 0), (q * 3.3, 1.5, 0), (q * 3.4, 0, 0), (q * 3.3, -2.0, 0), (q * 2.2, -2.1, 0)], [.26] * 5, BRASS, 7, 14, 1, V3) for q in (1, -1)] + [t for q in (1, -1) for t in wheel((q * 4.0, .1, 0), .8, .24, None, RED, 5, 12, BRASS, False)])
for i in range(9): # nine tongues of steam
    a = math.radians(-120 + 30 * i); d = Vector((math.sin(a), math.cos(a), 0)); nm = f'f{i + 1}'; c = d * (4.9 if abs(a) > .3 else 5.1) + Vector((0, .3, .2)); L = 1.7 + .4 * (i % 3); sd = Vector((d.y, -d.x, 0)); f.seg(nm, tuple(c)); f.add(nm, tube([c, c + d * L * .35 + sd * .3, c + d * L * .7 - sd * .22, c + d * L + sd * .16], [.22, .5, .34, .02], W, 6, 6, 1, V3), 'g')
for i in range(8): a = i / 8 * math.tau; f.add('d2', ball((math.cos(a) * 4.2, -2.6 + .5 * math.sin(i * 2.4), math.sin(a) * 4.2), (.5, .4, .5), _t('#9cc4c8', '#fbfff8'), None, 1, 70))
for a in (s, f): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((6.5, 5, 0)); f.to_scene((-5.5, 5, 0)); render(ROOT / 'assets/preview/souls_rail.png', (0, 8, -40), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
fresh(); s.to_scene((6.5, 5, 0)); f.to_scene((-5.5, 5, 0)); render(ROOT / 'assets/preview/souls_rail_back.png', (4, 9, 40), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
