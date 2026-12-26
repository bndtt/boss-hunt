"""The souls of The Long Game. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_baize.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from baize_kit import *
from baize_kit import _t
def dense(bm, cuts=1): bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=cuts, use_grid_fill=True); bmesh.ops.triangulate(bm, faces=bm.faces); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm

# ---- the five creatures: a die that has come to rest on its corner. One, three and five: the nine pips are the lights
s = Asset('SoulDie'); DM = rot(-26, 0, 0) @ rot(0, 45, 0); E = 5.0
D = box((0, 0, 0), (E, E, E), W, DM, .7, 1.0, 50)
def die_c(p, n, i): return mix(rgb('#8a0c1c'), rgb('#ff4c40'), .5 + .36 * n[1] - .16 * n[2])
shatter(s, dense(D.bm, 2), 15, 5, die_c, '#ffd8b0', .98); s.seg('core', (0, 0, 0)); [s.add('core', ball((math.cos(i * 2.4) * .8, -.8 + i * .32, math.sin(i * 2.4) * .8), .8, W, sub=1, hard=20), 'g') for i in range(6)]; s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0)); k = 0
for num, fm in ((5, rot(0, 0, 0)), (3, rot(0, -90, 0)), (1, rot(90, 0, 0))):
    for x, y in PIPS[num]:
        k += 1; nm = f'f{k}'; m = DM @ fm; c = m @ Vector((x * 1.36, y * 1.36, -E / 2)); r = .52 if num > 1 else .95; s.add('d1', lathe([(.02, .02), (r * .94, .02), (r * .9, .27), (.02, .28)], CARDW, 12, tuple(c), m @ rot(-90, 0, 0), 40)); s.seg(nm, tuple(c)); s.add(nm, lathe([(r, .2), (r, .4), (r * .7, .54), (.02, .58)], W, 12, tuple(c), m @ rot(-90, 0, 0), 60), 'g')
# a leather tray lined with baize, and what else is on the table
adds(s, 'd1', [lathe([(4.9, -5.6), (5.3, -5.4), (5.5, -4.2), (5.2, -3.9), (4.8, -4.1), (4.7, -4.7), (.02, -4.7)], OXBL, 26, hard=40), lathe([(4.7, -4.66), (.02, -4.62)], FELTL, 24), ring(5.34, .2, BRASS, (0, -4.0, 0), None, 26, 5), ring(5.2, .24, BRASS, (0, -5.4, 0), None, 26, 5)] + [ball((math.sin(a) * 5.5, -4.8, -math.cos(a) * 5.5), .3, BRASS, sub=1) for a in [i / 14 * math.tau for i in range(14)]])
adds(s, 'd1', piece('pawn', (-3.5, -4.6, -1.5), 3.6, IVORY, BRASS, 12) + piece('pawn', (3.6, -4.6, -1.2), 3.2, EBONY, BRASS, 12) + domino((1.6, -4.6, 3.0), 1.7, 3.4, .5, 5, 3, rot(-10, 30, 0), sides=6) + [draught((-1.3, -4.6, -3.2), 1.05, .5, IVORY, 13)] + [draught((-1.2, -4.1, -3.1), 1.05, .5, EBONY2, 13)] + [draught((1.5, -4.6, -3.4), 1.05, .5, IVORY, 13)])
for i in range(8): # the four suits go round it
    a = i / 8 * math.tau; m = rot(0, -math.degrees(a) + 16, 0); c = Vector((math.sin(a) * 5.6, 1.5 * math.sin(i * 2.1) + .4, -math.cos(a) * 5.6)); kd = 'hsdc'[i % 4]; col = BRASS if kd in 'hd' else IVORY
    for mm in (m, m @ rot(0, 180, 0)): adds(s, 'd2', suit(kd, tuple(c), mm, .62, col))

# ---- Nobody: a black marble in a small wing chair, with somebody's glasses on
f = Asset('SoulNobody'); EG = ball((0, .3, 0), 2.7, W, None, 3)
def orb_c(p, n, i): v = noise.noise(Vector((p[0] * .5 + 7, p[1] * .42, p[2] * .5))) + .5 * noise.noise(Vector((p[0] * 1.1, p[1] * .9, p[2] * 1.1 + 5))); c = mix(rgb('#14202a'), rgb('#4c6c74'), .44 + .36 * n[1] - .16 * n[2]); return mix(c, rgb('#fff0d0'), .9 * smooth(.09, .02, abs(v)))
shatter(f, EG.bm, 16, 21, orb_c, '#ffdc9c', .98); f.seg('core', (0, .3, 0)); f.add('core', ball((0, .3, 0), (1.7, 1.75, 1.7), W, sub=2, hard=20), 'g'); f.seg('d1', (0, 0, 0)); f.seg('d2', (0, 0, 0))
TP = lambda x: 4.2 + 1.5 * math.cos(x / 3.9 * math.pi / 2)
rows = [[Vector((x, -3.4 + (TP(x) + 3.4) * j / 12, 3.0 - .5 * abs(math.cos(math.pi * (x / 2.6 + (j * .6) / 2.6))) ** .7 * abs(math.cos(math.pi * (x / 2.6 - (j * .6) / 2.6))) ** .7)) for x in [-3.9 + 7.8 * i / 16 for i in range(17)]] for j in range(13)]
f.add('d1', grid(rows, lambda p, n: mix(rgb('#4a0c12'), OXBL(p, n), smooth(-.02, .16, 3.0 - p[2])), 70, (0, 0, -1))); f.add('d1', plate([(-3.9, -4.4), (3.9, -4.4)] + [(3.9 - 7.8 * i / 12, TP(3.9 - 7.8 * i / 12)) for i in range(13)], 1.0, OXBL2, None, (0, 0, 3.55), 0, 40)); f.add('d1', tube([(x, TP(x) + .16, 3.4) for x in [-4 + i for i in range(9)]], [.34] * 9, MAHOG, 7, 16, 1, V3))
adds(f, 'd1', [box((0, -3.9, .2), (8.2, 1.6, 6.6), OXBL, None, .3, 1.0, 50), box((0, -4.8, .2), (8.4, .4, 6.8), MAHOG, None, .1), box((0, -2.9, -.2), (5.6, .9, 5.6), OXBL, None, .35, 1.0, 50)])
for q in (1, -1):
    adds(f, 'd1', [plate([(-3.0, .4), (-.4, .6), (.5, 1.6), (.7, 3.0), (.2, 4.2), (-1.2, 4.7), (-3.0, 4.7)], .8, OXBL, rot(0, 90, 0), (q * 4.1, 0, 0), 0, 50), box((q * 4.1, -2.4, -.2), (1.4, 3.0, 5.8), OXBL, None, .2, 1.0, 50), lathe([(.02, -3.3), (.95, -3.3), (1.05, -3.1), (1.05, 2.8), (.02, 2.8)], OXBL, 14, (q * 4.3, -.9, -.1), rot(90, 0, 0), 50), ring(.8, .12, BRASS, (q * 4.3, -.9, -3.4), rot(90, 0, 0), 14, 4), ball((q * 4.3, -.9, -3.45), .26, BRASS, sub=1)] + piece('pawn', (q * 3.95, 4.4, 3.4), 1.6, MAHOG, BRASS, 9))
    for z in (-2.5, 2.9): f.add('d1', tube([(q * 3.3, -4.8, z), (q * 3.9, -5.5, z - .4), (q * 3.6, -6.3, z - .3)], [.6, .42, .34], MAHOG, 7, 5)); f.add('d1', ball((q * 3.65, -6.45, z - .55), (.55, .36, .7), BRASS, None, 1))
    f.add('d1', ring(1.05, .17, BRASS, (q * 1.34, .9, -3.05), rot(90, 0, 0), 18, 5)); f.add('d1', tube([(q * 2.36, 1.0, -3.0), (q * 3.2, 1.0, -1.6), (q * 3.3, .9, .4)], [.12, .12, .12], BRASS, 5, 6)); f.add('d1', tube([(q * .5, 2.35, -3.0), (q * 1.3, 2.9, -2.9), (q * 2.4, 2.5, -2.6)], [.2, .36, .08], IVORY, 7, 6))
f.add('d1', tube([(-.34, 1.1, -3.1), (0, 1.36, -3.2), (.34, 1.1, -3.1)], [.14, .13, .14], BRASS, 5, 4))
for i in range(9): x = -3.5 + 7 * i / 8; nm = f'f{i + 1}'; c = (x, TP(x) + .5 + .62 * (1 - abs(i - 4) / 9), 3.1); f.seg(nm, c); f.add(nm, ball(c, .36 + .03 * (4 - abs(i - 4)), W, sub=2), 'g') # nine lights along the top of the chair
[f.add('d1', mark(DIAM, (x, y, 4.08), rot(0, 180, 0), .62, BRASS)) for x, y in ((-2, -2.4), (2, -2.4), (0, 0), (-2, 2.4), (2, 2.4))]
for i in range(8):
    a = i / 8 * math.tau; c = Vector((math.sin(a) * 6.3, 1.4 * math.sin(i * 1.9) - .4, -math.cos(a) * 6.3)); adds(f, 'd2', piece(('pawn', 'bishop', 'pawn', 'rook', 'pawn', 'queen', 'pawn', 'rook')[i], tuple(c), 1.9, (IVORY, EBONY)[i % 2], None, 8, rot(14 * math.sin(i), 0, 14 * math.cos(i * 1.7))))
for a in (s, f): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((7.8, 5.6, 0)); f.to_scene((-6.6, 6.6, 0)); render(ROOT / 'assets/preview/souls_baize.png', (0, 9, -44), (0, 6.0, 0), lens=48, size=(1300, 820), ground=False)
for o in [o for o in bpy.data.objects if o.type in ('LIGHT', 'CAMERA')]: bpy.data.objects.remove(o)
render(ROOT / 'assets/preview/souls_baize_back.png', (6, 10, 44), (0, 6.0, 0), lens=48, size=(1300, 820), ground=False)
