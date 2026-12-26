"""Simmerwater's two strongest and its boss.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_broth2.py [-- look back DimSumo]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from broth_kit import *
from broth_kit import _t
from world_kit import tree_of, Look, paint, stroke
out = {}

# ------------------------------------------------------------------ Dim Sumo: a steamed bun, grand champion. Has never been pushed off a plate
b = Asset('DimSumo').seg('body', (0, 6.2, .4)).seg('chest', (0, 9.2, .4), 'body').seg('head', (0, 14.0, -.6), 'chest').seg('knot', (0, 17.6, -.2), 'head').seg2('arm', (4.0, 12.6, -.2), 'chest').seg2('fore', (7.2, 10.2, -1.6), 'arm').seg('apron', (0, 6.0, -4.4), 'body').seg2('leg', (2.7, 5.8, .6)).seg2('shin', (4.9, 3.5, -2.2), 'leg').seg('steam', (0, 19.4, 0), 'head')
BUN = _t('#e6c8a6', '#fffef8', .3)
BODY = blob([ball((0, 8.6, .2), (5.7, 4.6, 5.0), BUN), ball((0, 12.0, .3), (4.5, 3.0, 3.7), BUN), ball((0, 6.6, .8), (4.7, 3.0, 4.3), BUN)], .3, 1100, 5); TR = tree_of(BODY); b.add('chest', BODY); L0 = Look((0, 8.8, -5))
def disc(x, y, r, n=9): return [(x + math.cos(i / n * math.tau) * r, y + math.sin(i / n * math.tau) * r) for i in range(n)]
for x, y in ((0, .62), (.62, 0), (0, -.62), (-.62, 0)): b.add('chest', paint(disc(x, y - .2, .46, 8), L0, TR, CHILLI, .07, .8)) # the red stamp every good bun has
for i in range(11): b.add('chest', stroke([(-.5, 3.6), (-.2, 2.2), (.35, .9), (.9, -.1)], [.34, .24, .13, .03], Look((0, 11.6, .2), i / 11 * 360 + 8, 38), TR, _t('#cf9c74', '#eec8a0'), .05, 6)) # pleats run together under the head
b.add('head', bao((0, 14.9, -.6), 3.3, rot(5, 0, 0), 27, .84, 9, BUN, .6)); HT = tree_of(b.segs['head']['mats']['m'][0]); LH = Look((0, 14.7, -4))
b.add('knot', blob([ball((0, 18.0, -.3), (.75, .5, .75), BUN), ball((0, 19.0, -.1), (1.15, .95, 1.2), BUN), ball((0, 19.3, -1.1), (.75, .5, .95), BUN)], .14, 260, 3)); b.add('knot', ring(.72, .24, CLOTHR, (0, 17.95, -.3), None, 11, 5))
for q in (1, -1):
    b.add('head', stroke([(q * 2.1, 1.0), (q * 1.4, .82), (q * .62, .34)], [.1, .26, .16], LH, HT, INKC, .1, 6)); b.add('head', stroke([(q * 1.8, .12), (q * 1.25, .0), (q * .8, -.12)], [.07, .19, .12], LH, HT, INKC, .1, 5)); b.add('head', paint(disc(q * 2.0, -.86, .62, 10), LH, HT, _t('#e87c6c', '#ffb4a0'), .06, .8))
b.add('head', stroke([(-.62, -1.24), (0, -.98), (.62, -1.24)], [.07, .16, .07], LH, HT, INKC, .1, 5))
# the belt is a steamer
b.add('body', lathe([(4.9, 4.7), (5.55, 4.85), (5.65, 7.0), (5.0, 7.2)], BAMB, 24, (0, 0, .5), Matrix.Diagonal((1, 1, .92)), 30)); [b.add('body', ring(5.62, .3, BAMB2, (0, y, .5), Matrix.Diagonal((1, 1, .92)), 24, 5)) for y in (4.95, 6.95)]; [b.add('body', box((math.sin(a) * 5.66, 5.95, .5 - math.cos(a) * 5.66 * .92), (.5, 1.7, .2), BAMB2, rot(0, -math.degrees(a), 0))) for a in [i / 14 * math.tau for i in range(14)] if abs(math.sin(a / 2)) > .3]
b.add('body', ring(1.3, .5, CLOTHR, (0, 6.3, 5.6), rot(90, 0, 0), 12, 6)); b.add('body', ball((0, 5.0, 1.0), (4.2, 1.9, 3.6), CLOTHR, None, 2))
b.add('apron', box((0, 5.9, -4.95), (3.4, 2.5, .5), CLOTHR, None, .15)); [b.add('apron', tube([(x, 5.0, -5.0), (x * 1.06, 3.4, -5.25), (x * 1.12, 1.9 + .3 * abs(x), -5.1)], [.24, .22, .16], SCAL if i % 2 else SCALW, 5, 4)) for i, x in enumerate((-1.5, -.9, -.3, .3, .9, 1.5))]; adds(b, 'apron', [s for x, y in ((0, 6.0),) for s in naruto((x, y, -5.3), .95, .24, rot(-90, 0, 0), 12, 1.6)])
for q, sg in ((1, 'R'), (-1, 'L')):
    b.add('arm' + sg, blob([tube([(q * 3.6, 12.6, -.2), (q * 5.8, 11.7, -.4), (q * 7.4, 10.1, -1.6)], [2.0, 1.9, 1.5], BUN, 10, 7, 1, V3)], .26, 330, 3)); b.add('fore' + sg, blob([tube([(q * 7.3, 10.3, -1.4), (q * 7.4, 9.7, -3.2), (q * 6.7, 10.4, -5.4)], [1.5, 1.45, 1.0], BUN, 10, 7), ball((q * 6.5, 11.0, -6.2), (1.35, 1.5, .7), BUN)] + [tube([(q * 6.5 + dx, 11.8, -6.2), (q * 6.5 + dx * 1.35, 13.0 - abs(dx) * .3, -6.4)], [.42, .36], BUN, 6, 2) for dx in (-.9, -.3, .3, .9)] + [tube([(q * 5.5, 10.9, -6.2), (q * 4.7, 11.6, -6.4)], [.44, .36], BUN, 6, 2)], .17, 640, 3, .2))
    b.add('leg' + sg, blob([ball((q * 3.0, 5.4, .4), (2.5, 2.3, 2.5), BUN), tube([(q * 2.8, 5.4, .3), (q * 4.5, 4.7, -.6), (q * 5.1, 3.4, -1.0)], [2.3, 2.0, 1.6], BUN, 10, 6)], .26, 380, 3)); b.add('shin' + sg, blob([tube([(q * 5.0, 3.9, -.9), (q * 5.3, 2.4, -.5), (q * 5.4, 1.0, -.4)], [1.65, 1.4, 1.3], BUN, 10, 6, 1, V3), ball((q * 5.5, .75, -1.2), (1.5, .74, 2.0), BUN)], .24, 380, 3)); b.add('shin' + sg, box((q * 5.5, .1, -1.1), (4.6, .2, 5.0), CLOTHW, rot(0, q * -7, 0))); [b.add('shin' + sg, ball((q * 5.5 + dx, .62, -3.0 + abs(dx) * .24), (.42, .42, .5), BUN, None, 1)) for dx in (-1.0, -.34, .34, 1.0)]
    b.add('fore' + sg, ring(1.36, .3, CLOTHR, (q * 7.2, 9.85, -3.7), rot(64, q * 14, 0), 12, 5))
for x, z, h, l in ((-1.7, .4, 3.8, -.6), (1.6, .8, 4.6, .7)): b.add('steam', wisp((x, 18.6, z), h, .6, l, .4, 9, x))
out['DimSumo'] = b

# ------------------------------------------------------------------ Yakitori: a yak. The horns are skewers, the coat is glaze, and it bastes itself with its tail
b = Asset('Yakitori').seg('body', (0, 11, 1)).seg('neck', (0, 12.6, -6.0), 'body').seg('head', (0, 11.6, -9.4), 'neck').seg('jaw', (0, 9.4, -11.6), 'head').seg('fringe', (0, 13.6, -10.0), 'head').seg2('horn', (1.7, 14.0, -9.2), 'head').seg2('coatA', (4.2, 12.6, -4.0), 'body').seg2('coatB', (4.4, 12.4, 3.6), 'body').seg('tailA', (0, 13.0, 9.0), 'body').seg('tailB', (0, 9.6, 12.2), 'tailA').seg('grill', (0, 18.2, 2.6), 'body').seg('smoke', (0, 21, 2.6), 'grill')
for F_, z in (('F', -4.6), ('B', 6.2)): b.seg2('leg' + F_, (2.9, 8.4, z)); b.seg2('shin' + F_, (3.0, 4.4, z + (-.5 if F_ == 'F' else .7)), 'leg' + F_)
SOY, SOY2, SOY3 = _t('#4c1c14', '#b05c2c', .42), _t('#3a1418', '#8a4024', .42), _t('#7a3414', '#e8954a', .42); HOOF = _t('#2a1820', '#6c4a48')
b.add('body', blob([ball((0, 12.4, -3.6), (4.7, 5.0, 5.0), SOY), ball((0, 15.4, -3.4), (3.4, 3.6, 3.8), SOY), ball((0, 11.8, 2.4), (4.6, 4.4, 5.6), SOY), ball((0, 12.0, 6.8), (4.2, 4.2, 3.6), SOY)], .36, 1100, 4)); b.add('neck', blob([ball((0, 12.8, -7.0), (3.4, 3.5, 3.0), SOY), ball((0, 12.0, -9.0), (2.8, 2.9, 2.2), SOY)], .28, 420, 3))
MUZ = _t('#d8a884', '#fff0d8'); b.add('head', blob([ball((0, 12.2, -10.6), (2.7, 2.7, 2.5), SOY2), ball((0, 10.6, -12.4), (2.0, 1.75, 1.7), MUZ), ball((0, 10.4, -13.0), (1.75, 1.3, 1.35), MUZ)], .2, 620, 3)); [b.add('head', ball((q * .72, 10.9, -14.2), (.34, .26, .22), INKC, rot(0, 0, q * 24), 1)) for q in (1, -1)]; b.add('jaw', blob([ball((0, 9.2, -12.5), (1.5, .75, 1.5), MUZ)], .2, 160, 2)); b.add('jaw', tube([(-.2, 9.5, -13.8), (.5, 9.4, -14.8), (1.7, 9.9, -15.4)], [.12, .11, .09], BAMB, 4, 3))
def lock(p0, p1, w, col, out_=(0, 0, 0), n=5, flat=.36, up=None):
    """A thick lock of hair, broad above, pointed below."""
    p0, p1, o = Vector(p0), Vector(p1), Vector(out_); d = p1 - p0; return tube([tuple(p0), tuple(p0 + d * .4 + o), tuple(p0 + d * .75 + o * .7), tuple(p1)], [w * .7, w, w * .74, .04], col, 6, n, flat, up or tuple(o if o.length > .1 else Vector((0, 0, 1))), 60)
for i in range(7): x = (i - 3) * .82; b.add('fringe', lock((x * .8, 14.7 - abs(x) * .16, -10.6), (x * 1.34, 11.3 + .24 * abs(x) + .3 * (i % 2), -13.1 + abs(x) * .42), .72, (SOY3, SOY)[i % 2], (x * .1, .7, -1.3), 5, .42, (0, .5, -1)))
b.add('fringe', blob([ball((0, 14.7, -10.0), (2.4, 1.2, 1.7), SOY3)], .2, 160, 2))
for q, sg in ((1, 'R'), (-1, 'L')):
    adds(b, 'horn' + sg, skewer((q * 1.4, 13.8, -9.4), (q * .86, .62, -.12), 1.28, 5, 1.2, .3, 1.8)); b.add('horn' + sg, lathe([(1.0, 0), (1.1, .5), (.8, .9)], SOY3, 9, (q * 1.5, 13.9, -9.4), turn_to((q * .86, .62, -.12)), 40)); b.add('head', tube([(q * 2.0, 12.9, -9.8), (q * 3.5, 12.4, -9.8), (q * 4.4, 11.3, -10.2)], [.5, .74, .06], SOY2, 6, 4, .45))
    for nm, z0, z1, n_ in (('coatA', -8.0, -.6, 6), ('coatB', .4, 9.4, 7)):
        for i in range(n_): z = z0 + (z1 - z0) * (i + .5) / n_; b.add(nm + sg, lock((q * 3.9, 13.0 + .4 * math.sin(i * 1.9), z), (q * (5.0 + .3 * math.sin(i * 2.7)), 2.6 + .8 * (i % 2), z + .3), 1.05, (SOY2, SOY)[i % 2], (q * 1.7, .4, 0), 5, .42)); i % 2 or b.add(nm + sg, lock((q * 3.6, 15.2, z + .5), (q * (5.7 + .2 * math.sin(i)), 7.4 + .8 * math.sin(i * 1.7), z + .8), .95, SOY3, (q * 1.7, .5, 0), 5, .42))
    for F_, z, dz in (('F', -4.6, -.5), ('B', 6.2, .7)): x = q * 3.0; b.add('leg' + F_ + sg, tube([(x, 8.8, z), (x, 6.4, z + dz * .6), (x, 4.0, z + dz)], [1.9, 1.5, 1.2], SOY2, 8, 5, 1, V3)); b.add('shin' + F_ + sg, tube([(x, 4.8, z + dz), (x, 2.4, z + dz * .3), (x, 1.2, z)], [1.3, 1.1, 1.15], SOY2, 8, 4, 1, V3)); b.add('shin' + F_ + sg, lathe([(.02, 0), (1.42, 0), (1.2, 1.3), (.02, 1.3)], HOOF, 9, (x, 0, z - .2), None, 30))
for i in range(6): a = i / 5 * math.pi - math.pi / 2; b.add('neck', lock((math.sin(a) * 2.6, 11.6 - math.cos(a) * 1.2, -8.2 - .4 * math.cos(a)), (math.sin(a) * 3.0, 5.4 + 1.9 * abs(math.sin(a)), -8.4 - .8 * math.cos(a)), .95, (SOY3, SOY2)[i % 2], (math.sin(a) * .8, 0, -1.2 * math.cos(a)), 5, .45))
for i in range(5): x = (i - 2) * 1.6; b.add('body', lock((x * .8, 14.6, 9.0), (x * 1.1, 4.0 + .8 * (i % 2), 11.0), 1.0, (SOY, SOY2)[i % 2], (0, .4, 1.8), 5, .42))
# the tail: a basting brush
b.add('tailA', tube([(0, 13.2, 8.6), (0, 13.4, 11.2), (0, 9.6, 12.4)], [.8, .6, .5], SOY, 7, 7, 1, (1, 0, 0))); TB, TD = Vector((0, 9.8, 12.3)), Vector((0, -1, .22)).normalized(); mt = turn_to(TD); b.add('tailB', lathe([(.44, 0), (.62, .6), (.5, 1.6)], WOODC, 8, tuple(TB), mt)); b.add('tailB', box(tuple(TB + TD * 2.2), (2.6, 1.5, .9), GOLDM, mt, .16)); [b.add('tailB', tube([tuple(TB + TD * 2.8 + Vector((x * .4, 0, 0))), tuple(TB + TD * 4.4 + Vector((x * .5, 0, .1))), tuple(TB + TD * 6.0 + Vector((x * .62, 0, .2 * (i % 2))))], [.3, .36, .1], lambda p, n: mix(CREAMW(p, n), SOY3(p, n), smooth(6.6, 5.2, p[1])), 5, 3, .8)) for i, x in enumerate((-2.4, -1.45, -.5, .5, 1.45, 2.4))]
# breakfast travels with it: a grill on a blanket
b.add('grill', grid([[Vector((x, 16.7 - .15 * x * x - .012 * (z - 2) ** 2, z)) for x in [-5.6 + 1.6 * i for i in range(8)]] for z in (-.6, 1.4, 3.4, 5.6)], lambda p, n: CLOTHW(p, n) if abs(p[2] + .5) < .42 or abs(p[2] - 5.4) < .42 else INDIGO(p, n), 60, UP)); b.add('grill', grid([[Vector((x, 16.4 - .15 * x * x - .012 * (z - 2) ** 2, z)) for x in [-5.6 + 1.6 * i for i in range(8)]] for z in (-.6, 1.4, 3.4, 5.6)], INDIGO, 60, (0, -1, 0)))
IRN = _t('#241c2c', '#6c5c6c'); b.add('grill', box((0, 17.8, 2.6), (6.6, 1.9, 4.4), IRN, None, .3, 1.1)); b.add('grill', box((0, 18.74, 2.6), (6.3, .12, 4.0), '#e0540c'), 'g'); [b.add('grill', ball((x, 18.8, 2.6 + z), (.7, .4, .6), _t('#3a1c1c', '#a04020'), rot(0, 50 * x, 0), 1, 20)) for x, z in ((-2.3, -.9), (-.9, .8), (.6, -1.0), (2.1, .5))]; [b.add('grill', tube([(x, 19.2, .3), (x, 19.2, 4.9)], [.1, .1], IRN, 4, 1)) for x in (-3, -1.5, 0, 1.5, 3)]
[b.add('grill', pole((q * 2.9, 17.0, z), (q * 3.5, 14.4, z), .3, IRN, 5)) for q in (1, -1) for z in (1.0, 4.2)]
for i, x in enumerate((-2.1, 0, 2.1)): adds(b, 'grill', skewer((x, 19.7, -1.4), (0, 0, 1), .78, 5, .7, .13, 1.4))
for x, z, h, l in ((-1.8, 1.4, 5.2, -.8), (1.2, 3.4, 6.4, .9)): b.add('smoke', wisp((x, 20.6, z), h, .8, l, .5, 9, x))
b.add('body', ring(4.7, .26, LACR, (0, 13.0, 2.4), rot(90, 0, 0) @ Matrix.Diagonal((1.06, 1, 1)), 18, 4))
[b.add('body', ball((1.9 * math.sin(i * 2.4) * (.5 + .1 * i % .5), 18.8 - .05 * (i % 3), -3.4 + 1.8 * math.cos(i * 2.4)), (.2, .1, .3), CREAMW, rot(0, 60 * i, 0), 1)) for i in range(9)]
out['Yakitori'] = b

# ------------------------------------------------------------------ Noodle-Doodle-Doo: the rooster off the noodle bowl. It got up. The bowl came along
b = Asset('NoodleDoo').seg('body', (0, 24, 2)).seg('soup', (0, 35, 3), 'body').seg('chest', (0, 31, -12), 'body').seg('neck', (0, 38, -14), 'chest').seg('head', (0, 51.5, -18.4), 'neck').seg('jaw', (0, 52.6, -23), 'head').seg('comb', (0, 57.2, -19), 'head').seg2('wattle', (1.4, 51.4, -23.4), 'head').seg2('wingA', (16.5, 34.6, -7), 'body').seg2('wingB', (20.4, 30, 5), 'wingA').seg('tailA', (0, 35.4, 11), 'body').seg('tailB', (0, 57, 20), 'tailA').seg('tailC', (0, 42, 36), 'tailB').seg('sticks', (0, 56, 20), 'tailA').seg('steam', (0, 40, 4), 'body').seg('drops', (0, 40, 3))
b.seg2('leg', (8.4, 22.5, 1)).seg2('shin', (9.2, 12.6, 5.4), 'leg')
TEALF, CRIM, FIREF, GOLDF, BEAK = _t('#0c4a54', '#38b8a4'), _t('#a00e28', '#ff4a3c'), _t('#d84410', '#ff9c34'), _t('#e8960c', '#ffe45c'), _t('#d07a08', '#ffd84a'); C0 = Vector((0, 0, 3))
def bowl_c(p, n): return LACB(p, n)
b.add('body', lathe([(8.5, 16.7), (8.6, 19.6), (12.6, 22.4), (15.9, 26.6), (17.05, 29.0), (19.4, 36.8), (18.8, 36.9), (17.9, 34.8), (.02, 34.6)], bowl_c, 32, tuple(C0), None, 60)); [b.add('body', ring(r_, .3, GOLDM, tuple(C0 + Vector((0, y, 0))), None, 32, 4)) for r_, y in ((16.95, 28.8), (19.0, 35.2))]; b.add('body', ring(19.2, .8, CRIM, tuple(C0 + Vector((0, 37.1, 0))), None, 32, 6)); b.add('body', ring(8.5, .6, GOLDM, tuple(C0 + Vector((0, 17.0, 0))), None, 20, 5))
for i in range(12): # the pattern every noodle bowl has
    a = math.radians(-128 + (i + .5) * 256 / 12) + math.pi; q = [(-1.7, -1.7), (-1.7, 1.7), (1.7, 1.7), (1.7, -.9), (-.5, -.9), (-.5, .5), (.6, .5)]
    def on(x, y, a=a): h = 31.9 + y; r = table([(16.8, 28.5), (19.0, 34.95)], h) + .12; w = a + x / 18.4; return Vector((-math.sin(w) * r, h, 3 + math.cos(w) * r * -1))
    for (x0, y0), (x1, y1) in zip(q, q[1:]): p0, p1 = on(x0, y0), on(x1, y1); o = Vector((p0.x + p1.x, 0, p0.z + p1.z - 6)).normalized(); b.add('body', box(tuple((p0 + p1) / 2), (.52, (p1 - p0).length + .5, .34), GOLDM, turn_to(p1 - p0, tuple(o))))
# breakfast
b.add('soup', lathe([(18.1, 35.3), (.02, 35.5)], BROTHC, 26, tuple(C0))); [b.add('soup', ring(r, .16, GOLDF, (x, 35.55, z), None, 10, 3)) for x, z, r in ((-4, -6, 1.6), (3, -9, 1.1), (6.4, -5, 1.4), (-9, 3, 1.2), (1, -4.4, .9))]
for i in range(11): a = i * 1.9; r = 5.4 + 1.8 * math.sin(i * 1.3); c = Vector((r * .6 * math.cos(a), 35.7 + .28 * i, 9 + r * .5 * math.sin(a))); b.add('soup', ring(5.2 - .22 * i, .62, (NOOD, NOOD2)[i % 2], tuple(c), rot(9 * math.sin(i * 2.1), 0, 9 * math.cos(i * 1.7)) @ Matrix.Diagonal((1.25, 1, .85)), 15, 4))
adds(b, 'soup', egghalf((11.4, 37.6, -4.6), 4.4, rot(-34, -46, 0), 15)); adds(b, 'soup', egghalf((13.0, 38.2, 5.2), 4.2, rot(-26, -84, 0), 15)); adds(b, 'soup', naruto((-11.0, 39.4, -4.0), 4.3, 1.1, rot(-62, 40, 0), 18)); adds(b, 'soup', naruto((-13.6, 39.4, 4.6), 4.0, 1.1, rot(-64, 76, 0), 18))
for x, z, a, t_ in ((-12.4, 12.4, 134, 14), (-9.0, 15.2, 156, 8), (11.8, 13.0, 222, 12)): b.add('soup', box((x, 42.6, z), (8.4, 13.5, .4), NORI, rot(0, a, 0) @ rot(-t_, 0, 0), .1))
[adds(b, 'soup', onion((x, 36.0, z), .95, rot(8, 0, 10), 9)) for x, z in ((-6.4, -8.6), (-2.4, -10.4), (4.6, -8.2), (7.2, -9.6), (-14.4, -.4), (15.0, .6))]
# in front it is all rooster
def fan(sg, at, d, L, w, col, bulge=(0, 0, 0), n=5, flat=.34, up=None): p0, d = Vector(at), Vector(d).normalized(); o = Vector(bulge); b.add(sg, tube([tuple(p0), tuple(p0 + d * L * .36 + o), tuple(p0 + d * L * .74 + o * .8), tuple(p0 + d * L)], [w * .6, w, w * .86, .05], col, 6, n, flat, up or tuple(o), 60))
b.add('chest', blob([ball((0, 30.6, -13.4), (9.6, 9.4, 7.6), TEALF), ball((0, 25.0, -11.0), (7.4, 6.6, 6.0), TEALF), ball((0, 37.4, -14.0), (7.0, 5.6, 6.0), TEALF)], .5, 700, 4))
for r_, (y, k, n_, L) in enumerate(((36.0, 1.0, 11, 7.4), (31.6, 1.12, 11, 7.6), (27.0, .98, 9, 7.0))):
    for i in range(n_): a = math.radians(-84 + 168 * (i + .5 * (r_ % 2)) / (n_ - .5)); d = Vector((math.sin(a), 0, -math.cos(a))); fan('chest', Vector((0, y, -12.6)) + Vector((d.x * 8.4 * k, 0, d.z * 7.2 * k)), d * .22 + Vector((0, -1, 0)), L, 1.9, (TEALF, _t('#0a3a4c', '#2a9a9c'), _t('#147060', '#6cdca4'))[(i + r_) % 3], d * 1.3)
b.add('neck', blob([tube([(0, 35.6, -13.4), (0, 41, -15.0), (0, 47, -17.4), (0, 52.4, -19.0)], [7.4, 6.2, 4.6, 3.9], CRIM, 14, 9)], .42, 500, 3))
NK = catmull([(0, 35.6, -13.4), (0, 41, -15.0), (0, 47, -17.4), (0, 52.4, -19.0)], 30)
for r_, (u, rad, n_, L, col) in enumerate(((13, 6.3, 16, 10.6, (CRIM, _t('#c0201c', '#ff6a34'))), (18, 5.5, 15, 9.8, (_t('#c0301c', '#ff7a34'), FIREF)), (22, 4.7, 13, 8.8, (FIREF, _t('#e06c10', '#ffb83c'))), (26, 4.1, 12, 7.8, (_t('#e07c10', '#ffc83c'), GOLDF)), (29, 3.7, 11, 6.2, (GOLDF, _t('#f0a818', '#fff08c'))))):
    p = NK[u]
    for i in range(n_): a = (i + .5 * (r_ % 2)) / n_ * math.tau; d = Vector((math.sin(a), 0, -math.cos(a))); fan('neck', p + d * rad * .9, d * .34 + Vector((0, -1, .24)), L, 1.5 - .1 * r_, col[i % 2], d * 1.0, 4)
FACE = _t('#b01020', '#ff5a48'); b.add('head', blob([ball((0, 54.4, -20.4), (3.7, 3.9, 4.3), GOLDF), ball((0, 53.6, -22.4), (3.0, 2.8, 2.8), FACE)], .24, 640, 3)); b.add('head', tube([(0, 54.6, -23.6), (0, 54.9, -26.4), (0, 53.9, -29.2), (0, 51.9, -30.6)], [2.1, 1.75, 1.05, .06], BEAK, 9, 9, 1.05, UP)); b.add('jaw', tube([(0, 52.7, -23.4), (0, 52.3, -26.0), (0, 51.8, -28.4)], [1.6, 1.2, .1], _t('#b8600c', '#f0b434'), 8, 6, .7, UP)); b.add('jaw', ball((0, 53.0, -25.2), (.8, .3, 1.8), '#c42848', None, 1))
for q, sg in ((1, 'R'), (-1, 'L')):
    m = rot(0, -q * 62, 0); c = Vector((q * 3.0, 55.4, -22.4)); b.add('head', ball(tuple(c), (1.95, 1.85, .8), FACE, m, 2)); b.add('head', ball(tuple(c + m @ Vector((0, 0, -.42))), (1.36, 1.36, .62), '#ffc420', m, 2)); b.add('head', ball(tuple(c + m @ Vector((-q * .16, -.04, -.86))), (.66, .7, .3), INKC, m, 2)); b.add('head', ball(tuple(c + m @ Vector((-q * .16 + .28, .3, -1.12))), .2, '#ffffff', sub=1), 'g'); b.add('head', tube([tuple(c + m @ Vector((q * 1.7, .8, -.5))), tuple(c + m @ Vector((0, 1.36, -.9))), tuple(c + m @ Vector((-q * 1.9, .52, -.8)))], [.3, .62, .3], CRIM, 5, 6, .8))
    b.add('head', ball((q * 3.3, 52.4, -20.0), (.7, 1.5, 1.2), EGGW, None, 2)); adds(b, 'wattle' + sg, chilli((q * 1.5, 51.9, -23.6), 6.4, 1.35, (q * .12, -1, -.06), .1, CHILLI, 8, 6, False)); b.add('head', tube([(q * 1.0, 54.9, -26.2), (q * 1.15, 54.75, -27.2)], [.16, .1], INKC, 4, 1))
for z, L, lean in ((-23.0, 5.0, -.5), (-21.0, 7.2, -.24), (-18.8, 8.4, .0), (-16.6, 7.6, .3), (-14.8, 5.6, .7)): adds(b, 'comb', chilli((0, 57.6 - .06 * (z + 20) ** 2, z), L, 1.35, (0, 1, lean), .12, CHILLI, 8, 6, False))
b.add('comb', tube([(0, 57.0, -23.8), (0, 58.3, -19.4), (0, 56.2, -14.6)], [.9, 1.3, .9], CHILLI, 7, 7, 1.1, UP))
# wings; the long feathers are seaweed
for q, sg in ((1, 'R'), (-1, 'L')):
    X = (q, 0, 0); b.add('wingA' + sg, ball((q * 18.0, 33.0, -5.0), (3.0, 5.4, 6.0), TEALF, rot(-20, q * 24, 0), 2))
    for i in range(7): fan('wingA' + sg, (q * (19.6 + .1 * i), 36.6 - 1.7 * i, -5.6 + .7 * i), (q * .1, -.36 - .03 * i, 1), 11.4, 1.9, (FIREF, CRIM)[i % 2], (q * 1.3, 0, 0), 5, .3)
    for i in range(5): fan('wingA' + sg, (q * 20.6, 36.4 - 2.2 * i, -8.0 + .8 * i), (q * .1, -.4, 1), 7.6, 1.8, (GOLDF, _t('#f0a818', '#fff08c'))[i % 2], (q * 1.4, 0, 0), 4, .3)
    for i in range(6): fan('wingB' + sg, (q * 20.8, 33.6 - 1.9 * i, 2.4 + .5 * i), (q * .1, -.34 - .07 * i, 1), 17.6 - 1.5 * i, 1.9, (NORI, _t('#123c30', '#4c9468'))[i % 2], (q * 1.1, .4, 0), 5, .22)
    # legs
    b.add('leg' + sg, blob([ball((q * 8.4, 20.6, 1.4), (4.7, 6.2, 5.2), CRIM), tube([(q * 8.6, 18, 2.2), (q * 9.2, 12.2, 5.2)], [3.6, 1.9], CRIM, 9, 4, 1, V3)], .34, 420, 3))
    for r_, (y, rad, n_, L) in enumerate(((21.0, 4.7, 10, 7.6), (17.2, 4.2, 9, 6.4))):
        for i in range(n_): a = (i + .5 * r_) / n_ * math.tau; d = Vector((math.sin(a), 0, -math.cos(a))); fan('leg' + sg, Vector((q * (8.5 + .3 * r_), y, 1.7 + 1.2 * r_)) + d * rad * .92, d * -.12 + Vector((q * .05, -1, .3)), L, 1.6, ((CRIM, FIREF), (FIREF, GOLDF))[r_][i % 2], d * .9, 4)
    def scaly(p, n): return mix(BEAK(p, n), rgb('#b86008'), .5 * smooth(.3, .8, math.sin(p[1] * 3.4)))
    b.add('shin' + sg, tube([(q * 9.2, 13.4, 5.5), (q * 9.3, 7.0, 2.6), (q * 9.4, 2.0, .4)], [1.7, 1.25, 1.35], scaly, 8, 9, 1, V3)); b.add('shin' + sg, ball((q * 9.2, 12.8, 5.5), 1.9, BEAK, None, 2)); b.add('shin' + sg, lathe([(.7, 0), (.5, 1.2), (.02, 3.0)], '#fff0cc', 6, (q * 8.6, 5.4, 2.6), turn_to((-q * .4, .25, 1)), 30))
    for dx, dz in ((-3.4, -6.0), (.2, -7.6), (3.8, -5.8), (0, 4.6)): F0, F1 = Vector((q * 9.4, 1.6, .2)), Vector((q * 9.4 + dx, .62, .2 + dz)); b.add('shin' + sg, tube([tuple(F0), tuple((F0 + F1) / 2 + Vector((0, .9, 0))), tuple(F1)], [1.3, 1.02, .8], scaly, 7, 5, 1, V3)); dd = (F1 - F0).normalized(); b.add('shin' + sg, tube([tuple(F1), tuple(F1 + dd * 1.4 + Vector((0, .1, 0))), tuple(F1 + dd * 2.5 + Vector((0, -.35, 0)))], [.72, .5, .04], WOODD, 6, 3, 1, V3))
# the tail: what a rooster's tail would be if it were lunch
for i in range(11):
    u = (i - 5) / 5; hi = 1 - .16 * u * u
    for j in range(3):
        o = (j - 1) * 1.05; x = u * 15 + o * .5; dz = .9 * (j == 1); P = catmull([(u * 5 + o * .5, 34.4, 10.6 + dz), (u * 7.6 + o, 48 * hi + 1, 13.4 + dz), (u * 9.6 + o, 60.4 * hi + 1.6 * (j == 1), 20.4), (x * .92 + o, 54.6 * hi, 29.4 + dz), (x + o, 40 * hi - (i % 2) * 1.2, 36.2 + dz), (x * 1.06 + o * 1.3, 23.4 + 4.4 * (i % 2) + 2.6 * j % 4 + 7 * u * u, 38.4 + dz * 2)], 18); col = (NOOD, NOOD2, NOOD)[(i + j) % 3]
        for sg, k0, k1 in (('tailA', 0, 8), ('tailB', 8, 14), ('tailC', 14, 18)): b.add(sg, tube(P[k0:k1 + 1], [.92, .92] if k1 < 18 else [.92, .88, .5], col, 5, k1 - k0, 1, (1, 0, .02), 75))
for z in (18.4, 22.2): [b.add('sticks', s) for s in chopstick((37, 62.6 + (z > 20) * 1.6, z + 3), (-15, 54.8, z), 1.35, LACR, GOLDM, 6)]
[b.add('sticks', tube([(x - 1.2, 56.4 + .15 * (x + 9), 20.3 + dz), (x + 1.2, 56.7 + .15 * (x + 9), 20.3 + dz)], [.5, .5], SCAL, 5, 1)) for x, dz in ((-9.8, .8), (9.6, -.6))]
for x, z, h, l in ((-7.4, -5, 14, -2), (6.4, -6.0, 16, 2.6), (15.4, 9.4, 13, 2.8), (-15.6, 8.6, 14, -2.8)): b.add('steam', wisp((x, 38.4, z), h, 1.8, l, 1.15, 10, x))
for i in range(7): a = i / 7 * math.tau; b.add('drops', lathe([(.01, 1.3), (.42, .5), (.56, -.1), (.36, -.5), (.01, -.62)], BROTHC, 7, (math.sin(a) * 22.6, 39 + 3.4 * math.sin(i * 2.3), 3 - math.cos(a) * 22.6), rot(0, 0, 0), 60))
out['NoodleDoo'] = b
finish(out, dict(DimSumo=22, Yakitori=27, NoodleDoo=66), sys.argv, (.62, .44, .40))
