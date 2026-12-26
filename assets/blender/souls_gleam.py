"""The souls of Gleamdeep. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_gleam.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from gleam_kit import *
from gleam_kit import _t
def adds(a, sg, shapes, mt='m'): [a.add(sg, s, mt) for s in shapes]

# ---- the five creatures: a grey stone, the kind you kick out of the way
s = Asset('SoulGeode'); GD = blob([ball((0, 0, 0), (2.7, 2.3, 2.5), W), ball((1.0, .8, -.4), (1.6, 1.4, 1.6), W), ball((-1.1, -.6, .5), (1.6, 1.4, 1.5), W)], .3, 900, 2)
shatter(s, GD.bm, 16, 21, lambda p, n, i: mix(rgb('#2a2440'), rgb('#9c90c4'), .5 + .4 * n[1] - .1 * n[2] + .1 * math.sin(p[0] * 3.1 + p[1] * 2.3) * math.sin(p[2] * 2.9)), '#d08cff', .98); s.seg('core', (0, 0, 0)); [s.add('core', prism((0, 0, 0), Vector((math.sin(b) * math.cos(a), math.cos(b), math.sin(b) * math.sin(a))) * 1.95, .52, W, 5), 'g') for a, b in [(i * 2.4, math.acos(1 - 2 * (i + .5) / 14)) for i in range(14)]]; s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
put(s, 'd1', [t for x, y, z, k, c in ((1.9, 1.7, -1.0, 1.6, (AMET, ROSEG)), (-1.9, 1.3, -1.1, 1.4, (SAPH, AMET)), (.3, 2.2, 1.0, 1.5, (ROSEG, AMET))) for t in cluster((x, y, z), k, 4, c, int(k * 10), .6, (x * .4, 0, z * .4))]); s.add('d1', tube([(-3.4, -2.2, -1.2), (0, -2.8, -.6), (3.4, -2.2, -1.2)], [.2, .22, .2], TIMB, 6, 6)); s.add('d1', tube([(-3.2, -2.4, .9), (0, -2.9, .4), (3.2, -2.4, .9)], [.2, .22, .2], TIMB, 6, 6))
for i in range(9): # nine crystals stand up one after the other
    a = math.radians(-124 + 31 * i); d = Vector((math.sin(a), math.cos(a), 0)); nm = f'f{i + 1}'; c = d * (3.9 if abs(a) > .3 else 4.1) + Vector((0, .1, .3)); L = 1.7 + .4 * (i % 3); s.seg(nm, tuple(c)); s.add(nm, prism(c, c + d * L, .42, W, 6), 'g'); s.add(nm, prism(c + Vector((d.y, -d.x, 0)) * .36, c + Vector((d.y, -d.x, 0)) * .62 + d * L * .56, .26, W, 5), 'g')
for i in range(8): a = i / 8 * math.tau; s.add('d2', brilliant((math.cos(a) * 3.9, 1.6 * math.sin(i * 2.1) - .4, math.sin(a) * 3.9), .26, GEMS[i % 6], rot(40 * i, 0, 30 * i), 6))

# ---- the Motherlode: the first stone it ever kept
f = Asset('SoulBrilliant'); BR_ = lathe([(.02, -2.7), (1.3, -1.3), (2.75, .3), (2.85, .7), (2.3, 1.5), (1.5, 2.0), (.02, 2.0)], W, 8, (0, 0, 0), rot(0, 22.5, 0), 8); bmesh.ops.subdivide_edges(BR_.bm, edges=BR_.bm.edges[:], cuts=1, use_grid_fill=True)
shatter(f, BR_.bm, 17, 4, lambda p, n, i: mix(mix(rgb('#8c1060'), rgb('#ff9ccc'), .5 + .3 * n[1] + .26 * math.sin(n[0] * 7 + n[2] * 5)), mix(rgb('#3a1c9c'), rgb('#b4a0ff'), .5 + .3 * n[1] + .26 * math.sin(n[0] * 5 - n[2] * 7)), smooth(-1.4, 1.4, p[1])), '#ffd0f0', .98); f.seg('core', (0, 0, 0)); f.add('core', ball((0, .2, 0), (1.7, 1.3, 1.7), W, sub=2, hard=10), 'g'); f.seg('d1', (0, 0, 0)); f.seg('d2', (0, 0, 0))
adds(f, 'd1', [ring(1.9, .24, GOLDG, (0, -1.6, 0), None, 22, 5), lathe([(.02, -4.0), (1.9, -4.0), (2.0, -3.7), (.9, -3.3), (.6, -2.8), (.02, -2.8)], GOLDG, 18, hard=40)]); [adds(f, 'd1', [tube([(math.cos(a) * .7, -3.1, math.sin(a) * .7), (math.cos(a) * 2.2, -2.2, math.sin(a) * 2.2), (math.cos(a) * 3.1, -.2, math.sin(a) * 3.1), (math.cos(a) * 2.6, 1.3, math.sin(a) * 2.6)], [.26, .3, .24, .05], GOLDG, 6, 9)]) for a in [i / 5 * math.tau + .3 for i in range(5)]]; [f.add('d1', brilliant((math.cos(a) * 1.95, -3.5, math.sin(a) * 1.95), .28, (EMER, RUBY, SAPH)[i % 3], turn_to(Vector((math.cos(a), .2, math.sin(a)))), 6)) for i, a in enumerate([k / 9 * math.tau for k in range(9)])]
for i in range(9): # its fire: nine sparks
    a = math.radians(-120 + 30 * i); d = Vector((math.sin(a), math.cos(a), 0)); nm = f'f{i + 1}'; c = d * 4.8 + Vector((0, .3, .3)); r = .8 + .22 * (i % 3) + (.4 if i == 4 else 0); f.seg(nm, tuple(c)); f.add(nm, plate([(math.sin(j * math.pi / 4) * r * (1 if j % 2 == 0 else .24), math.cos(j * math.pi / 4) * r * (1.25 if j % 4 == 0 else 1 if j % 2 == 0 else .24)) for j in range(8)][::-1], .3 * r, W, None, tuple(c), .5), 'g')
for i in range(7): a = i / 7 * math.tau; f.add('d2', coin((math.cos(a) * 4.1, 1.6 * math.sin(i * 1.9) - .6, math.sin(a) * 4.1), .42, rot(60, 50 * i, 0), 9))
for a in (s, f): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((6.5, 5, 0)); f.to_scene((-5.5, 5, 0)); render(ROOT / 'assets/preview/souls_gleam.png', (0, 8, -40), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
