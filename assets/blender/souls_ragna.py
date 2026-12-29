"""The souls of Ragnarok. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
sh tools/blender.sh souls_ragna.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from ragna_kit import *
from ragna_kit import _t, _shape

# ---- the five creatures: a rune stone in chains. Nine signs, and each one that lights up is a link the fewer
s = Asset('SoulRunestone'); STO = _t('#3c5068', '#94acc0')
PRO = [(.02, -4.2), (2.5, -4.2), (2.75, -2.6), (2.6, 0), (2.2, 2.4), (1.5, 4.0), (.02, 4.9)]; ROT = rot(0, 22.5, 0)
shatter(s, lathe(PRO, W, 8, (0, 0, 0), ROT, 20).bm, 18, 4, lambda p, n, i: mix(STO(p, n), rgb('#1c2c44'), .14 * (i % 3)), '#8cf4e0', 1.0); s.seg('core', (0, 0, 0)); s.add('core', ball((0, -.4, 0), 1.8, W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
def face(x, y): r = lerp_list([2.75, 2.6, 2.2, 1.5], max(0, min(1, (y + 2.6) / 6.6))) * .93; return Vector((x, y, -r - .3 - .0 * x))
for i, (x, y, g) in enumerate(((0, 3.2, 5), (-.85, 1.6, 1), (.85, 1.6, 3), (-1.4, -.05, 4), (0, .05, 6), (1.4, -.05, 2), (-1.4, -1.8, 3), (0, -1.7, 7), (1.4, -1.8, 0))):
    nm = f'f{i + 1}'; s.seg(nm, tuple(face(x, y))); s.add(nm, rune(g, lambda a, b, x=x, y=y: face(x + a, y + b) + Vector((0, 0, .28 * max(0, abs(x + a) - 1.0))), .66, .17, .12, W, (0, 0, -1)), 'g')
# the chain goes round it twice and is broken in front
for y0, sl in ((2.35, .55), (-3.0, -.5)):
    P = [Vector((math.sin(a) * 3.35, y0 + sl * math.sin(a), -math.cos(a) * 3.35)) for a in [math.radians(x) for x in range(38, 323, 19)]]; adds(s, 'd1', chain_(P, 1.75, 1.15, .23, IRONL, 10, 5), 'c')
for q in (1, -1): adds(s, 'd1', chain_([(q * 2.1, 2.7 if q > 0 else 2.0, -2.7), (q * 2.7, 1.3, -3.1), (q * 2.9, .1, -3.0)], 1.5, 1.0, .2, IRON, 9, 4), 'c')
s.add('d1', rock((0, -4.7, 0), (8.6, 1.7, 7.6), _t('#28384c', '#6c8498'), 5, 24)); s.add('d1', ring(3.05, .3, GOLD, (0, -3.95, 0), rot(0, 22.5, 0), 8, 5), 'c')
for i in range(6): a = i / 6 * math.tau; s.add('d2', locks([(Vector((math.sin(a) * 6.4, -2.6 + 2.8 * (i % 2), math.cos(a) * 6.4)), (.25, 1, 0), (math.sin(a), 0, math.cos(a)), 2.3, .8, .1, 0, .3)], [P3('#4c5a78', '#c4d0e4', '#f0f4fa')]))
resize(s, list(s.segs), .86, (0, 0, 0), (0, .1, 0))

# ---- Fenrir: the sun, a moment before it is gone
t = Asset('SoulSunfang'); SUN_ = _t('#d05008', '#ffc43c', .4)
C0 = Vector((0, -.3, -2.6)); shatter(t, ball((0, 0, 0), 2.35, W, sub=3).bm, 18, 7, lambda p, n, i: mix(SUN_(p, n), rgb('#a83008'), .2 * (i % 3)), '#fff0b0', .8)
for nm in list(t.segs): t.segs[nm]['pivot'] = tuple(Vector(t.segs[nm]['pivot']) + C0); [setattr(v, 'co', v.co + B(C0)) for L in t.segs[nm]['mats'].values() for sh in L for v in sh.bm.verts]
for nm in t.segs:
    for L in t.segs[nm]['mats'].values():
        for sh in L: sh.color = (lambda p, n, f=sh.color: f(tuple(Vector(p) - C0), n))
t.seg('core', tuple(C0)); t.add('core', ball(tuple(C0), 1.45, W, sub=2, hard=10), 'g'); t.seg('d1', (0, 0, 0)); t.seg('d2', (0, 0, 0))
FLT = [lambda p, n, u: mix(rgb('#ffb428'), rgb('#e04c08'), smooth(.1, .8, u)), lambda p, n, u: mix(rgb('#f08010'), rgb('#a82808'), smooth(.1, .9, u))]
rnd = random.Random(8); t.add('d1', locks([(C0 + Vector((math.cos(a) * 1.95, math.sin(a) * 1.95, .3 + .5 * (i % 2))), (math.cos(a), math.sin(a) + .7, .15), (0, 0, -1), rnd.uniform(1.4, 2.5), 1.15, .1, i % 2, .4) for i, a in enumerate([k / 15 * math.tau for k in range(15)])], FLT)) # it burns, or it would be a ball
MASK, MASKD, CHK, GUM = _t('#34445e', '#8ca0b8'), _t('#182238', '#40526e'), _t('#8494a4', '#e4ecee'), _t('#3c1420', '#90343c'); IVO = _t('#a89c84', '#fbf4e0')
HM, HA, HS = rot(17, 0, 0), Vector((0, 2.35, .9)), .92; at_h = lambda sh: moved(sh, HM, HA, HS); H = lambda sh, mt='m': [t.add('d1', at_h(x), mt) for x in (sh, mirror(sh))]
t.add('d1', at_h(carved(WOLFH, [MASK, MASKD, CHK, GUM], lambda i, j: 3 if j == 4 else 2 if j == 3 or (j == 2 and i > 2) else 0 if j == 0 else 1, 22))); t.add('d1', at_h(ball((0, .7, -7.8), (.52, .4, .3), INK, None, 1)))
m = rot(0, -40, 0) @ rot(0, 0, 25); C = Vector((1.72, 1.72, -2.5)); H(plate([(-1.15, -.2), (-.2, -.56), (.9, -.36), (1.3, .26), (.1, .4), (-.7, .2)], .4, INK, m, tuple(C))); H(plate([(-.9, -.17), (-.14, -.42), (.74, -.26), (1.06, .18), (0, .18)], .4, '#f8a010', m, tuple(C + m @ Vector((0, 0, -.16)))), 'g'); H(tube([(.5, 1.85, -4.0), (1.35, 2.45, -2.9), (2.5, 3.1, -1.6), (3.5, 4.0, .4)], [.2, .62, .66, .08], MASK, 6, 9, .8, (0, 1, 0), 24))
H(plate([(-1.0, 0), (1.0, 0), (.1, 5.6)], .7, MASK, rot(4, -14, -22), (2.5, 2.7, .2), .5, 20)); H(plate([(-.6, .3), (.6, .3), (.08, 4.6)], .2, GUM, rot(4, -14, -22), (2.5, 2.75, -.25)))
for x, z, L in ((.3, -7.2, .8), (.88, -6.7, 2.3), (1.2, -5.5, 1.0), (1.45, -4.4, 1.1), (1.75, -3.4, 1.1)): H(tube([(x, -.3, z), (x + .05, -.35 - L * .5, z - .1), (x, -.35 - L, z)], [.36 if L > 2 else .28, .24, .02], IVO, 5, 3, 1, (0, 0, 1), 30))
JM = rot(-42, 0, 0); at_j = lambda sh: at_h(moved(sh, JM, (0, -.5, .2), 1, (0, -.5, .6))); J = lambda sh: [t.add('d1', at_j(x)) for x in (sh, mirror(sh))]; t.add('d1', at_j(carved(WOLFJ, [CHK, MASKD, GUM], lambda i, j: 2 if j == 0 else 1 if j == 1 else 0, 24)))
for x, z, L in ((.24, -6.7, .7), (.72, -6.25, 1.9), (1.0, -5.0, .9), (1.3, -3.8, .9)): J(tube([(x, -.7, z), (x + .05, -.6 + L * .5, z - .1), (x, -.6 + L, z)], [.32 if L > 1.5 else .25, .22, .02], IVO, 5, 3, 1, (0, 0, 1), 30))
FT = [P3('#566884', '#94a8bc', '#e8f0f4'), P3('#8090a4', '#c0ccd4', '#f4f8f8'), P3('#28344c', '#5c7090', '#b4c8d8')]
for k, (r_, L, z, n) in enumerate(((3.0, 3.0, .7, 17), (3.3, 3.8, 1.9, 19))): t.add('d1', locks([(Vector((math.cos(a) * r_, 2.6 + math.sin(a) * r_ * .95, z)), (math.cos(a), math.sin(a), .55), (0, 0, -1), L, 1.35, -.1, (1, 0, 0, 2)[(i + k * 3) % 4] if k == 0 else 2, .34) for i, a in enumerate([math.radians(-112 + 404 * (j + .5 * k) / n) for j in range(n)])], FT))
# his collar, with nine holes for nine lights
CC, CI = Vector((0, -4.0, .8)), rot(10, 0, 0); t.add('d1', moved(lathe([(3.9, -.75), (4.5, -.75), (4.7, -.45), (4.7, .45), (4.5, .75), (3.9, .75), (3.9, -.75)], IRON, 24, (0, 0, 0), None, 30), CI, CC), 'c'); [t.add('d1', ring(4.62, .16, GOLD, tuple(CC + CI @ Vector((0, y, 0))), CI, 24, 5), 'c') for y in (-.66, .66)]
for i, a in enumerate([(-1) ** k * 19 * ((k + 1) // 2) for k in range(9)]): c = CC + CI @ Vector((math.sin(math.radians(a)) * 4.95, 0, -math.cos(math.radians(a)) * 4.95)); nm = f'f{i + 1}'; t.seg(nm, tuple(c)); t.add(nm, ball(tuple(c), .58, W, None, 2), 'g')
for i in range(5): a = i / 5 * math.tau; t.add('d2', link(Vector((math.sin(a) * 7.4, 1.5 * math.sin(i * 2.4), math.cos(a) * 7.4)), rot(30 * i, 50 * i, 40), 2.6, 1.7, .34, IRONL, 12, 5, 1.0, (0.0, .72) if i % 2 else (0.0, 1.0)), 'c')
resize(t, list(t.segs), .84, (0, 0, 0), (0, -.1, .9))
for a in (s, t): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_ragna.png', (0, 9, -46), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
fresh(); s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_ragna_side.png', (-24, 14, -40), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
