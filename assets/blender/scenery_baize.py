"""The Long Game's scenery and its boss gate: the cup table, Dominohenge, Card House Row, the chess wood, Dice Heights; one lamp over all of it.
blender -b --factory-startup --python-exit-code 1 -P assets/blender/scenery_baize.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from region_kit import *
from baize_kit import *
from baize_kit import _t
import region_kit
fresh()
S = Asset('BaizeScenery')
def seg(n): S.seg(n, (0, 0, 0)); return n
def adds(nm, shapes, mt='m', a=None): [(a or S).add(nm, s, mt) for s in shapes]
def tile(at, w, h, d, a, b, m=None, sides=6, face=IVORY, back=EBONY, pip=INKC):
    """A domino for far away: no round edges, 12 triangles a half."""
    m = m or Matrix.Identity(3); P = P_(at, m); z = -d / 2 - .012 * w; out = [box(tuple(P(0, h / 2, -d * .2)), (w, h, d * .6), face, m), box(tuple(P(0, h / 2, d * .3)), (w * .99, h * .995, d * .4), back, m), mark([(-.4 * w, -.025 * w), (.4 * w, -.025 * w), (.4 * w, .025 * w), (-.4 * w, .025 * w)], tuple(P(0, h / 2, z)), m, 1, pip)]
    return out + [s for n, y in ((a, h * .75), (b, h * .25)) if n for s in pips(n, tuple(P(0, y, z)), m, w, pip, .1, .27, sides)]
def cardhouse(at, w, n, kinds='shdc', tilt=20, m=None, back=BLUEB, pattern=False, big=.27):
    """n storeys of cards leaning against each other, their faces to m's -z and +z."""
    m = m or Matrix.Identity(3); P = P_(at, m); h = w * 1.4; a = math.radians(tilt); H_ = h * math.cos(a) + w * .06; out = []; k = 0
    for i in range(n):
        y = i * H_; q = n - i
        for j in range(q):
            x = (j - (q - 1) / 2) * w * 1.07
            for s in (1, -1): k += 1; mm = m @ rot(0, 0 if s > 0 else 180, 0) @ rot(tilt, 0, 0); c = P(x, y + h / 2 * math.cos(a), -s * (h / 2 * math.sin(a) + w * .03)); out += card(tuple(c), w, mm, kinds[(k // 2 + i) % len(kinds)], back, None, w * .05, big, False, pattern)
        if q > 1: out.append(box(tuple(P(0, y + H_ - w * .02, 0)), ((q - .2) * w * 1.07, w * .05, w * .9), back, m))
    return out
def puff(kind, at, r, col, m=None, th=.62):
    """A suit as a fat cushion, seen from both sides."""
    O = HEART if kind == 'h' else DIAM if kind == 'd' else [(x, -y * .92 + .16) for x, y in HEART]
    if kind == 'c': m_ = m or Matrix.Identity(3); return [ball(tuple(Vector(at) + m_ @ Vector((x * r, y * r, 0))), (.5 * r, .5 * r, .34 * r), col, m, 2) for x, y in ((0, .52), (-.52, -.16), (.52, -.16))]
    return [plate([(x * r, y * r) for x, y in (O if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(O, O[1:] + O[:1])) > 0 else O[::-1])], th * r, col, m, at, .42, 50)]
def top_(at, r, m=None, a=REDL, b=IVORY, seg_=14):
    """A wooden spinning top on its point."""
    def c(p, n, o=Vector(at), mi=(m or Matrix.Identity(3)).inverted()): y = (mi @ (Vector(p) - o)).y / r; return b(p, n) if .86 < y < 1.12 or .42 < y < .58 else a(p, n)
    return [lathe([(.02, 0), (.1 * r, .12 * r), (.46 * r, .42 * r), (.6 * r, .58 * r), (.96 * r, .86 * r), (r, 1.0 * r), (.94 * r, 1.12 * r), (.4 * r, 1.32 * r), (.16 * r, 1.4 * r), (.12 * r, 1.9 * r), (.19 * r, 1.98 * r), (.02, 2.06 * r)], c, seg_, at, m, 40), lathe([(.02, -.05 * r), (.1 * r, .13 * r), (.02, .2 * r)], BRASS, 6, at, m)]
def lamp_(nm, at, r, m=None, a=None, seg_=12, glow='#ffae3c', shade=GLASSG):
    """A brass lamp's green glass shade, its light below."""
    adds(nm, [lathe([(.12 * r, .62 * r), (.24 * r, .56 * r), (.62 * r, .42 * r), (.9 * r, .12 * r), (r, -.16 * r), (.95 * r, -.16 * r), (.8 * r, .08 * r), (.02, .3 * r)], shade, seg_, at, m, 50), ring(r, .05 * r, BRASS, tuple(Vector(at) + (m or Matrix.Identity(3)) @ Vector((0, -.16 * r, 0))), m, seg_, 4)], 'm', a); adds(nm, [lathe([(.84 * r, 0), (.02, -.14 * r)], glow, seg_, at, m)], 'g', a)

# ---- the cup table: somebody was about to lift one of them
nm = seg('cupT'); [adds(nm, cup((dx, y, 0), 3.6 - .16 * i, 7.0 - .3 * i, rot(0, 40 * i, 3 * (-1) ** i), COPPER, BRASS, 13)) for i, (y, dx) in enumerate(((0, 0), (4.0, .1), (7.8, -.15), (11.3, .1)))]; adds(nm, [marble((0, 18.6, 0), 1.5, REDL, IVORY, 2)])
nm = seg('bilbT') # cup and ball, planted like a tree
adds(nm, [lathe([(2.6, 0), (2.7, .5), (1.4, 1.1), (.7, 2.4), (.62, 5.0), (1.05, 5.6), (.62, 6.2), (.7, 9.0), (1.5, 10.4), (2.9, 11.6), (3.3, 13.2), (3.0, 13.3), (2.4, 12.2), (.02, 11.8)], MAHOG, 14, hard=40), ring(3.2, .2, BRASS, (0, 13.2, 0), None, 14, 4), ring(1.05, .2, BRASS, (0, 5.6, 0), None, 10, 4), ball((0, 14.6, 0), 2.5, REDL, None, 2), ring(2.52, .16, IVORY, (0, 14.6, 0), rot(12, 0, 8), 16, 3), tube([(.5, 16.8, -.6), (3.0, 16.6, -2.0), (4.4, 10.8, -2.0), (2.6, 6.6, -1.0), (.7, 5.8, -.4)], [.13] * 5, IVORY2, 4, 10, 1, (1, 0, 0))])
nm = seg('ballL'); adds(nm, [ball((x, k, z), k, c, None, 2) for x, z, k, c in ((0, 0, 1.15, REDL), (2.3, .7, .9, IVORY), (.9, -1.9, .8, REDL))] + [ring(k * 1.02, .07, c, (x, k, z), rot(70, y, 0), 12, 3) for x, z, k, c, y in ((0, 0, 1.15, IVORY, 20), (2.3, .7, .9, REDL, 60), (.9, -1.9, .8, IVORY, -30))])
nm = seg('marbL'); adds(nm, [marble((x, k, z), k, a, b_, 2, i) for i, (x, z, k, a, b_) in enumerate(((0, 0, 1.0, _t('#0c5a6c', '#48c8d0'), IVORY), (1.9, .5, .72, _t('#b86c0c', '#ffd050'), REDL), (.5, 1.7, .66, _t('#1a6a34', '#74d870'), IVORY), (-1.6, .9, .6, REDL, IVORY)))])
nm = seg('cupL'); adds(nm, cup((0, 1.0, -1.3), 1.45, 3.0, rot(82, 24, 0), COPPER, BRASS, 11) + [ball((-1.7, .62, -2.2), .62, REDL, None, 1)])
nm = seg('spillB') # a leather cup, thrown. Nobody waited to see how the marbles would stop
LEA = _t('#5c2c16', '#c07a44'); m = rot(0, 24, 0) @ rot(0, 0, 80); C0 = (6.6, 5.0, 1.6)
o = [lathe([(.02, -7), (4.2, -7), (4.6, -6.2), (4.9, 0), (5.3, 6.4), (5.5, 6.9), (4.9, 7.0), (4.5, 5.6), (4.1, -4), (.02, -4.2)], LEA, 20, C0, m, 40)] + [ring(r_, .34, BRASS, tuple(Vector(C0) + m @ Vector((0, y, 0))), m, 20, 5) for r_, y in ((5.3, 6.6), (4.75, -5.6))] + [box(tuple(Vector(C0) + m @ Vector((math.cos(a) * 5.02, 3.4, math.sin(a) * 5.02))), (.24, .2, .9), STITCH, m @ rot(0, -math.degrees(a), 0)) for a in [i / 18 * math.tau for i in range(18)]]
adds(nm, o + [marble((x, k, z), k, a, b_, 2, i) for i, (x, z, k, a, b_) in enumerate(((-3.6, -2.0, 2.5, _t('#0c5a6c', '#48c8d0'), IVORY), (-8.2, 1.6, 2.1, _t('#b86c0c', '#ffd050'), REDL), (-6.4, -5.0, 1.6, REDL, IVORY), (-11.4, -2.2, 1.5, _t('#1a6a34', '#74d870'), IVORY), (-1.4, 3.6, 1.7, REDL, IVORY), (-10.0, 5.2, 1.3, _t('#0c5a6c', '#48c8d0'), IVORY)))])
nm = seg('topB'); adds(nm, top_((-3.6, .2, 0), 7.2, rot(6, 0, -13), REDL, IVORY, 18) + top_((7.4, .1, -2.4), 3.9, rot(-8, 0, 15), _t('#0c5a6c', '#48c8d0'), IVORY, 14) + top_((6.0, 2.5, 5.0), 2.7, rot(80, 30, 0), _t('#b86c0c', '#ffd050'), EBONY2, 12))

# ---- Dominohenge: older than the rules
nm = seg('dolmT'); adds(nm, tile((-3.9, -.3, 0), 4.6, 11.4, 1.9, 5, 2, rot(0, -8, 2)) + tile((3.9, -.3, 0), 4.6, 11.4, 1.9, 3, 6, rot(0, 6, -2)) + tile((-6.4, 12.4, 0), 4.6, 12.8, 2.0, 6, 4, rot(0, 0, -90) @ rot(0, 0, 0)))
nm = seg('stoneT'); adds(nm, tile((0, -.4, 0), 7.0, 15.4, 2.6, 6, 5, rot(-4, 10, 3), 7) + tile((5.6, -.3, 2.2), 3.8, 8.4, 1.6, 1, 4, rot(6, -24, -5)) + tile((-4.8, .5, -3.0), 3.6, 7.8, 1.5, 2, 3, rot(-88, 30, 0)))
nm = seg('flatL'); adds(nm, tile((0, .34, 1.7), 1.9, 3.8, .6, 4, 1, rot(90, 20, 0)) + tile((1.9, .34, 1.2), 1.9, 3.8, .6, 3, 5, rot(90, -48, 0)) + tile((1.2, .94, .9), 1.9, 3.8, .6, 2, 6, rot(90, -14, 0)))
nm = seg('rowL'); adds(nm, [s for i in range(4) for s in tile((.3 * i, 0, 1.6 * i - 2.4), 1.9, 3.9, .56, (3, 6, 1, 5)[i], (2, 4, 5, 3)[i], rot((0, 0, 9, 24)[i], 0, 0))])
nm = seg('hengeB')
for i in range(7):
    a = i / 7 * math.tau + .22; p = Vector((math.sin(a) * 9.8, -.4, -math.cos(a) * 7.8)); m = rot(0, -math.degrees(a), 0); adds(nm, tile(tuple(p), 4.6, 10.8, 1.8, (6, 3, 5, 2, 4, 1, 5)[i], (1, 4, 2, 6, 3, 5, 6)[i], m))
    if i in (0, 2, 3, 5): b_ = a + math.tau / 7; p2 = Vector((math.sin(b_) * 9.8, -.4, -math.cos(b_) * 7.8)); c = (p + p2) / 2; d = (p2 - p).normalized(); adds(nm, tile(tuple(c - d * 5.6 + Vector((0, 11.8, 0))), 2.9, 11.2, 1.8, 4, 5, Matrix((Vector((0, 1, 0)), d, Vector((0, 1, 0)).cross(d))).transposed()))
adds(nm, [lathe([(3.4, 0), (3.2, .8), (.02, .8)], IVORY2, 12)]); adds(nm, die((0, 2.6, 0), 3.4, rot(0, 24, 0), REDL, CARDW, (5, 3, 4, 6, 2, 0), None, .1, .105, 6))
nm = seg('spirB') # they fell a long time ago, all but the last one
for i in range(17):
    u = i / 16; a = u * 1.55 * math.tau; r = 11.6 - 7.0 * u; p = Vector((math.cos(a) * r * 1.08, 0, math.sin(a) * r * .86)); y_ = -math.degrees(a) + 0; fall = 62 if i < 13 else (44, 25, 9, 0)[i - 13]; adds(nm, tile(tuple(p), 3.5, 7.4, 1.2, i % 6 + 1, (i * 3) % 6 + 1, rot(0, y_, 0) @ rot(-fall, 0, 0), 5))

# ---- Card House Row: please do not sneeze
nm = seg('houseT'); adds(nm, cardhouse((0, 0, 0), 4.4, 3, 'shdc'))
nm = seg('heartT'); adds(nm, [pole((0, -.4, 0), (0, 9.6, 0), .46, BRASS, 7), lathe([(2.2, 0), (2.0, .7), (.8, 1.3), (.02, 1.3)], MAHOG, 10), ring(.8, .26, BRASS, (0, 8.6, 0), None, 8, 4)] + puff('h', (0, 13.0, 0), 4.4, REDL))
nm = seg('spadeT'); adds(nm, [pole((0, -.4, 0), (0, 8.6, 0), .46, BRASS, 7), lathe([(2.2, 0), (2.0, .7), (.8, 1.3), (.02, 1.3)], MAHOG, 10), ring(.8, .26, BRASS, (0, 7.4, 0), None, 8, 4)] + puff('s', (0, 12.4, 0), 4.4, EBONY2) + [ring(2.2, .2, BRASS, (0, 7.4 + 0, 0), rot(0, 0, 0), 12, 4)])
nm = seg('finL'); adds(nm, card((0, 1.0, 0), 2.2, rot(-14, 24, 16), 's', BLUEB, None, .1, .27, False, False) + card((2.4, .8, 1.0), 2.0, rot(16, -30, -24), 'h', REDL, None, .1, .27, False, False) + card((-1.9, .1, 1.3), 2.0, rot(88, 40, 0), 'c', BLUEB, None, .1, .27, False, False))
nm = seg('deckL'); adds(nm, [box((0, .75, 0), (2.4, 1.5, 3.4), CARDW, rot(0, 18, 0)), box((.1, 1.56, 0), (2.4, .1, 3.4), CARDW, rot(0, 26, 0))] + card((.1, 1.7, 0), 2.4, rot(90, 26, 0), 'd', BLUEB, None, .08, .27, False, False) + card((2.9, .1, .7), 2.4, rot(90, -24, 0), 'h', BLUEB, None, .08, .27, False, False))
nm = seg('handB') # a hand of seven, and it is held by nobody
for i in range(7): a = (i - 3) * 13; c = Vector((0, -4.0, .28 * i)) + rot(0, 0, -a) @ Vector((0, 13.6, 0)); adds(nm, card(tuple(c), 6.8, rot(0, 0, -a), 'hsdchsd'[i], BLUEB, None, .26, .27, True, True))
adds(nm, [box((0, 1.4, .9), (13, 2.8, 5.4), MAHOG, None, .3), box((0, 2.9, .9), (12.2, .3, 4.6), BRASS2)])
nm = seg('castB'); adds(nm, cardhouse((-6.8, 0, 0), 4.7, 3, 'hcsd', 20, None, REDL) + cardhouse((7.2, 0, 1), 4.7, 2, 'sdhc', 20, rot(0, -14, 0), BLUEB)); adds(nm, [box((.6, 6.3, .4), (11, .24, 4.4), CARDW, rot(0, 0, 2)), pole((-6.8, 17.6, 0), (-6.8, 21.6, 0), .16, BRASS, 5), mark([(0, 0), (4.4, 1.0), (0, 2.2)], (-6.7, 19.2, -.04), None, 1, REDL), mark([(0, 0), (-4.4, 1.0), (0, 2.2)], (-6.7, 19.2, .04), rot(0, 180, 0), 1, REDL)])

# ---- the chess wood: they have been standing so long that they have taken root
nm = seg('bishT'); adds(nm, piece('bishop', (0, 0, 0), 17.4, EBONY2, BRASS, 13) + piece('pawn', (4.6, 0, 1.6), 6.4, IVORY, BRASS, 10))
nm = seg('pawnT'); adds(nm, piece('pawn', (-1.4, 0, 0), 12.4, IVORY, BRASS, 14) + piece('pawn', (3.8, 0, -1.6), 8.6, IVORY, BRASS, 11) + piece('pawn', (2.4, 0, 3.4), 6.6, EBONY2, BRASS, 10))
nm = seg('rookT'); adds(nm, piece('rook', (0, 0, 0), 14.6, IVORY, BRASS, 14)); S.add(nm, box((0, 8.4, -2.5), (1.1, 2.4, .4), '#e88a14'), 'g')
nm = seg('pawnL'); adds(nm, piece('pawn', (0, 0, 0), 3.2, IVORY, None, 9) + piece('pawn', (2.0, 0, .8), 2.6, EBONY2, None, 9))
nm = seg('slabL'); adds(nm, [box((x, .24, z), (2.1, .48, 2.1), IVORY2 if (i % 2) else EBONY2) for i, (x, z) in enumerate(((0, 0), (2.1, 0), (2.1, 2.1), (0, 2.1)))])
nm = seg('fallL'); adds(nm, piece('bishop', (-2.0, .8, 0), 4.6, EBONY2, BRASS, 9, rot(0, 20, -86)))
def board(nm, at, n, s, th, m=None, a=IVORY2, b_=EBONY2, frame=MAHOG):
    P = P_(at, m); m = m or Matrix.Identity(3); W_ = n * s; adds(nm, [box(tuple(P(0, -th / 2 - .06, 0)), (W_ + s * .8, th, W_ + s * .8), frame, m)]); F_ = ([], [])
    for i in range(n):
        for j in range(n): x, z = (i - n / 2) * s, (j - n / 2) * s; F_[(i + j) % 2].append(facing([P(x, 0, z), P(x + s, 0, z), P(x + s, 0, z + s), P(x, 0, z + s)], m @ Vector((0, 1, 0))))
    adds(nm, [sheet(F_[0], a), sheet(F_[1], b_)]); return lambda i, j: tuple(P((i + .5 - n / 2) * s, 0, (j + .5 - n / 2) * s))
nm = seg('boardB'); m = rot(17, -16, 0); at = board(nm, (0, 4.2, 0), 6, 3.0, 1.6, m); adds(nm, piece('queen', at(3, 3), 8.6, EBONY2, BRASS, 13, m) + piece('pawn', at(1, 1), 5.0, IVORY, BRASS, 10, m) + piece('rook', at(5, 4), 6.0, IVORY, BRASS, 11, m) + piece('pawn', at(2, 4), 5.0, EBONY2, BRASS, 10, m) + piece('bishop', at(0, 4), 7.2, IVORY, BRASS, 11, m) + piece('pawn', at(4, 0), 5.0, IVORY, BRASS, 10, m)); adds(nm, [box((0, 2.6, 7.6), (15, 6.4, 1.2), MAHOG2, rot(0, -16, 0))])
nm = seg('queenB') # the last queen who tried to leave
adds(nm, piece('queen', (-10.6, 3.6, 0), 23, IVORY, BRASS, 16, rot(0, 12, -84)) + piece('pawn', (-3.0, 0, -6.6), 6.2, EBONY2, BRASS, 10) + piece('pawn', (3.4, 0, -6.4), 6.2, EBONY2, BRASS, 10) + piece('pawn', (8.6, 0, 6.0), 7.0, EBONY2, BRASS, 10) + piece('pawn', (-7.0, 0, 6.2), 6.6, EBONY2, BRASS, 10))

# ---- Dice Heights
TEALD = _t('#0c5a6c', '#48c8d0')
def dice(nm, L, bevel=.1, sides=6): [adds(nm, die((x, y, z), s, rot(rx, ry, rz), (IVORY, REDL, EBONY2)[c], (INKC, CARDW, CARDW)[c], n, None, bevel, .105, sides)) for x, y, z, s, rx, ry, rz, c, n in L]
nm = seg('diceT'); dice(nm, [(0, 2.9, 0, 5.8, 0, 14, 0, 0, (5, 3, 4, 0, 2, 0)), (.3, 8.2, .1, 4.8, 0, -18, 0, 1, (6, 2, 5, 0, 1, 0)), (-.2, 12.6, 0, 4.0, 0, 32, 0, 0, (3, 1, 6, 0, 4, 0)), (.2, 16.0, 0, 3.0, 4, 8, -6, 1, (4, 5, 2, 1, 3, 0))])
nm = seg('diceT2'); dice(nm, [(0, 3.2, 0, 6.4, 0, -22, 0, 1, (4, 5, 2, 0, 3, 0)), (0, 8.9, 0, 5.0, 0, 12, 0, 2, (5, 1, 6, 0, 2, 0)), (.2, 13.2, .2, 3.7, 0, -30, 0, 0, (2, 3, 4, 6, 5, 0)), (4.9, 1.5, -2.4, 3.0, 0, 40, 0, 0, (3, 2, 5, 6, 4, 0))])
nm = seg('glassT') # it ran out during the opening
adds(nm, [lathe([(4.0, y), (4.2, y + .3), (4.2, y + 1.0), (4.0, y + 1.3), (.02, y + 1.3)], MAHOG, 14, hard=30) for y in (0, 14.2)] + [pole((math.cos(a) * 3.4, 1, math.sin(a) * 3.4), (math.cos(a) * 3.4, 14.4, math.sin(a) * 3.4), .3, BRASS, 5) for a in (.5, 2.6, 4.7)] + [lathe([(2.4, 1.3), (2.8, 3.0), (2.4, 5.4), (.9, 7.2), (.4, 7.9), (.9, 8.6), (2.4, 10.4), (2.8, 12.6), (2.4, 14.2)], _t('#7cc0ac', '#eafff4', .3), 13, hard=60), lathe([(2.86, 2.0), (2.88, 3.2), (2.3, 4.4), (.02, 5.6)], BRASS, 13, hard=60)])
nm = seg('dieL'); dice(nm, [(0, 1.05, 0, 2.1, 0, 20, 0, 1, (3, 2, 5, 6, 4, 0)), (2.6, .85, .8, 1.7, 0, -30, 0, 0, (5, 1, 6, 4, 2, 0))])
nm = seg('drauL'); adds(nm, [draught((x, y, z), 1.15, .56, c, 11, None, y < h) for x, z, h, cs in ((0, 0, .5, (EBONY2, EBONY2)), (2.6, .6, 0, (IVORY,)), (.8, 2.4, 0, (IVORY,))) for y, c in [(i * .57, c) for i, c in enumerate(cs)]])
nm = seg('topL'); adds(nm, top_((0, 1.0, 0), 1.5, rot(68, 20, 0), REDL, IVORY, 10) + top_((2.4, .1, .8), 1.3, rot(0, 0, 10), TEALD, IVORY, 10))
nm = seg('heapB'); dice(nm, [(-7.4, 3.3, 0, 6.6, 0, 12, 0, 0, (5, 3, 4, 6, 2, 0)), (.2, 3.4, -1.2, 6.8, 0, -8, 0, 1, (3, 1, 6, 2, 4, 0)), (7.6, 3.1, .6, 6.2, 0, 24, 0, 0, (6, 2, 5, 3, 1, 0)), (-3.6, 9.5, 0, 5.8, 0, -16, 0, 2, (4, 5, 2, 1, 3, 0)), (3.6, 9.4, .4, 5.4, 0, 30, 0, 1, (5, 4, 3, 6, 2, 0)), (.2, 14.8, 0, 5.0, 0, 8, 0, 0, (2, 3, 4, 5, 6, 0)), (-11.8, 1.6, -4.6, 3.2, 0, 34, 0, 1, (3, 6, 1, 5, 4, 0)), (11.6, 1.5, -4.4, 3.0, 0, -24, 0, 2, (4, 2, 5, 6, 3, 0))])
nm = seg('clockB') # two faces: his time and yours. Both have stopped
adds(nm, [box((0, 6.4, 0), (24, 11.6, 6.4), MAHOG, None, .8), box((0, .7, 0), (26, 1.5, 7.8), MAHOG2, None, .3)] + [s for q in (1, -1) for s in [lathe([(4.7, 0), (4.5, .5), (4.2, .5), (4.2, .3), (.02, .3)], lambda p, n: BRASS(p, n) if math.hypot((abs(p[0]) - 6.2), p[1] - 6.6) > 4.1 else CARDW(p, n), 22, (q * 6.2, 6.6, -3.2), rot(-90, 0, 0), 30), lathe([(.5, 0), (.02, .3)], BRASS, 8, (q * 6.2, 6.6, -3.6), rot(-90, 0, 0)), box((q * 6.2, 8.0, -3.7), (.34, 3.2, .12), INKC), box((q * 6.2 + q * .9, 6.1, -3.7), (.44, 2.2, .12), INKC, rot(0, 0, q * 62)), lathe([(.8, 0), (.8, 1.7 if q > 0 else .8), (1.2, 1.7 if q > 0 else .8), (1.2, 2.5 if q > 0 else 1.6), (.02, 2.7 if q > 0 else 1.8)], BRASS, 10, (q * 6.2, 12.2, 0))]] + [box((q * 6.2 + math.sin(a) * 3.5, 6.6 + math.cos(a) * 3.5, -3.58), (.26, .7 if i % 3 else 1.1, .1), INKC, rot(0, 0, -math.degrees(a))) for q in (1, -1) for i, a in enumerate([j / 12 * math.tau for j in range(12)])] + [mark(DIAM, (0, 6.6, -3.24), None, 1.4, BRASS)])
S.add('clockB', ball((0, 11.0, -3.2), (.5, .5, .3), '#e02a14', None, 1), 'g')

LOW = ('ballL', 'marbL', 'cupL', 'flatL', 'rowL', 'finL', 'deckL', 'pawnL', 'slabL', 'fallL', 'dieL', 'drauL', 'topL')
for nm in LOW: # small things have to be giant too, or the big steps look swept
    for shapes in S.segs[nm]['mats'].values():
        for sh in shapes:
            for v in sh.bm.verts: v.co *= 1.6
            sh.color = (lambda p, n, c=sh.color: c(tuple(x / 1.6 for x in p), n))

# ---- edges: the rim of the table, and on it one row of dominoes as long as the road. All set up. Nobody has pushed it yet
def rim(nm, v):
    adds(nm, [box((0, 3.6, 3.6), (53.2, 9.0, 8.4), MAHOG), box((0, 8.5, 3.2), (53.2, 1.0, 10.0), MAHOG2), box((0, 5.0, -1.4), (53.2, 4.4, 1.8), FELTL), box((0, 7.5, -1.1), (53.2, .8, 2.4), MAHOG2)] + [mark(DIAM, (x, 1.4, -.66), None, 1.05, IVORY) for x in (-22.2, -13.3, -4.4, 4.4, 13.3, 22.2)] + [box((x, 5.0, -1.5), (.8, 4.8, 2.1), BRASS) for x in (-26.2, 0)])
    for i in range(8):
        x = -23.3 + 6.65 * i; A_ = ((6, 3, 5, 1, 4, 2, 6, 5), (2, 5, 4, 6, 3, 5, 1, 4))[v]; B_ = ((4, 5, 2, 6, 3, 6, 1, 3), (6, 1, 5, 3, 6, 4, 5, 2))[v]; adds(nm, tile((x, 9.0, 3.4 + .5 * math.sin(i * math.pi / 4 + v * math.pi)), 8.2, 16.4, 2.5, A_[i], B_[i], rot(0, 90, 0), 5))
rim(seg('cliffM1'), 0); rim(seg('cliffM2'), 1)
nm = seg('ledgeM'); adds(nm, [box((0, 2.9, 1.0), (26.8, 6.0, 2.0), MAHOG), box((0, 6.2, .7), (26.8, .9, 3.6), MAHOG2), box((0, 4.4, -.4), (26.8, 1.5, 1.2), FELTL)] + [mark(DIAM, (-11.2 + 4.48 * i, 1.9, -.04), None, 1.3, (IVORY, BRASS)[i % 2]) for i in range(6)] + [box((x, 3.4, -.1), (.6, 6.8, 2.4), BRASS) for x in (-13.1, 0)] + piece('pawn', (-6.7, 6.6, .8), 3.4, IVORY, None, 8) + piece('pawn', (6.7, 6.6, .8), 3.4, EBONY2, None, 8))
nm = seg('lampM'); adds(nm, [lathe([(1.7, -.3), (1.7, .5), (.9, 1.0), (.36, 1.6), (.3, 5.0), (.6, 5.3), (.3, 5.6), (.26, 9.6), (.02, 9.7)], BRASS, 9, hard=40), tube([(0, 9.2, 0), (.6, 10.9, 0), (2.2, 11.2, 0), (3.2, 10.2, 0)], [.24, .22, .2, .2], BRASS, 5, 7, 1, V3)]); lamp_(nm, (3.2, 9.0, 0), 2.1, None, None, 11)
def rail(x, tilt):
    for q in (1, -1):
        for k, z in enumerate((.2, -8.0, -16.2)): y = -z * 6 / 16; adds('stairs', piece('pawn', (x * q, y - 1.0, z), 7.6, (IVORY, EBONY2)[k % 2], BRASS, 8))
        for h, r in ((3.0, .24), ): S.add('stairs', pole((x * q, .1 + h, .2), (x * q, 6.1 + h, -16.2), r, BRASS, 5))
region_kit.stairs(S, ('#0c4830', '#287c50'), ('#8a5c14', '#c89838'), ('#5a3020', '#96603c'), rail)

# ---- far off: the ones that were taken off the board and have been watching ever since
SLIM = lambda k: Matrix.Diagonal((k, 1, k)) # as wide as real pieces they would be a wall beside the road
IVF, EBF = _t('#b89c70', '#fff0cc', .38), _t('#241c30', '#66587a', .4)
nm = seg('farqueen'); adds(nm, piece('queen', (0, -8, 0), 74, IVF, BRASS, 13, SLIM(.52)))
nm = seg('farbishop'); adds(nm, piece('bishop', (0, -8, 0), 66, EBF, BRASS, 13, SLIM(.6)) + [ball((0, 58.6, 0), 2.2, BRASS, None, 1)])
nm = seg('farrook'); adds(nm, piece('rook', (0, -8, 0), 56, IVF, BRASS, 13, SLIM(.5))); [S.add(nm, box((math.sin(a) * 4.9, 26, -math.cos(a) * 4.9), (2.2, 5.0, 1.4), '#e88a14', rot(0, -math.degrees(a), 0)), 'g') for a in (0, math.pi / 2, math.pi, -math.pi / 2)]
nm = seg('farpawn'); adds(nm, piece('pawn', (0, -8, 0), 47, EBF, BRASS, 12, SLIM(.74)) + piece('pawn', (12, -8, 5), 32, IVF, BRASS, 10, SLIM(.74)))
nm = seg('fardice'); [adds(nm, die((dx, y, 0), s, rot(0, ry, 0), c, p, n, None, 0, .105, 6)) for dx, y, s, ry, c, p, n in ((0, 0, 17, 12, IVF, INKC, (5, 3, 4, 0, 2, 0)), (1, 15.5, 14.6, -20, REDL, CARDW, (6, 2, 5, 0, 1, 0)), (-.6, 28.6, 12, 30, IVF, INKC, (3, 1, 6, 0, 4, 0)), (.4, 39.4, 9.8, 4, EBF, CARDW, (4, 5, 2, 0, 3, 0)), (0, 48, 7.6, 40, REDL, CARDW, (2, 3, 4, 1, 5, 0)))]

# ---- behind the arena: a palace of cards under the only lamp there is
nm = seg('palace'); CZ = 26
def tower(x, z, w, n, hw, kinds, back=BLUEB, spire=True):
    """n storeys of standing cards, hw wide, a pointed roof of leaning ones."""
    h = w * 1.4; y = 0
    for i in range(n):
        for a in range(4): adds(nm, card((x + math.sin(a * math.pi / 2) * w * .5, y + h / 2, z - math.cos(a * math.pi / 2) * w * .5), w * .98, rot(0, -a * 90, 0), kinds[(i + a) % len(kinds)], back, None, w * .04, .25, a == 0, False)) if a != 2 else None
        y += h; adds(nm, [box((x, y + .3, z), (w * 1.14, w * .06, w * 1.14), CARDW)]); y += w * .06
    if spire:
        for a in range(4): m = rot(0, -a * 90, 0) @ rot(26, 0, 0); c = Vector((x, y + h * .42, z)) + rot(0, -a * 90, 0) @ Vector((0, 0, -w * .28)); a != 2 and adds(nm, card(tuple(c), w * .8, m, kinds[(a + n) % len(kinds)], back, w * 1.1, w * .04, .25, False, False))
        adds(nm, [pole((x, y + h * .6, z), (x, y + h * 1.3, z), w * .03, BRASS, 5), ball((x, y + h * 1.34, z), w * .08, BRASS, sub=1)] + [sheet([[(x, y + h * 1.26, z - .1), (x, y + h * 1.0, z - .1), (x + w * .5, y + h * 1.12, z - .1)], [(x, y + h * 1.26, z), (x + w * .5, y + h * 1.12, z), (x, y + h * 1.0, z)]], REDL)])
    return y
tower(0, CZ + 6, 27, 2, 0, 'hdhd', REDL); tower(-33, CZ, 20, 2, 0, 'sdch'); tower(33, CZ, 20, 2, 0, 'chsd'); tower(-60, CZ + 4, 15, 2, 0, 'hcds', REDL); tower(60, CZ + 4, 15, 2, 0, 'dshc', REDL)
adds(nm, cardhouse((-47, 0, CZ - 12), 11, 2, 'cdhs') + cardhouse((47, 0, CZ - 12), 11, 2, 'hscd') + cardhouse((-18.6, 0, CZ - 17), 9, 1, 's') + cardhouse((18.6, 0, CZ - 17), 9, 1, 'c'))
for x, y, k, r_ in ((0, 19, 'h', 5.6), (0, 57, 'd', 5.6)): S.add(nm, mark(HEART if k == 'h' else DIAM, (x, y, CZ + 6 - 14.3), None, r_, '#e0480c'), 'g')
adds(nm, [box((0, -1.2, CZ), (150, 3.0, 60), MAHOG), box((0, .5, CZ), (146, .5, 56), FELTL)] + [draught((0, .6 + 2.2 * i, CZ - 23 + i * 1.5), 13 - 1.6 * i, 2.2, (IVORY, EBONY2, IVORY)[i], 20) for i in range(3)] + piece('rook', (-70, 0, CZ - 22), 26, EBONY2, BRASS, 14) + piece('rook', (70, 0, CZ - 22), 26, EBONY2, BRASS, 14))
LC, LR = (0, 158, CZ), 66
adds(nm, [lathe([(5, 44), (12, 41), (13, 36), (32, 30), (52, 16), (63, -1), (LR, -14), (62.6, -14), (59, -2), (48, 12), (28, 24), (.02, 27)], GLASSG, 34, LC, None, 50), ring(LR - 1, 1.9, BRASS, (LC[0], LC[1] - 14, LC[2]), None, 34, 5), ring(13, 1.8, BRASS, (LC[0], LC[1] + 36, LC[2]), None, 18, 5), lathe([(12, 40), (10, 47), (3, 52), (.02, 52)], BRASS, 16, LC, None, 40)] + [ring(3.6, 1.0, BRASS, (LC[0], LC[1] + 55 + 6.2 * i, LC[2]), rot(90, 90 * (i % 2), 0), 9, 4) for i in range(12)])
S.add(nm, lathe([(58, -5), (46, 6), (26, 14), (.02, 17)], lambda p, n: mix(rgb('#ffd890'), rgb('#b8741c'), smooth(10, 58, math.hypot(p[0], p[2] - LC[2]))), 28, LC)); S.add(nm, ring(56, 1.5, '#e8941c', (LC[0], LC[1] - 6, LC[2]), None, 30, 4), 'g'); S.add(nm, lathe([(.02, -22), (9, -17), (13, -8), (10, 3), (5, 9), (.02, 9)], '#ffcf70', 14, LC, None, 80), 'g')
adds(nm, [pole((LC[0] + 30, LC[1] - 12, LC[2] - 20), (LC[0] + 30, LC[1] - 40, LC[2] - 20), .5, BRASS, 5), ball((LC[0] + 30, LC[1] - 42, LC[2] - 20), 2.6, BRASS, sub=2)])

# ---- the gate: two rooks who have agreed on a draw, and one very large card
g = Asset('BaizeGate').seg('frame', (0, 0, 0)).seg('doorR', (13, 0, 0)).seg('doorL', (-13, 0, 0)); ga = lambda sh, mt='m': adds('frame', sh, mt, g)
for q in (1, -1):
    col = IVORY if q > 0 else EBONY; X = q * 25.6; GM = Matrix.Diagonal((.64, 1, .64))
    ga(piece('rook', (X, -1, 2.4), 49, col, BRASS, 24, GM)); [ga([ring(r_, .5, BRASS, (X, y, 2.4), None, 24, 4)]) for r_, y in ((10.9, 2.4), (5.9, 12.4), (5.3, 28.0))]
    for y in (17.5, 24.0): g.add('frame', box((X, y, -2.7 if y < 20 else -2.4), (2.2, 4.2, 1.6), '#e88a14'), 'g'); ga([box((X, y, -2.9 if y < 20 else -2.6), (.36, 4.4, 1.6), BRASS), box((X, y - 2.4, -3.0 if y < 20 else -2.8), (3.4, .6, 2.0), BRASS)])
    ga([box((q * 14.0, 15.4, .8), (2.4, 31.6, 4.0), MAHOG, None, .2), box((q * 14.0, 15.4, -1.4), (.8, 31, .5), BRASS)])
    # what lies about beside it
    for x, y, z, s, ry, c, n in ((40.6, 4.4, 1.0, 8.8, 16, q > 0, (5, 3, 4, 0, 2, 0)), (40.2, 12.0, 1.2, 6.6, -20, q < 0, (6, 1, 2, 3, 4, 0)), (35.0, 2.6, -8.6, 5.2, 34, q < 0, (3, 2, 5, 6, 4, 0))): ga(die((q * x, y, z), s, rot(0, ry * q, 0), (IVORY, REDL)[c], (INKC, CARDW)[c], n, None, .1, .105, 8))
    ga(piece('pawn', (q * 21.0, 0, -9.6), 9.4, (IVORY, EBONY)[q > 0], BRASS, 13) + piece('pawn', (q * 27.6, 0, -11.0), 8.0, (IVORY, EBONY)[q > 0], BRASS, 12)); lamp_('frame', (q * 13.8, 26.6, -6.0), 3.0, None, g, 14); ga([tube([(q * 13.8, 31.4, -1.0), (q * 13.8, 32.2, -4.0), (q * 13.8, 28.2, -6.0)], [.34, .32, .3], BRASS, 5, 6)])
    # a card, and each half of it is a door
    sg = 'doorR' if q > 0 else 'doorL'; g.add(sg, box((q * 6.5, 15.4, .8), (12.9, 30.8, 1.4), CARDW)); g.add(sg, box((q * 6.5, 15.4, 1.7), (12.9, 30.8, .5), BLUEB)); z = -.02
    F_ = lambda x0, x1, y0, y1, c: g.add(sg, mark([(q * x0, y0), (q * x1, y0), (q * x1, y1), (q * x0, y1)], (0, 0, z), None, 1, c)); [F_(*v, BRASS) for v in ((11.4, 12.0, 1.4, 29.4), (.0, 12.0, .8, 1.4), (.0, 12.0, 29.4, 30.0))]
    half = [(x * q, y) for x, y in ((0, 8.0), (5.7, 0), (0, -8.0))]; g.add(sg, plate(half, 1.0, REDL, None, (0, 15.4, -.3))); [g.add(sg, plate([(x * q, y) for x, y in o], .5, c, None, (0, 15.4, zz))) for o, c, zz in (([(0, 5.8), (4.1, 0), (0, -5.8)], CARDW, -.8), ([(0, 4.0), (2.8, 0), (0, -4.0)], REDL, -1.0))]
    for x, y, r_, k, up in ((9.4, 26.6, 1.5, 'd' if q > 0 else 's', 0), (9.4, 4.2, 1.5, 's' if q > 0 else 'd', 180), (8.4, 21.0, 1.7, 'c', 0), (8.4, 9.8, 1.7, 'c', 180), (3.4, 25.6, 1.5, 'h', 0), (3.4, 5.2, 1.5, 'h', 180)): adds(sg, suit(k, (q * x, y, z - .02), rot(0, 0, up), r_), 'm', g)
    adds(sg, [lathe([(1.0, 0), (.8, .5), (.02, .6)], BRASS, 10, (q * 1.7, 15.4, -1.2), rot(-90, 0, 0)), ring(1.3, .26, BRASS, (q * 1.7, 14.4, -1.9), rot(90, 0, 0), 12, 5)], 'm', g)
# the beam is a double six
ga([box((0, 34.4, .3), (55, 7.4, 3.6), IVORY, None, .5), box((0, 34.4, 3.0), (55, 7.4, 2.2), EBONY, None, .4), box((0, 38.6, 1.2), (57, 1.1, 6.6), MAHOG), box((0, 30.4, 1.2), (31, 1.0, 5.4), MAHOG)] + [s for q in (1, -1) for x in (14.6, 17.0) for dy in (2.0, 0, -2.0) for s in [mark(disc(.86, 10), (q * x, 34.4 + dy, -1.54), None, 1, INKC)]])
# a hand of five above it
for i in range(5): a = (i - 2) * 19; c = Vector((0, 34.6, 3.4 - .5 * i)) + rot(0, 0, -a) @ Vector((0, 17.4, 0)); ga(card(tuple(c), 10.6, rot(0, 0, -a), 'shdcs'[i], (BLUEB, REDL)[i % 2], None, .4, .27, True, True))
ga([lathe([(4.6, 0), (4.2, 1.6), (2.6, 2.4), (.02, 2.6)], BRASS, 16, (0, 40.6, -1.6), rot(-90, 0, 0), 40)] + suit('d', (0, 40.6, -4.3), None, 2.2, REDL))
region_kit.sockets(g, BRASS2)
P1 = ['cupT', 'bilbT', 'spillB', 'topB', 'ballL', 'marbL', 'cupL', 'dolmT', 'stoneT', 'hengeB', 'spirB', 'flatL', 'rowL']; P2 = ['houseT', 'heartT', 'spadeT', 'handB', 'castB', 'finL', 'deckL', 'bishT', 'pawnT', 'rookT', 'boardB', 'queenB', 'pawnL', 'slabL', 'fallL']; P3 = ['diceT', 'diceT2', 'glassT', 'heapB', 'clockB', 'dieL', 'drauL', 'topL']; P4 = ['cliffM1', 'cliffM2', 'ledgeM', 'lampM', 'stairs', 'farqueen', 'farbishop', 'farrook', 'farpawn', 'fardice']
region_kit.finish(S, g, [(P1, 2, (0, 24, -.95), 8), (P2, 2, (0, 24, -.95), 8), (P3, 2, (0, 24, -.95), 8), (P4, 4, (0, 50, -.95), 24), (['palace'], 2, (0, 60, -1.3), 100)], 'baize', (.10, .26, .18), sys.argv)
