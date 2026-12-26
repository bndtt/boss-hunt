"""The souls of the Hedge Fund. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_hedge.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from hedge_kit import *
from hedge_kit import _t, _shape

# ---- the five creatures: the best tree of the orangery. Nine oranges, and it has counted them
s = Asset('SoulOrangery'); CR = Vector((0, 1.9, 0))
shatter(s, ball(tuple(CR), 3.5, W, None, 3).bm, 17, 6, lambda p, n, i: mix(BOXG.base(p, n), rgb('#2c6018'), .14 * (i % 3)), '#ffe8a0', 1.0); s.seg('core', tuple(CR)); s.add('core', ball(tuple(CR), 2.2, W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
q = random.Random(4); cage = ball(tuple(CR), 3.78, W, None, 3); SHD = [(nm, Vector(g['pivot'])) for nm, g in s.segs.items() if nm[0] == 's']
for i, (nm, c) in enumerate(SHD): # every piece of the crown takes its own leaves along
    own = lambda p, nm=nm: min(SHD, key=lambda x: (x[1] - Vector(p)).length)[0] == nm; s.add(nm, leaves(cage, 27, .95, BOXG, i, 0, (8, 45), .4, own)); s.add(nm, leaves(cage, 7, 1.05, IVY, i + 50, 0, (8, 40), .4, own))
s.add('d1', tube([(0, -4.4, 0), (.16, -3.4, 0), (-.05, -2.2, 0), (0, -1.4, 0)], [.62, .44, .42, .6], BARK, 9, 6, 1, V3))
TW_ = 2.35; tub = box((0, -5.9, 0), (TW_ * 2, 3.2, TW_ * 2), MARB, None, 0, .9); s.add('d1', tub); s.add('d1', box((0, -4.36, 0), (TW_ * 1.66, .2, TW_ * 1.66), SOIL))
for y, w, h in ((-7.45, TW_ * 1.12, .42), (-4.4, TW_ * 1.0, .4)):
    for a in range(4): m = rot(0, a * 90, 0); s.add('d1', box(tuple(m @ Vector((0, y, -w + .16))), (w * 2, h, .42), MARBL, m, .06))
for x in (1, -1):
    for z in (1, -1): s.add('d1', box((x * TW_ * 1.0, -5.9, z * TW_ * 1.0), (.56, 3.6, .56), MARBL, None, .06)); s.add('d1', lathe([(.02, 0), (.34, 0), (.2, .16), (.42, .5), (.3, .86), (.02, 1.0)], GILD, 9, (x * TW_, -4.15, z * TW_), None, 40), 'c')
for a in range(4): # a rose on every side of the tub
    m = rot(0, a * 90, 0); s.add('d1', rose(tuple(m @ Vector((0, -5.9, -2.42))), .98, m @ Vector((0, 0, -1)), (ROSC, ROSL)[a % 2], 4)); [s.add('d1', ball(tuple(m @ Vector((q_ * 1.42, -5.9, -2.3))), (.3, .3, .12), GILD, m, 1), 'c') for q_ in (1, -1)]
ORA = [(0, .05), (-.52, .5), (.55, .42), (-.86, -.12), (.88, -.2), (-.42, -.56), (.36, -.62), (.0, .82), (.02, -.28)]
for i, (x, y) in enumerate(ORA): # low down first, the topmost last
    d = Vector((x, y, -math.sqrt(max(.05, 1 - x * x - y * y)))).normalized(); c = CR + d * 4.0; nm = f'f{i + 1}'; s.seg(nm, tuple(c)); s.add(nm, ball(tuple(c), .62, W, None, 2), 'g'); s.add('d1', lathe([(.7, -.28), (.74, .05), (.5, .3), (.02, .34)], _t('#c05408', '#ff9c30'), 9, tuple(c + d * -.36), turn_to(-d), 50)); s.add('d1', lathe([(.02, 0), (.2, .02), (.16, .1), (.02, .12)], IVY.base, 6, tuple(c + Vector((0, .6, 0))), None, 30))
    for k in (-1, 1): s.add('d1', plate([(0, 0), (.24, .4), (0, .95), (-.24, .4)], .07, IVY.tips[1], turn_to(Vector((k * .8, .55, d.z * .5))), tuple(c + Vector((0, .55, 0)) - d * .1), .4))
for i in range(6): a = i / 6 * math.tau; c = Vector((math.sin(a) * 6.3, -2.4 + 1.6 * (i % 2), math.cos(a) * 6.3)); s.add('d2', rose(tuple(c), .62, Vector((math.sin(a), .5, math.cos(a))), (ROSW, ROSC, ROSL)[i % 3], 4))
resize(s, list(s.segs), .84, (0, 0, 0), (0, .5, 0))

# ---- the Dead End: a maze without an edge. It has a way in, and a key, and that is all it has
t = Asset('SoulMaze')
shatter(t, ball((0, 0, 0), 3.5, W, None, 3).bm, 18, 9, lambda p, n, i: mix(YEW.base(p, n), rgb('#0c3c34'), .16 * (i % 3)), '#ffe8a0', .98); t.seg('core', (0, 0, 0)); t.add('core', ball((0, 0, 0), 2.3, W, sub=2, hard=10), 'g'); t.seg('d1', (0, 0, 0)); t.seg('d2', (0, 0, 0))
SHB = Vector((3.2, -.6, .4)); WMS = rot(-6, -14, 0); LO, HI, NF = -24, 80, 4
def Rm(a): return lerp_list([4.1, 5.6, 6.0, 5.4, 4.2], (a - LO) / (HI - LO))
def pl(a, u): v = ((a - LO) / (HI - LO) * NF) % 1; r = Rm(a) * u * ((.93 + .1 * math.sqrt(max(0, 1 - (2 * v - 1) ** 2))) if u > .9 else 1); return (math.cos(math.radians(a)) * r, math.sin(math.radians(a)) * r)
M = lambda x, y, z: SHB + WMS @ Vector((x, y, z)); rim_ = [pl(LO + (HI - LO) * j / 20, 1) for j in range(21)]; ARC = lambda a, b, u: [pl(a + (b - a) * j / 4, u) for j in range(5)]; an = lambda i: LO + (HI - LO) * i / NF
WL = [(rim_, .55)] + [([pl(e, u) for u in (.1, .5, 1)], .5) for e in (LO, HI)] + [(ARC(an(0), an(2), .42), .4), (ARC(an(3), an(4), .42), .4), (ARC(an(1), an(3), .7), .4), ([pl(an(1), .7), pl(an(1), .97)], .4), ([pl(an(2), .42), pl(an(2), .7)], .4), ([pl(an(3), .42), pl(an(3), .7)], .4), (ARC(an(3) + 6, an(4), .72), .4)]
for i, (pts, w) in enumerate(WL): wl = wall(M, pts, w, .2, -.85); t.add('d1', wl); t.add('d1', mirror(wl)); lv = leaves(wl, 26 if i == 0 else 9, .5, MAZE, i, .9); t.add('d1', lv); t.add('d1', mirror(lv))
F_ = [[M(*pl(LO + (HI - LO) * (i + a) / 8, .1 + .86 * b / 2), 0) for a, b in ((0, 0), (0, 2), (1, 2), (1, 0))] for i in range(8)]; nz = WMS @ Vector((0, 0, 1)); ori = lambda F, d: [f if (f[1] - f[0]).cross(f[2] - f[0]).dot(d) > 0 else f[::-1] for f in F]
for sh in (surf(ori(F_, -nz), _t('#c4a884', '#fff0d0', .3), 60), surf(ori([[v + nz * .5 for v in f] for f in F_], nz), YEW.base, 60)): t.add('d1', sh); t.add('d1', mirror(sh))
# nine lamps: one at the end of every feather, one in the crown
k = 0
for i in range(4):
    for q_ in (-1, 1): k += 1; x, y = pl(an(i + .5), 1); c = M(x * 1.07, y * 1.07, -.2); c = Vector((q_ * c.x, c.y, c.z)); nm = f'f{k}'; t.seg(nm, tuple(c)); t.add(nm, ball(tuple(c), .6, W, None, 2), 'g'); t.add('d1', ring(.62, .15, GILD, tuple(c), rot(90, 0, 0), 14, 5), 'c')
t.seg('f9', (0, 5.0, 0)); t.add('f9', ball((0, 5.0, 0), .85, W, None, 2), 'g')
CRN = lathe([(1.75, 3.0), (1.95, 3.05), (1.95, 3.7), (1.75, 3.8), (1.6, 3.7), (1.6, 3.05), (1.75, 3.0)], GILD, 20, (0, 0, 0), None, 30); t.add('d1', CRN, 'c')
for i in range(8): a = (i + .5) / 8 * math.tau; m = rot(0, -math.degrees(a) - 90 + 180, 0); c = Vector((math.cos(a) * 1.82, 3.7, math.sin(a) * 1.82)); t.add('d1', plate([(-.5, 0), (.5, 0), (0, 1.35)], .2, GILD, m, tuple(c)), 'c'); t.add('d1', ball(tuple(c + Vector((0, 1.45, 0))), .26, CORAL if i % 2 else MARBL, None, 1), 'c')
# the key hangs in front, the talons hold it from below
t.add('d1', ring(.92, .24, GILD, (0, 1.35, -4.0), rot(90, 0, 0), 18, 6), 'c'); t.add('d1', rod((0, .45, -4.0), (0, -2.7, -4.0), .27, GILD, 8), 'c'); [t.add('d1', box((-w / 2 - .1, y, -4.0), (w, .5, .34), GILD, None, .06), 'c') for y, w in ((-1.5, 1.0), (-2.4, 1.35))]
for i in range(5):
    a = math.radians(i * 72 + 36); o_ = Vector((math.sin(a), 0, -math.cos(a))); P = [o_ * .5 + Vector((0, -5.3, 0)), o_ * 2.9 + Vector((0, -4.8, 0)), o_ * 3.9 + Vector((0, -2.9, 0))]; t.add('d1', tube(P, [.8, .7, .52], GILD, 8, 7, 1, (.1, 0, .1) if False else V3), 'c'); t.add('d1', tube([P[2] - Vector((0, .15, 0)), o_ * 4.05 + Vector((0, -2.0, 0)), o_ * 3.5 + Vector((0, -.9, 0))], [.5, .36, .04], MARBL, 7, 4))
t.add('d1', lathe([(.02, -7.3), (2.3, -7.3), (2.5, -6.9), (1.7, -6.5), (1.05, -6.0), (1.0, -5.2), (.02, -4.9)], MARB, 14, (0, 0, 0), None, 32)); t.add('d1', ring(1.35, .2, GILD, (0, -6.3, 0), None, 14, 5), 'c')
for i in range(6): a = i / 6 * math.tau; c = Vector((math.sin(a) * 6.9, -4.0 + 1.0 * (i % 2), math.cos(a) * 6.9)); t.add('d2', rose(tuple(c), .66, Vector((math.sin(a), .5, math.cos(a))), (ROSC, ROSL)[i % 2], 4))
resize(t, list(t.segs), .82, (0, 0, 0), (0, .3, 0))
for a in (s, t): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((8.5, 5, 0)); t.to_scene((-7, 5, 0)); render(ROOT / 'assets/preview/souls_hedge.png', (0, 8, -46), (0, 5, 0), lens=46, size=(1300, 760), ground=False)
fresh(); s.to_scene((8.5, 5, 0)); t.to_scene((-7, 5, 0)); render(ROOT / 'assets/preview/souls_hedge_back.png', (-14, 14, 42), (0, 5, 0), lens=46, size=(1300, 760), ground=False)
