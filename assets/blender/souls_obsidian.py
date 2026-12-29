"""The souls of the Obsidian Temple. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
sh tools/blender.sh souls_obsidian.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from obsidian_kit import *
from obsidian_kit import _t, _shape
from chart_kit import resize
from ragna_kit import moved

# ---- the five creatures: a drop of black glass, still hot inside, before a crown of nine feathers. Every feather knows one of the nine lights
s = Asset('SoulPlumeglass'); D = lambda *T, mt='m': one(s, 'd1', *T, mt=mt); GLS = obsidian('#10141e', '#38434c', '#7cd0b4', '#9068e0', 1.1)
shatter(s, lathe([(.02, -4.6), (1.0, -3.7), (2.15, -2.0), (2.6, -.3), (2.2, 1.3), (1.2, 2.5), (.02, 3.2)], W, 9, (0, 0, -.2), None, 10).bm, 17, 6, lambda p, n, i: mix(GLS(p, n), rgb('#5c4c9c'), .10 * (i % 3)), '#ffe0b0', 1.0)
s.seg('core', (0, -.4, -.2)); s.add('core', ball((0, -.4, -.2), (1.45, 2.3, 1.45), W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
KN = (QUETZ, TURQ, RUBY, AMETH, SUNF)
for i in range(9):
    a = math.radians(-100 + 25 * i); d = Vector((math.sin(a), math.cos(a), .10)); L = 7.4 + 1.5 * math.cos(a); p = Vector((0, -.7, 1.7)) + d * 1.5; q = KN[(0, 1, 2, 3, 4, 3, 2, 1, 0)[i]]
    D(plume(p, d, L, 2.9, (0, 0, -1), (q[0], q[1], GOLDL), .1, .05, ((.18, 0), (.66, .3), (1.0, .66), (.72, .88), (0, 1)), .16)); c = p + d * L * .70 + Vector((0, 0, -.42)); m = turn_to((0, 0, -1), d)
    D(lathe([(.02, 0), (.86, 0), (.80, .2), (.02, .2)], GOLDL, 8, tuple(c), m, 25)); nm = f'f{i + 1}'; s.seg(nm, tuple(c)); s.add(nm, lathe([(.56, .16), (.5, .42), (.02, .66)], W, 8, tuple(c), m, 40), 'g')
for i in range(8): a = math.radians(-88 + 25.14 * i); d = Vector((math.sin(a), math.cos(a), .02)); q = KN[(1, 2, 4, 0, 0, 4, 2, 1)[i]]; D(plume(Vector((0, -.7, 1.1)) + d * 1.4, d, 4.6, 2.1, (0, 0, -1), (q[0], q[1], SHELL), .08, .04, ((.2, 0), (.8, .3), (1.0, .66), (.7, .88), (0, 1)), .16))
# gold claws hold the drop, and a jade hangs from it
for q in (1, -1):
    for x0, y1, z_ in ((3.1, 1.9, -1.5), (3.5, -.4, .9)): D(tube([(0, -5.2, -.1), (q * x0 * .62, -4.0, z_ * .7), (q * x0, -1.7, z_), (q * x0 * .86, y1, z_ * 1.05)], [.42, .44, .36, .05], GOLD, 6, 9))
D(tube([(0, -5.2, -.1), (0, -4.1, -2.0), (0, -2.0, -3.1), (0, -.2, -3.0)], [.42, .46, .38, .05], GOLDL, 6, 9), lathe([(.02, -6.0), (.7, -5.7), (.9, -5.1), (.5, -4.6), (.02, -4.5)], GOLD, 9, (0, 0, -.1), None, 30), flint([(0, -5.9, -.1), (0, -7.0, -.1), (0, -8.3, -.1)], [.45, .72, .04], (0, 0, -1), .34, 3, 3, (JADE, JADEL)))
for q in (1, -1): D(ball((q * 1.4, -5.6, -.2), .36, GOLDL, None, 1), flint([(q * 1.45, -5.9, -.2), (q * 1.6, -6.7, -.2), (q * 1.75, -7.5, -.2)], [.3, .5, .04], (0, 0, -1), .24, 2, 5, (TILES[4], JADEL)), tube([(0, -5.2, -.1), (q * .8, -5.7, -.2), (q * 1.4, -5.5, -.2)], [.13, .13], GOLD, 4, 4))
for i in range(6): a = i / 6 * math.tau; p = Vector((math.sin(a) * 6.9, -1.0 + 2.6 * math.sin(i * 2.4), -math.cos(a) * 6.9)); one(s, 'd2', flint([p, p + Vector((.3, 1.1, 0)), p + Vector((0, 2.3, 0))], [.05, .62, .05], (math.sin(a), 0, -math.cos(a)), .24, 3, i, (OBSL, GEDGE)), mt='c')

# ---- Worldbearer: the eye under which a city was built, and the city on its brow. Wherever it looks, a fire is lit on the steps
t = Asset('SoulFirstShore'); D = lambda *T, mt='m': one(t, 'd1', *T, mt=mt); EB = _t('#a83c04', '#f8b83c')
def iris(p, n, i):
    r = math.hypot(p[0], p[1] + 1.2); a = math.atan2(p[1] + 1.2, p[0]); w = .5 + .5 * math.sin(a * 13 + 2 * math.sin(a * 5))
    if p[2] > -1.0: return mix(rgb('#3c1408'), rgb('#7c300c'), .5 + .5 * n[1])
    return mix(mix(rgb('#ffd458'), rgb('#e8780c'), smooth(.6, 2.3, r)), mix(rgb('#a83404'), rgb('#5c1804'), smooth(2.2, 3.1, r)), smooth(1.5, 2.8, r + .5 * w))
bm = lathe([(.02, -3.25), (1.1, -3.05), (2.05, -2.5), (2.8, -1.6), (3.2, -.5), (3.2, .5), (2.8, 1.6), (2.05, 2.5), (1.1, 3.05), (.02, 3.25)], W, 28, (0, -1.2, 0), rot(90, 0, 0), 40).bm; shatter(t, bm, 18, 4, iris, '#fff0c0', 1.0)
t.seg('core', (0, -1.2, 0)); t.add('core', ball((0, -1.2, 0), 2.0, W, sub=2, hard=10), 'g'); t.seg('d1', (0, 0, 0)); t.seg('d2', (0, 0, 0)); HID, HIDD, HIDL = _t('#3c2c2c', '#a08468'), _t('#241a1e', '#6c5648'), _t('#5c4844', '#c4a884')
D(plate([(-.3, -2.3), (.3, -2.3), (.62, 0), (.3, 2.3), (-.3, 2.3), (-.62, 0)], .3, INK, None, (0, -1.2, -3.5), .3))
# lids of old hide, a gold rim, and lashes of black glass
O_ = lambda a, r, z: (math.cos(a) * r * 1.0, -1.2 + math.sin(a) * r * .88, z); lidr = lambda a: 3.5 + .5 * abs(math.cos(a)) ** 3
for lo, hi, sd in ((8, 172, 2), (188, 352, 3)):
    A_ = [math.radians(lo + (hi - lo) * j / 8) for j in range(9)]; R_ = [[O_(a, lidr(a) * k, z) for a in A_] for k, z in ((.80, -2.75), (1.10, -2.3), (1.36, -.7), (1.38, 1.4))]
    D(mosaic(R_, (0, -1.2, 1.5), 5, 13, (HID, HIDL, HID, HIDD), HIDD, .05, .16, sd)); D(tube([O_(a, lidr(a) * .80, -2.8) for a in A_], [.26, .36, .36, .26], GOLDL, 6, 14, 1, (0, 0, 1)))
D(lathe([(3.4, 0), (4.6, .3), (4.6, 1.6), (3.0, 3.0), (.02, 3.2)], HIDD, 14, (0, -1.2, .6), rot(90, 0, 0) @ Matrix.Diagonal((1, 1, .9)), 30))
for q in (1, -1): D(tube([(q * 3.5, -1.2, -2.2), (q * 4.8, -1.0, -1.6), (q * 6.2, -.3, .2)], [.62, .6, .06], GOLD, 7, 7)); D([flint([O_(a, 3.9 + .4 * abs(math.cos(a)), .2), O_(a, 5.4, .1), O_(a, 6.9, .9)], [.75, .85, .05], (0, 0, -1), .4, 3, int(a * 9), (OBSL, GEDGE)) for a in [math.radians(270 + q * x) for x in (12, 34, 56)]], mt='c')
# the city: four storeys, a flight of steps, a door
Y = 1.7
for i, (w, h) in enumerate(((8.6, 1.35), (6.7, 1.3), (4.9, 1.25), (3.3, 1.15))): D(tier((0, Y, .2), w, w * .74, h, OBSL, GOLDL, JADEL if i % 2 == 0 else TILES[1], .88, .2)); Y += h
D(tier((0, Y, .2), 2.3, 1.9, 1.5, STONEL, GOLDL, OBS, .94, .22), *[box((x, Y + 1.5 + h / 2, .2), (.62, h, .5), GOLD if x else GOLDL, None, .06) for x, h in ((-.72, .6), (0, 1.3), (.72, .6))], stairs(1.7, -3.7, Y, -1.0, 1.5, 12, STONEL, STONED, GOLDL, .3, 0, .3))
D(gem((0, Y + 2.2, -.1), (0, 0, -1), .34, JADEL)); SP_ = [(0, Y + .62, -.86, .42)]
for i, (y, x, z) in enumerate(((3.05, 3.5, -2.3), (4.35, 2.6, -1.75), (5.6, 1.85, -1.2), (6.75, 1.25, -.75))): SP_ += [(q * x, y + .42, z, .34) for q in (1, -1)]
for i, (x, y, z, r) in enumerate(SP_): # the door and eight bowls of fire
    nm = f'f{i + 1}'; t.seg(nm, (x, y, z)); i and D(lathe([(.02, -.32), (.2, -.32), (.46, 0), (.4, .06), (.02, .02)], GOLD, 7, (x, y - .12, z), None, 30)); t.add(nm, plate([(-.34, -.6), (.34, -.6), (.34, .25), (.18, .25), (.18, .55), (-.18, .55), (-.18, .25), (-.34, .25)], .2, W, None, (x, y, z)) if i == 0 else locks([(Vector((x, y - .1, z)) + Vector((math.cos(a) * .12, 0, math.sin(a) * .12)), (math.cos(a) * .25, 1, math.sin(a) * .25), (math.cos(a), 0, math.sin(a)), 1.05 if j == 0 else .78, .42, -.1, 0, .6) for j, a in enumerate((4.7, .5, 2.6))], [lambda p, n, u: (1, 1, 1)]), 'g')
from eden_kit import crown
for q, x, y, k in ((1, 4.6, 3.2, 1.25), (-1, 4.7, 2.9, 1.1)): D(tube([(q * 3.9, 1.5, .4), (q * 4.3, 2.4, .3), (q * x, y, .3)], [.24, .18, .14], BRKL, 5, 4), crown((q * x, y + .35, .3), (k, k * .66, k), MOSS, 3 + q, 10, .55, .3, 1))
for i in range(7): a = i / 7 * math.tau; p = Vector((math.sin(a) * 7.0, -1.4 + 2.8 * math.sin(i * 2.1), -math.cos(a) * 7.0)); one(t, 'd2', lathe([(.02, 1.0), (.16, .5), (.4, -.1), (.3, -.5), (.02, -.65)], TILES[4], 7, tuple(p), None, 60), mt='c')
for a, k in ((s, .84), (t, .84)): resize(a, list(a.segs), k, (0, 0, 0), (0, .1 if a is s else -.9, 0)); a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_obsidian.png', (0, 9, -46), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
fresh(); s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_obsidian_side.png', (-24, 14, -40), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
