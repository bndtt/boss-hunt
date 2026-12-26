"""The souls of After Hours. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_museum.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from museum_kit import *
from museum_kit import _t
def fine(sh, cuts=1): bmesh.ops.subdivide_edges(sh.bm, edges=sh.bm.edges[:], cuts=cuts, use_grid_fill=True); return sh

# ---- the five creatures: one drop of paint that has not decided yet what it wants to be, on the palette it came from
s = Asset('SoulPalette'); COLS = [('#1c2ca0', '#5484ff'), ('#b01450', '#ff5c94'), ('#c8500c', '#ffa038'), ('#c88c08', '#ffe054'), ('#0c7070', '#40d8c4')]; COLS = [(rgb(a), rgb(b_)) for a, b_ in COLS]
TWC = math.tau / 20; TW = lambda y: (y + 3.7) * .62 * TWC # its colours run round it in ten ribbons, and so do the edges of its skin: a corner knows by its normal to which ribbon it belongs
DR = lathe([(.02, -3.7), (1.5, -3.5), (2.7, -2.8), (3.5, -1.6), (3.75, -.3), (3.5, .9), (2.8, 2.0), (1.95, 2.9), (1.2, 3.8), (.62, 4.7), (.02, 5.3)], W, 20)
for v in DR.bm.verts: q = rot(0, -math.degrees(TW(R(v.co)[1])), 0) @ Vector(R(v.co)); v.co = B(q)
def lean(sh):
    for v in sh.bm.verts: q = Vector(R(v.co)); k = smooth(1.6, 5.3, q.y); v.co = B((q.x + 1.7 * k * k, q.y - .7 * k * k, q.z - .3 * k))
    return sh
def paintc(p, n, i): k = int(math.floor((math.atan2(n[2], n[0]) - TW(p[1])) / TWC)) // 2 % 5; lo, hi = COLS[k]; return mix(lo, hi, .5 + .4 * n[1] - .2 * n[2])
DP = fine(lean(DR)); [setattr(v, 'co', v.co * .84) for v in DP.bm.verts]; shatter(s, DP.bm, 15, 5, lambda p, n, i: paintc(tuple(x / .84 for x in p), n, i), '#fff2d0', .98); s.seg('core', (0, 0, 0)); s.add('core', ball((0, -.3, 0), (1.9, 2.1, 1.9), W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
PM = rot(-6, 8, 0); PC = Vector((-1.5, -.7, 3.3)); PW = lambda x, y, z=0: PC + PM @ Vector((x, y, z)); HO = [(math.cos(t) * 1.25 - 5.1, math.sin(t) * .95 - 3.2) for t in [i / 14 * math.tau for i in range(14)]]
OUT = soft([(-7.6, 1.2), (-6.2, 4.6), (-2.8, 6.9), (1.6, 7.2), (5.6, 5.6), (7.9, 2.0), (7.8, -2.2), (5.6, -5.4), (1.8, -6.6), (-1.6, -5.4), (-3.0, -4.7), (-4.6, -5.4), (-6.6, -4.8), (-7.7, -2.2)], 4)
for x in cut([OUT, HO], .7, grain('#9c5c24', '#f0bc74', .7), PM, tuple(PC), WODD): s.add('d1', x)
for i in range(9): # nine dabs along its edge, each waiting to be somebody's favourite colour
    t = math.radians(200 - 25.5 * i); x, y = math.cos(t) * 6.5, math.sin(t) * 5.5 + .5; c = PW(x, y, -.62); nm = f'f{i + 1}'; s.seg(nm, tuple(c)); q = random.Random(i); s.add(nm, lathe([(1.02, .22), (1.0, -.1), (.74, -.48), (.3, -.72), (.02, -.8 - .16 * (i % 2))], W, 9, tuple(c), PM @ rot(90, 0, 0), 60, lambda a, h, i=i: 1 + .14 * math.sin(3 * a + i)), 'g')
for i, (x, y, an, L, c) in enumerate(((-5.4, -3.2, 22, 13.0, ('#1c4ca8', '#64a8f8')), (-5.0, -3.0, 9, 12.0, ('#a81c40', '#ff6c84')), (-4.7, -3.4, -5, 10.6, ('#b87808', '#ffd850')))): # three brushes through the hole
    d = PM @ Vector((-math.sin(math.radians(an)), math.cos(math.radians(an)), .10 + .05 * i)).normalized(); p0 = PW(x, y, .4 + .7 * i) - d * 3.6; s.add('d1', rod(p0, p0 + d * L * .72, .2, WOD, 6, .34)); s.add('d1', rod(p0 + d * L * .72, p0 + d * L * .84, .42, GLDL, 8, .46), 'c'); s.add('d1', tube([p0 + d * L * .83, p0 + d * L * .92, p0 + d * L * 1.04], [.44, .66, .05], _t(*c), 8, 6, 1, V3))
for x, y, z, r, c in ((-7.0, 6.6, .4, .55, 0), (8.6, 5.6, -.5, .62, 1), (8.4, -5.4, 1.2, .48, 2), (-8.8, -1.0, -1.0, .5, 3)): s.add('d2', ball((x, y, z), r, lambda p, n, c=c: mix(*COLS[c], .5 + .45 * n[1]), None, 1, 80), 'c') # drops that go round
resize(s, list(s.segs), .8, (0, 0, 0), (.6, .2, 0))

# ---- Still Alive: dinner is served. Dinner has objections
t = Asset('SoulLobster'); LOB, LOBL, LOBD, BEL = _t('#7c0c14', '#f43c28', .46), _t('#b83018', '#ff8c50', .4), _t('#4c0c1c', '#a82430', .44), _t('#a84c30', '#ffc088', .4)
DM = lathe([(.02, -2.6), (3.9, -2.6), (4.1, -2.3), (3.95, -1.6), (3.8, -.4), (3.4, .9), (2.7, 1.95), (1.7, 2.7), (.7, 3.05), (.02, 3.1)], W, 24)
def silver(p, n, i): k = n[1] * .75 + .42 * math.sin(math.atan2(p[0], -p[2]) * 3 + .6) - .1 * n[2]; return mix(mix(rgb('#3c3c58'), rgb('#a8a8c0'), smooth(-.6, .1, k)), rgb('#fff6e4'), smooth(.25, .85, k))
shatter(t, fine(DM).bm, 16, 9, silver, '#ffe8d0', .98); t.seg('core', (0, 0, 0)); t.add('core', ball((0, -.2, 0), (2.4, 2.0, 2.4), W, sub=2, hard=10), 'g'); t.seg('d1', (0, 0, 0)); t.seg('d2', (0, 0, 0))
SILC = lambda p, n: silver(p, n, 0)
t.add('d1', lathe([(.02, -3.3), (3.0, -3.3), (5.2, -3.0), (6.1, -2.55), (6.2, -2.7), (5.2, -3.3), (3.0, -3.7), (.02, -3.7)], SILC, 26, wob=lambda a, h: 1 + .03 * abs(math.sin(a * 6))), 'c') # the dish
t.add('d1', lathe([(.02, 3.5), (.3, 3.5), (.34, 3.9), (.75, 4.3), (.75, 4.75), (.3, 5.1), (.02, 5.1)], GLDL, 12), 'c') # its knob: the only thing on the lid that stays
for q in (1, -1): # the claws hold on to the lid from both sides
    A0 = Vector((q * 5.0, -.6, 2.6)); t.add('d1', tube([(q * 3.6, -1.6, 4.0), (q * 5.6, -1.7, 3.0), tuple(A0 + Vector((q * .9, .2, -1.6)))], [1.1, 1.2, .9], LOB, 9, 6, 1, V3), 'c'); C0 = A0 + Vector((q * .8, .2, -1.7)); t.add('d1', ball(tuple(C0), 1.15, LOBD, None, 2), 'c'); k = 1.12 if q > 0 else .95; X = lambda x, y, z=0: C0 + Vector((q * x * k, y * k, z * k))
    t.add('d1', blob([ball(tuple(X(.5, 2.3, -.8)), (1.55 * k, 2.3 * k, 1.15 * k), LOB, rot(0, 0, q * 6), 3), tube([X(.9, 3.6, -1.0), X(.9, 5.4, -1.7), X(-.4, 6.9, -2.3), X(-1.9, 7.3, -2.5)], [1.15 * k, 1.0 * k, .72 * k, .08], LOB, 10, 7, .8, V3)], .18, 620, 2, .4), 'c')
    t.add('d1', blob([tube([X(-.7, 3.5, -1.1), X(-1.3, 4.6, -1.8), X(-1.9, 5.5, -2.3), X(-3.0, 5.9, -2.5)], [.72 * k, .74 * k, .55 * k, .07], LOB, 9, 7, .8, V3)], .16, 300, 1, .4), 'c')
    for i in range(3): t.add('d1', tube([X(1.8 - .1 * i, 1.2 + 1.3 * i, -.8), X(2.4 - .1 * i, 1.6 + 1.35 * i, -.8), X(2.9 - .1 * i, 2.1 + 1.4 * i, -.7)], [.42, .28, .03], LOBL, 6, 4), 'c')
    e = Vector((q * 1.75, 4.9, .9)); t.add('d1', tube([(q * 1.2, 2.6, 2.6), tuple(e + Vector((-q * .1, -.4, .3)))], [.6, .55], LOBD, 8, 2, 1, (1, 0, 0)), 'c'); t.add('d1', ball(tuple(e), 1.12, INKB, None, 2), 'c'); t.add('d1', ball(tuple(e + Vector((q * .26, .42, -.96))), .26, '#ffffff', None, 1)); t.add('d1', blob([ball(tuple(e + Vector((0, .55, .14))), (1.3, .85, 1.18), LOB, rot(-10, 0, q * 14), 3)], .16, 200, 0), 'c') # his eyes look over it
    t.add('d1', tube([(q * .9, 3.4, 2.6), (q * 3.2, 6.4, 1.6), (q * 6.6, 8.6, 1.4), (q * 9.4, 7.6, 2.0), (q * 10.4, 4.6, 2.4)], [.34, .28, .22, .16, .04], LOBL, 6, 14, 1, V3), 'c')
t.add('d1', ball((0, 2.2, 3.4), (2.6, 2.2, 1.6), LOB, None, 3), 'c')
# an oval frame, as portraits have them, with a lamp for each of the nine
RX, RY, ZR = 7.6, 7.0, 6.4; OV = lambda a, k=1.0, z=0.0: Vector((math.sin(a) * RX * k, math.cos(a) * RY * k + .6, ZR + z))
for r0, w_, h, c in ((1.0, .62, .55, GLD), (.93, .3, .75, GLDL), (1.085, .34, .6, GLDL)): # three mouldings in one
    sh = ring(1, .1, c, (0, 0, 0), rot(90, 0, 0), 40, 6)
    for v in sh.bm.verts: q = Vector(R(v.co)); a = math.atan2(q.x, q.y); k = math.hypot(q.x, q.y) - 1; v.co = B(OV(a, r0) + Vector((math.sin(a), math.cos(a), 0)) * k * 10 * w_ + Vector((0, 0, q.z * 10 * h)))
    t.add('d1', sh)
for z, to, c in ((.1, -1, '#30202c'), (.3, 1, CANVD)): t.add('d1', surf([facing([OV(i / 28 * math.tau, .95, z), OV((i + 1) / 28 * math.tau, .95, z), Vector((0, .6, ZR + z))], (0, 0, to)) for i in range(28)], c, 60))
t.add('d1', shell(OV(0, 1.02, -.3), (0, 1, 0), (0, 0, -1), 2.2, GLDL, 7, 100)); t.add('d1', shell(OV(math.pi, 1.02, -.3), (0, -1, 0), (0, 0, -1), 1.6, GLDL, 7, 100))
for q in (1, -1):
    for a0 in (.55, 1.25, 1.95, 2.6): a = a0 * q; t.add('d1', acanthus(OV(a, 1.0, -.5), (math.cos(a) * q, -math.sin(a) * q, 0), (0, 0, -1), 3.0, .62, GLDL if a0 in (.55, 1.95) else GLD))
for i in range(9): a = math.radians(-128 + 32 * i); c = OV(a, 1.2, -.7); nm = f'f{i + 1}'; t.seg(nm, tuple(c)); t.add(nm, ball(tuple(c), .8 if i != 4 else .95, W, None, 2), 'g'); t.add('d1', rod(OV(a, 1.05, -.4), OV(a, 1.16, -.6), .34, GLDL, 6, .5))
for x, y, z, r, c in ((-9.2, 1.0, .4, .7, ('#5c1c6c', '#c07ce0')), (9.6, -2.6, -.5, .75, ('#b87808', '#ffe440')), (7.8, 8.6, 1.2, .6, ('#5c1c6c', '#c07ce0')), (-8.6, -5.2, -1.0, .65, ('#b03c1c', '#ffb060'))): t.add('d2', ball((x, y, z), r, _t(*c), None, 1, 80), 'c') # some fruit
resize(t, list(t.segs), .8, (0, 0, 0), (0, -.6, 0))
for a in (s, t): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((8, 5, 0)); t.to_scene((-8, 5, 0)); render(ROOT / 'assets/preview/souls_museum.png', (0, 8, -46), (0, 5, 0), lens=46, size=(1300, 760), ground=False)
fresh(); s.to_scene((8, 5, 0)); t.to_scene((-8, 5, 0)); render(ROOT / 'assets/preview/souls_museum_back.png', (4, 14, 44), (0, 5, 0), lens=46, size=(1300, 760), ground=False)
