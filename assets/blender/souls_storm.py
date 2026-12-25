"""The souls of the Storm Isles. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_storm.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from storm_kit import *
def adds(a, sg, shapes, mt='m'): [a.add(sg, s, mt) for s in shapes]

# ---- the five creatures: a glass float torn off a fishing net. The storm that tore it off is inside
s = Asset('SoulFloat'); shatter(s, ball((0, 0, 0), 2.2, W, sub=3).bm, 16, 21, lambda p, n, i: mix(mix(rgb('#0f5f66'), rgb('#8cf0dc'), .5 + .42 * n[1] + .03 * (i % 4)), rgb('#3a4668'), .55 * smooth(.2, -1.6, p[1] + .4 * math.sin(p[0] * 2 + p[2] * 3))), '#fff0a0', .95)
s.seg('core', (0, 0, 0)); s.add('core', ball((0, 0, 0), 1.55, W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
for i in range(6): # the net: ropes from pole to pole, each leaning on its neighbour
    for q in (1, -1): a0 = i / 6 * math.tau; s.add('d1', tube([(math.sin(t) * 2.36 * math.cos(a0 + q * t * .33), math.cos(t) * 2.36, math.sin(t) * 2.36 * math.sin(a0 + q * t * .33)) for t in [.3 + k / 7 * (math.pi - .6) for k in range(8)]], [.11] * 8, ROPE, 4, 12))
for y, r in ((2.25, .74), (-2.25, .74)): s.add('d1', ring(r, .2, ROPE, (0, y, 0), None, 14, 5))
s.add('d1', ring(.8, .17, ROPE, (0, 3.2, 0), rot(90, 0, 0), 14, 5)); adds(s, 'd1', [lathe([(.5, 2.2), (.62, 2.35), (.5, 2.7), (.02, 2.75)], lambda p, n: mix(rgb('#8a5a34'), rgb('#e8b880'), .5 + .4 * n[1]), 9, hard=30)]); adds(s, 'd1', barnacles([((.4, -2.3, -.5), (.2, -1, -.3)), ((-.5, -2.25, -.2), (-.4, -1, -.1)), ((.1, -2.35, .5), (0, -1, .4))], .5, 4))
s.add('d1', tube([(0, -2.3, 0), (.3, -3.1, .1), (-.1, -3.9, 0)], [.12, .1, .12], ROPE, 5, 5, 1, V3)); s.add('d1', lathe([(.02, -4.9), (.4, -4.7), (.46, -4.2), (.2, -3.8), (.02, -3.75)], IRONS, 8, hard=30))
for i in range(8): a = i / 8 * math.tau; c = Vector((math.cos(a) * 3.8, 1.5 * math.sin(i * 2.1), math.sin(a) * 3.8)); adds(s, 'd2', bolt(c + Vector((.1, .9, 0)), c - Vector((.1, .9, 0)), .2, W, 3, i), 'g') if i % 4 == 0 else s.add('d2', lathe([(.02, -.4), (.2, -.2), (.16, .05), (.02, .6)], '#bfe8f4', 6, tuple(c), hard=60))

# ---- Drowned Junk (boss only): the ship's bell, still ringing under water. Behind it the wheel, whose nine handles light up in turn
f = Asset('SoulBell'); f.seg('core', (0, 0, 0)); bl = lathe([(.02, -2.0), (1.6, -2.05), (2.35, -2.2), (2.45, -1.95), (1.95, -1.2), (1.6, -.1), (1.5, 1.0), (1.2, 1.75), (.6, 2.1), (.02, 2.15)], W, 28, hard=60)
shatter(f, bl.bm, 15, 17, lambda p, n, i: mix(mix(rgb('#7a4a18'), rgb('#ffd070'), .5 + .44 * n[1] - .12 * n[2]), mix(rgb('#1f7a68'), rgb('#8ff0c8'), .5 + .4 * n[1]), smooth(.1, .7, math.sin(p[0] * 1.9 + p[1] * 1.3) * math.cos(p[2] * 1.6 - p[1] * .8) + .25)), '#d8ff70', .95); f.add('core', lathe([(.02, -1.5), (1.5, -1.6), (1.3, -.5), (1.05, .9), (.02, 1.6)], W, 14, hard=10), 'g'); f.seg('d1', (0, 0, 0)); f.seg('d2', (0, 0, 0))
adds(f, 'd1', [ring(.55, .2, BRASSO, (0, 2.55, 0), rot(90, 0, 0), 12, 6), tube([(-1.1, 3.0, 0), (0, 3.2, 0), (1.1, 3.0, 0)], [.24, .3, .24], WETW, 7, 6), tube([(0, -2.1, 0), (.1, -2.7, -.1)], [.12, .12], IRONS, 5, 1, 1, V3), ball((.1, -2.9, -.1), .42, IRONS, sub=1), tube([(.1, -3.2, -.1), (.4, -3.9, 0), (.1, -4.6, .1)], [.14, .16, .26], ROPE, 6, 5, 1, V3)])
f.add('d1', ring(3.5, .3, WETW, (0, 0, 1.6), rot(90, 0, 0), 36, 6, squash=1.2)); f.add('d1', ring(3.5, .16, BRASSO, (0, 0, 1.25), rot(90, 0, 0), 36, 4)); f.add('d1', ring(2.75, .12, WETW, (0, 0, 1.6), rot(90, 0, 0), 30, 4))
for i in range(9):
    a = math.radians(40 * i); d = Vector((math.sin(a), math.cos(a), 0)); z = Vector((0, 0, 1.6)); nm = f'f{i + 1}'; f.add('d1', tube([d * 1.2 + z, d * 2.4 + z, d * 3.6 + z], [.16, .22, .2], WETW, 6, 4, 1, V3)); f.seg(nm, tuple(d * 4.5 + z)); f.add(nm, tube([d * 3.75 + z, d * 4.1 + z, d * 4.7 + z, d * 5.2 + z, d * 5.4 + z], [.18, .36, .44, .3, .06], W, 8, 8, 1, V3), 'g')
for i in range(6): a = i / 6 * math.tau + .3; c = Vector((math.cos(a) * 4.1, -.4 + 1.6 * math.sin(i * 1.9), math.sin(a) * 4.1)); f.add('d2', tube([c - Vector((0, .5, 0)), c, c + Vector((.12, .5, 0)), c + Vector((-.08, 1.0, 0))], [.06, .3, .2, .02], GHOST, 6, 6, 1, V3), 'g') if i % 2 == 0 else f.add('d2', ball(tuple(c), .22, '#c8f0f0', sub=1))
for a in (s, f): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((6.5, 5, 0)); f.to_scene((-5.5, 5.4, 0)); render(ROOT / 'assets/preview/souls_storm.png', (0, 8, -40), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
