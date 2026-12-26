"""The souls of the Safari Symphony. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_savanna.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from savanna_kit import *
from savanna_kit import _t
def adds(a, sg, shapes, mt='m'): [a.add(sg, s, mt) for s in shapes]

# ---- the five creatures: a gourd full of seeds. Shake it and it remembers a rhythm
s = Asset('SoulGourd'); GR = lathe([(.02, -2.5), (1.3, -2.35), (2.2, -1.5), (2.4, -.5), (2.0, .55), (1.25, 1.35), (1.05, 1.9), (1.2, 2.5), (.85, 3.0), (.02, 3.15)], W, 30, hard=70)
def paintg(p, n, i):
    a = math.atan2(p[2], p[0]); y = p[1]; zig = .24 * (1 if math.sin(a * 7) > 0 else -1); c = mix(rgb('#a85a1c'), rgb('#ffc874'), .5 + .42 * n[1]); c = mix(rgb('#7c1424'), rgb('#ff6a66'), .5 + .4 * n[1]) if abs(y + .6 - zig) < .42 else c; return mix(rgb('#0f6664'), rgb('#7af0dc'), .5 + .4 * n[1]) if 1.45 < y < 2.15 else c
shatter(s, GR.bm, 16, 11, paintg, '#ffe0a0', .97); s.seg('core', (0, 0, 0)); s.add('core', ball((0, -.7, 0), 1.5, W, sub=2, hard=10), 'g'); s.add('core', ball((0, 2.0, 0), .7, W, sub=1), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
adds(s, 'd1', [ring(1.12, .16, BRASS, (0, 1.75, 0), None, 20, 5), tube([(0, 3.1, 0), (.3, 3.9, 0), (1.0, 4.4, .1)], [.26, .2, .12], _t('#5a7a2c', '#b8de5c'), 6, 5), tube([(.2, 3.6, 0), (1.4, 4.0, .4), (2.5, 3.3, .6)], [.06, .52, .03], LEAFP, 5, 5, .3)])
q_ = random.Random(3) # the net of beads round its belly
for i in range(14): a = i / 14 * math.tau; b = (i + .5) / 14 * math.tau; T = [Vector((math.cos(x) * r, y, math.sin(x) * r)) for x, r, y in ((a, 1.85, .9), (b, 2.6, -.55), (a, 2.05, -2.0))]; adds(s, 'd1', [tube([T[0], T[1]], [.045, .045], FELTP, 3, 1), tube([T[1], T[2]], [.045, .045], FELTP, 3, 1)]); s.add('d1', ball(tuple(T[1]), .2, (CRIM, BRASS, TEALP)[i % 3], sub=1))
for i in range(9):
    a = math.radians(-124 + 31 * i); d = Vector((math.sin(a), math.cos(a), 0)); nm = f'f{i + 1}'; c = d * 4.7 + Vector((0, .3, .3)); k_ = 1.5 + .16 * (i % 3); s.seg(nm, tuple(c)); adds(s, nm, note(tuple(c - Vector((.1, .55 * k_, 0))), k_, rot(0, 0, 8 * math.sin(i * 2)), W, both=i % 3 == 1), 'g')
for i in range(8): a = i / 8 * math.tau; s.add('d2', ball((math.cos(a) * 3.8, 1.4 * math.sin(i * 2.1) - .4, math.sin(a) * 3.8), (.16, .26, .12), MAPLE, sub=1, hard=80))

# ---- the Grand Maestro: his metronome. It only ever waited for him
f = Asset('SoulMetronome'); TW = lathe([(2.9, -2.9), (2.9, -2.3), (2.5, -2.0), (1.15, 2.5), (1.3, 2.8), (.02, 3.7)], W, 4, (0, 0, 0), rot(0, 45, 0), 25); bmesh.ops.subdivide_edges(TW.bm, edges=TW.bm.edges[:], cuts=3, use_grid_fill=True)
shatter(f, TW.bm, 17, 8, lambda p, n, i: mix(mix(rgb('#5a1c0c'), rgb('#f0904a'), .5 + .4 * n[1] - .12 * n[2] + .1 * math.sin(p[1] * 4 + p[0] * 2)), mix(rgb('#a4570f'), rgb('#ffe07a'), .5 + .4 * n[1]), smooth(.0, .1, .16 - abs(abs(p[1] + .2) - 2.2))), '#ffd890', .97); f.seg('core', (0, 0, 0)); f.add('core', lathe([(1.7, -2.0), (.8, 2.0), (.02, 2.6)], W, 4, (0, 0, 0), rot(0, 45, 0), 10), 'g'); f.seg('d1', (0, 0, 0)); f.seg('d2', (0, 0, 0))
adds(f, 'd1', [box((x * 2.0, -3.15, z * 2.0), (.8, .5, .8), BRASS, rot(0, 45, 0), .1) for x in (1, -1) for z in (1, -1)] + [ball((0, 3.9, 0), .36, BRASS, sub=2)] + keys((0, -2.55, -2.7), 9, .5, 1.5, rot(-10, 0, 0), .24)); f.add('d1', tube([(-.3, -2.0, -2.2), (1.9, 4.6, -1.5)], [.1, .07], SILV, 6, 1)); f.add('d1', box((1.1, 2.2, -1.8), (.9, .8, .5), BRASS, rot(0, 0, -18), .1)); [f.add('d1', curl((q * 2.9, -2.4, -.6), .9, .32, VARN, Matrix.Diagonal((1, 1, 1)), 1.4, (-1.0, -.7), 16, 5, 1.6) if q > 0 else mirror(curl((2.9, -2.4, -.6), .9, .32, VARN, None, 1.4, (-1.0, -.7), 16, 5, 1.6))) for q in (1, -1)]
for i in range(9): # nine marks on the scale it swings along
    a = math.radians(-76 + 19 * i); d = Vector((math.sin(a), math.cos(a), 0)); nm = f'f{i + 1}'; c = Vector((0, -.8, .2)) + d * 5.9; L = (.55, .55, .95)[(i + 1) % 3 if i != 4 else 2] * (1.3 if i == 4 else 1); f.seg(nm, tuple(c)); m = rot(0, 0, -math.degrees(a)); f.add(nm, plate([(-.24, -L), (.24, -L), (.4, L * .5), (0, L), (-.4, L * .5)], .3, W, m, tuple(c), .3), 'g'); f.add(nm, ball(tuple(c + d * (L + .35)), .2, W, sub=1), 'g')
for i in range(7): a = i / 7 * math.tau; adds(f, 'd2', note((math.cos(a) * 4.0, 1.6 * math.sin(i * 1.9) - .8, math.sin(a) * 4.0), .9, rot(0, 0, 9 * math.sin(i)), (CRIM, TEALP, BRASS)[i % 3]))
for a in (s, f): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((6.5, 5, 0)); f.to_scene((-5.5, 5, 0)); render(ROOT / 'assets/preview/souls_savanna.png', (0, 8, -40), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
