"""The Night Post's scenery and its boss gate: Posting Street, the tube works, the stamp gallery, the parcel yard, the letter wood; behind it all somebody's front door.
blender -b --factory-startup --python-exit-code 1 -P assets/blender/scenery_post.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from region_kit import *
from baize_kit import smoke
from post_kit import *
from post_kit import _t, _open
import region_kit
fresh()
S = Asset('PostScenery'); rnd = random.Random(12)
def seg(n): S.seg(n, (0, 0, 0)); return n
def adds(nm, shapes, mt='m', a=None): [(a or S).add(nm, s, mt) for s in shapes]
def bit(at, w, m, col=PAPER, flap=PAPER2, h=None):
    """A letter in the air or on a twig, for five triangles."""
    h = h or w * .7; P = P_(at, m); return [mark(rect(-w / 2, -h / 2, w / 2, h / 2), at, m, 1, col), mark([(-w / 2, h / 2), (0, -.08 * h), (w / 2, h / 2)], tuple(P(0, 0, -.03 * w)), m, 1, flap), mark(rect(-w / 2, -h / 2, w / 2, h / 2), tuple(P(0, 0, .02 * w)), m @ rot(0, 180, 0), 1, col)]
def snowed(nm, pts, w, seed=0): [adds(nm, bit(p, w * (.8 + .4 * r_.random()), rot(r_.uniform(-50, 50), r_.uniform(0, 360), r_.uniform(-40, 40)), *((PAPER, PAPER2) if r_.random() < .75 else (INKL, INKB)))) for r_ in [random.Random(seed)] for p in pts]
def flat_(at, w, turn, col=PAPER, flap=PAPER2, th=.16, seal=False, tilt=0):
    """A letter lying about."""
    m = rot(0, turn, 0) @ rot(90 + tilt, 0, 0); P = P_(at, m); return [box(at, (w, w * .7, th), col, m), mark([(-w * .48, w * .33), (0, -w * .05), (w * .48, w * .33)], tuple(P(0, 0, -th / 2 - .03)), m, 1, flap)] + ([_open(lathe([(.1 * w, 0), (.1 * w, .1), (.02, .12)], WAX, 7, tuple(P(0, -w * .04, -th / 2 - .03)), m @ rot(-90, 0, 0), 60))] if seal else [])
def dome(at, r, h, col=BRASS, seg_=12): return lathe([(r, 0), (r * .94, h * .3), (r * .7, h * .66), (r * .34, h * .92), (.02, h)], col, seg_, at, None, 50)
def handstamp(at, h, m=None, wood=WOODP, seg_=12, die=BRASS):
    """A hand stamp: brass foot, turned handle."""
    k = h; P = P_(at, m); return [lathe([(.02, 0), (.2 * k, 0), (.22 * k, .02 * k), (.22 * k, .1 * k), (.19 * k, .13 * k), (.09 * k, .16 * k), (.075 * k, .24 * k), (.02, .25 * k)], die, seg_, at, m, 40), lathe([(.02, .23 * k), (.095 * k, .23 * k), (.07 * k, .33 * k), (.075 * k, .46 * k), (.14 * k, .66 * k), (.165 * k, .8 * k), (.14 * k, .92 * k), (.07 * k, .985 * k), (.02, k)], wood, seg_, at, m, 60), ring(.092 * k, .022 * k, BRASS, tuple(P(0, .25 * k, 0)), m, seg_, 4)]

# ---- Posting Street: everybody meant to send it
nm = seg('boxT') # a letter box of nobody's making
adds(nm, [lathe([(3.2, -.3), (3.2, .7), (2.7, 1.1), (2.7, 11.2), (3.1, 11.5), (3.1, 12.2), (2.7, 12.5), (.02, 12.5)], INKB, 14, hard=40), dome((0, 12.4, 0), 2.7, 2.6), ball((0, 15.4, 0), .5, BRASS, None, 1), ring(2.76, .16, BRASS, (0, 1.9, 0), None, 14, 4), ring(2.76, .16, BRASS, (0, 7.4, 0), None, 14, 4), box((0, 9.5, -2.55), (4.0, 1.9, .5), BRASS, None, .12), box((0, 9.5, -2.8), (3.1, .8, .2), INKC), box((.3, 9.6, -3.1), (2.4, .22, 1.6), PAPER, rot(-9, 8, 0))] + wax((0, 4.7, -2.66), 1.15, None, 'h', WAX, 12))
HAND = [(-2.3, -.62), (-.7, -.62), (-.6, -.95), (1.0, -.95), (1.15, -.3), (2.9, -.26), (3.1, .06), (2.9, .38), (1.1, .42), (.5, 1.1), (.1, 1.0), (.2, .55), (-.6, .85), (-.7, .62), (-2.3, .62)]
nm = seg('signT') # whichever way you go, it was the other one
adds(nm, [lathe([(1.2, -.3), (1.2, .4), (.6, .8), (.02, .8)], BRASS, 10), pole((0, 0, 0), (0, 14.0, 0), .36, WOODP2, 7, .8)] + [s for y, a, k in ((12.4, 14, 1.25), (9.9, 196, 1.15), (7.4, -36, 1.05)) for m in [rot(0, a, 0)] for P in [P_((0, y, 0), m)] for s in [plate([(x * k, y_ * k) for x, y_ in HAND], .36, PAPER, m, tuple(P(1.2 * k, 0, -.42)), 0, 25)] + [box(tuple(P(-.9 * k, 0, -.42)), (.9 * k, 1.5 * k, .5), WAX if y > 10 else INKB, m)]])
LM, LG = lantern((0, 17.6, 0), 1.3, 3.2, GLOW, BRASS2, 6); adds(nm, LM + [pole((0, 13.8, 0), (0, 14.5, 0), .5, BRASS, 6)]); adds(nm, LG, 'g')
nm = seg('pileL'); adds(nm, [s for i, (x, z, a, c) in enumerate(((0, 0, 14, PAPER), (.2, .1, -20, INKL), (-.1, 0, 40, PAPER2), (.1, -.1, 8, PAPER))) for s in flat_((x, .12 + .2 * i, z), 2.6, a, c, INKB if c is INKL else PAPER2, .18, i == 3)] + flat_((2.3, .1, 1.0), 2.2, 60, PAPER, PAPER2, .16, True) + flat_((-1.7, .1, 1.7), 2.0, -30, PAPER2, PAPER3))
nm = seg('sackL'); SACK = _t('#6c5030', '#d8b47c'); adds(nm, [lathe([(.02, 0), (1.5, .05), (1.85, .7), (1.7, 1.7), (1.1, 2.5), (.95, 2.7), (1.35, 3.2), (1.1, 3.1), (.02, 2.6)], SACK, 11, hard=60, wob=lambda a, y: 1 + .06 * math.sin(3 * a + y)), ring(1.02, .13, STRR, (0, 2.64, 0), None, 10, 4)] + [s for x, z, rz, ry, c in ((-.4, -.2, 14, 10, PAPER), (.4, .1, -16, -24, INKL), (0, .4, 3, 50, PAPER2)) for s in bit((x, 3.5, z), 1.7, rot(-12, ry, rz), c, INKB if c is INKL else PAPER3)] + flat_((2.3, .1, -.7), 1.9, 24, PAPER, PAPER2, .16, True))
nm = seg('inkB') # somebody began, and went to look for the right word
adds(nm, [box((-4.6, 3.3, 0), (9.4, 6.6, 9.4), GLASSB, None, 1.0, .96, 50), lathe([(3.0, 6.4), (3.0, 7.7), (3.5, 7.9), (3.5, 8.7), (2.6, 8.7), (2.5, 7.9), (.02, 7.8)], lambda p, n: rgb('#141a4c') if math.hypot(p[0] + 4.6, p[2]) < 2.55 else BRASS(p, n), 16, (-4.6, 0, 0), None, 40), box((-4.6, 4.0, -4.78), (4.6, 3.2, .12), PAPER), box((6.2, .4, -.6), (12.4, .5, 13.4), PAPER, rot(0, 12, 0))] + quill((-3.6, 6.0, .4), (3.4, 25.0, 3.0), 2.7, (-1.6, 1.0, 0), (.93, -.34, .1), PAPER, TEAL, 12) + wax((-4.6, 4.0, -4.86), 1.1, None, 'h', WAX, 12) + [mark([(-w_ / 2, -.16), (w_ / 2, -.16), (w_ / 2, .16), (-w_ / 2, .16)], tuple(Vector((6.2, .7, -.6)) + rot(0, 12, 0) @ Vector((dx, 0, dz))), rot(0, 12, 0) @ rot(90, 0, 0), 1, INKB) for w_, dx, dz in ((7.6, -.8, -4.0), (8.6, -.3, -2.4), (6.4, -1.4, -.8), (2.0, -3.6, .8))] + [ball((1.6, .8, 3.6), (1.1, .3, .8), INKD, None, 1)])
nm = seg('mugB') # the night clerk's tea. There is always one light on
CUPC = lambda p, n: mix(PAPER(p, n), INKB(p, n), 1 if 2.3 < p[1] < 3.3 or 8.2 < p[1] < 8.8 else 0)
adds(nm, [lathe([(.02, 0), (7.0, .1), (8.2, .9), (8.2, 1.2), (4.6, 1.0), (.02, 1.0)], CUPC, 20, (-2.4, 0, 0), None, 40), lathe([(4.0, 1.0), (4.6, 1.6), (4.9, 9.4), (4.9, 9.7), (4.4, 9.7), (4.3, 8.8), (.02, 8.8)], lambda p, n: rgb('#a8541c') if math.hypot(p[0] + 2.4, p[2]) < 4.38 and p[1] < 9.3 else CUPC(p, n), 20, (-2.4, 0, 0), None, 40), tube([(2.2, 8.2, 0), (5.2, 8.2, 0), (5.6, 5.2, 0), (4.2, 3.2, 0), (2.0, 3.0, 0)], [.62] * 5, INKB, 7, 11, 1, V3)] + [smoke([(-2.4 + dx, 9.6, dz), (-1.6 + dx, 12.6, dz), (-3.4 + dx, 16.0, dz), (-2.0 + dx, 19.6, dz)], .62, _t('#a8a4c4', '#fff4e4', .3), 9, 5, .7, V3) for dx, dz in ((-1.2, .6), (1.6, -.6))] + wax((-2.4, 5.8, -4.84), 1.35, rot(3, 0, 0), 'h', WAX, 13))
adds(nm, [lathe([(.02, 0), (3.0, 0), (3.2, .3), (3.2, 1.0), (2.9, 1.3), (.02, 1.3)], _t('#a8642c', '#f0b870'), 16, (8.0, 0, -3.4), None, 40, lambda a, y: 1 + .035 * math.cos(a * 8))] + [ball((8.0 + math.cos(a) * r_, 1.3, -3.4 + math.sin(a) * r_), .2, WOODP2, None, 1) for a, r_ in ((0, 1.6), (1.6, 1.8), (3.2, 1.5), (4.7, 1.8), (.8, .2))] + flat_((8.2, .2, 4.6), 5.4, 30, PAPER, PAPER2, .3, True))

# ---- the tube works: it left here at once. Then it took a wrong turn
nm = seg('tubeT'); adds(nm, pipe([(-1.6, -.4, 0), (-1.6, 9, 0), (-1.4, 14.6, 0), (1.2, 17.0, -.4), (3.6, 15.2, -1.0), (3.8, 12.6, -1.2)], 1.05, 17, 9, BRASS, (.08, .36, .58, .8)) + horn((3.8, 12.4, -1.2), 1.15, (0, -1, 0), BRASS, 11) + [box((3.8, 9.4, -1.2), (2.4, 1.7, .16), PAPER, rot(8, 24, 14)), box((3.0, 6.0, -.8), (2.4, 1.7, .16), INKL, rot(-20, -30, -24)), lathe([(1.9, -.3), (1.9, .4), (1.1, .9), (.02, .9)], INKB, 10, (-1.6, 0, 0)), ring(1.3, .2, WAX, (-1.6, 6.0, -1.9), rot(90, 0, 0), 11, 4), pole((-1.6, 6, -.9), (-1.6, 6, -2.0), .22, BRASS2, 5)] + [box((-1.6, 6, -1.9), (2.4, .22, .2), WAX, rot(0, 0, a)) for a in (0, 60, 120)])
nm = seg('tubeT2')
for x, z, h, a in ((-2.6, .4, 10.6, 16), (0, .8, 16.4, 0), (2.7, -.2, 13.2, -18)): d = rot(0, a, 0) @ Vector((0, .2, -1)); adds(nm, pipe([(x, -.4, z), (x, h * .6, z), (x, h - 1.0, z), tuple(Vector((x, h, z)) + d * 1.2)], .92, 9, 8, BRASS, (.05, .5)) + horn(tuple(Vector((x, h, z)) + d * 1.3), 1.0, tuple(d), BRASS, 10))
adds(nm, [box((0, .5, .4), (8.4, 1.4, 3.6), INKB, None, .2)] + capsule((0, 16.7, -1.7), 3.4, .84, (0, .2, -1), 9) + [box((3.6, 13.6, -3.0), (2.2, 1.5, .16), PAPER, rot(-60, -20, 6))])
nm = seg('capL'); adds(nm, capsule((0, .86, 0), 3.6, .86, (1, 0, .4), 9) + capsule((1.6, .7, 2.0), 2.8, .7, (.6, 0, -1), 9, WAX))
nm = seg('valveL'); adds(nm, [lathe([(1.7, 0), (1.7, .5), (1.1, .9), (1.0, 1.6), (1.4, 2.3), (1.9, 2.6), (1.7, 2.7), (1.1, 2.2), (.02, 1.9)], BRASS, 11, hard=45)] + [s for x, z, rz, ry, c in ((-.4, 0, 16, 20, PAPER), (.5, .2, -20, -30, INKL), (0, -.3, 0, 60, PAPER2)) for s in bit((x, 3.2, z), 1.6, rot(-10, ry, rz), c, PAPER3)])
nm = seg('junctB') # all the way there and all the way back
adds(nm, pipe([(-10.6, -.4, 1), (-10.4, 9, 1), (-6.4, 14.6, .4), (0, 16.2, 0), (6.4, 14.6, .4), (10.4, 9, 1), (10.6, -.4, 1)], 1.35, 26, 9, BRASS, (.04, .22, .4, .6, .78, .96)) + pipe([(-6.8, -.4, -1), (-6.6, 5.4, -1), (-3.4, 9.0, -.6), (0, 9.6, -.4)], 1.0, 12, 8, COPPER, (.06, .5)) + pipe([(6.8, -.4, -1), (6.6, 5.4, -1), (3.4, 9.0, -.6), (0, 9.6, -.4)], 1.0, 12, 8, COPPER, (.06, .5)) + [lathe([(2.6, -1.3), (2.9, -1.0), (2.9, 1.0), (2.6, 1.3)], BRASS2, 16, (0, 9.6, -.4), rot(90, 0, 0), 40), lathe([(2.5, 0), (2.3, .3), (.02, .3)], PAPER, 16, (0, 9.6, -1.7), rot(-90, 0, 0), 40), box((.5, 10.2, -2.1), (.26, 2.0, .1), WAX, rot(0, 0, -38)), ball((0, 9.6, -2.1), .34, BRASS, None, 1)] + [box((math.sin(a) * 1.8, 9.6 + math.cos(a) * 1.8, -2.06), (.18, .5, .08), INKC, rot(0, 0, -math.degrees(a))) for a in [math.radians(q) for q in range(-120, 121, 40)]] + [pole((0, 12.2, -.2), (0, 15.2, -.1), .5, BRASS2, 7), box((0, .4, .4), (24, 1.0, 5.6), INKB, None, .2)] + capsule((-2.6, 1.8, -1.6), 4.4, 1.0, (1, 0, .3), 9) + capsule((3.4, 1.7, -1.2), 3.6, .9, (1, 0, -.5), 9, WAX))
nm = seg('pumpB') # it breathes in, and every letter in town leans a little
adds(nm, [lathe([(.02, -7.6), (2.6, -7.2), (4.2, -5.6), (4.6, -4.4), (4.6, 4.4), (4.2, 5.6), (2.6, 7.2), (.02, 7.6)], COPPER, 16, (0, 6.6, 0), rot(0, 0, 90), 40)] + [ring(4.66, .28, BRASS, (x, 6.6, 0), rot(0, 0, 90), 16, 4) for x in (-4.4, 0, 4.4)] + [box((x, 1.4, 0), (1.6, 3.4, 7.0), INKB, None, .2) for x in (-4.4, 4.4)] + pipe([(-2.6, 10.6, 0), (-2.8, 14.0, 0), (-5.0, 17.0, -.6), (-7.6, 17.4, -1.6)], .95, 10, 8, BRASS, (.1, .5)) + horn((-7.7, 17.4, -1.7), 1.0, (-1, .05, -.45), BRASS, 11) + pipe([(3.0, 10.6, 0), (3.2, 15.4, 0), (4.6, 18.6, -.6), (5.0, 21.0, -.8)], .95, 10, 8, BRASS, (.1, .5)) + horn((5.0, 21.2, -.8), 1.0, (.1, 1, -.1), BRASS, 11) + [s for x, c in ((-2.4, WAX), (2.4, TEAL)) for s in [lathe([(1.7, 0), (1.7, .4), (1.4, .4), (1.4, .2), (.02, .2)], lambda p, n, x=x: BRASS(p, n) if math.hypot(p[0] - x, p[1] - 6.8) > 1.38 else PAPER(p, n), 14, (x, 6.8, -4.4), rot(-90, 0, 0), 30), box((x + .3, 7.2, -4.8), (.2, 1.4, .1), c, rot(0, 0, -40))]])
snowed(nm, [(-10.4, 17.0, -3.0), (-12.6, 14.4, -4.2), (5.2, 24.4, -1.0), (6.8, 26.2, -.4)], 2.2, 3)

# ---- the stamp gallery: as large as doors, and some of them ajar
def easel(nm, x, z, w, h, kd, turn, lean=-5, base=True): m = rot(0, turn, 0) @ rot(lean, 0, 0); adds(nm, stamp_((x, h / 2 + .5, z), w, h, m, kd, .7, 6, 7, False, PAPER, True)); base and adds(nm, [box((x, .45, z), (w * .86, .9, 2.6), WOODP2, rot(0, turn, 0), .1)])
nm = seg('stampT'); easel(nm, 0, 0, 9.6, 12.2, 'moon', 8)
nm = seg('stampT2'); easel(nm, -2.4, .6, 7.6, 9.6, 'whale', 16); easel(nm, 4.0, -1.2, 5.6, 7.0, 'flower', -20)
nm = seg('stampT3'); easel(nm, 0, 0, 9.0, 11.4, 'house', -10); adds(nm, handstamp((6.4, 0, -1.4), 6.4, None, WOODP, 10))
nm = seg('punchT'); adds(nm, handstamp((0, 0, 0), 16.4, rot(0, 0, 4), WOODP, 14))
nm = seg('padL'); adds(nm, [box((0, .4, 0), (3.4, .8, 2.4), INKB, rot(0, 14, 0), .08), box((0, .82, 0), (3.0, .16, 2.0), WAX, rot(0, 14, 0)), box((-.4, 1.8, 1.5), (3.4, 2.4, .3), INKB, rot(0, 14, 0) @ rot(-14, 0, 0))])
nm = seg('loosL'); adds(nm, stamp_((0, 1.3, 0), 2.1, 2.6, rot(-16, 24, 6), 'bird', .16, 4, 5, False, PAPER, True) + stamp_((2.3, .12, .8), 1.9, 2.3, rot(0, 30, 0) @ rot(90, 0, 0), 'fish', None, 4, 5) + stamp_((-1.9, .12, 1.2), 1.9, 2.3, rot(0, -40, 0) @ rot(90, 0, 0), 'heart', None, 4, 5))
nm = seg('albumB') # every place a letter could have gone
for q, ks in ((1, ('peak', 'boat', 'heart', 'key')), (-1, ('fish', 'moon', 'flower', 'bird'))):
    m = rot(0, q * 24, 0); P = P_((0, .3, 2.2), m); adds(nm, [box(tuple(P(q * 6.0, 7.2, .5)), (12.4, 14.4, .7), LEATH, m, .1), box(tuple(P(q * 5.7, 7.2, -.2)), (11.2, 13.4, .9), PAPER2, m)]); [adds(nm, stamp_(tuple(P(q * x, y, -.72)), 4.0, 5.0, m, k_, None, 5, 6)) for k_, (x, y) in zip(ks, ((3.1, 10.4), (8.3, 10.4), (3.1, 4.2), (8.3, 4.2)))]; adds(nm, [box(tuple(P(q * 11.6, y, -.05)), (1.3, 1.3, 1.6), BRASS, m) for y in (.8, 13.6)])
nm = seg('franksB') # one for every reason: moved, unknown, too late
adds(nm, [lathe([(5.0, 0), (5.0, .8), (1.2, 1.5), (.7, 2.4), (.6, 12.0), (.9, 12.4), (.02, 13.4)], BRASS2, 14, hard=40), ring(5.6, .4, BRASS, (0, 10.6, 0), None, 20, 5), ball((0, 13.8, 0), .9, BRASS, None, 1)] + [pole((0, 10.8, 0), (math.sin(a) * 5.6, 10.6, math.cos(a) * 5.6), .24, BRASS2, 4) for a in [i / 3 * math.pi for i in range(6)]] + [s for i in range(6) for a in [i / 3 * math.pi + .3] for s in handstamp((math.sin(a) * 5.6, 4.0, math.cos(a) * 5.6), 6.2, None, (WOODP, WAX, INKB)[i % 3], 9)] + flat_((8.6, .2, -4.4), 5.0, 20, PAPER, PAPER2, .3) + flat_((-8.0, .2, -5.0), 4.4, -30, PAPER2, PAPER3, .3, True))

# ---- the parcel yard: tied by somebody with cold hands
nm = seg('parcT'); [adds(nm, parcel((x, y, z), s, rot(0, a, 0), c, .16, k_, False, True, 0, 2.4)) for x, y, z, s, a, c, k_ in ((0, 2.7, 0, (7.0, 5.4, 6.0), 8, KRAFT, 'boat'), (.3, 7.3, .1, (5.6, 3.8, 5.0), -14, KRAFT2, 'flower'), (-.2, 11.2, 0, (4.4, 4.0, 4.0), 20, KRAFT, 'moon'))]; adds(nm, parcel((.1, 14.5, 0), (3.2, 2.6, 3.0), rot(0, -10, 0), INKL, .15, 'heart', True, True, 0, 2.4))
nm = seg('twineT') # it was going to be used for something
adds(nm, [lathe([(3.0, 0), (3.0, .6), (.8, 1.2), (.5, 2.4), (.02, 2.4)], WOODP, 12), pole((0, 2, 0), (0, 15.0, 0), .34, BRASS, 6), ball((0, 8.4, 0), 4.9, STRING, None, 2)] + [ring(4.95, .34, (STRW, STRING, STRR)[i % 3], (0, 8.4, 0), rot(ax, ay, 0), 18, 4) for i, (ax, ay) in enumerate(((18, 20), (62, 10), (70, 70), (62, 130), (34, 60), (38, 150), (84, 20), (50, 100)))] + twine([(4.0, 5.4, -1.8), (5.4, 2.4, -2.4), (4.6, .3, -3.6), (7.0, .3, -4.8), (6.0, .3, -6.6)], .26, 18, STRW, STRR, 5))
nm = seg('parcL'); adds(nm, parcel((0, 1.0, 0), (2.8, 2.0, 2.2), rot(0, 16, 0), KRAFT, .1, 'key', True, True, 0, 2.6) + parcel((2.5, .7, .9), (1.9, 1.4, 1.8), rot(0, -28, 0), INKL, .09, None, False, True, 0, 2.6))
nm = seg('tagL'); adds(nm, tag((0, 3.3, 0), 1.25, rot(-10, 20, 8), PAPER, 'h') + tag((2.0, .1, .4), 1.1, rot(0, 50, 0) @ rot(88, 0, 0), WAX, None) + twine([(0, 3.0, 0), (.6, 3.6, .2), (1.6, 1.6, .6), (2.0, .3, .5)], .08, 9, STRW, STRR, 4))
nm = seg('scaleB') # so that is what it weighed
adds(nm, [box((0, 1.1, 1.0), (15.0, 2.2, 9.0), INKB, None, .4), box((0, 2.4, 1.0), (13.6, .5, 7.8), BRASS, None, .1), box((0, 7.4, 4.0), (3.4, 10.4, 2.4), INKB, None, .3), lathe([(4.7, 0), (4.5, 1.0), (4.0, 1.0), (4.0, .8), (.02, .8)], lambda p, n: BRASS(p, n) if math.hypot(p[0], p[1] - 14.6) > 3.95 else PAPER(p, n), 20, (0, 14.6, 4.2), rot(-90, 0, 0), 30), box((1.1, 15.7, 3.2), (.34, 3.2, .16), WAX, rot(0, 0, -46)), lathe([(.6, 0), (.02, .4)], BRASS, 8, (0, 14.6, 3.4), rot(-90, 0, 0))] + [box((math.sin(a) * 3.3, 14.6 + math.cos(a) * 3.3, 3.34), (.24, .7, .1), INKC, rot(0, 0, -math.degrees(a))) for a in [i / 12 * math.tau for i in range(12)]] + parcel((-2.2, 5.0, -.4), (6.0, 4.6, 5.0), rot(0, 10, 0), KRAFT, .16, 'fish', True, True, 0, 2.2) + parcel((4.2, 4.1, -.2), (3.6, 2.8, 3.4), rot(0, -16, 0), WAX, .14, None, True, True, 0, 2.4))
nm = seg('dareB') # nobody has dared to open it. It has started to look out
adds(nm, parcel((0, 6.4, 0), (15, 12.6, 12), rot(0, 6, 0), KRAFT2, .3, 'peak', True, True, 0, 2)); m = rot(0, 6, 0); P = P_((0, 6.4, 0), m)
for x, y in ((2.8, 1.6), (5.3, 1.7)): o = [(math.cos(a) * r_, math.sin(a) * r_ * .8) for i, a in enumerate([j / 12 * math.tau for j in range(12)]) for r_ in [1.25 if i % 2 else .95]]; adds(nm, [plate([(a * 1.25, b_ * 1.25) for a, b_ in o], .16, PAPER2, m, tuple(P(x, y, -6.06))), mark(o, tuple(P(x, y, -6.18)), m, 1, '#120c14')]); S.add(nm, ball(tuple(P(x, y, -6.2)), (.62, .5, .2), '#d0700c', m, 1), 'g'); S.add(nm, ball(tuple(P(x - .1, y, -6.4)), (.16, .4, .1), INKC, m, 1))
adds(nm, [mark([(x0, 0), (x0 + .5, .1), (x0 + 1.0, -3.6), (x0 + .7, -3.6)], tuple(P(2.4, -1.4, -6.06)), m, 1, PAPER2) for x0 in (0, 1.2, 2.4)] + flat_((-11, .2, -5), 4.6, 24, PAPER, PAPER2, .3, True))

# ---- the letter wood: what is never answered grows
BARK = grain('#2a2448', '#6c60a0', .8)
def tree(nm, at, h, seed, n=13, w=2.3, spread=1.0, trunk=1.0):
    r_ = random.Random(seed); at = Vector(at); top = at + Vector((r_.uniform(-.6, .6), h * .5, 0)); adds(nm, [tube([tuple(at + Vector((0, -.4, 0))), tuple(at + Vector((.3, h * .25, .2))), tuple(top)], [1.15 * trunk, .72 * trunk, .56 * trunk], BARK, 7, 6, 1, V3)])
    for i in range(5):
        a = i / 5 * math.tau + r_.uniform(-.3, .3); d = Vector((math.cos(a), 0, math.sin(a))); L = h * (.3 if i % 2 else .24) * spread; e = top + d * L + Vector((0, h * (.2 + .13 * (i % 3)), 0)); adds(nm, [tube([tuple(top - Vector((0, h * .06, 0))), tuple(top + d * L * .5 + Vector((0, h * .1, 0))), tuple(e)], [.42 * trunk, .3 * trunk, .1], BARK, 5, 4, 1, V3)])
        for j in range(n):
            v = Vector((r_.gauss(0, 1), r_.gauss(0, 1), r_.gauss(0, 1))).normalized(); p = e + Vector((v.x * w * 1.25, v.y * w * .9, v.z * w * 1.25)); t = math.degrees(math.atan2(-v.x, -v.z)); c = (PAPER, PAPER, INKL, PAPER2)[(i + j) % 4]; adds(nm, bit(tuple(p), 1.9, rot(0, t, 0) @ rot(r_.uniform(-34, 24), 0, r_.uniform(-30, 30)), c, INKB if c is INKL else PAPER3 if c is PAPER2 else PAPER2))
nm = seg('treeT'); tree(nm, (0, 0, 0), 15.6, 3)
nm = seg('treeT2'); tree(nm, (-1.2, 0, 0), 12.6, 8); LM, LG = lantern((2.7, 7.0, -1.0), .9, 2.4, GLOW, BRASS2, 6); adds(nm, LM + [pole((2.6, 9.6, -.8), (2.7, 7.4, -1.0), .07, STRR, 4)]); adds(nm, LG, 'g')
nm = seg('candT') # burning low, but burning
CW = _t('#cda468', '#fff0cc', .3); adds(nm, [lathe([(3.8, .2), (4.2, .5), (4.2, 1.1), (3.7, 1.2), (3.4, .7), (.02, .7)], BRASS, 16, hard=36), ring(1.0, .22, BRASS, (4.9, 1.0, 0), rot(90, 0, 0), 10, 4), lathe([(2.0, .6), (1.9, 1.4), (1.7, 1.8), (1.65, 11.4), (1.8, 11.9), (1.5, 12.0), (1.1, 11.5), (.02, 11.4)], CW, 12, hard=50, wob=lambda a, y: 1 + .06 * math.sin(3 * a + y * .5))] + drips([(math.sin(a) * 1.74, 11.6, math.cos(a) * 1.74) for a in (.4, 1.7, 3.0, 4.1, 5.4)], 5.2, .36, CW, 5) + [pole((0, 11.4, 0), (.1, 12.7, 0), .12, INKC, 4)])
S.add(nm, tube([(.1, 12.3, 0), (0, 13.4, 0), (.2, 14.9, 0), (.05, 16.2, 0)], [.3, .8, .5, .02], GLOW, 7, 6, 1, V3), 'g')
nm = seg('letL'); r_ = random.Random(6); adds(nm, [s for i in range(9) for a in [i * 2.4] for q in [.42 * i ** .7] for s in flat_((math.cos(a) * q, .1 + .13 * (8 - i) * .7, math.sin(a) * q), 1.7, r_.uniform(0, 360), (PAPER, PAPER2, PAPER, INKL)[i % 4], (PAPER2, PAPER3, PAPER2, INKB)[i % 4], .12, i == 0, r_.uniform(-12, 12))])
nm = seg('waxL'); adds(nm, [box((0, .45, 0), (4.0, .9, .9), WAX, rot(0, 24, 0), .06), box((.6, .4, 1.6), (3.4, .8, .8), INKL, rot(0, -14, 0), .06)] + wax((-2.0, .05, 1.0), .95, rot(90, 0, 0), 'h', WAX, 11))
nm = seg('sproutL'); adds(nm, [tube([(x, 0, z), (x + .2, 1.6, z), (x + dx, 2.9, z)], [.16, .13, .06], BARK, 4, 4, 1, V3) for x, z, dx in ((0, 0, .5), (1.8, .8, -.3))] + [s for x, y, z, t, c in ((.5, 3.2, 0, 10, PAPER), (-.5, 2.3, .1, 60, INKL), (1.5, 3.1, .8, -30, PAPER2), (2.5, 2.2, .8, 20, PAPER)) for s in bit((x, y, z), 1.4, rot(-14, t, 14), c, PAPER3 if c is not INKL else INKB)])
nm = seg('benchB') # it said: I will wait here
tree(nm, (-5.2, 0, 3.0), 19.5, 21, 15, 2.8, 1.0, 1.35); adds(nm, [box((3.0, 3.0, 0), (11.0, .6, 3.6), WOODP, None, .08), box((3.0, 5.6, 1.9), (11.0, 1.2, .5), WOODP, rot(-8, 0, 0), .08), box((3.0, 7.2, 2.1), (11.0, 1.2, .5), WOODP, rot(-8, 0, 0), .08)] + [tube([(x, 0, -1.4), (x, 2.6, -1.2), (x, 3.0, 1.2), (x, 8.0, 2.5)], [.3, .28, .28, .24], BRASS2, 5, 8, 1, (1, 0, 0)) for x in (-1.6, 7.6)] + [tube([(x, 0, 2.0), (x, 3.0, 1.3)], [.3, .28], BRASS2, 5, 1, 1, (1, 0, 0)) for x in (-1.6, 7.6)] + flat_((1.4, 3.42, -.2), 2.6, 20, PAPER, PAPER2, .2, True)); LM, LG = lantern((5.4, 6.4, -.2), 1.0, 2.9, GLOW, BRASS2, 6); adds(nm, LM); adds(nm, LG, 'g')
nm = seg('waxB') # sealed, and then not sent
m = rot(0, 10, 0); adds(nm, [box((0, .5, 0), (22, .8, 15), PAPER, m), mark([(-10.4, 7.0), (0, -1.0), (10.4, 7.0)], (0, .94, 0), m @ rot(90, 0, 0), 1, PAPER2)] + rim((0, .95, 0), 22, 15, m @ rot(90, 0, 0), .9, 13, 8) + [wax_ for wax_ in wax((0, .95, .4), 4.4, m @ rot(90, 0, 0), 'h', WAX, 22, 3, .3)] + handstamp((8.0, 1.0, -3.6), 12.5, rot(4, 0, -7), WOODP, 13) + [box((-8.2, 3.6, 2.6), (2.0, 13.0, 2.0), WAX, rot(24, 20, 38), .12), lathe([(.02, 0), (1.5, .1), (1.7, .5), (.02, .5)], WAX, 10, (-4.6, .9, -2.8), None, 50, lambda a, y: 1 + .12 * math.sin(3 * a))])
LOW = ('pileL', 'sackL', 'capL', 'valveL', 'padL', 'loosL', 'parcL', 'tagL', 'letL', 'waxL', 'sproutL')
for nm in LOW: # small things have to be giant too, or the big steps look swept
    for shapes in S.segs[nm]['mats'].values():
        for sh in shapes:
            for v in sh.bm.verts: v.co *= 1.6
            sh.color = (lambda p, n, c=sh.color: c(tuple(x / 1.6 for x in p), n))

# ---- edges: one wall of pigeonholes as long as the road. Whatever has no address ends up here
WALLC, HOLE = grain('#1c2458', '#4c5cac', .5), _t('#0c0e28', '#1c2250')
def wall(nm, v):
    r_ = random.Random(40 + v); W2, x0, dx, y0, dy = 53.2, -26.6, 53.2 / 9, 1.6, 7.3; adds(nm, [box((0, .4, 2.6), (W2, 2.6, 7.4), WOODP2), box((0, 12, 5.0), (W2, 24, 1.6), HOLE), box((0, y0 + 3 * dy + 1.2, 2.2), (W2, 1.6, 8.0), WALLC), box((0, y0 + 3 * dy + 2.4, 2.0), (W2, .8, 9.0), BRASS2)] + [box((0, y0 + dy * i, 2.0), (W2, .8, 6.4), WALLC) for i in (1, 2)] + [box((x0 + dx * i + (0 if 0 < i < 9 else .4 if i == 0 else -.4), y0 + 1.5 * dy, 2.0), (.8, 3 * dy, 6.2), WALLC) for i in range(10)])
    pick = [(i, j) for j in range(3) for i in range(9)]; r_.shuffle(pick); lit, birds, full = pick[:5], pick[5:7], pick[7:19]
    for i, j in lit: x, y = x0 + dx * (i + .5), y0 + dy * (j + .5) + .2; S.add(nm, mark(rect(-dx / 2 + .4, -dy / 2 + .3, dx / 2 - .4, dy / 2 - .5), (x, y, 3.6), None, 1, '#c8680c'), 'g')
    for i, j in lit[:3] + full:
        x, y = x0 + dx * (i + .5), y0 + dy * j + .4; k_ = r_.choice((0, 0, 1)) # envelopes and bundles; upright and narrow they would be books
        if k_: adds(nm, [box((x + r_.uniform(-.3, .3), y + .42 + .8 * q, .3 + .3 * q), (4.2, .6, 3.6), (PAPER, INKL, PAPER2)[(i + q) % 3], rot(0, r_.uniform(-14, 14), 0)) for q in range(2 + (i + j) % 2)] + [box((x, y + .8, -1.4), (.4, 1.9, .5), STRR)])
        else:
            for q in range(2): c = (PAPER, INKL, PAPER2, KRAFT)[(i + j + q * 3) % 4]; m = rot(-9, 0, r_.uniform(-13, 13)); C = Vector((x + (.5 - q) * .9, y + 1.75 + .5 * q, .2 + 1.0 * q)); adds(nm, [box(tuple(C), (4.3, 3.0, .3), c, m), mark([(-2.05, 1.42), (0, -.3), (2.05, 1.42)], tuple(C + m @ Vector((0, 0, -.19))), m, 1, INKB if c is INKL else PAPER3 if c is not PAPER else PAPER2)] + ([mark(disc(.42, 7), tuple(C + m @ Vector((0, -.25, -.24))), m, 1, WAX)] if (i + q) % 2 else []))
    for i, j in birds: adds(nm, pigeon((x0 + dx * (i + .5), y0 + dy * j + .4, .6), 2.5, r_.uniform(-24, 24)))
    snowed(nm, [(r_.uniform(-24, 24), r_.uniform(27, 58), r_.uniform(-4, 7)) for _ in range(7)], 2.7, v)
wall(seg('cliffP1'), 0); wall(seg('cliffP2'), 1)
nm = seg('ledgeP') # the counter
adds(nm, [box((0, 3.0, 1.0), (26.8, 6.2, 2.0), WALLC), box((0, 6.4, .7), (26.8, .9, 3.6), WOODP), box((0, 5.2, -.2), (26.8, 1.3, .5), PAPER)] + slants((0, 5.2, -.47), 26.8, 1.0, None, 15) + [box((x, 2.6, -.15), (7.0, 3.4, .5), INKD) for x in (-8.9, 0, 8.9)] + [box((x, 3.0, -.45), (4.4, 1.2, .3), BRASS) for x in (-8.9, 0, 8.9)] + [box((x, 3.0, -.62), (3.4, .5, .1), INKC) for x in (-8.9, 0, 8.9)] + [box((x, 3.4, -.2), (.7, 6.8, 2.5), BRASS2) for x in (-13.0, -4.45, 4.45)] + bit((.2, 3.1, -1.1), 2.6, rot(-70, 10, 0)) + handstamp((-6.0, 6.85, .8), 2.8, None, WOODP, 7) + flat_((5.6, 6.95, .8), 2.2, 24, PAPER, PAPER2, .18, True))
nm = seg('lampP'); adds(nm, [lathe([(1.7, -.3), (1.7, .5), (.9, 1.0), (.42, 1.6), (.36, 5.0), (.7, 5.3), (.36, 5.6), (.3, 10.4), (.02, 10.5)], BRASS2, 8, hard=40), tube([(0, 9.8, 0), (.3, 11.6, 0), (1.8, 12.2, 0), (2.9, 11.3, 0), (2.9, 10.6, 0)], [.26, .24, .22, .2, .18], BRASS2, 5, 8, 1, V3), ring(.42, .16, STRR, (0, 7.4, 0), None, 8, 4), ring(.42, .16, STRW, (0, 7.75, 0), None, 8, 4)]); LM, LG = lantern((2.9, 10.3, 0), 1.35, 3.4, GLOW, BRASS2, 6, None, False); adds(nm, LM); adds(nm, LG, 'g')
def rail_(x, tilt):
    for q in (1, -1):
        for k, z in enumerate((.2, -8.0, -16.2)): y = -z * 6 / 16; adds('stairs', handstamp((x * q, y - 1.0, z), 7.0, None, (WOODP, WAX)[k % 2], 8))
        adds('stairs', twine([(x * q, 3.6, .2), (x * q, 5.2, -4.0), (x * q, 6.6, -8.0), (x * q, 8.2, -12.0), (x * q, 9.6, -16.2)], .3, 22, STRW, STRR, 5))
region_kit.stairs(S, ('#6c0c1c', '#b02430'), ('#8c6c44', '#cca870'), ('#1c2656', '#4458a4'), rail_)

# ---- far off: the rest of the office. It goes on like this for some time
def cabinet(nm, w, h, rows, cols, seed, y=-8, roof=True, at=(0, 0), col=WALLC):
    r_ = random.Random(seed); X, Z = at; adds(nm, [box((X, y + h / 2, Z), (w, h, w), col), box((X, y + h + .6, Z), (w * 1.12, 1.4, w * 1.12), BRASS2)]); L = ([], [], [])
    for f_ in range(4):
        m = rot(0, f_ * 90, 0); P = P_((X, y, Z), m)
        for i in range(cols):
            for j in range(rows): k_ = r_.random(); L[0 if k_ < .3 else 1 if k_ < .62 else 2].append(facing([P((i + .5 + sx * .38) * w / cols - w / 2, h * (.16 + .8 * (j + .5 + sy * .36) / rows), -w / 2 - .12) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))], m @ Vector((0, 0, -1))))
    S.add(nm, sheet(L[0], '#c8680c'), 'g'); adds(nm, [sheet(L[1], '#0e1230'), sheet(L[2], PAPER3)])
    if roof: adds(nm, [lathe([(w * .78, 0), (w * .3, h * .1), (.02, h * .2)], INKB, 4, (X, y + h + 1.2, Z), rot(0, 45, 0), 20), ball((X, y + h * 1.2 + 1.6, Z), 1.1, BRASS, None, 1)])
nm = seg('farcab'); cabinet(nm, 14.5, 54, 8, 3, 2)
nm = seg('farcab2'); cabinet(nm, 12.5, 70, 10, 3, 5); cabinet(nm, 10, 34, 5, 2, 9, -8, True, (12.4, 4))
nm = seg('farstack') # letters, piled up by somebody who did not want to look
r_ = random.Random(4); y = -8
for i in range(13): h_ = (4.2, 3.4, 5.0)[i % 3]; w_ = 15.6 - .5 * i; adds(nm, [box((1.1 * math.sin(i * 1.3), y + h_ / 2, .9 * math.cos(i * 1.9)), (w_, h_ * .92, w_ * .8), (PAPER2, INKL, PAPER, KRAFT, PAPER3)[i % 5], rot(0, 13 * math.sin(i * 2.1), 0))]); y += h_
LM, LG = lantern((.4, y + 7.6, .4), 2.6, 7.6, GLOW, BRASS2, 6); adds(nm, LM + twine([(-7.6, 0, 0), (-8.3, 10, -.4), (-7.0, 22, .3), (-6.4, 34, 0), (-5.6, y, 0), (0, y + .4, 0), (5.6, y, 0), (6.4, 34, 0), (7.0, 22, 0), (8.3, 10, 0), (7.6, 0, 0)], .55, 34, STRW, STRR, 4)); adds(nm, LG, 'g')
nm = seg('farhand'); adds(nm, handstamp((0, -8, 0), 70, Matrix.Diagonal((.62, 1, .62)), WOODP, 12, BRASS2))
nm = seg('farquill'); adds(nm, [box((0, -1, 0), (15, 14, 15), INKB, None, 1.4, .92, 50), lathe([(4.6, 6), (4.6, 8.6), (5.4, 9.0), (5.4, 11), (.02, 11)], BRASS2, 10)] + quill((0, 8, 0), (7.0, 72, 2), 7.4, (-5.0, 0, 0), (.99, -.12, .1), PAPER, INKL, 11, False))
nm = seg('fartube'); adds(nm, pipe([(0, -8, 0), (0, 24, 0), (-.6, 44, 0), (3.0, 54, -1), (9.0, 55, -3)], 3.1, 13, 9, BRASS2, (.2, .45, .7)) + horn((9.4, 55, -3.2), 3.2, (1, 0, -.4), BRASS2, 11) + pipe([(-7.0, -8, 3), (-7.0, 20, 3), (-7.6, 33, 3)], 2.2, 7, 8, COPPER2, (.3, .7)) + horn((-7.6, 33.4, 3), 2.3, (-.1, 1, 0), COPPER2, 10))
for i, nm in enumerate(('farcab', 'farcab2', 'farstack', 'farhand', 'farquill', 'fartube')): r_ = random.Random(i + 70); snowed(nm, [(r_.uniform(-19, 19), r_.uniform(18, 84), r_.uniform(-9, 9)) for _ in range(8)], 3.4, i)

# ---- behind the arena: somebody's front door. The light in the hall is on, and the flap is open
nm = seg('door'); CZ = 24; DOOR, DOOR2, STONE_, STONE2 = _t('#5c0e20', '#b03040'), _t('#440a18', '#8c2434'), _t('#8c7c90', '#dcc8b8', .34), _t('#5a5478', '#a094a8', .36)
P = lambda x, y, z=0: (x, y, CZ + z)
adds(nm, [box(P(0, 6 - 2.2 * i, -16 - 4.5 * i), (112 + 9 * i, 3.4, 26), (STONE_, STONE2, STONE_)[i], None, .4) for i in range(3)]) # three steps up to it
adds(nm, [box(P(0, 67, 5), (66, 118, 5), DOOR2)] + [box(P(q * x, y, 1.6), (w_, h_, 2.4), DOOR, None, .5) for q in (1, -1) for x, y, w_, h_ in ((15.5, 96, 24, 48), (15.5, 33, 24, 40))] + [box(P(q * 15.5, y, .2), (w_, h_, 1.4), DOOR2, None, .3) for q in (1, -1) for y, w_, h_ in ((96, 17, 40), (33, 17, 32))] + [box(P(0, y, 2.0), (66, h_, 2.6), DOOR) for y, h_ in ((10, 5), (61, 13.4), (123, 6))])
for q in (1, -1): # the frame, two columns with lanterns
    adds(nm, [box(P(q * 39.5, 66, 1), (11, 120, 12), STONE_, None, .8), box(P(q * 39.5, 12, -1), (15, 9, 16), STONE2, None, .6), box(P(q * 39.5, 126, -.5), (15.5, 6, 15), STONE2, None, .6), box(P(q * 39.5, 66, -5.6), (5.4, 96, 1.4), STONE2)] + [lathe([(4.4, 0), (4.4, 1.2), (3.2, 2.0), (.02, 2.2)], BRASS, 12, P(q * 39.5, 84, -5.4), rot(-90, 0, 0)), tube([P(q * 39.5, 84, -7), P(q * 39.5, 88, -13), P(q * 39.5, 86, -17), P(q * 39.5, 82.4, -17)], [.9, .8, .8, .7], BRASS2, 6, 8)]); LM, LG = lantern(P(q * 39.5, 81, -17), 6.4, 19, '#d8780e', BRASS2, 8, None, True); adds(nm, LM); adds(nm, LG, 'g')
    # a clipped tree in a tub on either side, and it is made of letters like all of them
    X = q * 66; adds(nm, [lathe([(8.0, 0), (10.0, 14), (10.8, 14.6), (10.8, 17), (9.0, 17), (.02, 16)], INKB, 14, P(X, -1, -14), None, 40), ring(9.6, .7, BRASS, P(X, 9, -14), None, 14, 4), pole(P(X, 14, -14), P(X, 42, -14), 1.5, BARK, 7)]); r_ = random.Random(5 + q)
    for (y, R0, n) in ((36, 11.5, 60), (57, 8.6, 38), (72, 5.6, 22)):
        adds(nm, [ball(P(X, y, -14), R0 * .8, INKD, None, 2)])
        for i in range(n): v = 1 - 2 * (i + .5) / n; a = i * 2.39996; s_ = math.sqrt(1 - v * v); d = Vector((s_ * math.cos(a), v, s_ * math.sin(a))); c = (PAPER, PAPER2, PAPER, INKL)[i % 4]; adds(nm, bit(tuple(Vector(P(X, y, -14)) + d * R0), 5.6, face(d, (0, 1, .01)) @ rot(-16, 0, r_.uniform(-20, 20)), c, INKB if c is INKL else PAPER3))
# the window over the door: panes, not rays
AR = [P(math.cos(a) * 31, 130 + math.sin(a) * 31, 3) for a in [math.pi * i / 16 for i in range(17)]]; adds(nm, [tube([P(math.cos(a) * 38.5, 128 + math.sin(a) * 38.5, 1) for a in [math.pi * i / 10 for i in range(11)]], [6.2] * 11, STONE_, 8, 20, 1, V3), box(P(0, 129.6, 0), (78, 4.4, 10), STONE2, None, .5), tube([P(math.cos(a) * 31.6, 130 + math.sin(a) * 31.6, 1.4) for a in [math.pi * i / 10 for i in range(11)]], [1.2] * 11, BRASS2, 5, 18, 1, V3), plate([(0, -4.5), (5.6, 0), (6.6, 12), (-6.6, 12), (-5.6, 0)], 12, STONE2, None, P(0, 160, -.5), 0, 30)])
S.add(nm, sheet([[Vector(p) for p in AR][::-1]] if (Vector(AR[1]) - Vector(AR[0])).cross(Vector(AR[2]) - Vector(AR[0])).z > 0 else [[Vector(p) for p in AR]], lambda p, n: mix(rgb('#e8901c'), rgb('#b85c0c'), smooth(8, 32, math.hypot(p[0], p[1] - 134)))), 'g')
adds(nm, [box(P(x, 130 + math.sqrt(31 ** 2 - x * x) / 2, 1.6), (1.3, math.sqrt(31 ** 2 - x * x), 1.6), PAPER3) for x in (-20, -10, 0, 10, 20)] + [box(P(0, y, 1.6), (2 * math.sqrt(31 ** 2 - (y - 130) ** 2), 1.3, 1.6), PAPER3) for y in (140, 150)])
# the flap stands open, and light falls out of it
adds(nm, [box(P(0, 61, .2), (38, 15.4, 1.6), BRASS2, None, .6), box(P(0, 61, -.7), (34, 11.4, 1.0), BRASS, None, .3), box(P(0, 69.4, -5.4), (31, 10.4, 1.2), BRASS, rot(-68, 0, 0), .4)] + [lathe([(1.2, 0), (1.0, .6), (.02, .7)], BRASS, 8, P(q * 17, y, -.6), rot(-90, 0, 0)) for q in (1, -1) for y in (55.4, 66.6)] + wax(P(0, 74.8, -7.0), 0.01, None, None))
S.add(nm, mark(rect(-15, -4.4, 15, 4.4), P(0, 60.6, -1.4), None, 1, '#e08614'), 'g')
LW_ = [(-3, 60.4, -4, 8), (6, 61.0, -5, -16)]; adds(nm, [s for x, y, z, a in LW_ for s in [box(P(x, y, z), (11, .5, 8), PAPER, rot(-12, a, 0)), mark([(-5.2, 3.8), (0, -.6), (5.2, 3.8)], P(x, y + .4, z), rot(0, a, 0) @ rot(78, 0, 0), 1, PAPER2)]])
# they are coming home, one after the other
r_ = random.Random(33)
for i in range(26): u = i / 25; a = -2.5 + 4.4 * u; R0 = 10 + 62 * u ** .8; adds(nm, bit(P(math.cos(a) * R0 * 1.05, 62 + math.sin(a) * R0 * .62 + 26 * u, -14 - 26 * u + r_.uniform(-5, 5)), 6.6 - 1.2 * u, rot(r_.uniform(-30, 20), r_.uniform(-50, 50), r_.uniform(-40, 40)), *((PAPER, PAPER2) if i % 4 else (INKL, INKB))))
# a knocker in the shape of the one who has carried them this far
adds(nm, [lathe([(5.4, 0), (5.2, 1.2), (.02, 1.6)], BRASS2, 14, P(0, 98, 1.2), rot(-90, 0, 0), 40), ring(5.0, .95, BRASS, P(0, 90, -1.6), rot(78, 0, 0), 16, 5)] + [plate([(q * x, y) for x, y in ((0, -1), (1.0, 2), (7, 7.4), (9.4, 6.2), (8.0, 1.4), (5.0, -1.0), (6.0, -5), (3.4, -7.4), (1.6, -5), (0, -3))][::q], 1.6, BRASS, None, P(0, 99, -.8), .35, 40) for q in (1, -1)] + [ball(P(0, 99, -2.0), (1.5, 5.4, 1.5), BRASS2, None, 2), ball(P(24.6, 61, -2.6), 3.6, BRASS, None, 2), lathe([(2.2, 0), (1.4, 2.6)], BRASS2, 10, P(24.6, 61, .6), rot(-90, 0, 0))])
# the mat has been lying there all this time, too
adds(nm, [box(P(0, 8.2, -25), (54, 1.2, 15), KRAFT2, None, .2)] + slants(P(0, 8.9, -30.6), 52, 1.9, rot(90, 0, 0), 15) + slants(P(0, 8.9, -19.4), 52, 1.9, rot(90, 0, 0), 15) + [mark(HEART, P(0, 8.9, -25), rot(90, 0, 0), 3.2, WAX)])

# ---- the gate: a letter as high as a house. Go on, open it
g = Asset('PostGate').seg('frame', (0, 0, 0)).seg('doorR', (13, 0, 0)).seg('doorL', (-13, 0, 0)); ga = lambda sh, mt='m': adds('frame', sh, mt, g)
for q in (1, -1):
    X = q * 20.4
    ga([box((X, .9, 2.0), (12.6, 3.0, 11.0), WOODP2, None, .3), box((X, 2.9, 2.0), (11.4, 1.4, 9.8), BRASS2, None, .2), box((q * 14.0, 16.0, 1.4), (2.0, 32.0, 5.0), INKB, None, .2), box((q * 14.0, 16.0, -1.2), (.7, 31.4, .5), BRASS)])
    for dx, r, z, top, out, c in ((0, 2.1, 1.6, 41, 11.0, BRASS), (4.6, 1.6, 2.4, 33.4, 15.0, COPPER)): # tubes, and what comes out of them
        x = q * (18.4 + dx); e = Vector((q * (18.4 + dx + out * .72), top + 4.6, z - 4.0)); d = Vector((q * .8, .12, -.6)).normalized(); ga(pipe([(x, 2.6, z), (x, top * .5, z), (x, top - 3.0, z), (x + q * out * .28, top + 3.4, z - 1.2), tuple(e)], r, 16, 11, c, (.03, .3, .56)) + horn(tuple(e + d * .6), r * 1.08, tuple(d), c, 14)); k = r / 2.1
        [ga(letter(tuple(e + d * L + Vector((0, dy, 0))), 5.2 * k, 3.7 * k, .24, rot(rx, q * ry, q * rz), c_, f_, 'h' if i == 0 else None, .13, False, None, False)) for i, (L, dy, rx, ry, rz, c_, f_) in enumerate(((4.2 * k, .4, -20, -36, 14, PAPER, PAPER2), (8.6 * k, 2.2, 24, -20, -22, INKL, INKB), (12.6 * k, .8, -12, -50, 34, PAPER2, PAPER3)))]
    ga([lathe([(1.4, -.5), (1.6, 0), (1.4, .5)], BRASS2, 12, (q * 18.4, 14.0, -1.0), rot(90, 0, 0), 40), ring(2.5, .36, WAX, (q * 18.4, 14.0, -2.4), rot(90, 0, 0), 16, 5)] + [box((q * 18.4, 14.0, -2.4), (4.8, .4, .36), WAX, rot(0, 0, a)) for a in (0, 60, 120)] + [ball((q * 18.4, 14.0, -2.6), .7, BRASS, None, 1)])
    # sacks at its foot, a lantern above them
    for x, y, z, k in ((21.4, 0, -8.6, 2.1), (28.6, 0, -6.4, 2.6)): ga([lathe([(.02, 0), (1.5 * k, .05 * k), (1.85 * k, .7 * k), (1.7 * k, 1.7 * k), (1.1 * k, 2.5 * k), (.95 * k, 2.7 * k), (1.35 * k, 3.2 * k), (1.1 * k, 3.1 * k), (.02, 2.6 * k)], _t('#6c5030', '#d8b47c'), 14, (q * x, y, z), None, 60, lambda a, h: 1 + .06 * math.sin(3 * a + h)), ring(1.02 * k, .13 * k, STRR, (q * x, 2.64 * k, z), None, 12, 4)] + [s for dx, dz, rz, ry, c in ((-.4, -.2, 14, 10, PAPER), (.4, .1, -16, -24, INKL), (0, .4, 3, 50, PAPER2)) for s in letter((q * x + dx * k, 3.6 * k, z + dz * k), 1.9 * k, 1.35 * k, .14, rot(-12, ry, rz), c, INKB if c is INKL else PAPER3, None, .1, False, None, False)] + wax((q * x, 1.25 * k, z - 1.8 * k), .72 * k, None, 'h', WAX, 12))
    LM, LG = lantern((q * 14.0, 28.0, -6.0), 1.9, 5.2, '#d8780e', BRASS2, 8); ga(LM + [tube([(q * 14.0, 30.6, -1.0), (q * 14.0, 31.6, -4.0), (q * 14.0, 29.8, -6.0), (q * 14.0, 28.6, -6.0)], [.4, .36, .32, .3], BRASS, 6, 7)]); ga(LG, 'g')
    # the letter, and each half of it is a door
    sg = 'doorR' if q > 0 else 'doorL'; z = -.05; F_ = lambda o, c, dz=0: g.add(sg, mark([(q * x, y) for x, y in o], (0, 0, z - dz), None, 1, c))
    g.add(sg, box((q * 6.5, 15.4, .8), (12.9, 30.8, 1.6), PAPER)); g.add(sg, plate([(q * .05, 11.4), (q * 11.4, 28.9), (q * .05, 28.9)][::q], .5, PAPER2, None, (0, 0, -.16), 0, 20)); [F_(o, PAPER3, .02) for o in ([(11.4, 2.2), (10.9, 1.7), (.4, 12.0), (.9, 12.5)],)]
    adds(sg, slants((q * 6.4, 30.0, z), 12.4, 1.1, None, 6) + slants((q * 6.4, .9, z), 12.4, 1.1, None, 6) + slants((q * 12.2, 15.4, z), 27.6, 1.1, rot(0, 0, 90), 12), 'm', g)
    w = lambda a: 4.4 * (1 + .07 * math.sin(3 * a + 1) + .04 * math.sin(5 * a)); A_ = [math.pi * (i / 11 - .5) for i in range(12)]; half = [(q * math.cos(a) * w(a), math.sin(a) * w(a)) for a in A_]; inner = [(x * .76, y * .76) for x, y in half]; g.add(sg, plate(half if q > 0 else half[::-1], 1.5, WAX, None, (0, 12.4, -.9), .16, 50)); g.add(sg, plate(inner if q > 0 else inner[::-1], .5, WAXM, None, (0, 12.4, -1.7), 0, 40)); hh = [(x * 2.3, y * 2.3) for x, y in HEART if x * q > -.01]; hh = sorted(hh, key=lambda p: math.atan2(p[1] - .2, p[0] * q)); g.add(sg, plate((hh if q > 0 else hh[::-1]), .8, WAXL, None, (0, 12.4, -2.1), .2, 50))
# the beam: a strip of night post, and above it the only stamp this office has ever sold
ga([box((0, 34.6, .6), (56, 7.6, 3.6), PAPER, None, .5), box((0, 34.6, 2.9), (56.6, 8.2, 1.8), INKB, None, .4), box((0, 39.0, 1.0), (58, 1.1, 6.4), BRASS2), box((0, 30.4, 1.0), (31, 1.0, 5.2), BRASS2)] + slants((0, 37.4, -1.25), 54, 1.3, None, 28) + slants((0, 31.8, -1.25), 54, 1.3, None, 28))
ga(stamp_((0, 50.4, .6), 17.6, 21.6, None, 'house', 1.6, 9, 11, True)); ga([box((0, 40.4, .6), (15, 2.0, 5.0), WOODP2, None, .3)])
[ga(quill((q * 8.6, 41.6, 1.6), (q * (24 + 3.4 * i), 65 - 7.4 * i, 2.4 + .6 * i), 3.0, (q * -1.4, 3.6, 0), Vector((.5, -.86 * q, 0)) if True else None, (PAPER, INKL, PAPER)[i], (INKB, PAPER, WAX)[i], 12)) for q in (1, -1) for i in range(3)]
region_kit.sockets(g, BRASS2)
P1 = ['boxT', 'signT', 'inkB', 'mugB', 'pileL', 'sackL', 'tubeT', 'tubeT2', 'junctB', 'pumpB', 'capL', 'valveL']; P2 = ['stampT', 'stampT2', 'stampT3', 'punchT', 'albumB', 'franksB', 'padL', 'loosL']; P3 = ['parcT', 'twineT', 'scaleB', 'dareB', 'parcL', 'tagL', 'treeT', 'treeT2', 'candT', 'benchB', 'waxB', 'letL', 'waxL', 'sproutL']; P4 = ['cliffP1', 'cliffP2', 'ledgeP', 'lampP', 'stairs', 'farcab', 'farcab2', 'farstack', 'farhand', 'farquill', 'fartube']
region_kit.finish(S, g, [(P1, 2, (0, 24, -.95), 8), (P2, 2, (0, 24, -.95), 8), (P3, 2, (0, 24, -.95), 8), (P4, 4, (0, 50, -.95), 24), (['door'], 2, (0, 60, -1.3), 86)], 'post', (.09, .11, .30), sys.argv)
