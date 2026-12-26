"""The souls of Saltlick Observatory. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_salt.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from salt_kit import *
from salt_kit import _t
def fine(sh, cuts=1): bmesh.ops.subdivide_edges(sh.bm, edges=sh.bm.edges[:], cuts=cuts, use_grid_fill=True); return sh

# ---- the five creatures: a star that has been broken before, and mended. It opens along other lines this time
s = Asset('SoulMendedStar'); RS, KS, TS, ES, ODD = 6.3, .5, 2.3, .42, 1
O = [Vector((math.sin(i * math.pi / 5) * RS * (KS if i % 2 else 1), math.cos(i * math.pi / 5) * RS * (KS if i % 2 else 1), 0)) for i in range(10)]; F = []
for sg in (-1, 1):
    e = Vector((0, 0, sg * ES)); top = Vector((0, 0, sg * TS)); F += [[O[i] + e, O[(i + 1) % 10] + e, top] for i in range(10)]
F += [[O[i] - Vector((0, 0, ES)), O[(i + 1) % 10] - Vector((0, 0, ES)), O[(i + 1) % 10] + Vector((0, 0, ES)), O[i] + Vector((0, 0, ES))] for i in range(10)]
ST = surf(outward(F, (0, 0, 0)), W, 20)
def point_of(p): a = math.atan2(p[0], p[1]) % math.tau; return int(((a + math.pi / 5) % math.tau) / (math.tau / 5)), ((a + math.pi / 5) % (math.tau / 5)) / (math.tau / 5) - .5
def goldc(p, n, i):
    k, _ = point_of(p); r = math.hypot(p[0], p[1]); a = k * math.tau / 5; side = n[0] * math.cos(a) - n[1] * math.sin(a); lit = .5 - .36 * max(-1, min(1, side * 5)) * (1 if p[2] < 0 else -1) + .16 * n[1]
    a, b_ = ('#0c5c6c', '#7ce4d4') if k == ODD and r > 3.35 else ('#a8580c', '#ffd850'); return mix(rgb(a), rgb(b_), lit)
shatter(s, fine(ST, 2).bm, 17, 8, goldc, '#fff0b8', .98); s.seg('core', (0, 0, 0)); s.add('core', ball((0, 0, 0), (2.3, 2.3, 1.1), W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
zf = lambda x, y: (lambda r, k: TS - (TS - ES) * min(1, r / (RS * k)))(math.hypot(x, y), 1 - (1 - KS) * min(1, abs(point_of((x, y))[1]) * 2) ** .62) # height of its surface
ang = ODD * math.tau / 5; D_, S_ = Vector((math.sin(ang), math.cos(ang), 0)), Vector((math.cos(ang), -math.sin(ang), 0))
for sg in (-1, 1): # brass bands where the spare point has been put on, and staples along an old crack
    for q in (-1.05, 0, 1.05): a, b_ = D_ * 2.5 + S_ * q, D_ * 4.2 + S_ * q * .55; s.add('d1', bar(a + Vector((0, 0, sg * (zf(a.x, a.y) + .3))), b_ + Vector((0, 0, sg * (zf(b_.x, b_.y) + .3))), .42, BRSD, .3)); [s.add('d1', ball(tuple(v + Vector((0, 0, sg * (zf(v.x, v.y) + .5)))), .22, BRSL, None, 1), 'c') for v in (a, b_)]
    CR = [Vector(v) for v in ((-3.9, 1.35, 0), (-2.7, .5, 0), (-1.9, .75, 0), (-.9, -.45, 0), (-.2, -.3, 0), (.5, -1.6, 0), (1.3, -2.3, 0))]; s.add('d1', tube([v + Vector((0, 0, sg * (zf(v.x, v.y) + .22))) for v in CR], [.1, .15, .15, .1], '#5a2408', 4, 14, 1, (0, 1, .01)))
    for i in range(5): v = CR[i].lerp(CR[i + 1], .5); t_ = (CR[i + 1] - CR[i]).normalized(); w_ = Vector((-t_.y, t_.x, 0)) * .62; s.add('d1', bar(v - w_ + Vector((0, 0, sg * (zf(v.x, v.y) + .34))), v + w_ + Vector((0, 0, sg * (zf(v.x, v.y) + .34))), .2, BRSL, .2), 'c')
s.add('d1', ring(.62, .17, BRS, (0, 6.75, 0), rot(90, 0, 0), 12, 5), 'c'); s.add('d1', tube([(0, 7.2, 0), (.1, 8.2, .05), (-.05, 9.4, 0)], [.13] * 3, IVO, 5, 5, 1, V3)); 
for q in (1, -1): s.add('d1', tube([(0, 7.35, 0), (q * .7, 7.8, -.1), (q * 1.1, 7.35, -.15), (q * .5, 7.2, -.1), (0, 7.35, 0)], [.12] * 4, IVO, 5, 9, 1, V3)); s.add('d1', tube([(0, 7.3, 0), (q * .5, 6.9, -.7), (q * .8, 6.1, -1.0)], [.12, .11, .09], IVO, 5, 5, 1, V3))
for i in range(9): # nine small ones on threads, waiting for their turn
    x = -5.6 + 1.4 * i; y = -4.0 - 1.3 * (.5 + .5 * math.cos(i * 2.2)) - .9 * (1 - abs(x) / 5.6); z = -.9 if i % 2 else .7; r = .66 if i % 2 else .82; nm = f'f{i + 1}'; s.seg(nm, (x, y, z)); [s.add(nm, v, 'g') for v in fstar((x, y, z), r, rot(0, (i - 4) * 9, (i % 3 - 1) * 14), .36, .48, W, W, None)]
    top = min(-1.2, -1.9 + .1 * abs(x)) if abs(x) < 4 else .3 if abs(x) < 5 else 1.75; s.add('d1', rod((x, y + r * .9, z), (x, top, z * .6), .05, IVO, 3))
for x, y, z, r in ((-6.6, 3.8, .4, .5), (6.9, 4.4, -.5, .62), (6.2, -1.6, 1.2, .4), (-6.8, -1.2, -1.0, .44)): adds(s, 'd2', fstar((x, y, z), r, rot(0, x * 9, 12), .36, .46, STR, STRD, None)) # d2 goes round
resize(s, list(s.segs), .8, (0, 0, 0), (0, 1.25, 0))

# ---- The Great Telescopine: rolled up, but not asleep
t = Asset('SoulTelescopine'); RB = 3.5
def coat(p, n, i): c = mix(rgb('#4c2440'), rgb('#c0849c'), .5 + .42 * n[1] - .16 * n[2]); return mix(c, rgb('#f0c0ac'), .5 * smooth(-1.9, -3.2, p[2]) * smooth(1.2, -.6, p[1]))
shatter(t, fine(ball((0, 0, 0), (RB, RB * .94, RB), W, None, 2)).bm, 16, 4, coat, '#ffe2d4', .98); t.seg('core', (0, 0, 0)); t.add('core', ball((0, 0, 0), 2.1, W, sub=2, hard=10), 'g'); t.seg('d1', (0, 0, 0)); t.seg('d2', (0, 0, 0))
CO = [(PLUMD, IVO, PLUMD), (TEA, IVO, TEAD), (IVO, PLUMD, IVO), (PLUM, IVO, PLUM), (LEA, IVO, LEAD), (PLUM, IVO, PLUM), (IVO, PLUMD, IVO), (COR, IVO, CORD), (PLUMD, IVO, PLUMD)]
for i in range(9): # nine telescopes, and they shine when they have found something
    a = math.radians(-96 + 24 * i); d = Vector((math.sin(a), math.cos(a), -.1)).normalized(); o_ = Vector((0, .25, .9)); L = (7.6, 7.0)[i % 2] + (1.3 if i == 4 else 0); r1 = (.86, .72)[i % 2] + (.24 if i == 4 else 0); p0, p1 = o_ + d * 2.9, o_ + d * L; put(t, 'd1', scope(p0, p1, r1 * .55, r1, CO[i], 10, BRS, False, None)); nm = f'f{i + 1}'; c = p1 + d * .06; t.seg(nm, tuple(c)); t.add(nm, lathe([(.02, 0), (r1 * .98, 0), (r1 * .8, .16), (.02, .3)], W, 12, tuple(c), turn_to(d), 60), 'g')
for i in range(12): # shorter ones behind, looking the other way
    a = math.radians(-120 + 240 * i / 11); d = Vector((math.sin(a) * .8, math.cos(a) * .8, .75 + .3 * (i % 2))).normalized(); put(t, 'd1', scope(d * 3.1, d * (5.6 + .7 * (i % 3)), .3, .55, CO[(i * 2) % 9], 7, BRS, False, None))
for q_ in (1, -1):
    for i, (dy, L, r) in enumerate(((0, 3.3, .42), (-.34, 2.6, .36), (.2, 2.3, .3))): p = Vector((q_ * .45, -.75 + dy, -3.85 - .04 * i)); t.add('d1', tube([p, p + Vector((q_ * L * .36, -.42, -.12)), p + Vector((q_ * L * .74, -.42, .5)), p + Vector((q_ * L, .55 - .3 * i, 1.3))], [r * .8, r, r * .7, .03], (WOL, IVO)[i % 2], 8, 8, .75, V3)) # the moustache
    for i in range(4): p = Vector((q_ * (.65 + .42 * i), 1.75 + .1 * math.sin(i), -3.35 + .17 * i)); t.add('d1', tube([p + Vector((0, -.2, .1)), p + Vector((q_ * .2, .3, -.35)), p + Vector((q_ * .6, .8, -.2))], [.28, .3, .03], (IVO, WOL)[i % 2], 6, 5, .8, V3))
t.add('d1', ball((0, -.05, -3.85), (.72, .54, .5), INKN, None, 2), 'c'); [t.add('d1', box((x, -1.75, -3.55), (.52, .95, .3), _t('#c06c14', '#ffc454'), rot(-14, 0, 0), .08), 'c') for x in (-.28, .28)]
em = rot(0, 22, 0); e = Vector((-1.35, .95, -3.25)); t.add('d1', ball(tuple(e), (.66, .66, .42), _t('#c47c14', '#ffd45c'), em, 2), 'c'); t.add('d1', ball(tuple(e + em @ Vector((.04, -.02, -.25))), (.36, .4, .24), INKN, em, 2), 'c'); t.add('d1', ball(tuple(e + Vector((-.02, .32, -.02))), (.74, .46, .52), COAT if 'COAT' in globals() else PLUM, em, 2)); put(t, 'd1', scope((1.25, .9, -2.9), (1.55, .95, -5.0), .52, .8, (LEA, BRSL), 14, BRS, True, None))
for x, y, z, r in ((-8.6, 5.4, .4, .6), (8.9, 6.4, -.5, .75), (8.2, -2.6, 1.2, .5), (-8.8, -2.2, -1.0, .55)): adds(t, 'd2', fstar((x, y, z), r, rot(0, x * 9, 12), .36, .46, STR, STRD, None))
resize(t, list(t.segs), .8, (0, 0, 0), (0, -.6, 0))
for a in (s, t): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((8, 5, 0)); t.to_scene((-8, 5, 0)); render(ROOT / 'assets/preview/souls_salt.png', (0, 8, -46), (0, 5, 0), lens=46, size=(1300, 760), ground=False)
fresh(); s.to_scene((8, 5, 0)); t.to_scene((-8, 5, 0)); render(ROOT / 'assets/preview/souls_salt_back.png', (4, 14, 44), (0, 5, 0), lens=46, size=(1300, 760), ground=False)
