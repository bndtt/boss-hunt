"""The scenery Off the Map and its boss gate: finished coast, engraved sea, unclimbed mountains, surveyors' camp, not drawn yet; at the end a mountain that is only half there.
blender -b --factory-startup --python-exit-code 1 -P assets/blender/scenery_chart.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from region_kit import *
from chart_kit import *
from chart_kit import _shape, _t
import region_kit
fresh()
S = Asset('ChartScenery')
def seg(n): S.seg(n, (0, 0, 0)); return n
def A_(nm, shapes, mt='m'): [S.add(nm, s, mt) for s in shapes]
# wide pale things burn out in Studio, so the paper is darker here than on the creatures
PAP, PAPD, LINE, GLOWC = ('#a88454', '#e4cc9c'), ('#8a683c', '#c8a470'), ('#8c5424', '#c88c40'), '#d8780e'
ROOFS = [OX, TERRA, ROSE]; SHD, SHO, HAT, SNW = ('#7c4a3c', '#cc9270'), ('#94602c', '#dca864'), ('#54302a', '#86564a'), ('#c4a478', '#ecdab6') # the shady side of a mountain, its strokes, its snow
def house(at, w, h, d, turn=0, wall=PAP, roof=OX, chimney=False): # as small as a town on a map
    at = Vector(at); m = rot(0, turn, 0); P = lambda x, y, z: at + m @ Vector((x, y, z)); a, b, e = w / 2, d / 2, w * .1; r = h + d * .55
    o = [box(P(0, h / 2, 0), (w, h, d), t_(wall), m), surf(outward([[P(-a - e, h - .1, -b - e), P(a + e, h - .1, -b - e), P(a, r, 0), P(-a, r, 0)], [P(-a - e, h - .1, b + e), P(a + e, h - .1, b + e), P(a, r, 0), P(-a, r, 0)], [P(-a - e, h - .1, -b - e), P(-a - e, h - .1, b + e), P(-a, r, 0)], [P(a + e, h - .1, -b - e), P(a + e, h - .1, b + e), P(a, r, 0)]], P(0, h, 0)), t_(roof), 20)]
    if chimney: o.append(box(P(a * .5, r - .1, b * .3), (w * .14, d * .5, w * .14), t_(UMBER), m))
    return o + [_shape([[P(x - w * .07, h * .35, -b - .03), P(x - w * .07, h * .7, -b - .03), P(x + w * .07, h * .7, -b - .03), P(x + w * .07, h * .35, -b - .03)]], INK) for x in (-w * .26, w * .26)] + [_shape([[P(-w * .09, 0, -b - .03), P(-w * .09, h * .55, -b - .03), P(w * .09, h * .55, -b - .03), P(w * .09, 0, -b - .03)]], INK)]
def tower(at, r, h, wall=PAP, roof=OX, rh=None, seg_=8): at = Vector(at); rh = rh or r * 2.4; return [lathe([(r * 1.06, 0), (r, h * .5), (r * .98, h), (r * 1.2, h + r * .1), (r * 1.2, h + r * .35)], t_(wall), seg_, tuple(at), None, 30), lathe([(r * 1.32, h + r * .3), (.02, h + rh)], t_(roof), seg_, tuple(at), None, 30)]
def pine(at, h, r, col=TEALD, tiers=3, nu=8): # an engraver's fir
    at = Vector(at); o = [tube([at, at + Vector((0, h * .3, 0))], [r * .16, r * .14], t_(UMBER), 5, 1, 1, V3)]
    for i in range(tiers): k = 1 - .27 * i; y = h * (.16 + .25 * i); o.append(engraved(on_lathe([(r * k, 0), (r * k * .55, h * .2), (.03, h * .42)], tuple(at + Vector((0, y, 0)))), nu, 3, col, INKP, shade(.25, .6, .28), True, None, None, 40)); o.append(lathe([(r * k, .02), (.02, .1)], INK, nu, tuple(at + Vector((0, y, 0))), None, 30))
    return o
def fish(at, L, m=None, col=TEAL): # leaps for ever
    at, m = Vector(at), m or I3; FL = Limb([at + m @ Vector((math.cos(a) * L * .5, math.sin(a) * L * .42, 0)) for a in [math.radians(160 - 28 * k) for k in range(6)]], [L * .03, L * .13, L * .16, L * .13, L * .07, L * .03], tuple(m @ Vector((0, 0, 1))), .5); T_ = FL.pos(1); d = (FL.pos(1) - FL.pos(.9)).normalized(); s = m @ Vector((0, 0, 1)); u = s.cross(d)
    e = FL.pos(.16) ; return [along_lines(FL, 4, 8, col, PARCHL, .22), _shape([[T_, T_ + d * L * .22 + u * L * .16, T_ + d * L * .1, T_ + d * L * .22 - u * L * .16][::k] for k in (1, -1)], t_(OX))] + [ball(tuple(e + s * q * L * .06), L * .035, INK, None, 1) for q in (1, -1)]
def ship(at, k, m=None, hullc=UMBER, sails=(PAP, OX), flag=OX): # a galleon, 9 long and 9 high at k = 1
    at, m = Vector(at), m or I3; P = lambda x, y, z: at + m @ Vector((x, y, z)) * k; HL = [(-4.6, 2.7, .5), (-3.4, 1.0, 1.15), (0, .55, 1.4), (3.0, .8, 1.15), (4.7, 2.0, .15)]; o = []
    rows = [[P(x * (1 if y_ else .9), (y if y_ else -.2) + 0, s * w * (1 if y_ else .5)) for x, y, w in [(x, y + 1.1, w) for x, y, w in HL]] for s in (1, -1) for y_ in (0, 1)]
    F_ = []; [F_.append([rows[2 * s][i], rows[2 * s][i + 1], rows[2 * s + 1][i + 1], rows[2 * s + 1][i]]) for s in (0, 1) for i in range(4)]; F_ += [[rows[1][i], rows[1][i + 1], rows[3][i + 1], rows[3][i]] for i in range(4)] + [[rows[0][0], rows[1][0], rows[3][0], rows[2][0]]]; o.append(surf(outward(F_, P(0, 1.2, 0)), t_(hullc), 30))
    for s in (1, -1): o.append(tube([P(x * 1.0, y + 1.15, s * w * 1.02) for x, y, w in HL], [.16 * k] * 5, t_(GOLD), 4, 6, 1, (0, 1, 0)))
    o.append(box(P(-3.6, 3.9, 0), (2.0 * k, 1.3 * k, 1.7 * k), t_(OXD), m)); o.append(tube([P(4.2, 2.8, 0), P(6.4, 4.2, 0)], [.14 * k, .06 * k], t_(UMBER), 4, 1, 1, V3))
    for x, h, ws in ((-2.3, 7.4, 1.5), (.2, 9.6, 2.0), (2.5, 7.8, 1.6)):
        o.append(tube([P(x, 1.4, 0), P(x, h, 0)], [.15 * k, .08 * k], t_(UMBER), 4, 1, 1, V3))
        for j, (y0, y1, f) in enumerate(((2.6, 2.6 + (h - 2.6) * .55, 1.0), (2.6 + (h - 2.6) * .6, h - .5, .72))):
            C = [[P(x + .75 * math.sin(math.pi * v) * f + .12, y0 + (y1 - y0) * v, (u - .5) * 2 * ws * f * (1 - .16 * v)) for u in (0, .5, 1)] for v in (0, .5, 1)]; Q = [[C[a][b], C[a][b + 1], C[a + 1][b + 1], C[a + 1][b]] for a in (0, 1) for b in (0, 1)]; o.append(_shape(Q + [[p - m @ Vector((.12 * k, 0, 0)) for p in q][::-1] for q in Q], t_(sails[j])))
        o.append(_shape([[P(x, h, 0), P(x + 1.5, h - .25, 0), P(x, h - .6, 0)][::q] for q in (1, -1)], t_(flag)))
    return o
def rod_(at, h, r=.24, n=6, cols=(OX, PAP), flag=None): # a ranging pole
    at = Vector(at); o = [tube([at + Vector((0, h * i / n, 0)), at + Vector((0, h * (i + 1) / n, 0))], [r, r], t_(cols[i % 2]), 6, 1, 1, V3) for i in range(n)] + [ball(tuple(at + Vector((0, h, 0))), r * 1.7, t_(GOLD), None, 1)]
    return o + ([plate([(0, 0), (0, -2.0), (3.0, -1.0)], .14, t_(flag), None, tuple(at + Vector((r, h - .4, 0))))] if flag else [])
def pin(at, h, col=OX, r=1.0, lean=(0, 0)): at = Vector(at); T = at + Vector((lean[0], h, lean[1])); return [tube([at, T], [.09 * r, .16 * r], t_(STEEL), 5, 1, 1, V3), ball(tuple(T), r, t_(col), None, 2), ball(tuple(T + Vector((-.35, .4, -.75)) * r * .9), .17 * r, '#ffffff', None, 1)]
def gulls(nm, n, w, h0, h1, z0, z1, seed, k=1.3):
    q = random.Random(seed); A_(nm, [gull((q.uniform(-w, w), q.uniform(h0, h1), q.uniform(z0, z1)), k * q.uniform(.7, 1.2), rot(0, q.uniform(-25, 25), q.uniform(-14, 14)), INKP[0]) for _ in range(n)])
def line_hill(at, rx, rz, h, lv, seed, r=.1, col=LINE, n=14, seg_=3, posts=2, **kw):
    L = contours(at, rx, rz, h, lv, seed, n, **kw); o = wires(L, r, col, seg_)
    for i in range(posts): j = int((i + .3) * n / posts); o.append(tube([(O[j][0], y1, O[j][1]) for O, y0, y1 in L], [r * .8] * 3, t_(col), 3, lv - 1, 1, (.1, .1, 1), 80))
    return o

# ---- step 1, the finished coast: here somebody has taken a lot of trouble
nm = seg('treeT'); A_(nm, tree((-2.6, 0, .4), 15.5, 3.6, MOSS, 1, UMBER, 10, 6, INKP, 3) + tree((2.8, 0, -.4), 12, 3.1, MOSSL, 2, UMBER, 9, 6, INKP, 2) + tree((.6, 0, 2.6), 9, 2.4, MOSSD, 4, UMBER, 8, 5))
nm = seg('beaconT'); A_(nm, [hill((0, 0, 0), 4.6, 4.0, 2.6, 2, [MOSS, OCHRE], 3, 14, .14, .2, LINE)])
A_(nm, [lathe([(1.75 - .16 * i, 2.4 + 2.5 * i), (1.6 - .16 * i, 2.4 + 2.5 * i + 2.55)], t_(PAP if i % 2 else OX), 11, (0, 0, 0), None, 30) for i in range(5)] + [lathe([(1.5, 14.9), (1.5, 15.3), (.02, 15.3)], t_(INKP), 11, (0, 0, 0), None, 30), lathe([(1.35, 17.4), (.5, 18.6), (.02, 19.4)], t_(OX), 11, (0, 0, 0), None, 30)]); A_(nm, [lathe([(.85, 15.3), (.85, 17.4)], GLOWC, 9, (0, 0, 0), None, 30)], 'g')
nm = seg('townB'); H_ = contours((0, 0, 0), 9.0, 6.4, 3.4, 3, 7, 22, .1, lambda t: 1 - .3 * t); A_(nm, [steps_(H_, [MOSSD, MOSS, MOSSL], .22, LINE)])
A_(nm, sum((house((x, y, z), w, h, d, a, PAP, ROOFS[i % 3], i % 2) for i, (x, y, z, w, h, d, a) in enumerate(((-4.2, 3.4, -1.6, 2.8, 2.2, 2.2, 12), (-1.0, 3.4, -2.6, 2.4, 2.8, 2.0, -6), (2.0, 3.4, -2.4, 2.8, 2.1, 2.2, 8), (4.6, 3.4, -.8, 2.4, 2.4, 2.2, -16), (-2.6, 3.4, 1.2, 2.6, 3.4, 2.2, 4), (2.8, 3.4, 1.4, 2.6, 3.2, 2.2, -8)))), []) + tower((.2, 3.4, .6), 1.15, 7.4, PAP, TEAL) + tree((-6.4, 2.2, -.2), 4.2, 1.4, MOSS, 3, UMBER, 7, 4) + tree((6.6, 2.2, .4), 3.8, 1.3, MOSS, 5, UMBER, 7, 4) + [_shape([[Vector((.2, 14.4, .6)), Vector((2.0, 14.0, .6)), Vector((.2, 13.4, .6))][::q] for q in (1, -1)], t_(OX)), tube([(.2, 13, .6), (.2, 14.5, .6)], [.08, .06], t_(GOLD), 4, 1, 1, V3)])
nm = seg('hillB'); A_(nm, [hill((0, 0, 0), 9.4, 6.6, 8.4, 5, [MOSS, MOSSL, OCHRE, TERRA, ROSE], 9, 26, .16, .24, GOLD, lean=(-1.6, .6))] + tree((5.0, 1.7, -2.0), 4.6, 1.5, MOSS, 6, UMBER, 7, 4) + tree((-1.8, 8.3, .7), 4.0, 1.4, MOSS, 8, UMBER, 7, 4) + tree((6.6, 1.7, .4), 3.8, 1.3, MOSSD, 7, UMBER, 7, 4))
nm = seg('bushL'); A_(nm, sum((tree((x, -.4, z), h, r, c, i, UMBER, 7, 4, INKP, 2) for i, (x, z, h, r, c) in enumerate(((-1.0, 0, 2.9, 1.1, MOSS), (.9, -.4, 2.3, .95, MOSSL), (.3, .9, 2.0, .8, MOSSD)))), []))
nm = seg('hillL'); A_(nm, [hill((0, 0, 0), 2.7, 2.2, 2.2, 3, [MOSS, MOSSL, OCHRE], 4, 15, .16, .14, GOLD)] + pin((.3, 2.0, .1), 1.8, OX, .42))
nm = seg('fieldL') # somebody's fields, seen from far too high up
for i, (x, z, c_) in enumerate(((-1.3, -.8, OCHRE), (1.2, -.7, MOSSL), (-1.2, 1.1, MOSS), (1.3, 1.2, TERRA))): A_(nm, [engraved(on_quad((x - 1.15, .3, z - .8), (x + 1.15, .3, z - .8), (x + 1.05, .3, z + .8), (x - 1.05, .3, z + .8), 0), 1, 4, c_, UMBER, lambda u, v: .3, False, None, (0, 1, 0)), box((x, .14, z), (2.3, .28, 1.6), t_(UMBER))])
A_(nm, tree((0, .2, 0), 2.6, .8, MOSS, 3, UMBER, 6, 3))

# ---- step 2, the engraved sea
nm = seg('mastT'); m = rot(0, 0, 7); PM = lambda x, y, z=0: m @ Vector((x, y, z)); A_(nm, [tube([PM(0, -1), PM(0, 17.4)], [.5, .26], t_(UMBER), 7, 1, 1, V3), tube([PM(-4.6, 12.6), PM(4.6, 12.6)], [.26, .26], t_(UMBER), 5, 1, 1, (0, 1, 0)), lathe([(.9, 14.0), (1.3, 15.4), (1.2, 15.5), (.02, 14.2)], t_(UMBER), 9, (0, 0, 0), m, 30), plate([(0, 0), (4.2, -.9), (0, -1.9)], .16, t_(OX), m, tuple(PM(0, 17.2)))])
SL = lambda u, v: PM(-4.2 + 8.4 * u, 12.4 - 7.4 * v * (1 - .2 * math.sin(math.pi * u)), -.4 - 1.9 * math.sin(math.pi * v) * (.6 + .4 * math.sin(math.pi * u))); A_(nm, [engraved(SL, 6, 7, PAP, OX, lambda u, v: .42, False, None, (0, 0, -1)), engraved(lambda u, v: SL(u, v) + Vector((0, 0, .15)), 6, 3, PAPD, OX, lambda u, v: 0, False, None, (0, 0, 1))]); A_(nm, billow(on_wall((-4.4, -.2, -1.6), rot(0, 6, 0)), 0, 5.4, 4.4, TEAL, PAP, .12, .26) + billow(on_wall((.2, -.2, -2.0), rot(0, -8, 0)), 0, 4.8, 3.6, AQUA, PAP, .12, .26))
nm = seg('spoutT') # there she blows. She is never there when you look
for q in (1, -1): A_(nm, [along_lines(Limb([(q * .4, 0, 0), (q * .7, 6, 0), (q * 1.9, 11.6, 0), (q * 4.6, 14.4, 0), (q * 6.8, 12.4, 0), (q * 6.6, 10.2, 0), (q * 5.4, 10.4, 0)], [.7, .75, .95, 1.1, .9, .6, .2], V3), 5, 12, AQUA, PAP, .24)])
A_(nm, sea_ring((0, -.1, 0), 4.4, 3.6, 3.6, 4, TEAL, PAP, 10, .2, .11, .22, .2, 40, 2))
nm = seg('shipB'); A_(nm, ship((0, .5, 0), 1.35, rot(0, 24, 3)) + sum((billow(on_wall((x, -.2, z), rot(0, a, 0)), 0, 5.6, h, c, PAP, .12, .26) for x, z, a, h, c in ((-7.6, -2.6, 8, 3.0, TEAL), (-2.4, -4.0, 14, 2.5, AQUA), (2.8, -4.4, 6, 3.1, TEAL), (-5.0, 3.4, 20, 3.6, TEALD), (1.4, 3.0, 10, 3.9, TEAL))), []))
nm = seg('waveB'); A_(nm, sum((billow(on_wall((x, -.2, z), rot(0, a, 0)), 0, w, h, c, PAP, .16, .34) for x, z, a, w, h, c in ((-8.4, 1.6, 4, 9.0, 8.4, TEALD), (-.4, 2.2, -6, 8.4, 7.0, TEAL), (-6.4, -.8, -4, 7.4, 5.2, TEAL), (.6, -1.4, 6, 7.2, 5.8, AQUA), (-3.4, -3.2, 3, 6.4, 3.4, AQUA))), []) + fish((-1.2, 7.2, -.2), 4.4, rot(0, -8, 0), OX))
nm = seg('waveL'); A_(nm, billow(on_wall((-2.2, -.1, -.4), rot(0, 8, 0)), 0, 2.9, 2.0, TEAL, PAP, .08, .16) + billow(on_wall((.2, -.1, -.9), rot(0, -10, 0)), 0, 2.4, 1.6, AQUA, PAP, .08, .16) + billow(on_wall((-.9, -.1, .7), rot(0, 4, 0)), 0, 2.6, 2.4, TEALD, PAP, .08, .16))
nm = seg('fishL'); A_(nm, fish((0, 1.1, 0), 3.4, rot(0, 12, 0), OX) + billow(on_wall((-2.3, -.1, -.3), rot(0, 6, 0)), 0, 2.0, 1.2, TEAL, PAP, .07, .14) + billow(on_wall((.7, -.1, -.4), rot(0, -6, 0)), 0, 1.9, 1.1, AQUA, PAP, .07, .14))
nm = seg('isleL'); A_(nm, [hill((0, -.1, 0), 2.5, 2.0, 1.2, 2, [OCHRE, MOSSL], 6, 14, .15, .12, PAP), tube([(0, 1, 0), (.3, 2.4, 0), (1.0, 3.7, 0)], [.24, .17, .13], t_(UMBER), 5, 4, 1, V3)] + [tube([(1.0, 3.7, 0), (1.0 + math.cos(a) * .9, 4.1, math.sin(a) * .9), (1.0 + math.cos(a) * 1.7, 3.3, math.sin(a) * 1.7)], [.12, .34, .03], t_(MOSS), 4, 4, .4, (0, 1, 0)) for a in [k / 6 * math.tau for k in range(6)]] + [box((-.9, 1.25, -.7), (.7, .5, .5), t_(UMBER), rot(0, 20, 0)), box((-.9, 1.52, -.7), (.76, .12, .56), t_(GOLD), rot(0, 20, 0))])

# ---- step 3, the mountains nobody has climbed
nm = seg('peakT'); A_(nm, peak((-1.0, 0, .4), 17.6, 5.0, PAP, SHD, 3, 4.0, 11, HAT, SNW, light=.1) + peak((4.0, 0, -1.2), 9.6, 3.2, PAP, SHO, 4, 2.6, 5) + peak((-5.0, 0, -1.0), 7.4, 2.6, PAP, SHO, 5, 2.2, 4))
nm = seg('pineT'); A_(nm, pine((-2.0, 0, 0), 15.6, 3.0, TEAL, 3, 9) + pine((2.6, 0, .8), 12.0, 2.5, MOSSD, 3, 8) + pine((.6, 0, -2.4), 8.0, 1.9, TEAL, 3, 7))
nm = seg('rangeB'); A_(nm, sum((peak((x, 0, z), h, w, PAP, SHO if c == OCHRE else SHD, i + 6, w * .8, k, HAT, sn) for i, (x, z, h, w, c, k, sn) in enumerate(((-6.0, .8, 8.8, 3.8, OCHRE, 7, None), (-1.2, 1.6, 13.0, 4.8, ROSE, 9, PARCHL), (4.4, 1.2, 10.0, 4.2, TERRA, 8, None), (1.4, -2.2, 6.0, 3.0, OCHRE, 4, None), (-3.8, -2.4, 5.0, 2.6, TERRA, 4, None), (7.6, -1.0, 5.6, 2.6, OCHRE, 4, None)))), []))
nm = seg('volcanoB'); VC = on_lathe([(6.6, 0), (4.4, 3.6), (2.7, 7.4), (1.75, 10.0)], (0, 0, 0), None, 0, 360, lambda a, v: 1 + .07 * math.sin(a * 5) * (1 - v)); A_(nm, [engraved(VC, 14, 9, OXD, INKP, shade(.25, .6, .3)), lathe([(1.75, 10.0), (1.3, 9.2), (.02, 9.0)], '#e0560c', 14, (0, 0, 0), None, 30)]); A_(nm, [tube([(math.sin(a) * 1.7, 10.1, -math.cos(a) * 1.7), (math.sin(a) * 2.5, 7.6, -math.cos(a) * 2.5), (math.sin(a + .1) * 3.7, L, -math.cos(a + .1) * 3.7)], [.5, .42, .3], '#e06410', 5, 4, .6, tuple((math.sin(a), 0, -math.cos(a)))) for a, L in ((-.5, 5.2), (.4, 3.9), (2.8, 5.0))], 'g')
A_(nm, [along_lines(Limb([(0, 9.6, 0), (.4, 12.4, 0), (-.8, 15.0, 0), (.8, 17.4, 0), (3.4, 17.8, 0), (4.4, 16.0, 0), (3.2, 15.2, 0)], [.9, 1.3, 1.6, 1.7, 1.4, .9, .3], V3), 5, 12, PAP, UMBER, .2)])
nm = seg('peakL'); A_(nm, peak((-.7, 0, .2), 3.6, 1.6, PAP, SHO, 2, 1.3, 4) + peak((1.3, 0, -.4), 2.5, 1.2, PAP, SHD, 3, 1.0, 3))
nm = seg('pineL'); A_(nm, pine((-.6, 0, 0), 3.8, 1.1, TEAL, 2, 7) + pine((1.0, 0, -.3), 2.7, .85, MOSSD, 2, 6))
nm = seg('rockL'); A_(nm, sum((slices(rock((x, h / 2, z), (w, h, d), INK, i + 2, 14), .55, [PAPD, OCHRE, TERRA][i:i + 2], .9, None, None, 0, GOLD, 9) for i, (x, z, w, h, d) in enumerate(((-.7, 0, 2.6, 2.2, 2.2), (1.3, -.3, 1.8, 1.5, 1.7)))), []))

# ---- step 4, the surveyors' camp. They have been at lunch for some time
nm = seg('rodT'); A_(nm, rod_((-1.6, 0, .3), 17, .32, 8, (OX, PAP), TEAL) + rod_((1.9, 0, -.4), 13, .28, 6, (TEAL, PAP), OX) + [tube([(-1.6, 11.5, .3), (.2, 10.2, 0), (1.9, 10.0, -.4)], [.07] * 3, t_(GOLD), 3, 4, 1, (0, .1, 1))])
nm = seg('scopeT'); TP = Vector((0, 9.4, 0)); A_(nm, [tube([TP, (math.sin(a) * 4.0, 0, -math.cos(a) * 4.0)], [.34, .26], t_(UMBER), 6, 1, 1, V3) for a in (0.4, 2.5, 4.6)] + [lathe([(.02, -.6), (.9, -.6), (.9, .6), (.02, .6)], t_(GOLD), 10, tuple(TP), None, 30)]); d_ = Vector((-.25, .52, -.82)).normalized(); mt_ = turn_to(d_); A_(nm, [lathe([(.02, -5), (.8, -5), (.95, -4.6), (.72, -4.4), (.78, -1.2), (1.0, -1.1), (1.0, -.7), (1.05, 3.0), (1.28, 3.1), (1.28, 3.5), (1.3, 6.4), (1.55, 6.5), (1.55, 7.2), (1.2, 7.2), (.02, 6.8)], lambda p, n, d_=d_: t_(GOLD)(p, n) if (Vector(p) - Vector((0, 10.6, 0))).dot(d_) < -1.0 or (Vector(p) - Vector((0, 10.6, 0))).dot(d_) > 3.05 else t_(OX)(p, n), 13, (0, 10.6, 0), mt_, 30)])
nm = seg('armilB'); C_ = Vector((0, 8.0, 0)); A_(nm, [lathe([(3.4, 0), (3.4, .6), (1.6, 1.2), (.7, 2.0), (.6, 2.8), (1.1, 3.0), (.02, 3.1)], t_(UMBER), 14, (0, 0, 0), None, 30)] + [ring(5.0, .3, t_(GOLD), tuple(C_), m_, 30, 4, 60, 1.6) for m_ in (rot(90, 0, 0), rot(0, 0, 90) @ rot(0, 0, 0), rot(0, 0, 24))] + [ring(4.3, .2, t_(OX), tuple(C_), rot(66, 24, 0), 26, 4), ring(3.7, .18, t_(TEAL), tuple(C_), rot(40, 60, 0), 24, 4), tube([C_ - Vector((2.1, 5.2, 0)), C_ + Vector((2.1, 5.2, 0))], [.14, .14], t_(GOLD), 5, 1, 1, V3)] + [engraved(on_lathe([(.05, -1.6), (1.2, -1.05), (1.6, 0), (1.2, 1.05), (.05, 1.6)], tuple(C_), rot(0, 0, -22)), 12, 5, TEAL, PAP, lambda u, v: .18)] + sum((country(on_ball(C_, 1.6, d, 0), coast(i + 3, .75, 12, .3), [c], .06, .08, INKP, 2) for i, (d, c) in enumerate((((.2, .3, -1), MOSS), ((-1, -.1, -.4), OCHRE), ((.9, -.2, .3), MOSSL)))), []))
nm = seg('tentB') # a sheet of the atlas, and nobody will miss it
Q = lambda s: on_quad((-6.4, .1, s * 4.6), (6.4, .1, s * 4.6), (6.0, 7.0, 0), (-6.0, 7.0, 0), -.5, (0, .5, s))
for s in (1, -1): A_(nm, [engraved(Q(s), 6, 7, PAP, OX, lambda u, v: .16, False, None, (0, .6, s)), engraved(lambda u, v, s=s: Q(s)(u, v) - Vector((0, .1, s * .12)), 6, 2, PAPD, OX, lambda u, v: 0, False, None, (0, -.6, -s))])
A_(nm, [tube([(x, 0, 0), (x, 8.0, 0)], [.26, .2], t_(UMBER), 6, 1, 1, V3) for x in (-6.1, 6.1)] + [ball((x, 8.1, 0), .4, t_(GOLD), None, 1) for x in (-6.1, 6.1)] + [tube([(-6.6, 7.05, 0), (6.6, 7.05, 0)], [.2, .2], t_(UMBER), 5, 1, 1, (0, 1, 0))] + [tube([(q * 6.1, 7.4, 0), (q * 9.4, .1, 0)], [.06, .06], t_(GOLD), 3, 1, 1, V3) for q in (1, -1)] + scalebar((-6.4, .2, -4.7), (6.4, .2, -4.7), .34, 10, INKP, PAP))
nm = seg('inkL') # four tints make every atlas in the world
for i, (x, z, k, c_) in enumerate(((-1.5, .2, 1.0, OX), (.2, -.5, .85, TEAL), (1.6, .3, .95, MOSS))): A_(nm, [lathe([(.02, 0), (.85 * k, 0), (.9 * k, .3 * k), (.9 * k, 1.1 * k), (.45 * k, 1.5 * k), (.42 * k, 1.8 * k), (.6 * k, 1.9 * k), (.6 * k, 2.1 * k), (.02, 2.1 * k)], lambda p, n, c_=c_, k=k: t_(PAP)(p, n) if p[1] > 1.45 * k else t_(c_)(p, n), 9, (x, 0, z), None, 30)])
A_(nm, [tube([(.2, 1.4, -.5), (.9, 3.2, -.9), (1.5, 4.8, -1.2)], [.12, .1, .08], t_(UMBER), 5, 2, 1, V3)])
nm = seg('rulerL'); m = rot(0, 24, 0); A_(nm, scalebar(m @ Vector((-2.6, .24, .4)), m @ Vector((2.6, .24, .4)), .9, 8, OX, PAP, .3) + [tube([(-1.8, .5, 1.5), (2.2, .7, 1.0)], [.26, .26], t_(OCHRE), 6, 1, 1, (0, 1, 0)), tube([(2.2, .7, 1.0), (3.0, .74, .9)], [.26, .03], t_(PAP), 6, 1, 1, (0, 1, 0)), tube([(-1.8, .5, 1.5), (-2.3, .48, 1.56)], [.28, .28], t_(OX), 6, 1, 1, (0, 1, 0))])
nm = seg('pinL'); A_(nm, pin((-1.1, 0, .2), 2.9, OX, .75, (.2, 0)) + pin((.7, 0, -.4), 2.2, TEAL, .65, (.1, 0)) + pin((1.7, 0, .7), 1.6, GOLD, .55, (.2, .1)))
nm = seg('compassL'); m = rot(18, 14, 0); at = Vector((0, .7, 0)); A_(nm, [lathe([(.02, -.3), (1.9, -.3), (2.05, 0), (2.05, .35), (1.75, .42), (1.7, .2), (.02, .2)], lambda p, n: t_(GOLD)(p, n), 16, tuple(at), m, 30), lathe([(.02, .22), (1.68, .22)], t_(PAP), 16, tuple(at), m, 30)] + rose(at + m @ Vector((0, .34, 0)), 1.45, m @ rot(90, 0, 0), ((OX, OXD), (AQUA, TEAL)), None, .1, .2, False) + [lathe([(.02, -.14), (1.95, -.14), (2.05, .05), (1.9, .2), (.02, .3)], t_(GOLD), 16, tuple(at + m @ Vector((0, 1.7, 2.35))), m @ rot(-76, 0, 0), 30)])

# ---- step 5, not drawn yet
nm = seg('wireT'); A_(nm, line_hill((0, 0, 0), 5.4, 4.6, 17.5, 9, 4, .13, LINE, 14, 3, 3, prof=lambda t: 1 - .88 * t ** .7, rough=.14)); A_(nm, [_shape([[Vector((.2, 21.2, 0)), Vector((2.6, 20.4, 0)), Vector((.2, 19.6, 0))][::q] for q in (1, -1)], t_(OX)), tube([(.1, 17.4, 0), (.2, 21.4, 0)], [.12, .09], t_(GOLD), 4, 1, 1, V3)])
nm = seg('stakeT') # a few lines to hold the place
for x, z in ((-4.4, -2.0), (0, -2.4), (4.4, -2.0), (-4.4, 2.2), (4.4, 2.2)): A_(nm, [tube([(x, 0, z), (x, 12.6 if z < 0 else 14.6, z)], [.22, .16], t_(UMBER), 5, 1, 1, V3), ball((x, 12.7 if z < 0 else 14.7, z), .36, t_(OX), None, 1)])
for y in (3.2, 6.6, 10.0): A_(nm, [tube([(-4.4, y, -2.0), (0, y - .25, -2.4), (4.4, y, -2.0), (4.4, y + .6, 2.2), (-4.4, y + .6, 2.2), (-4.4, y, -2.0)], [.09] * 4, t_(LINE), 3, 10, 1, (0, 1, 0), 80)])
nm = seg('houseB') # it will be lovely
E_ = [(-5, 0, -3.4), (5, 0, -3.4), (5, 0, 3.4), (-5, 0, 3.4)]; T_ = [(x, 6.4, z) for x, y, z in E_]; R0_, R1_ = (-5, 11, 0), (5, 11, 0); LN = [(E_[i], E_[(i + 1) % 4]) for i in range(4)] + [(T_[i], T_[(i + 1) % 4]) for i in range(4)] + [(E_[i], T_[i]) for i in range(4)] + [(T_[0], R0_), (T_[3], R0_), (T_[1], R1_), (T_[2], R1_), (R0_, R1_)] + [((-1, 0, -3.4), (-1, 4, -3.4)), ((-1, 4, -3.4), (1, 4, -3.4)), ((1, 4, -3.4), (1, 0, -3.4))]
for x in (-3.2, 3.2): LN += [((x - .9, 2.6, -3.4), (x + .9, 2.6, -3.4)), ((x + .9, 2.6, -3.4), (x + .9, 4.6, -3.4)), ((x + .9, 4.6, -3.4), (x - .9, 4.6, -3.4)), ((x - .9, 4.6, -3.4), (x - .9, 2.6, -3.4))]
A_(nm, [tube([a, b], [.15, .15], t_(LINE), 4, 1, 1, (.31, .2, 1)) for a, b in LN]); A_(nm, [engraved(on_quad((-5, 6.4, -3.4), (-1.2, 6.4, -3.4), (-1.6, 10.9, -.05), (-5, 10.9, -.05), 0), 1, 5, OX, INKP, lambda u, v: .16, False, None, (0, .6, -1)), box((-3.0, 3.2, -3.45), (3.9, 6.3, .25), t_(PAP))]) # they have begun with a corner
nm = seg('curlB') # and here the paper stops
CU_ = lambda u, v: Vector((-8.4 + 16.8 * u, 4.1 - 4.0 * math.cos(math.radians(270 * v)) + .5 * u, -2.0 + 4.2 * math.sin(math.radians(270 * v)) * -1 + 3.0 * (1 - v) * (v < .001) + 1.2 * u)); A_(nm, [engraved(CU_, 5, 9, PAP, LINE, lambda u, v: .1, False, None, tuple(CU_(.37, .5) - Vector((-2.2, 4.2, -1.6)))), engraved(lambda u, v: CU_(u, v).lerp(Vector((-8.4 + 16.8 * u, 4.2, -1.6)), .06), 5, 5, PAPD, LINE, lambda u, v: 0, False, None, tuple(Vector((-2.2, 4.2, -1.6)) - CU_(.37, .5)))])
A_(nm, [tube([CU_(u, 1) for u in (0, .33, .66, 1)], [.2] * 4, t_(GOLD), 4, 3, 1, (0, 1, 0))])
nm = seg('lineL'); A_(nm, line_hill((0, 0, 0), 2.7, 2.2, 3.0, 4, 8, .075, LINE, 11, 3, 2))
nm = seg('ghosttreeL'); A_(nm, [tube([(0, 0, 0), (0, 1.8, 0)], [.1, .1], t_(LINE), 4, 1, 1, V3)] + [ring(1.15, .075, t_(LINE), (0, 2.7, 0), m_, 12, 3) for m_ in (rot(90, 0, 0), rot(90, 90, 0), rot(0, 0, 0))])
nm = seg('scrapL') # pieces that were left over
for x, z, a, w, c_ in ((-1.2, .2, 14, 1.5, PAP), (1.1, -.4, -26, 1.2, PAPD), (.5, 1.3, 50, .9, PAP)): F_ = on_flat((x, .12, z), rot(4, a, 5)); A_(nm, country(F_, coast(int(a) + 70, w, 9, .3), [c_], .06, .08, LINE, 3))
A_(nm, [tube([(-.4, .5, -.9), (2.0, .7, -1.7)], [.2, .2], t_(OX), 6, 1, 1, (0, 1, 0)), tube([(2.0, .7, -1.7), (2.6, .74, -1.9)], [.2, .02], t_(PAP), 6, 1, 1, (0, 1, 0))])

# ---- the two sides of the road: one land in contour steps, as long as the road
W2 = 26.7; YS = [0, 3.0, 5.6, 8.2, 10.8, 13.2]; CC = [MOSSD, MOSS, MOSSL, OCHRE, TERRA]
def terraces(nm, seed, n=16, amp=2.7):
    q = random.Random(seed); A = [[(q.uniform(0, 6.28), q.uniform(.5, 1)) for _ in range(3)] for _ in YS]
    def z(k, t): e = min(1, 6 * t, 6 * (1 - t)); return -4.3 + k * 2.35 + e * amp * sum(b * math.sin(t * math.tau * (j + 1.3) + p + k * .5) for j, (p, b) in enumerate(A[0])) * .62 + e * .5 * math.sin(t * 19 + k * 1.7)
    P, F_ = [], []; pal = [P_(c) for c in CC] + [P_(LINE)]
    def row(f): i = len(P); P.extend(Vector((-W2 + 2 * W2 * j / n, *f(j / n))) for j in range(n + 1)); return i
    for k in range(len(CC)):
        a, b = row(lambda t: (YS[k] - (.4 if k == 0 else 0), z(k, t))), row(lambda t: (YS[k + 1] - .34, z(k, t))); c = row(lambda t: (YS[k + 1] - .34, z(k, t) - .16)); d = row(lambda t: (YS[k + 1], z(k, t) - .16)); e = row(lambda t: (YS[k + 1], max(z(k + 1, t), z(k, t) + .3) if k + 1 < len(CC) else z(k, t) + 4))
        for p_, q_, cl in ((a, b, k), (c, d, len(CC)), (d, e, k)): F_ += [((p_ + j, p_ + j + 1, q_ + j + 1, q_ + j), cl) for j in range(n)]
    s = skin(P, F_, pal, None, 40); 
    if sum(f.normal.z for f in s.bm.faces) < 0: bmesh.ops.reverse_faces(s.bm, faces=s.bm.faces)
    s.bm.normal_update(); A_(nm, [s]); return z
nm = seg('cliffA'); z_ = terraces(nm, 3); A_(nm, peak((-13.5, 13.0, 6.5), 8.4, 3.8, PAP, SHO, 2, 3, 5) + peak((-8.6, 13.0, 6.0), 6.0, 2.9, PAP, SHD, 3, 2.4, 4) + peak((-18.4, 13.0, 6.2), 5.2, 2.6, PAP, SHD, 4, 2.2, 4) + tree((9.0, 10.7, 4.2), 5.0, 1.6, MOSS, 2, UMBER, 7, 3) + tree((12.6, 13.0, 6.2), 5.8, 1.8, MOSS, 5, UMBER, 7, 3))
nm = seg('cliffB'); z_ = terraces(nm, 8); A_(nm, house((-12, 13.1, 6.0), 3.4, 2.6, 2.6, 6, PAP, OX) + house((-8.0, 13.1, 6.8), 2.8, 3.4, 2.6, -8, PAP, TERRA) + tower((-10.0, 13.1, 7.6), 1.1, 6.4, PAP, TEAL, None, 7) + peak((10.6, 13.0, 6.6), 7.4, 3.4, PAP, SHD, 7, 2.6, 5) + peak((15.0, 13.0, 6.2), 5.0, 2.5, PAP, SHD, 8, 2, 4) + tree((-16.4, 10.7, 4.0), 4.6, 1.5, MOSS, 7, UMBER, 7, 3))
gulls('cliffA', 3, 22, 24, 36, -12, 6, 1, 1.6); gulls('cliffB', 3, 22, 26, 38, -12, 6, 2, 1.6)
nm = seg('ledgeC'); A_(nm, [box((0, 2.2, .3), (26.8, 4.8, 1.6), t_(PAPD))] + scalebar((-13.4, 4.7, -.1), (13.4, 4.7, -.1), 1.0, 14, INKP, PAP, 1.6) + [box((0, 3.85, -.62), (26.8, .34, .3), t_(GOLD)), box((0, .5, -.62), (26.8, .34, .3), t_(GOLD))] + [peak((x, .8, -.56), 2.5, 1.2, OCHRE if i % 2 else TERRA, OX, i, .3, 3, HAT, None, False)[j] for i, x in enumerate((-9.6, -4.8, 0, 4.8, 9.6)) for j in (0, 1)])
nm = seg('lampC'); A_(nm, [lathe([(.02, 0), (1.2, 0), (1.2, .4), (.5, .9), (.3, 1.4), (.24, 9.2), (.5, 9.5), (.02, 9.6)], t_(GOLD), 8, (0, 0, 0), None, 30), ring(1.75, .13, t_(GOLD), (0, 11.5, 0), rot(90, 0, 0), 16, 3), ring(1.75, .13, t_(GOLD), (0, 11.5, 0), rot(90, 90, 0), 16, 3), ring(1.8, .13, t_(OX), (0, 11.5, 0), rot(0, 0, 24), 16, 3), ball((0, 13.6, 0), .34, t_(OX), None, 1)]); A_(nm, [ball((0, 11.5, 0), .95, GLOWC, None, 1)], 'g')
def rail(x, tilt):
    for q in (1, -1):
        A_('stairs', scalebar((x * q, 3.7, .2), (x * q, 9.85, -16.2), .62, 10, INKP, PAP))
        for z in (.2, -8.0, -16.2): y = -z * 6 / 16; A_('stairs', [box((x * q, y + 1.6, z), (1.5, 5.0, 1.5), t_(PAPD), None, .16), box((x * q, y + 4.2, z), (1.9, .5, 1.9), t_(GOLD))] + pin((x * q, y + 4.4, z), 1.5, OX, .72))
region_kit.stairs(S, OXD, (GOLD[0], '#c89438'), ('#7c6a54', '#b09a78'), rail)

# ---- far off
nm = seg('farpeak'); A_(nm, peak((-1, -1, 1), 46, 12.5, PAP, SHD, 12, 9, 10, HAT, SNW, light=.1) + peak((9.0, -1, -3), 24, 7.4, PAP, SHO, 13, 5, 8) + peak((-10, -1, -2), 18, 6.0, PAP, SHD, 14, 4.4, 7)); gulls(nm, 3, 14, 40, 62, -8, 4, 5, 2.4)
nm = seg('farhill'); A_(nm, [hill((-1, -1, 0), 16.5, 12, 45, 11, [TEALD, TEAL, MOSSD, MOSS, MOSS, MOSSL, OCHRE, OCHRE, TERRA, OX, PAP], 4, 13, .3, .4, LINE, prof=lambda t: 1 - .82 * t ** .92, lean=(5, -1))])
nm = seg('farwire'); A_(nm, line_hill((0, -1, 0), 16, 12, 42, 10, 7, .24, LINE, 12, 3, 3, prof=lambda t: 1 - .92 * t ** .92, rough=.26) + [tube([(0, 40, 0), (0, 51, 0)], [.3, .22], t_(UMBER), 4, 1, 1, V3), _shape([[Vector((.2, 51, 0)), Vector((7, 48.6, 0)), Vector((.2, 46.4, 0))][::q] for q in (1, -1)], t_(OX))])

# ---- behind the arena: the largest mountain there is. The left half
nm = seg('mountain'); n_ = 44; L = contours((0, 0, 0), 80, 36, 104, 13, 6, n_, .2, lambda t: 1 - .87 * t ** .84, (-14, 6)); BC = [TEAL, MOSSD, MOSS, MOSS, MOSSL, MOSSL, OCHRE, OCHRE, TERRA, TERRA, OX, PAP, PARCHL]
sh = steps_(L, BC, .9, GOLD, lipout=.6); cut = lambda y: 4 + 5 * math.sin(y * .11) - y * .13
bmesh.ops.triangulate(sh.bm, faces=sh.bm.faces); bmesh.ops.delete(sh.bm, geom=[f for f in sh.bm.faces if R(f.calc_center_median())[0] > cut(R(f.calc_center_median())[1]) or R(f.calc_center_median())[2] > 16], context='FACES'); A_(nm, [sh])
for k, (O, y0, y1) in enumerate(L): # and the lines for the rest
    I = [i for i in range(-n_ // 2, n_ // 2 + 1) if O[i % n_][0] > cut(y1) - 6]; runs = []
    for i in I: runs[-1].append(i) if runs and runs[-1][-1] == i - 1 else runs.append([i])
    for r_ in runs:
        if len(r_) > 1: A_(nm, [tube([(O[i % n_][0], y1, O[i % n_][1] - .3) for i in r_], [.42] * 3, t_(LINE), 3, max(2, len(r_) - 1), 1, (0, 1, 0), 80)])
for j in (12, 16, 20, 24, 28, 32): # poles that hold them up
    p = [(O[j % n_][0], y1, O[j % n_][1]) for O, y0, y1 in L if O[j % n_][0] > cut(y1) and O[j % n_][1] < 3]; len(p) > 1 and A_(nm, [tube(p, [.34, .34], t_(LINE), 3, len(p) - 1, 1, (.2, .1, 1), 80)])
at_ = lambda k, i: Vector((L[k][0][i][0], L[k][2], L[k][0][i][1])) # on the edge of step k
A_(nm, [ring(17.0, .7, t_(GOLD), (46, 47, -26), rot(90, 0, 0), 36, 4), ring(12.4, .4, t_(GOLD), (46, 47, -26), rot(90, 0, 0), 30, 4)] + rose((46, 47, -27), 21, None, ((GOLD, OXD), (AQUA, TEALD)), (PAP, UMBER), .07, .2)) # where a chart is empty, it has a compass
F1 = [i for i in range(n_) if L[0][0][i][1] < -6 and L[0][0][i][0] < -2]
q_ = random.Random(5)
for k, js, kind in ((1, range(0, 99), 'tree'), (2, range(0, 99), 'town'), (4, range(0, 99), 'tree'), (6, range(0, 99), 'peak'), (8, range(0, 99), 'peak')):
    I = [i for i in range(n_) if L[k][0][i][1] < 2 and L[k][0][i][0] < cut(L[k][2]) - 5]
    for c, i in enumerate(I[::2]):
        p, nx = at_(k, i), Vector((L[k + 1][0][i][0], 0, L[k + 1][0][i][1])); b_ = Vector((p.x, 0, p.z)).lerp(nx, .45); b_.y = p.y - .1; b_.x += q_.uniform(-1.5, 1.5)
        A_(nm, tree(b_, q_.uniform(8, 11), q_.uniform(2.7, 3.5), (MOSS, MOSSD)[c % 2] if k < 4 else MOSS, c, UMBER, 7, 3, INKP, 2) if kind == 'tree' else house(b_, 6.4, 5 + 2 * (c % 2), 4.4, q_.uniform(-14, 14), PAP, ROOFS[c % 3]) if kind == 'town' else peak(b_, q_.uniform(9, 13), q_.uniform(4, 5.4), PAP, (SHD, SHO)[c % 2], c, 3.4, 5))
WF = [i for i in range(n_) if L[5][0][i][1] < -4 and L[5][0][i][0] < cut(L[5][2]) - 9]; i = WF[len(WF) // 2]; P0 = [at_(k, i) + Vector((0, .5, -1.0)) for k in (7, 6, 5, 4, 3, 2, 1, 0)]; PW = []
for a_, b_ in zip(P0, P0[1:]): PW += [a_, Vector((a_.x, b_.y + 1, a_.z - .6))]
A_(nm, [along_lines(Limb([p for p in PW] + [P0[-1], P0[-1] + Vector((0, -8, -2))], [1.6, 2.2, 2.6, 3.0, 3.4], V3, .5), 5, 26, AQUA, PAP, .2)]) # one river, already coloured in
A_(nm, sum((billow(on_wall((x, -1, z), rot(0, a, 0)), 0, 17, h, c, PAP, .4, .8, 9) for x, z, a, h, c in ((-88, -30, -4, 11, TEALD), (-72, -36, 4, 13, TEAL), (-56, -38, 0, 10, TEAL), (-40, -41, 3, 12.5, TEALD), (-24, -42, 0, 10, TEAL), (-8, -41, -3, 11, AQUA))), []) + ship((-64, 6, -30), 2.5, rot(0, 14, 5)))
A_(nm, sum((rod_((x, y, z), 17, .5, 6, (OX, PAP), f) for x, y, z, f in ((24, 0, -36, TEAL), (72, 0, -26, OX))), []) + [tube([(-15, 103, 5), (-15, 120, 5)], [.5, .35], t_(UMBER), 5, 1, 1, V3), _shape([[Vector((-14.8, 119.6, 5)), Vector((-3, 115.6, 5)), Vector((-14.8, 112, 5))][::q] for q in (1, -1)], t_(OX))]); gulls(nm, 7, 70, 88, 124, -30, -6, 9, 4.2)

# ---- the gate: a pair of dividers astride the door, and the door is a chart
g = Asset('ChartGate').seg('frame', (0, 0, 0)).seg('doorR', (13, 0, 0)).seg('doorL', (-13, 0, 0)); G = lambda sg, *sh, mt='m': [g.add(sg, s, mt) for s in sh]
HB = Vector((0, 63, 0))
for q in (1, -1):
    FT = Vector((q * 31, 1.5, 0)); KN = HB.lerp(FT, .6); d = (FT - HB).normalized(); s_ = Vector((d.y, -d.x, 0)) * -1
    LG = lambda u, v, KN=KN, s_=s_: HB.lerp(KN, v) + s_ * (math.cos(u * math.tau) * lerp_list([2.9, 2.6, 2.2, 2.0], v)) + Vector((0, 0, 1)) * (math.sin(u * math.tau) * lerp_list([2.0, 1.9, 1.7, 1.6], v)); G('frame', engraved(LG, 12, 15, GOLD, ('#5c3010', '#a06020'), lambda u, v: .14, True, tuple(HB.lerp(KN, .5)), None, 50))
    G('frame', lathe([(.02, -1.4), (2.6, -1.4), (3.0, -1.0), (3.0, 1.0), (2.6, 1.4), (.02, 1.4)], t_(GOLD), 16, tuple(KN), turn_to(d), 30), tube([KN, KN.lerp(FT, .35), FT + d * 1.2], [2.0, 1.5, .12], t_(STEEL), 10, 6, 1, V3), lathe([(.02, 0), (1.3, 0), (1.5, .5), (1.3, 1.6), (.02, 1.7)], t_(OX), 12, tuple(KN + Vector((q * 2.4, .9, 0))), rot(0, 0, -q * 63), 30))
    G('frame', hill((q * 30.4, 0, 0), 12, 8.6, 6.4, 4, [MOSSD, MOSS, MOSSL, OCHRE], 5 + q, 24, .13, .3, GOLD, prof=lambda t: 1 - .6 * t), hill((q * 45, 0, 1.5), 8.4, 6.4, 5.0, 3, [TEAL, MOSSD, MOSS], 9 + q, 20, .13, .3, LINE)); G('frame', *tree((q * 40.6, 3.4, -3.4), 8.4, 2.6, MOSS, 3 + q, UMBER, 8, 4), *tree((q * 46.6, 4.8, 1.0), 9.6, 2.9, MOSSL, 5 + q, UMBER, 8, 4), *peak((q * 24.6, 3.4, 2.0), 13, 4.2, PAP, SHD if q > 0 else SHO, 4 + q, 3.2, 9, HAT, SNW))
    G('frame', box((q * 15.0, 15.2, 0), (3.2, 30.4, 3.6), t_(PAPD), None, .3)); G('frame', *[x for z in (-1.95, 1.95) for x in scalebar((q * 15.0, .4, z), (q * 15.0, 30, z), 1.5, 14, INKP, PAP, .5)])
    sg = 'doorR' if q > 0 else 'doorL'; X0, X1 = (.08, 13.2) if q > 0 else (-13.2, -.08); G(sg, box(((X0 + X1) / 2, 15.4, .6), (13.1, 28.6, 1.2), t_(PAPD), None, .15))
    for z, to in ((-.04, -1), (1.24, 1)): G(sg, engraved(on_quad((X0 + .1, 1.2, z), (X1 - .1, 1.2, z), (X1 - .1, 29.6, z), (X0 + .1, 29.6, z), 0, (0, 0, to)), 1, 9, AQUA if q > 0 else TEAL, PAP, lambda u, v: .05, False, None, (0, 0, to)))
    WM = on_wall((0, 0, -.06))
    for sd, x, y, r, cs, sx in (((31, 7.6, 22.6, 4.2, [MOSS, MOSSL, OCHRE], .95), (33, 9.0, 8.0, 3.2, [ROSE, TERRA], .9), (35, 4.0, 4.4, 1.5, [OCHRE], 1.1)) if q > 0 else ((41, -7.8, 8.6, 4.4, [OCHRE, TERRA, OX], .95), (43, -8.6, 22.4, 3.4, [MOSSL, MOSS], .9), (45, -4.0, 26.2, 1.5, [ROSE], 1.1))): G(sg, *country(WM, shifted(coast(sd, r, 20, .3, sx), x, y), cs, .16, .24, INKP, 5, .58))
    for x, y, h in (((7.4, 21.8, 3.6), (9.4, 21.0, 2.6)) if q > 0 else ((-8.2, 7.4, 4.0), (-6.0, 6.8, 2.8))): G(sg, *peak((x, y, -.7), h, h * .46, PAP, SHO, int(h * 3), .7, 4, HAT, None, False))
    for s in rose((0, 15.4, -.35), 5.4, None, ((GOLD, OXD), (PAP, UMBER)), (AQUA, TEALD), .16, .22) + [ring(3.2, .26, t_(GOLD), (0, 15.4, -.3), rot(90, 0, 0), 24, 4)]: # half a compass on each wing
        bm = s.bm.copy(); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(-q, 0, 0), clear_outer=True); G(sg, Shape(bm, s.color, s.hard))
G('frame', box((0, 32.2, -.2), (33.6, 5.0, 3.8), t_(PAPD), None, .3), box((0, 34.9, -.2), (34.6, .8, 4.6), t_(GOLD)), box((0, 29.5, -.2), (34.6, .7, 4.4), t_(GOLD)))
G('frame', tube([(math.sin(a) * 21, 63 - math.cos(a) * 21, 0) for a in [math.radians(-27 + 54 * k / 10) for k in range(11)]], [.8] * 11, t_(STEEL), 6, 12, 1, V3)); [G('frame', bar((math.sin(a) * 20.2, 63 - math.cos(a) * 20.2, -.6), (math.sin(a) * 22.2, 63 - math.cos(a) * 22.2, -.6), .28, INKP[0])) for a in [math.radians(-22 + 44 * k / 10) for k in range(11)]]
for z, s in ((-2.2, -1), (2.2, 1)): G('frame', lathe([(.02, -.6), (4.9, -.6), (5.3, 0), (5.0, .9), (3.6, 1.2), (3.4, .9), (.02, .9)], t_(GOLD), 24, (0, 63, z), rot(90 * s, 0, 0), 30)); G('frame', *rose((0, 63, z + s * 1.3), 3.3, rot(0, 0 if s < 0 else 180, 0), ((OX, OXD), (AQUA, TEALD)), None, .16, .24))
G('frame', lathe([(1.5, 66.6), (1.2, 69), (1.7, 69.4), (1.7, 70), (.02, 70.4)], t_(GOLD), 12, (0, 0, 0), None, 30), ring(2.2, .5, t_(GOLD), (0, 72.3, 0), rot(90, 0, 0), 18, 5))
region_kit.sockets(g, t_(GOLD))
for n in [n for n in S.segs if n.endswith('L')]: # small things look smaller in the game than here
    for L_ in S.segs[n]['mats'].values():
        for i, sh in enumerate(L_):
            for v in sh.bm.verts: v.co = v.co * 1.35
            f = sh.color; new = Shape(sh.bm, lambda p, n_, f=f: f(tuple(Vector(p) / 1.35), n_), sh.hard); new.pal = sh.pal; L_[i] = new
V_ = (0, 24, -.95)
region_kit.finish(S, g, [(['treeT', 'beaconT', 'townB', 'hillB', 'bushL', 'hillL', 'fieldL'], 2, V_, 8), (['mastT', 'spoutT', 'shipB', 'waveB', 'waveL', 'fishL', 'isleL'], 2, V_, 8), (['peakT', 'pineT', 'rangeB', 'volcanoB', 'peakL', 'pineL', 'rockL'], 2, V_, 8), (['rodT', 'scopeT', 'armilB', 'tentB', 'inkL', 'rulerL', 'pinL', 'compassL'], 2, V_, 8), (['wireT', 'stakeT', 'houseB', 'curlB', 'lineL', 'ghosttreeL', 'scrapL', 'lampC', 'farpeak', 'farhill', 'farwire'], 3, (0, 34, -.95), 20), (['cliffA', 'cliffB', 'ledgeC', 'stairs'], 3, (0, 34, -.6), 8), (['mountain'], 0, (0, 40, -1.0), 48)], 'chart', (.80, .72, .56), sys.argv)
