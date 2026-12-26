"""The Weather Works' first three.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_weather1.py [-- look back WateringGander]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from weather_kit import *
from weather_kit import _t
out = {}
BG = (.40, .56, .78)

# ------------------------------------------------------------------ Watering Gander: responsible for light showers. Hisses at everybody who asks when it will stop
g = Asset('WateringGander').seg('body', (0, 3.4, .2)).seg('water', (0, 6.7, .3), 'body').seg('neckA', (0, 4.4, -2.2), 'body').seg('neckB', (0, 6.7, -4.0), 'neckA').seg('head', (0, 9.3, -4.3), 'neckB').seg('jaw', (0, 9.2, -5.3), 'head').seg('rain', (0, 8.9, -7.4), 'head').seg('tail', (0, 5.6, 2.7), 'body').seg2('wing', (2.5, 5.7, -.9), 'body').seg2('leg', (1.25, 3.2, .3)).seg2('shin', (1.35, 1.75, .9), 'leg')
WHT, FEET = _t('#b89c94', '#fbeee0'), _t('#c0500c', '#ffa03c')
g.add('body', lathe([(.02, 2.5), (2.15, 2.5), (2.5, 2.75), (2.5, 3.0), (2.45, 3.1), (2.62, 4.6), (2.62, 5.4), (2.42, 6.75)], ENRED, 24, (0, 0, .2), None, 40)); g.add('body', lathe([(2.42, 6.65), (2.62, 6.75), (2.62, 7.05), (2.42, 7.12), (2.24, 7.0), (2.2, 6.2), (.02, 6.2)], ENCREAM, 24, (0, 0, .2), None, 40)) # a real can: a foot, a belly, a rolled rim
adds(g, 'body', [lathe([(2.53, 2.42), (2.62, 2.46), (2.62, 2.8), (2.53, 2.84)], ENCREAM, 24, (0, 0, .2), None, 40)])
g.add('body', surf(outward([[Vector((math.sin(a + d0) * 2.42, 7.02, .2 - math.cos(a + d0) * 2.42)), Vector((math.sin(a + d1) * 2.42, 7.02, .2 - math.cos(a + d1) * 2.42)), Vector((0, 7.5, -.4))] for a in [math.radians(-84 + 24 * j) for j in range(7)] for d0, d1 in ((0, math.radians(24)),)], (0, 5, .2)), ENRED, 30))
g.add('water', lathe([(.02, .1), (.7, .16), (1.3, .02), (1.9, .12), (2.2, .04), (2.2, -.2), (.02, -.2)], lambda p, n: mix(rgb('#2c7cc4'), rgb('#a4dcf8'), .5 + .5 * math.cos(math.hypot(p[0], p[2] - .3) * 4.4)), 20, (0, 6.62, .2)))
g.add('body', tube([(0, 7.0, -2.0), (0, 8.5, -1.3), (0, 9.1, .6), (0, 8.3, 2.5), (0, 6.4, 3.1), (0, 5.0, 2.7)], [.3, .27, .3, .27, .24, .24], ENCREAM, 8, 18, 1.5, (1, 0, 0))) # the handle
NK = Limb([(0, 3.9, -1.9), (0, 4.7, -3.5), (0, 6.3, -4.2), (0, 8.0, -4.1), (0, 9.5, -4.4)], [1.25, .95, .7, .62, .68], (1, 0, 0))
for sg, u0, u1 in (('neckA', 0, .52), ('neckB', .47, 1)): g.add(sg, tube([tuple(NK.pos(u0 + (u1 - u0) * j / 5)) for j in range(6)], [NK.r(u0 + (u1 - u0) * j / 5) for j in range(6)], WHT, 12, 9, 1, (1, 0, 0)))
g.segs['neckB']['pivot'] = tuple(NK.pos(.5)); g.add('neckA', ring(1.12, .24, BRASSW, tuple(NK.pos(.12)), turn_to(NK.pos(.16) - NK.pos(.08)), 16, 5)); g.add('neckB', ring(.7, .15, BRASSW, tuple(NK.pos(.72)), turn_to(NK.pos(.76) - NK.pos(.68)), 14, 5))
g.add('head', blob([ball((0, 9.75, -4.6), (.98, .98, 1.15), WHT), ball((0, 9.6, -5.3), (.7, .68, .7), WHT)], .12, 420, 2)); g.add('head', tube([(0, 9.72, -5.5), (0, 9.62, -6.4), (0, 9.45, -7.5)], [.62, .58, .74], FEET, 10, 6, .5, (0, 1, .01))); g.add('head', ball((0, 10.05, -5.65), (.34, .42, .34), FEET, None, 2))
g.add('jaw', tube([(0, 9.3, -5.3), (0, 9.05, -6.3), (0, 8.85, -7.2)], [.5, .48, .6], FEET, 10, 5, .36, (0, 1, .01))); g.add('jaw', tube([(0, 9.42, -5.5), (0, 9.24, -6.4), (0, 9.06, -7.05)], [.3, .32, .3], _t('#8c1c30', '#e05060'), 8, 4, .3, (0, 1, .01)))
for x, z in ((-.34, -7.36), (0, -7.5), (.34, -7.36), (-.18, -7.05), (.18, -7.05)): g.add('head', ball((x, 9.72 - .03 * abs(x), z), (.1, .07, .1), INKW, None, 1)) # the holes of the rose
for q in (1, -1):
    g.add('head', ball((q * .8, 9.95, -5.0), (.2, .34, .3), INKW, rot(0, -q * 28, 0), 2)); g.add('head', ball((q * .93, 10.08, -5.15), .09, '#ffffff', None, 1), 'g'); g.add('head', tube([(q * .4, 10.12, -5.6), (q * .72, 10.38, -5.28), (q * .9, 10.5, -4.75)], [.12, .22, .08], _t('#6c4c50', '#b89490'), 6, 4, .7)) # a goose has opinions
R_ = [((.42, -.45)[i % 2], -.55 - 1.05 * i, -.12 - .9 * math.sin(min(1, i / 5) * 1.5), .29) for i in range(8)] # evenly spaced: the walk moves the row down by two and starts again
adds(g, 'rain', [drop((x, 9.0 + y, -7.3 + z), r * .95, RAINC, rot(14, 0, 0)) for x, y, z, r in R_])
for sg, x, L, h in (('tail', 0, 3.0, 2.3), ('tail', .75, 2.5, 1.9), ('tail', -.75, 2.5, 1.9)): g.add(sg, tube([(x * .5, 5.3, 2.3), (x, 5.9 + h * .3, 2.6 + L * .55), (x * 1.5, 5.9 + h, 2.4 + L)], [.5, .8, .12], WHT, 8, 6, .4, (1, 0, 0) if not x else (1, .5 * (1 if x < 0 else -1), 0)))
for q, sg in ((1, 'R'), (-1, 'L')):
    g.add('wing' + sg, blob([ball((q * 2.85, 5.35, -1.0), (.5, 1.35, 1.25), WHT)] + [tube([(q * 2.9, y0, -1.1), (q * 3.0, y0 + .02, .6), (q * 2.8, y1, z1)], [.62, .6, .16], WHT, 8, 6, .5, (q, 0, 0)) for y0, y1, z1 in ((5.95, 6.4, 3.3), (5.3, 5.45, 2.8), (4.7, 4.55, 2.1))], .13, 640, 1)) # one wing with three feathers at its end
    g.add('leg' + sg, tube([(q * 1.25, 3.4, .3), (q * 1.35, 2.5, .6), (q * 1.35, 1.75, .9)], [.72, .5, .32], FEET, 8, 5, 1, V3)); g.add('shin' + sg, ball((q * 1.35, 1.75, .9), .36, FEET, None, 2)); g.add('shin' + sg, tube([(q * 1.35, 1.75, .9), (q * 1.38, .9, .6), (q * 1.4, .3, .4)], [.32, .26, .3], FEET, 7, 4, 1, V3))
    T_ = [Vector((q * 1.4 + x, y, z)) for x, y, z in ((0, .5, .7), (1.15, .12, -1.7), (.6, .16, -1.55), (0, .12, -2.1), (-.6, .16, -1.55), (-1.15, .12, -1.7))]; c = T_[0]; LO = [Vector((v.x, 0, v.z)) for v in T_]; g.add('shin' + sg, surf(outward([[c, T_[i], T_[i + 1]] for i in range(1, 5)] + [[LO[0], LO[i], LO[i + 1]] for i in range(1, 5)] + [[T_[i], T_[(i + 1) % 6], LO[(i + 1) % 6], LO[i]] for i in range(6)], (q * 1.4, .1, -.9)), FEET, 30))
out['WateringGander'] = g

# ------------------------------------------------------------------ Lightning Bug: carries the lightning from the kettle to the cloud. Nobody has told it that this is dangerous
b = Asset('LightningBug').seg('body', (0, 10.4, 0)).seg('head', (0, 11.6, -1.5), 'body').seg2('feel', (.7, 13.0, -2.0), 'head').seg('bulb', (0, 9.4, .8), 'body').seg('spark', (0, 5.8, 2.6), 'bulb').seg2('wing', (1.1, 11.6, .9), 'body').seg2('hind', (1.0, 10.8, 1.2), 'body').seg2('armA', (1.1, 10.2, -1.2), 'body').seg2('armB', (1.3, 9.7, -.3), 'body')
PLUM, PLUML, WING, LAMPY = _t('#241844', '#6c50a4'), _t('#4c2c70', '#a47cd4'), _t('#2c94a4', '#a0ecdc'), lambda p, n: mix(rgb('#c86c08'), rgb('#ffc840'), .5 + .3 * n[1] - .2 * n[2])
b.add('body', blob([ball((0, 10.6, 0), (1.75, 1.7, 1.75), PLUM), ball((0, 9.7, .6), (1.3, 1.2, 1.3), PLUM), ball((0, 11.5, -.9), (1.1, 1.0, 1.1), PLUM)], .16, 620, 2)); b.add('body', tube([(-1.3, 11.6, -1.2), (0, 10.9, -1.95), (1.3, 11.6, -1.2)], [.3, .42, .3], ENRED, 8, 8, .7)); b.add('body', tube([(.4, 10.9, -1.9), (.7, 10.1, -2.1), (1.2, 9.2, -1.9)], [.3, .5, .32], ENRED, 7, 5, .4, V3)) # a scarf: up here it is always windy
b.add('head', blob([ball((0, 12.4, -2.2), (1.7, 1.45, 1.4), PLUM), ball((0, 11.9, -2.9), (.9, .7, .7), PLUML)], .14, 520, 2)); b.add('head', tube([(-.45, 11.75, -3.52), (0, 11.55, -3.62), (.45, 11.78, -3.5)], [.05, .09, .05], INKW, 5, 5)); b.add('head', tube([(-1.75, 12.6, -2.1), (-1.0, 12.85, -3.35), (0, 12.75, -3.6), (1.0, 12.85, -3.35), (1.75, 12.6, -2.1)], [.16] * 5, _t('#3c2414', '#8c5c34'), 6, 10, 1.6))
for q, sg in ((1, 'R'), (-1, 'L')):
    m = rot(6, -q * 26, 0); c = Vector((q * .84, 12.7, -3.25)); b.add('head', lathe([(.02, 0), (.7, 0), (.7, .3), (.02, .42)], lambda p, n: mix(rgb('#c86c0c'), rgb('#ffd468'), .5 + .5 * n[1]), 14, tuple(c), m @ rot(-90, 0, 0), 40)); b.add('head', ring(.72, .19, COPPER, tuple(c + m @ Vector((0, 0, -.22))), m @ rot(90, 0, 0), 16, 5)); b.add('head', ball(tuple(c + m @ Vector((q * -.05, -.02, -.4))), (.3, .38, .12), INKW, m, 2)); b.add('head', ball(tuple(c + m @ Vector((.16, .2, -.52))), .11, '#ffffff', None, 1), 'g')
    b.add('feel' + sg, bolt((q * .62, 13.2, -2.1), (q * 3.5, 17.6, -2.6), 1.15, BOLTC, 3, (q, -.6, 0), .4), 'g'); b.add('feel' + sg, ball((q * .62, 13.35, -2.1), .42, COPPER, None, 2))
    for sg2, p0, p1, w in (('wing', (1.0, 11.6, .8), (8.0, 15.2, 2.6), 1.75), ('hind', (.9, 10.9, 1.2), (6.6, 10.6, 3.6), 1.4)):
        p0, p1 = Vector((q * p0[0], *p0[1:])), Vector((q * p1[0], *p1[1:])); d = (p1 - p0); s = d.cross(Vector((0, .35, -1))).normalized() * q; s = s if s.y > 0 else -s; O = [p0 + d * u + s * w * v for u, v in ((0, .06), (.22, .42), (.5, .8), (.78, .84), (.96, .42), (1.0, .02), (.9, -.42), (.62, -.6), (.3, -.38), (0, -.08))]; nn = d.cross(s).normalized() * .08; mid = p0 + d * .5
        b.add(sg2 + sg, surf(outward([[mid + nn * 2, O[i] + nn, O[(i + 1) % 10] + nn] for i in range(10)], mid - nn * 4) + outward([[mid - nn * 2, O[i] - nn, O[(i + 1) % 10] - nn] for i in range(10)], mid + nn * 4), WING, 30)); b.add(sg2 + sg, tube([p0, p0 + d * .5 + s * w * .78, p1 + s * w * .1], [.2, .16, .08], COPPER, 5, 8)); b.add(sg2 + sg, tube([p0, p0 + d * .5, p0 + d * .86 - s * w * .1], [.14, .1, .05], COPPER, 4, 6))
    for sg2, P in (('armA', [(1.1, 10.2, -1.2), (2.3, 9.2, -2.2), (1.9, 8.2, -3.1), (1.6, 7.7, -3.2)]), ('armB', [(1.3, 9.7, -.3), (2.9, 8.5, -.9), (2.7, 6.9, -1.0), (2.5, 6.3, -1.4)])): b.add(sg2 + sg, tube([(q * x, y, z) for x, y, z in P], [.26, .2, .17, .24], PLUM, 6, 9))
AX = Vector((0, -.9, .44)).normalized(); MA = turn_to(AX, (1, 0, 0)); O_ = Vector((0, 9.5, .75)); LP = lambda r, h: O_ + MA @ Vector((r, h, 0))
b.add('bulb', lathe([(.02, -.4), (1.35, -.4), (1.5, 0), (1.5, .7), (1.3, .95)], COPPER, 16, tuple(O_), MA, 30)); PB = [(1.05, .9), (1.5, 1.5), (2.2, 2.6), (2.45, 3.7), (2.2, 4.8), (1.55, 5.7), (1.15, 6.2)]; b.add('bulb', lathe([(.02, .9)] + [(r * .84, h) for r, h in PB] + [(.02, 6.2)], LAMPY, 18, tuple(O_), MA, 60))
for j in range(6): a = (j + .5) / 6 * math.tau; b.add('bulb', tube([O_ + MA @ Vector((math.cos(a) * (r + .2), h, math.sin(a) * (r + .2))) for r, h in PB], [.15] * 7, COPPER, 5, 10, 1, tuple(MA @ Vector((-math.sin(a), 0, math.cos(a)))))) # a lamp cage
b.add('bulb', ring(2.62, .16, COPPER, tuple(LP(0, 3.7)), MA, 20, 4)); b.add('bulb', lathe([(1.2, 6.05), (1.32, 6.15), (1.32, 6.5), (1.1, 6.62), (1.26, 6.78), (1.2, 7.05), (1.0, 7.15), (1.1, 7.35), (.9, 7.7), (.02, 7.95)], COPPERD, 14, tuple(O_), MA, 30))
for a in (0, 60, 120, 180, 240, 300): # the lightning, one flash between every two bars, still a little cross about the cage
    d = MA @ Vector((math.cos(math.radians(a)), 0, math.sin(math.radians(a)))); b.add('spark', bolt(O_ + MA @ Vector((0, 2.1, 0)) + d * 2.1, O_ + MA @ Vector((0, 5.4, 0)) + d * 2.0, .8, '#fff0b0', 2, tuple(d.cross(AX)), .3, .5), 'g')
b.segs['spark']['pivot'] = tuple(LP(0, 3.7)); out['LightningBug'] = b

# ------------------------------------------------------------------ Windbag: sixty pounds of west wind, sewn up by hand. Talks a great deal
w = Asset('Windbag'); Y = 9.4; w.seg('body', (0, Y, 0)).seg('head', (0, Y + .2, -5.6), 'body').seg('puff', (0, Y - 1.0, -11.0), 'head').seg('tail', (0, Y + .2, 8.2), 'body').seg('fluke', (0, Y + .5, 9.6), 'tail').seg2('fin', (3.7, Y - 1.8, -3.4), 'body')
for F_, z in (('F', -2.8), ('B', 3.8)): w.seg2('sand' + F_, (3.4, Y - 3.0, z), 'body')
BLUEB, PATR, PATT, THREAD = _t('#20488c', '#6494dc'), _t('#c04438', '#ff9474'), _t('#1c7c7c', '#6cd0b8'), '#f8e8c8'
PF = [(2.9, -6.8), (3.75, -5.4), (4.5, -3.4), (4.85, -1.0), (4.85, 1.4), (4.4, 3.8), (3.4, 5.9), (2.2, 7.4), (1.05, 8.5)]
CS = [SACKC, SACKC, BLUEB, SACKC, SACKC, SACKC, SACKC, _t('#c0986c', '#f6e2bc'), _t('#c0986c', '#f6e2bc'), SACKC, SACKC, SACKC, SACKC, BLUEB, SACKC, SACKC]
adds(w, 'body', gores(PF, 16, CS, (0, Y, 0), rot(90, 0, 0), 3, None, 0, 60, None, 1, -.045))
rb = lambda z: table([(r, z_) for r, z_ in PF], z)
def patch(sg, yaw, z, s, col, seg_=4): # a patch that follows the belly, with its stitches
    G = []; a0 = math.radians(yaw); k = s / 2; f = lambda u, v, e: (lambda a, zz: Vector((math.sin(a) * (rb(zz) * 1.02 + e), Y + math.cos(a) * (rb(zz) * 1.02 + e), zz)))(a0 + u * k / rb(z), z + v * k); I = [i / seg_ * 2 - 1 for i in range(seg_ + 1)]
    w.add(sg, surf(outward([[f(I[i], I[j], .16), f(I[i + 1], I[j], .16), f(I[i + 1], I[j + 1], .16), f(I[i], I[j + 1], .16)] for i in range(seg_) for j in range(seg_)] + [[f(*a, .16), f(*b_, .16), f(*b_, -.2), f(*a, -.2)] for i in range(seg_) for a, b_ in (((I[i], -1), (I[i + 1], -1)), ((I[i], 1), (I[i + 1], 1)), ((-1, I[i]), (-1, I[i + 1])), ((1, I[i]), (1, I[i + 1])))], (0, Y, z)), col, 50))
    for u, v, du, dv in [(-1 + .5 * t_, sg_, 0, 1) for t_ in range(5) for sg_ in (1, -1)] + [(sg_, -1 + .5 * t_, 1, 0) for t_ in range(1, 4) for sg_ in (1, -1)]: p = f(u, v, .2); q_ = f(u + du * .16 * (1 if u > 0 else -1), v + dv * .16 * (1 if v > 0 else -1), .12); p2 = f(u - du * .16 * (1 if u > 0 else -1), v - dv * .16 * (1 if v > 0 else -1), .22); w.add(sg, tube([q_, p, p2], [.08] * 3, THREAD, 3, 2))
patch('body', 62, -.6, 3.3, PATR); patch('body', -52, 2.8, 2.9, PATT); patch('body', -78, -3.0, 2.2, PATR); patch('body', 12, 4.2, 2.3, _t('#c8840c', '#ffd45c'))
for q in (1, -1): # the stencil: a gust, printed on both flanks
    P = [(z, y) for z, y in ((-3.6, -.9), (-1.0, -.9), (1.2, -.6), (2.0, .3), (1.4, 1.1), (.6, .9), (.7, .2))] if q < 0 else [(3.4, -1.3), (1.4, -1.5), (3.6, -1.7)][:0]
    if P: w.add('body', tube([(q * math.sqrt(max(.1, (rb(z) * 1.03) ** 2 - y * y)), Y + y, z) for z, y in P], [.12, .22, .26, .24, .2, .16, .06], BLUEB, 5, 16, .5, (1, 0, 0)))
SKH = _t('#a4784c', '#f0d6aa'); MUZ = _t('#b8846c', '#fce0c4')
w.add('head', blob([ball((0, Y + .1, -6.3), (3.35, 3.2, 2.9), SKH), ball((0, Y - .5, -8.6), (2.5, 2.3, 2.0), SKH), ball((1.75, Y - 1.0, -9.0), (1.65, 1.6, 1.5), MUZ), ball((-1.75, Y - 1.0, -9.0), (1.65, 1.6, 1.5), MUZ), ball((0, Y - .1, -9.9), (1.7, 1.2, 1.2), MUZ)], .26, 1500, 3))
w.add('head', ring(.62, .3, _t('#a85448', '#f0a088'), (0, Y - 1.35, -10.75), rot(80, 0, 0), 14, 6)); w.add('head', ball((0, Y - 1.35, -10.6), (.55, .55, .3), INKW, None, 2)) # blowing
for q, sg in ((1, 'R'), (-1, 'L')):
    w.add('head', ball((q * .62, Y + .62, -10.75), (.28, .2, .22), INKW, None, 1)); e = Vector((q * 2.3, Y + 1.25, -8.05)); w.add('head', ball(tuple(e), (.42, .5, .42), INKW, None, 2)); w.add('head', ball(tuple(e + Vector((q * .1, .2, -.36))), .15, '#ffffff', None, 1), 'g'); w.add('head', tube([(q * 1.7, Y + 1.95, -8.7), (q * 2.45, Y + 2.05, -8.1), (q * 2.85, Y + 1.75, -7.4)], [.1, .22, .1], SACKD, 6, 5))
    for j in range(5): a = j * 1.3; w.add('head', ball((q * (2.0 + .75 * math.cos(a)), Y - 1.0 + .7 * math.sin(a), -10.35 + .16 * abs(math.cos(a)) * 1.5), .11, SACKD, None, 1))
    w.add('fin' + sg, tube([(q * 3.4, Y - 1.8, -3.4), (q * 5.2, Y - 3.2, -3.0), (q * 6.6, Y - 5.0, -1.8)], [.9, 1.5, .7], PATT if q > 0 else SKH, 9, 7, .34, (q * .5, .5, .6))); w.add('fin' + sg, ring(1.0, .16, THREAD, (q * 3.85, Y - 2.1, -3.35), turn_to((q * .8, -.6, .1)), 12, 3, 60, 1))
    for F_, z, L in (('F', -2.8, 3.7), ('B', 3.8, 3.2)): p = Vector((q * 3.4, Y - 3.0, z)); w.add('sand' + F_ + sg, rod(p + Vector((0, .3, 0)), p - Vector((0, L - .3, 0)), .11, ROPEW, 4)); adds(w, 'sand' + F_ + sg, bag(tuple(p - Vector((0, L - .5, 0))), 1.12, SACKD, None, 10)) # without them it would be gone
for z in (-2.8, 3.8): w.add('body', ring(rb(z) * 1.04, .17, ROPEW, (0, Y, z), rot(90, 0, 0), 32, 4))
w.add('tail', tube([(0, Y, 7.4), (0, Y + .1, 8.4), (0, Y + .3, 9.6)], [2.0, 1.1, 1.2], SACKC, 14, 6, 1, (1, 0, 0))); [w.add('tail', ring(1.12, .24, ROPEW, (0, Y + .12 + .03 * j, 8.3 + .4 * j), rot(86, 0, 0), 16, 5)) for j in range(3)]
G = []; 
for i in range(7): # what is left of the sack behind the string makes a fine paddle
    u = i / 6; z = 9.4 + 5.2 * u; wd = [1.0, 1.9, 2.9, 3.5, 3.6, 3.1, 1.9][i]; G.append([Vector((math.cos(a) * wd * (1 + .05 * math.cos(6 * a)), Y + .35 + .9 * u + (.75 - .5 * u) * math.sin(a) * (1 - .3 * abs(math.cos(a))) + .16 * math.cos(a * 5) * u, z + .5 * math.cos(2 * a) * u)) for a in [k / 18 * math.tau for k in range(18)]])
w.add('fluke', loft(G, SACKC, 60)); w.add('fluke', tube([(x, Y + .35 + .9 + .16 * math.cos(x * 2), 14.55 - .12 * abs(x) ** 1.7) for x in (-1.9, -1, 0, 1, 1.9)], [.13] * 5, BLUEB, 4, 10)); w.add('tail', tube([(.6, Y + 1.0, 8.6), (1.6, Y + .4, 9.0), (1.9, Y - 1.2, 8.8), (1.7, Y - 2.2, 9.0)], [.14] * 3 + [.2], ROPEW, 5, 8))
adds(w, 'puff', [curl((.1, Y - 1.35, -11.2), (.1, -.05, -1), 3.6, 1.0, (.3, 1, 0), .34, CLOUDW), curl((-.3, Y - 1.7, -11.1), (-.35, -.3, -1), 2.4, .62, (-.6, -1, 0), .26, CLOUDW)])
out['Windbag'] = w
finish(out, dict(WateringGander=11, LightningBug=17, Windbag=17), sys.argv, BG)
