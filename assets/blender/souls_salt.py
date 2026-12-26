"""The souls of Saltlick Observatory. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_salt.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from salt_kit import *
from salt_kit import _t
def fine(sh, cuts=1): bmesh.ops.subdivide_edges(sh.bm, edges=sh.bm.edges[:], cuts=cuts, use_grid_fill=True); return sh

# ---- the five creatures: a comet that has come down too often. Plump as a cushion, turned away and tilted, its long mended tail far
# outside the rune circle: a flat star in front of that circle would be a pentagram
s = Asset('SoulMendedStar'); RS, TS, SM = 4.1, 2.2, rot(8, 24, 14)
def plump(k=1.0): # five soft lobes instead of five points
    sh = ball((0, 0, 0), 1, W, None, 3)
    for v in sh.bm.verts:
        q = Vector(R(v.co)); a = math.atan2(q.x, q.y); w = .5 + .5 * math.cos(5 * a); f = .66 + .34 * w ** .8; r = math.hypot(q.x, q.y); v.co = B(SM @ Vector((q.x * f * RS * k, q.y * f * RS * k, q.z * TS * k * (1 - .32 * r * r))))
    return sh
ST = plump(); STT = tree_of(ST); SF, SX, SY = SM @ Vector((0, 0, -1)), SM @ Vector((1, 0, 0)), SM @ Vector((0, 1, 0))
def goldc(p, n, i): q = SM.inverted() @ Vector(p); odd = q.x > 0 and abs(math.atan2(q.x, q.y) - math.tau / 5) < math.pi / 5 and math.hypot(q.x, q.y) > 1.9; lit = .5 + .42 * n[1] - .16 * n[2]; return mix(rgb('#0c6070' if odd else '#b0600c'), rgb('#84e8d8' if odd else '#ffdc5c'), lit)
shatter(s, ST.bm, 16, 8, goldc, '#fff0b8', .98); s.seg('core', (0, 0, 0)); s.add('core', ball((0, 0, 0), (1.9, 1.9, 1.5), W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
class Front: # paint on the side that looks at you
    at = Vector((0, 0, 0)); d, u, v = -SF, SX, SY
    hit = Look.hit
FL = Front(); on = lambda outline, col, lift=.36: s.add('d1', paint(outline, FL, STT, col, lift, .8))
def plaster(x, y, turn, k=1.0, col=COR): # a sticking plaster with a pad and four holes
    c, d = math.cos(math.radians(turn)), math.sin(math.radians(turn)); T = lambda O: [(x + (a * c - b * d) * k, y + (a * d + b * c) * k) for a, b in O]; E = [(math.cos(t) * .42 + (.85 if math.cos(t) > 0 else -.85), math.sin(t) * .42) for t in [i / 12 * math.tau + .13 for i in range(12)]]
    on(T(E), col); on(T([(-.4, -.36), (.4, -.36), (.4, .36), (-.4, .36)]), IVO, .5)
plaster(-.75, .95, -28); plaster(1.0, -1.35, 24, .9, IVO)
CR = [(-2.3, -.5), (-1.5, -.75), (-.9, -.4), (-.1, -.7), (.6, -.2), (1.5, -.3)]; s.add('d1', stroke(CR, [.05, .13, .16, .13, .05], FL, STT, '#5a2408', .34, 10))
for i in range(4): x, y = (CR[i][0] + CR[i + 1][0]) / 2, (CR[i][1] + CR[i + 1][1]) / 2; on([(x - .1, y - .5), (x + .1, y - .5), (x + .1, y + .5), (x - .1, y + .5)], BRSL, .46)
# the tail: three strands, patched where it tore off
TD = Vector((.74, .66, .12)).normalized(); TN = Vector((-.66, .74, 0)).normalized(); AX = [TD * u + TN * (.10 * u * math.sin(u * .52)) for u in (1.6, 4.2, 6.8, 9.4, 12.0)]
for q, c, r0, u1, dz in ((0, STR, 1.7, 1.0, 1.5), (1.45, COR, 1.15, .84, 1.8), (-1.5, TEA, 1.2, .76, 1.8)):
    P = [v * (u1 if i else 1) + TN * q * (.62 + .3 * i / 4) + Vector((0, 0, dz)) for i, v in enumerate(AX)]; s.add('d1', tube(P, [r0, r0 * .98, r0 * .8, r0 * .5, .04], c, 9, 14, .5, (0, 0, 1)), 'c')
for u, w, c, tz in ((5.0, 2.1, PLUM, -8), (7.9, 1.5, IVO, 10)): # the patches run across it
    c0 = TD * u + TN * (.10 * u * math.sin(u * .52)) + Vector((0, 0, 1.4)); m = rot(0, 0, math.degrees(math.atan2(TD.y, TD.x)) + tz); s.add('d1', box(tuple(c0 + Vector((0, 0, -.62))), (1.15, w * 1.75, .3), c, m, .1))
    for k in (-1, 1):
        for j in range(4): p = c0 + m @ Vector((k * .58, (j - 1.5) * w * .42, -.76)); s.add('d1', bar(p - m @ Vector((.3, 0, 0)), p + m @ Vector((.3, 0, 0)), .14, BRSL, .12))
s.add('d1', ring(.5, .15, BRS, tuple(SY * 3.95 + Vector((0, .3, 0))), rot(90, 24, 14), 12, 5), 'c') # its bow
KN = SY * 3.95 + Vector((-.15, .85, -.1))
for q in (1, -1): s.add('d1', tube([KN, KN + Vector((q * .8, .7, -.1)), KN + Vector((q * 1.6, .45, -.15)), KN + Vector((q * 1.3, -.25, -.15)), KN], [.16, .34, .4, .3, .14], COR, 6, 10, .5, V3)); s.add('d1', tube([KN, KN + Vector((q * .5, -.5, -.6)), KN + Vector((q * 1.0, -1.5, -.8))], [.14, .26, .2], CORD, 6, 5, .5, V3))
s.add('d1', ball(tuple(KN), (.34, .34, .3), CORD, None, 1))
for i in range(9): # nine sparks that it scatters behind it
    u = 3.6 + 1.12 * i; sd = (1, -1)[i % 2] * (2.75 - .11 * i); c = TD * u + TN * (sd + .10 * u * math.sin(u * .52)) + Vector((0, 0, -.5)); nm = f'f{i + 1}'; s.seg(nm, tuple(c)); s.add(nm, octa(tuple(c), .56 if i % 2 else .68, W, 1.5), 'g')
for x, y, z, r in ((-5.6, 3.4, .4, .5), (4.4, -4.2, -.5, .6), (-4.6, -3.6, 1.2, .42)): s.add('d2', octa((x, y, z), r, STR, 1.4))
resize(s, list(s.segs), .86, (0, 0, 0), (-1.6, -.5, 0))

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
