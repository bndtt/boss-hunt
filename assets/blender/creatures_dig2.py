"""The Big Dig's two strongest and its boss.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_dig2.py [-- look back Bulldozer]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from dig_kit import *
from dig_kit import _t, _shape
out = {}
BG = (.40, .66, .92)

# ------------------------------------------------------------------ Bulldozer: half of it is a bull, the other half is asleep as well. Has flattened three hills and noticed none of them
z = Asset('Bulldozer').seg('chassis', (0, 2.6, .5)).seg('body', (0, 5.0, 1.5), 'chassis').seg('head', (0, 9.6, -5.6), 'body').seg('blade', (0, 2.4, 1.0), 'chassis').seg2('ear', (2.7, 12.0, -7.6), 'head').seg('bubble', (0, 10.6, -12.4), 'head').seg('jaw', (0, 9.3, -9.6), 'head').seg('tail', (0, 8.2, 7.4), 'body').seg('flap', (2.2, 13.4, .9), 'body').seg('puffA', (2.2, 7.0, .4), 'body').seg('puffB', (2.2, 7.0, .4), 'body')
HIDE, HIDED, HIDEL, MUZ = _t('#7c3018', '#d8703c'), _t('#4c1c14', '#94442c'), _t('#a05028', '#f09c5c'), _t('#cc8c78', '#ffdcc8')
TRACK = tracks(z, 'track', [4.75], 2.3, -5.2, 6.4, 2.0, 2.9, 10, TAR, TARL, ORNG, MACH, 'chassis')
z.add('chassis', box((0, 3.0, .7), (7.2, 2.2, 11.5), TARL, None, .2)); z.add('body', box((0, 6.3, 3.2), (6.9, 4.4, 9.2), MACH, None, .55), 'c')
for q in (1, -1):
    for i in range(5): z.add('body', box((q * 3.46, 6.9, .4 + i * .85), (.14, 1.7, .42), TAR))
    adds(z, 'body', hazard((q * 3.47, 4.85, 3.2), 8.0, .8, rot(0, -90 * q, 0), (TAR, CREAM), 12, .05, q)); z.add('chassis', box((q * 6.7, 2.7, -4.6), (.9, 1.1, 12.4), ORNGD, None, .12), 'c'); put(z, 'chassis', pin((q * 6.6, 2.7, 1.0), .75, 1.5, TARL)) # the push arms
adds(z, 'body', hazard((0, 5.2, 7.85), 5.4, 1.0, rot(0, 180, 0), (TAR, CREAM), 8)); [z.add('body', ball((q * 2.3, 7.0, 7.8), (.5, .5, .24), LAMPR, None, 1), 'g') for q in (1, -1)]
# the cab: anybody may climb in, it will not notice
z.add('body', box((0, 8.6, 4.5), (6.3, .4, 5.8), TARL)); z.add('body', box((0, 9.5, 5.3), (2.7, .9, 2.4), TEAL, None, .25), 'c'); z.add('body', box((0, 11.0, 6.4), (2.7, 2.9, .8), TEAL, rot(-10, 0, 0), .25), 'c')
for q in (1, -1):
    z.add('body', strut((q * 2.85, 8.6, 1.9), (q * 2.7, 14.4, 2.3), .42, MACH)); z.add('body', strut((q * 2.85, 8.6, 7.1), (q * 2.7, 14.4, 6.8), .42, MACH)); z.add('body', rod((q * .8, 8.7, 2.6), (q * .9, 10.6, 2.1), .12, STEEL, 5), 'c'); z.add('body', ball((q * .9, 10.8, 2.05), .34, (SIGN, SKYB)[q > 0], None, 1), 'c')
z.add('body', box((0, 14.6, 4.5), (6.7, .6, 6.4), MACH, None, .22, .94), 'c'); put(z, 'body', beacon((-1.8, 14.9, 4.5), 1.0))
z.add('body', tube([(2.2, 8.0, .4), (2.2, 10.5, .4), (2.2, 12.6, .5), (2.2, 13.5, 1.0)], [.42, .42, .42, .46], TARL, 9, 7, 1, (1, 0, 0)), 'c'); z.add('body', tube([(2.2, 9.4, .4), (2.2, 11.6, .4)], [.66, .66], STEEL, 9, 1, 1, (1, 0, 0)), 'c'); z.add('flap', lathe([(.02, 0), (.56, 0), (.56, .12), (.02, .12)], TARL, 9, (2.2, 13.75, 1.1), rot(24, 0, 0), 20))
for n_, k in (('A', 1.0), ('B', .8)): z.add('puff' + n_, puffs([(2.2, 7.0, .4, .8 * k), (2.9, 7.3, .5, .6 * k), (1.6, 7.4, .3, .62 * k), (2.3, 7.8, .5, .62 * k)], .2, 150, CREAM, None, 1))
# the bull
z.add('body', blob([ball((0, 8.6, -2.4), (4.1, 4.0, 3.9), HIDE), ball((0, 6.2, -4.1), (3.8, 3.4, 2.9), HIDE), ball((0, 9.3, -5.0), (3.1, 2.9, 2.8), HIDE), ball((2.6, 7.6, -3.0), (1.9, 2.8, 2.6), HIDE), ball((-2.6, 7.6, -3.0), (1.9, 2.8, 2.6), HIDE)], .32, 1100, 3))
SK = blob([ball((0, 11.3, -8.3), (2.75, 2.55, 2.8), HIDE), ball((0, 10.9, -10.4), (2.0, 1.9, 1.9), HIDEL), ball((0, 10.1, -11.7), (2.15, 1.35, 1.35), MUZ), ball((1.7, 12.1, -9.3), (1.0, .9, 1.1), HIDEL), ball((-1.7, 12.1, -9.3), (1.0, .9, 1.1), HIDEL)], .2, 1500, 2); z.add('head', SK); tr = tree_of(SK)
z.add('jaw', blob([ball((0, 9.25, -10.9), (1.6, .72, 1.6), MUZ), ball((0, 9.6, -9.2), (1.8, 1.0, 1.7), HIDE)], .18, 380, 2)); z.add('jaw', tube([(.55, 9.35, -11.6), (.6, 9.1, -12.7), (.65, 8.55, -13.15)], [.6, .62, .5], PINK, 8, 5, .36, (1, 0, 0)))
for q, sg in ((1, 'R'), (-1, 'L')):
    L_ = Look((0, 11.8, -8), q * 30, 6); z.add('head', stroke([(-q * .55 + 0, .1), (-q * .1, -.5), (q * .65, -.6), (q * 1.25, .1)], [.12, .17, .17, .1], L_, tr, INKD, .12, 8)); [z.add('head', stroke([(x, y), (x + q * .12 + dx, y - .5)], [.09, .03], L_, tr, INKD, .12, 2)) for x, y, dx in ((q * .1, -.55, 0), (q * .6, -.6, q * .1), (q * 1.05, -.2, q * .2))]
    z.add('head', stroke([(-q * .5, 1.05), (q * .4, 1.3), (q * 1.4, .95)], [.1, .22, .1], L_, tr, HIDED, .14, 6)); z.add('head', ball((q * 1.0, 10.45, -12.72), (.36, .28, .2), HIDED, rot(0, -q * 24, 0), 1))
    HN = [(q * 1.9, 13.0, -8.0), (q * 4.4, 13.5, -8.0), (q * 7.2, 14.1, -8.8), (q * 8.4, 16.2, -10.0)]; z.add('head', tube(HN, [1.0, .92, .72, .34], IVORY, 10, 12, 1, V3), 'c'); z.add('head', ring(.98, .24, HIDED, (q * 2.4, 13.15, -8.0), rot(0, 0, 90 - q * 10), 12, 5)); z.add('head', ball((q * 8.5, 16.7, -10.3), .82, ORNG, None, 2), 'c') # safety first
    z.add('ear' + sg, tube([(q * 2.5, 12.1, -7.6), (q * 4.2, 11.7, -7.8), (q * 5.8, 10.4, -8.1)], [.5, 1.05, .1], HIDE, 9, 7, .4, (0, .8, .6))); z.add('ear' + sg, tube([(q * 3.0, 11.95, -7.95), (q * 4.3, 11.5, -8.18), (q * 5.3, 10.6, -8.3)], [.2, .62, .1], MUZ, 7, 5, .3, (0, .8, .6))); z.add('ear' + sg, box((q * 4.7, 10.7, -8.35), (.9, 1.15, .14), MACH, rot(0, 0, q * 18), .05))
    put(z, 'blade', piston((q * 2.5, 4.9, -5.6), (q * 3.8, 5.0, -10.9), .5, TARL))
z.add('head', blob([ball((x, y, zz), r, HIDED) for x, y, zz, r in ((0, 14.0, -8.8, .95), (.8, 13.7, -9.6, .7), (-.7, 13.7, -9.7, .75), (.1, 13.3, -10.4, .62), (-.2, 14.2, -7.6, .9))], .16, 420, 1)); z.add('head', ring(.72, .16, BRASS, (0, 9.6, -13.0), rot(90, 0, 0) @ rot(-14, 0, 0), 16, 6), 'c')
z.add('bubble', ball((0, 10.6, -12.4), 1.25, _t('#58b4dc', '#c8f0ff'), None, 2), 't'); z.add('bubble', ball((.42, 11.2, -13.35), (.2, .3, .12), '#f0fcff', rot(0, -20, -30), 1), 'g') # in, and out
TL = Limb([(0, 8.3, 7.2), (0, 8.6, 9.0), (0, 6.6, 10.4), (0, 4.4, 10.2)], [.5, .36, .28, .26], (1, 0, 0)); z.add('tail', tube([tuple(TL.pos(i / 9)) for i in range(10)], [TL.r(i / 9) for i in range(10)], HIDE, 7, 9, 1, (1, 0, 0))); z.add('tail', tube([(0, 4.9, 10.3), (0, 3.7, 10.3), (0, 2.5, 10.7)], [.3, .72, .05], HIDED, 7, 5, .8, (1, 0, 0)))
# the blade, and on it the pillow
BL = catmull([(0, .3, -13.3), (0, 1.7, -12.0), (0, 3.8, -11.3), (0, 5.9, -11.7), (0, 7.1, -12.5)], 10); WB = 8.9
z.add('blade', strip(BL, [WB * 2] * 2, .7, ORNG, (1, 0, 0), 10, 50), 'c'); z.add('blade', tube([(-WB - .1, 7.15, -12.45), (WB + .1, 7.15, -12.45)], [.52, .52], ORNGD, 8, 1, 1, V3), 'c')
def BP(u, v): i = min(int(v * 10), 9); a, b = BL[i], BL[i + 1]; p = a.lerp(b, v * 10 - i); t = (b - a).normalized(); o = Vector((0, 1, 0)).cross(t); nrm = Vector((0, t.z, -t.y)); nrm = nrm if nrm.z < 0 else -nrm; return p + Vector((u * WB, 0, 0)) + nrm * .42
F = []
for q in (1, -1):
    for k in range(3):
        for j in range(5): v0, v1 = .1 + .8 * j / 5, .1 + .8 * (j + 1) / 5; X = lambda v, e: q * (.97 - .15 * k - .16 * (v - .1) / .8 - e * .075); F.append([BP(X(v0, 0), v0), BP(X(v0, 1), v0), BP(X(v1, 1), v1), BP(X(v1, 0), v1)])
z.add('blade', _shape(outward(F, (0, 4, 60)), CREAM))
z.add('blade', box((0, .55, -13.15), (WB * 2 + .3, 1.0, .5), STEEL, rot(-42, 0, 0)), 'c'); [z.add('blade', ball(tuple(BP(x / 6 * .52, .16)), .24, STEEL, None, 1), 'c') for x in range(-6, 7, 2)]
for q in (1, -1): z.add('blade', plate([(-13.7, .1), (-11.4, .5), (-10.7, 3.8), (-11.0, 6.4), (-12.5, 7.6), (-13.3, 7.2), (-13.5, 3)], .5, ORNGD, Matrix(((0, 0, 1), (0, 1, 0), (1, 0, 0))), (q * (WB + .1), 0, 0)), 'c')
PLW, PLB = _t('#c0b4b0', '#fff6ea'), _t('#3478bc', '#8cccf8'); PG = []
for i in range(17):
    u = -1 + i / 8; r = []
    for j in range(14): a = j / 14 * math.tau; k = (1 - abs(u) ** 3.2 * .62); r.append(Vector((u * 4.6 * (1 + .05 * math.cos(2 * a)), 8.35 + math.sin(a) * 1.05 * k - .35 * (1 - u * u), -11.5 + math.copysign(abs(math.cos(a)) ** .8, math.cos(a)) * 2.5 * (.93 + .07 * abs(u)))))
    PG.append(r)
for c in (0, 1): z.add('blade', surf([f for i in range(c, 16, 2) for f in outward([[PG[i][j], PG[i][(j + 1) % 14], PG[i + 1][(j + 1) % 14], PG[i + 1][j]] for j in range(14)], (PG[i][0] + PG[i][7]) / 2)] + (outward([PG[0]], (0, 8, -11.5)) if not c else outward([PG[16]], (0, 8, -11.5))), (PLW, PLB)[c], 60))
matte(z); out['Bulldozer'] = z

# ------------------------------------------------------------------ Crane Fly: all legs and no hurry. What it lifts, it lifts whether or not it is occupied
NETC = _t('#e0641c', '#ff9040'); f = Asset('CraneFly').seg('body', (0, 19.6, 0)).seg('head', (0, 18.8, -3.0), 'body').seg2('ant', (.9, 20.2, -5.8), 'head').seg('abdomen', (0, 19.8, 2.6), 'body').seg2('wing', (1.8, 21.0, .8), 'body').seg2('halter', (2.2, 19.6, 2.4), 'body').seg('cable', (0, 22.4, -10.2), 'body').seg('load', (0, 13.0, -10.2), 'cable').seg('door', (1.9, 6.0, -12.5), 'load').seg('paper', (-1.2, 3.8, -12.3), 'load')
f.add('body', blob([ball((0, 19.7, -.2), (2.7, 2.6, 3.2), MACH), ball((0, 20.9, -.4), (1.9, 1.7, 2.2), MACH), ball((0, 18.8, -2.4), (1.6, 1.6, 1.5), MACHD)], .24, 700, 3), 'c'); tb = tree_of(f.segs['body']['mats']['c'][0])
for q in (1, -1): L_ = Look((0, 19.8, -.2), q * 72, 4); [f.add('body', paint([(x - .3, -.8), (x + .3, -.8), (x + .3, .9), (x - .3, .9)], L_, tb, TAR, .08, 1.0)) for x in (-1.1, -.2, .7)]
adds(f, 'body', lattice((0, 21.6, .6), (0, 27.0, .5), 1.7, 4, .3, SIGN, CREAM, .8)); put(f, 'body', beacon((0, 27.0, .5), .9, LAMPR)); JB = [Vector((0, 22.7, -1.2)), Vector((0, 23.6, -14.6))]; adds(f, 'body', lattice(JB[0], JB[1], 1.7, 8, .28, MACH, None, 1.2, (0, 1, 0), True, True))
AP = Vector((0, 26.8, .5)); [f.add('body', strut(AP, p, .16, TARL)) for p in ((.5, 23.2, -9.4), (-.5, 23.2, -9.4), (0, 23.7, -14.2))]
f.add('abdomen', blob([ball((0, 19.8, 3.0), (2.0, 2.0, 1.5), MACH)], .2, 220, 1), 'c'); adds(f, 'abdomen', lattice((0, 19.8, 3.6), (0, 21.2, 16.4), 2.5, 8, .36, MACH, CREAM, 1.6)); f.add('abdomen', box((0, 21.2, 16.6), (2.2, 2.2, .5), MACHD, rot(6, 0, 0)))
for i, zz in enumerate((12.4, 13.7, 15.0)): f.add('abdomen', box((0, 19.9 + i * .14, zz), (3.7, 3.7, 1.05), CONC if i % 2 == 0 else CONCD, rot(6, 0, 0), .16)); f.add('abdomen', ring(.42, .12, TARL, (0, 22.0 + i * .14, zz), rot(90, 0, 0), 8, 4))
[f.add('abdomen', strut(AP - Vector((0, 0, 0)), (q * .7, 21.9, 11.2), .16, TARL)) for q in (1, -1)]
# its head is the cab, and its eyes are the windows
f.add('head', box((0, 18.5, -4.8), (3.5, 3.7, 3.2), MACH, None, .5), 'c'); f.add('head', box((0, 18.95, -6.42), (2.7, 1.9, .16), GLASS, None, 0), 'c'); f.add('head', box((0, 17.3, -6.42), (2.5, .7, .14), TAR)); f.add('head', _shape(outward([[Vector((-(x), y, -6.53)) for x, y in P] for P in ([(-1.1, 18.2), (-.6, 18.2), (.2, 19.75), (-.3, 19.75)], [(-.3, 18.2), (-.1, 18.2), (.7, 19.75), (.5, 19.75)])], (0, 19, 50)), GLASSL))
for q, sg in ((1, 'R'), (-1, 'L')):
    m = rot(0, 0, -q * 90) @ rot(0, 0, 0); m = turn_to(Vector((q * .8, .16, -.62))); c = Vector((q * 1.75, 18.9, -5.0)); f.add('head', lathe([(1.7, -.5), (1.78, .1), (1.62, .3), (1.3, .3)], MACHD, 18, tuple(c), m, 40), 'c'); f.add('head', lathe([(1.5, .1), (1.42, .72), (1.05, 1.22), (.5, 1.48), (.02, 1.55)], GLASS, 18, tuple(c), m, 60), 'c')
    ca = lambda r, y, a: c + m @ Vector((math.cos(a) * r, y, math.sin(a) * r))
    for a in [k / 3 * math.pi + .52 for k in range(3)]: f.add('head', tube([ca(r, y, a) for r, y in ((-1.48, .3), (-1.1, 1.24), (0, 1.6), (1.1, 1.24), (1.48, .3))], [.09] * 5, CREAM, 4, 8, 1, tuple(m @ Vector((math.sin(a), 0, -math.cos(a))))))
    f.add('head', lathe([(1.12, 1.16), (1.2, 1.2), (1.14, 1.3), (1.04, 1.26)], CREAM, 14, tuple(c), m, 60))
    f.add('ant' + sg, tube([(q * .9, 20.2, -5.8), (q * 1.7, 21.6, -7.0), (q * 3.0, 22.3, -8.4)], [.16, .13, .1], TARL, 5, 6)); f.add('ant' + sg, ball((q * 3.1, 22.35, -8.5), .36, LAMPO, None, 1), 'g')
    f.add('halter' + sg, rod((q * 2.0, 19.5, 2.2), (q * 4.6, 20.4, 4.0), .16, CREAM, 6)); f.add('halter' + sg, ball((q * 4.9, 20.5, 4.2), .7, LAMPR, None, 2), 'g'); f.add('halter' + sg, ring(.62, .14, TARL, (q * 4.75, 20.45, 4.1), turn_to(Vector((q * 2.6, .9, 1.8))), 10, 4))
    # wings of safety netting on a crane's jib
    RT = Vector((q * 1.9, 21.2, .9)); AX = Vector((q * .9, .46, .2)).normalized(); CH = Vector((-q * .1, -.86, .5)); CH = (CH - AX * CH.dot(AX)).normalized(); LW = 16.5; wd = lambda u: 4.9 * math.sin(math.pi * min(1, .1 + u * .62)) ** .8 * (1 if u < .82 else math.sqrt(max(0, 1 - ((u - .82) / .19) ** 2)))
    PW = lambda u, v: RT + AX * (LW * u) + CH * (wd(u) * v)
    f.add('wing' + sg, net(PW, 11, 3, .3, NETC)[0]) ; f.add('wing' + sg, net(PW, 11, 3, .3, NETC)[1])
    f.add('wing' + sg, tube([PW(u, 0) for u in (0, .33, .66, 1)], [.42, .36, .28, .18], CREAM, 6, 6)); 
    for k in range(4): u0 = .08 + k * .24; f.add('wing' + sg, tube([PW(u0, 0), PW(u0 + .11, 0)], [.5 - k * .06] * 2, SIGN, 6, 1))
    f.add('wing' + sg, tube([PW(u / 10, 1) for u in range(11)], [.16] * 4, CREAM, 4, 12)); [f.add('wing' + sg, tube([PW(u, 0), PW(u, .5), PW(u, 1)], [.18, .14], CREAM, 4, 2)) for u in (.3, .56, .8)]
    for nm, b, k, an, to in (('A', (1.5, 18.2, -1.5), (8.2, 22.6, -5.0), (11.4, 9.0, -7.0), (12.6, .7, -8.6)), ('B', (1.8, 17.9, .3), (10.2, 21.4, 1.2), (13.6, 8.6, 1.8), (14.8, .7, 1.4)), ('C', (1.5, 18.0, 2.0), (8.0, 21.8, 6.6), (10.8, 8.8, 10.2), (11.6, .7, 12.0))):
        b, k, an, to = [Vector((q * p[0], p[1], p[2])) for p in (b, k, an, to)]; f.seg('hip' + nm + sg, tuple(b), 'body').seg('knee' + nm + sg, tuple(k), 'hip' + nm + sg)
        def banded(sgm, P, r0, r1, n, odd=0): # red and white, as everything is that low aircraft might meet
            C_ = catmull(P, n)
            for i in range(n): f.add(sgm, tube([C_[i], C_[i + 1]], [r0 + (r1 - r0) * i / n, r0 + (r1 - r0) * (i + 1) / n], (SIGN, CREAM)[(i + odd) % 2], 6, 1, 1, V3))
        banded('hip' + nm + sg, [b, (b + k) / 2 + Vector((0, 1.2, 0)), k], .64, .54, 4); f.add('knee' + nm + sg, ball(tuple(k), .8, MACH, None, 1), 'c'); banded('knee' + nm + sg, [k, (k + an) / 2 + Vector((q * .5, 0, 0)), an, to], .52, .34, 7, 1); f.add('knee' + nm + sg, ball(tuple(to), (.62, .4, .72), TAR, None, 1))
f.add('head', tube([(0, 17.0, -5.6), (0, 16.0, -6.4), (0, 14.9, -6.3)], [.42, .3, .36], TARL, 7, 5, 1, (1, 0, 0)))
# the hook, and what hangs on it
TX = Vector((0, 22.5, -10.2)); f.add('cable', box(tuple(TX), (2.3, .7, 1.8), SIGN, None, .1), 'c'); [f.add('cable', strut(TX + Vector((q * .55, 0, 0)), (q * .4, 14.4, -10.2), .13, TARL)) for q in (1, -1)]
f.add('cable', box((0, 13.9, -10.2), (1.7, 1.5, 1.0), MACH, None, .2), 'c'); [f.add('cable', lathe([(.02, -.6), (.5, -.6), (.5, .6), (.02, .6)], TAR, 10, (q * .45, 14.0, -10.2), rot(90, 0, 0), 30)) for q in (1, -1)]; f.add('cable', tube([(0, 13.3, -10.2), (0, 12.6, -10.2), (.55, 12.1, -10.2), (0, 11.6, -10.2), (-.6, 12.0, -10.2)], [.24, .24, .26, .24, .08], STEEL, 7, 12, 1, V3), 'c')
LX = Vector((0, 0, -10.2)); [f.add('load', strut((0, 12.0, -10.2), LX + Vector((a * 1.9, 10.0, b * 1.9)), .14, CREAM)) for a in (1, -1) for b in (1, -1)]
LO, LOL = _t('#0c7c84', '#50dccc'), _t('#2c9ca0', '#9cf0dc')
f.add('load', box(tuple(LX + Vector((0, 2.0, 0))), (4.9, .6, 4.9), TARL, None, .1)); f.add('load', box(tuple(LX + Vector((0, 5.8, .25))), (4.4, 7.2, 3.9), LO, None, .16), 'c'); f.add('load', box(tuple(LX + Vector((0, 9.6, 0))), (5.0, .7, 5.0), CREAM, None, .22, .8), 'c'); f.add('load', rod(LX + Vector((1.4, 9.8, 1.4)), LX + Vector((1.4, 11.0, 1.4)), .22, CREAM, 7))
f.add('load', box(tuple(LX + Vector((0, 5.7, -1.74))), (3.7, 6.7, .1), INKD)); [f.add('load', box(tuple(LX + Vector((q * 2.05, 5.8, -1.95))), (.34, 7.2, .7), LO), 'c') for q in (1, -1)]; [f.add('load', box((q * 2.24, 8.3 - i * .45, -10.2), (.1, .16, 2.2), TEALD)) for i in range(3) for q in (1, -1)]
DZ = -12.42; f.add('door', box((0, 5.75, DZ), (3.7, 6.6, .34), LOL, None, .1), 'c');
MN = [(math.cos(a) * .85, math.sin(a) * .85) for a in [math.radians(60 + i * 24) for i in range(11)]] + [(math.cos(a) * .62 + .42, math.sin(a) * .7) for a in [math.radians(280 - i * 25) for i in range(9)]]; f.add('door', _shape(outward([[Vector((-(x), 7.4 + y, DZ - .2)) for x, y in q_] for q_ in [[MN[i], MN[i + 1], MN[19 - i - 1] if 19 - i - 1 > i + 1 else MN[i + 1], MN[19 - i]] for i in range(9)]], (0, 7, 50)), CREAM))
f.add('door', box((-1.35, 5.6, DZ - .3), (.36, .9, .3), STEEL), 'c'); f.add('door', box((-1.3, 6.45, DZ - .2), (.5, .3, .1), SIGN)) # engaged
f.add('paper', strip([(-1.3, 4.2, -12.5), (-1.55, 3.0, -12.9), (-1.5, 1.6, -12.75), (-1.75, .6, -13.4), (-1.5, .1, -14.6)], [.95] * 3, .08, CREAM, (1, 0, .1), 12))
matte(f, (LO, LOL)); resize(f, ['head', 'antR', 'antL'], 1.38, (0, 19.0, -3.0), (0, 19.2, -3.4)); out['CraneFly'] = f
_b = pathlib.Path(__file__).parent / 'creatures_dig_boss.py'
if _b.exists(): exec(compile(_b.read_text(), 'creatures_dig_boss.py', 'exec'))
finish(out, dict(Bulldozer=20, CraneFly=30, HydraulicHydra=72), sys.argv, BG)
