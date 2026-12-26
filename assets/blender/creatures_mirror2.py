"""The Mirror Flats' two strongest and the boss.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_mirror2.py [-- look back FataMorgana]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from mirror_kit import *
from mirror_kit import _t
from circus_kit import resize, gores
out = {}

# ------------------------------------------------------------------ Nobody's Reflection: somebody went home, and it stayed. On top of the water only the boots still walk
H = 20.0; n_ = Asset('NobodysReflection').seg('pane', (0, H + .2, 0)); F = lambda sh, col=None: flipy(sh, H / 2, col); PV = lambda x, y, z: (x, H - y, z)
for nm, pv, pr in (('torso', (0, 8.6, 0), 'pane'), ('coat', (0, 9.8, .1), 'torso'), ('head', (0, 13.4, 0), 'torso'), ('hat', (0, 15.4, 0), 'head'), ('scarfA', (0, 13.2, .9), 'torso'), ('scarfB', (0, 13.4, 4.4), 'scarfA'), ('scarfC', (0, 12.9, 7.6), 'scarfB'), ('armR', (1.5, 12.3, 0), 'torso'), ('lamp', (4.75, 14.4, -3.3), 'armR'), ('armL', (-1.5, 12.3, 0), 'torso')): n_.seg(nm, PV(*pv), pr)
n_.seg2('leg', PV(.85, 8.4, 0), 'pane').seg2('shin', PV(.95, 4.9, -.4), 'leg').seg2('boot', (.95, H + .4, 0), 'pane')
adds(n_, 'pane', pane((0, H + .2, 0), 5.0, None, .34, 36, waves=3)); adds(n_, 'pane', stars([(math.cos(i * 2.4) * (3.4 + .3 * i % 1.2), H - .1, math.sin(i * 2.4) * (3.4 + .3 * i % 1.2)) for i in range(9)], .15), 'g')
COAT, COATD, LINE, SCARF, HAT = _t('#1e2566', '#5a6cd0'), _t('#141846', '#3c48a0'), _t('#6858a8', '#c4b4f0'), _t('#b83c5c', '#ff9c94'), _t('#2c2a68', '#7c78cc')
def boot(q, a, b): # one pair, and its other pair
    return [blob([tube([(q * .95, 2.5, .1), (q * .95, 1.4, .1), (q * .95, .7, 0)], [.62, .52, .56], a, 9, 5, 1, V3), ball((q * .95, .5, -.55), (.52, .46, 1.05), a)], .1, 300, 2), ring(.64, .13, b, (q * .95, 2.45, .1), None, 12, 4), box((q * .95, .12, -.4), (1.0, .22, 2.0), b, None, .08), box((q * .95, .2, .5), (.8, .4, .6), b)]
for q, sg in ((1, 'R'), (-1, 'L')):
    [n_.add('boot' + sg, turned(sh, (0, H + .38, 0), Matrix.Identity(3), 1.12)) for sh in boot(q, _t('#84402c', '#e89868'), _t('#4c2420', '#a86040'))]
    adds(n_, 'shin' + sg, [F(sh) for sh in boot(q, COATD, LINE)] + [F(tube([(q * .95, 5.0, -.4), (q * .95, 3.4, -.1), (q * .95, 2.0, .1)], [.6, .5, .44], COATD, 9, 5, 1, V3))]); n_.add('leg' + sg, F(tube([(q * .75, 8.8, 0), (q * .9, 6.8, -.25), (q * .95, 4.8, -.4)], [.95, .74, .58], COATD, 9, 5, 1, V3)))
n_.add('torso', F(blob([ball((0, 9.0, 0), (1.35, 1.0, 1.0), COATD), ball((0, 11.0, -.05), (1.3, 1.9, .95), LINE), ball((0, 12.2, .05), (1.6, .8, .95), COAT)], .16, 420, 3)))
PRC = [(1.0, 13.2), (1.95, 12.5), (1.8, 11.2), (1.45, 9.8), (1.95, 8.2), (2.8, 6.0), (4.0, 3.7)]
adds(n_, 'coat', [F(sh) for sh in gores(PRC, 12, (COAT,), (0, 0, .1), None, 2, LINE, sag=.12, only=range(1, 11), a0=math.pi / 12)]); adds(n_, 'coat', [F(sh) for sh in gores([(4.0, 3.75), (4.2, 3.2)], 12, (GOLDM,), (0, 0, .1), None, 2, LINE, sag=.12, only=range(1, 11), a0=math.pi / 12)]); adds(n_, 'coat', [F(ball((q * 1.0, y, -1.45 + .1 * i), .16, GOLDM, None, 1)) for q in (1, -1) for i, y in enumerate((11.4, 10.4, 9.4))])
n_.add('head', F(blob([ball((0, 14.5, -.05), (1.12, 1.3, 1.1), lambda p, n: mix(rgb('#0c0e34'), rgb('#283080'), .5 + .5 * n[1])), tube([(0, 12.8, .1), (0, 13.6, .05)], [.6, .55], COATD, 8, 3)], .1, 420, 2)))
adds(n_, 'head', [F(octa((q * .46, 14.2, -1.12), .34, '#ffe9a8', 1.5)) for q in (1, -1)] + [F(octa((x, y, -1.05), .08, STARM, 1.2)) for x, y in ((0, 13.6), (-.75, 13.75), (.78, 13.7), (.05, 14.75))], 'g') # it has no face, only a clear night
adds(n_, 'hat', [F(sh) for sh in (lathe([(.02, 15.3), (2.6, 15.0), (3.5, 15.2), (3.5, 15.42), (2.4, 15.35), (1.28, 15.6), (1.2, 16.4), (.85, 17.0), (.02, 17.15)], HAT, 24, (0, 0, 0), rot(-5, 0, 0), 40), ring(1.29, .2, SCARF, (0, 15.75, .05), rot(-5, 0, 0), 20, 5))])
adds(n_, 'torso', [F(ring(.98, .42, SCARF, (0, 13.0, .05), rot(8, 0, 0), 16, 6)), F(ring(.92, .36, SCARF, (0, 13.5, .0), rot(-8, 0, 6), 16, 6))])
SC = [(.3, 13.2, .9), (.6, 13.9, 2.7), (.2, 13.2, 4.7), (.8, 13.2, 6.6), (.3, 12.3, 8.6), (.9, 11.9, 10.6)]; CP = catmull(SC, 30)
for sg, u0, u1 in (('scarfA', 0, 11), ('scarfB', 10, 21), ('scarfC', 20, 30)): n_.add(sg, F(strip([tuple(CP[j]) for j in range(u0, u1 + 1, 2 if (u1 - u0) % 2 == 0 else 1)], [1.5] * 3 if sg != 'scarfC' else [1.5, 1.6, 1.7], .16, SCARF, (0, 1, .25), 7))); n_.segs[sg]['pivot'] = PV(*CP[u0])
[n_.add('scarfC', F(tube([CP[30] + Vector((0, y, -.1)), CP[30] + Vector((.05, y - .1, .5)), CP[30] + Vector((0, y - .15, 1.0))], [.09, .1, .03], GOLDM, 4, 3))) for y in (-.6, -.2, .2, .6)]
adds(n_, 'armR', [F(blob([tube([(1.6, 12.3, 0), (3.2, 11.2, -.3), (4.5, 10.4, -1.7)], [.74, .64, .5], COAT, 9, 7), ball((4.7, 10.3, -2.0), (.44, .46, .48), LINE)], .12, 380, 2)), F(ring(.58, .18, LINE, (4.42, 10.45, -1.6), turn_to((.65, -.3, -.7)), 10, 4)), F(tube([(4.7, .3, -2.0), (4.72, 6, -2.0), (4.7, 12, -2.0), (4.7, 14.8, -2.1), (4.72, 15.7, -2.7), (4.75, 15.0, -3.3)], [.2, .19, .19, .18, .17, .12], WOODM, 6, 16, 1, (1, 0, 0)))])
LP = (4.75, 0, -3.3); adds(n_, 'lamp', [F(sh) for sh in (ring(.24, .06, GOLDM, (4.75, 14.4, -3.3), rot(0, 0, 90), 8, 3), lathe([(.02, 14.2), (.3, 14.1), (.98, 13.2), (1.0, 13.0), (.02, 13.0)], GOLDM, 8, LP, None, 30), lathe([(.02, 11.2), (1.0, 11.2), (.92, 10.8), (.02, 10.7)], GOLDM, 8, LP, None, 30))] + [F(rod((4.75 + math.cos(a) * .85, 13.1, -3.3 + math.sin(a) * .85), (4.75 + math.cos(a) * .88, 11.1, -3.3 + math.sin(a) * .88), .08, GOLDM, 4)) for a in (.4, 1.97, 3.54, 5.11)]); n_.add('lamp', F(lathe([(.02, 13.0), (.7, 13.0), (.76, 11.2), (.02, 11.2)], '#e07c14', 8, LP, None, 40)), 'g')
adds(n_, 'armL', [F(blob([tube([(-1.45, 12.4, 0), (-2.2, 10.6, .1), (-2.3, 8.6, -.5)], [.66, .56, .42], COAT, 9, 7), ball((-2.3, 8.2, -.6), (.34, .5, .36), LINE)], .12, 340, 2)), F(ring(.5, .15, LINE, (-2.3, 8.75, -.45), rot(14, 0, 0), 10, 4))])
resize(n_, ('head', 'hat'), 1.24, PV(0, 13.2, 0), PV(0, 13.1, 0)); resize(n_, ('bootR', 'bootL'), 1.2, (0, H + .4, 0), (0, H + .38, 0))
out['NobodysReflection'] = n_

# ------------------------------------------------------------------ Mola Mola: a fish as flat as the lake it swims in. Its lower half has already gone to bed
m = Asset('MolaMola'); YM = 13.0; m.seg('body', (0, YM, 0)).seg('water', (0, YM, 0), 'body')
for nm, pv in (('fin', (0, 5.0, 3.0)), ('clav', (0, .6, 5.6)), ('sideR', (1.9, 1.4, -1.2)), ('sideL', (-1.9, 1.4, -1.2))): m.seg(nm + 'A', (pv[0], YM + pv[1], pv[2]), 'body').seg(nm + 'B', (pv[0], YM - pv[1], pv[2]), 'body')
m.seg2('lid', (1.75, YM + 2.0, -4.0), 'body')
OUTR = lambda a: 6.5 * (1 + .13 * max(0, math.cos(a)) ** 5 - .1 * max(0, -math.cos(a)) ** 3 + .03 * math.sin(a) ** 2)
def mola_c(p, n): x, y, z = p[0], p[1] - YM, p[2]; v = noise.noise(Vector((x * .3 + 3, y * .42, z * .42))) + .5 * noise.noise(Vector((x, y * .9, z * .9))); c = mix(rgb('#d8607c'), rgb('#ffb478'), smooth(0, 5.6, y + .5 * v)); c = mix(c, rgb('#ffe6b0'), smooth(4.2, 7.4, y + 1.4 * v)); c = mix(c, rgb('#fff2dc'), .75 * smooth(.2, .34, v) * smooth(.4, 1.6, y)); return mix(tuple(k * .7 for k in c), c, .62 + .36 * n[1] - .12 * n[2])
NM = lambda p, n: (lambda y: mix(rgb('#34409c'), rgb('#12143e'), smooth(0, 6.4, y - .2)))(abs(p[1] - YM)) if n is None else mix(tuple(k * .74 for k in NM(p, None)), tuple(min(1, k * 1.3 + .03) for k in NM(p, None)), .5 - .4 * n[1] - .1 * n[2])
F_ = []; NA, NB = 22, 9
def SK_(i, j): a, b = i / NA * math.pi, (j / NB - .5) * math.pi; r = OUTR(a); return Vector((2.35 * math.sin(b) * (1 - .25 * max(0, -math.cos(a))), YM + math.cos(b) ** .8 * r * math.sin(a), -math.cos(b) ** .8 * r * math.cos(a)))
for i in range(NA):
    for j in range(NB): f = [SK_(i, j), SK_(i + 1, j), SK_(i + 1, j + 1), SK_(i, j + 1)]; f = [v for k, v in enumerate(f) if (v - f[k - 1]).length > 1e-3]; F_ += outward([f], (0, YM, 0)) if len(f) > 2 else []
up_ = surf(F_, mola_c, 80); m.add('body', up_); FM = lambda sh, c=NM: Shape(flipy(sh, YM).bm, c, sh.hard); m.add('body', FM(up_))
def twins(sg, shapes): [(m.add(sg + 'A', sh), m.add(sg + 'B', FM(sh))) for sh in shapes]
twins('fin', [tube([(0, YM + 4.6, 2.2), (0, YM + 7.4, 3.0), (0, YM + 10.2, 4.4), (0, YM + 12.6, 6.8)], [2.5, 2.3, 1.7, .3], mola_c, 12, 10, .2, (1, 0, 0), 60)])
twins('clav', [tube([(0, YM + 6.0 * math.sin(a) * .92, -5.2 * math.cos(a)), (0, YM + 7.0 * math.sin(a), -6.4 * math.cos(a)), (0, YM + 7.7 * math.sin(a), -7.5 * math.cos(a))], [1.0, 1.15, .5], mola_c, 9, 4, .3, (1, 0, 0), 60) for a in [math.radians(d) for d in (176, 159, 142, 126)]])
for q, sg in ((1, 'R'), (-1, 'L')):
    twins('side' + sg, [tube([(q * 1.9, YM + 1.5, -1.3), (q * 2.9, YM + 2.1, .2), (q * 3.3, YM + 2.5, 1.7)], [.5, 1.0, .75], mola_c, 9, 6, .24, (q, 0, -.6), 60)])
    MQ = rot(0, -q * 76, 0); C = Vector((q * 1.72, YM + 2.0, -4.0)); put(m, 'body', eye(tuple(C), .98, MQ, (0, -.1), '#fff4dc', '#3c1c48', None, GOLDM)); CB = Vector((q * 1.72, YM - 2.0, -4.0))
    m.add('body', ball(tuple(CB), (.98, 1.04, .54), '#0c0c30', MQ, 2)); m.add('body', ring(1.04, .16, GOLDM, tuple(CB), MQ @ rot(90, 0, 0), 14, 4)); m.add('body', moon(tuple(CB + MQ @ Vector((0, 0, -.62))), .62, MQ @ rot(0, 0, 200), '#ffe9a8', .16), 'g')
    LF = lambda u, v: C + MQ @ Vector((math.sin(u) * math.cos(v) * 1.1, math.sin(v) * 1.16, -math.cos(u) * math.cos(v) * .74)); m.add('lid' + sg, surf(outward([[LF(u, v), LF(u + .35, v), LF(u + .35, v + .32), LF(u, v + .32)] for u in [-1.75 + .35 * j for j in range(10)] for v in (.12, .44, .76, 1.08)], C), _t('#b85078', '#f09c8c'), 60)); m.segs['lid' + sg]['pivot'] = tuple(C)
for col, r0, r1 in ((_t('#b04464', '#ff9c94'), 0, math.pi), (_t('#28308c', '#7484dc'), math.pi, math.tau)): m.add('body', tube([(math.cos(a) * .72, YM + math.sin(a) * .8, -7.35) for a in [r0 + (r1 - r0) * j / 6 for j in range(7)]], [.32] * 7, col, 6, 8, 1, V3))
m.add('body', ball((0, YM, -7.1), (.7, .78, .3), INKM, None, 2))
TB = BVHTree.FromBMesh(FM(up_).bm); ST = []
for q in (1, -1):
    for y, z in ((-1.4, -1.8), (-3.4, -2.6), (-2.2, 1.2), (-4.6, 1.0), (-1.2, 3.6), (-3.2, 4.0), (-5.6, -.8), (-4.4, 2.8), (-2.9, -.4), (-4.7, -3.4), (-.9, .8)): h = TB.ray_cast(B((q * 9, YM + y, z)), B((-q, 0, 0))); ST += [R(h[0])] if h[0] else []
adds(m, 'body', stars(ST, .24, seed=4), 'g')
W_ = pane((0, YM, .6), 5.6, 9.4, .26, 44, waves=4, lip=.17); adds(m, 'water', W_); adds(m, 'water', stars([(math.cos(a) * 4.6, YM - .24, .6 + math.sin(a) * 7.6) for a in [j * 2.4 for j in range(12)]], .16), 'g')
out['MolaMola'] = m

# ------------------------------------------------------------------ Fata Morgana (boss): the mountain on the horizon that nobody ever reaches. Today it is coming here
f = Asset('FataMorgana'); YF = 35.0
f.seg('body', (0, YF, 0)).seg('peaks', (0, YF, 0), 'body').seg('city', (0, YF, 0), 'body').seg('water', (0, YF, 0), 'body').seg('neck', (0, YF, -15), 'body').seg('head', (0, 45, -26.5), 'neck').seg('jaw', (0, 42.6, -28.6), 'head').seg('beard', (0, 40.4, -31.6), 'jaw').seg2('ear', (2.6, 46.6, -26.4), 'head').seg2('lid', (2.3, 45.4, -29.6), 'head').seg('clouds', (0, 49, 0), 'body').seg('moon', (-15, 31, -8), 'body')
for F_, z, zk in (('F', -9.5, -12.0), ('B', 10.0, 7.2)): f.seg2('leg' + F_, (14.0, 34.0, z)).seg2('shin' + F_, (15.6, 18.6, zk), 'leg' + F_)
FUR, FURL = _t('#2a2c74', '#8088dc'), _t('#8478b8', '#f0e0ec')
PK = [(1, 3, 27.5, 13.5), (-9.5, 0, 17, 9.5), (11, 1, 19.5, 9.5), (-16, 3, 9, 7), (17.5, -1, 9.5, 6.5), (4, -9, 10.5, 7), (-6, -9, 8.5, 6), (6, 10, 13, 8), (-8, 10, 11, 7)]
def rockc(p, n): h = p[1] - YF; v = noise.noise(Vector((p[0] * .3, p[1] * .2, p[2] * .3))); c = mix(rgb('#584a90'), rgb('#b48cb8'), .45 + .5 * n[1] + .1 * v); c = mix(c, rgb('#f0a088'), .6 * smooth(.1, .7, n[0] * .8 - n[2] * .5) * smooth(2, 12, h)); s = smooth(-.08, .1, n[1] - .42 + (h - 11) * .055 + .34 * v); return mix(c, mix(rgb('#c8b4dc'), rgb('#fff6ec'), .55 + .3 * n[1] + .35 * n[0]), s)
mt, HF = range_(PK, 20.5, 15.5, YF, 14, 48, .45, 5, rockc); f.add('peaks', mt)
PL = [(x, z, h * .82, w) for x, z, h, w in PK]; NR = lambda p, n: mix(rgb('#161a50'), rgb('#4c58b0'), .42 - .4 * n[1] - .16 * n[2] + .1 * n[0]); lo_, HL = range_(PL, 20.5, 15.5, YF, 11, 40, .7, 5, NR); lo_ = Shape(flipy(lo_, YF).bm, NR, 24); f.add('city', lo_)
q_ = random.Random(12); T1, T2, T3 = _t('#3440a0', '#98a8f4'), _t('#48409c', '#b8a4f0'), _t('#1c2264', '#5664c4'); PT = [] # in the reflection somebody has been living on it for a long time
CD = lambda sh, c: Shape(flipy(sh, YF).bm, lambda p, n, c=c: c(p, (n[0], -n[1], n[2])), sh.hard)
for i in range(260):
    x, z = q_.uniform(-17, 17), q_.uniform(-14, 12); h = HL(x, z)
    if h < 1.2 or math.hypot(x / 18.5, z / 13.5) > .96 or any(math.hypot(x - a, z - b) < 2.9 for a, b in PT) or len(PT) > 33: continue
    PT.append((x, z)); r = q_.uniform(.8, 1.35); t = q_.uniform(2.4, 5.4) * (1.25 if h > 9 else 1); c = (T1, T2)[i % 2]; y0 = YF + h - 1.6; sd = 4 if i % 3 else 7; rr = rot(0, q_.uniform(-25, 25) + 45, 0)
    f.add('city', CD(lathe([(r, y0), (r * .92, y0 + t + 1), (r * 1.25, y0 + t + 1.05), (r * 1.2, y0 + t + 1.4), (.03, y0 + t + 1.4 + r * (2.6 if sd == 7 else 1.5))], c, sd, (x, 0, z), rr, 20), c)); f.add('city', CD(lathe([(r * 1.3, y0 + t + 1.3), (.03, y0 + t + 1.5 + r * (2.7 if sd == 7 else 1.6))], T3, sd, (x, 0, z), rr, 20), T3))
    for a, y in ((0, .75), (90, .55), (180, .75), (270, .5), (0, .42)): m_ = rot(0, a + math.degrees(math.atan2(rr[0][2], rr[0][0])) + 45, 0); f.add('city', CD(box(tuple(Vector((x, y0 + 1.2 + t * y, z)) + m_ @ Vector((0, 0, -r * (.69 if sd == 4 else .93)))), (.42, .8, .16), WINM, m_), lambda p, n: rgb(WINM)), 'g')
adds(f, 'water', pane((0, YF, 0), 24.5, 19.5, .7, 56, waves=6, lip=.5)); adds(f, 'water', stars([(math.cos(a) * 22, YF - .7, math.sin(a) * 17.2) for a in [j / 22 * math.tau for j in range(22)]], .42), 'g')
f.add('body', blob([ball((0, YF - .6, 0), (17, 1.7, 14.6), FUR), ball((0, YF - .6, -14.6), (6.4, 4.2, 4.2), FUR)] + [ball((q * 14.0, YF - 3.0, z), (4.3, 4.3, 5.3), FUR) for q in (1, -1) for z in (-9.5, 10)], .62, 2300, 4))
furc = lambda p, n: mix(FUR(p, n), FURL(p, n), smooth(.1, .8, -n[2] * .7 - n[1] * .6 - .1) * .8)
f.add('neck', tube([(0, YF - .4, -14.5), (0, 38.2, -20.6), (0, 43.0, -24.6), (0, 46.0, -27.0)], [5.2, 4.1, 3.2, 2.7], furc, 14, 10, 1, (1, 0, 0)))
for i in range(11): a = math.radians(-100 + 20 * i); u = i % 2; f.add('neck', tube([(math.sin(a) * 3.9, 37.6 + u, -20.2 - math.cos(a) * 2.6), (math.sin(a) * 4.9, 34.4 + u, -20.8 - math.cos(a) * 3.8), (math.sin(a) * 4.0, 30.8 + u * 1.6, -20.2 - math.cos(a) * 3.2)], [1.1, 1.35, .05], FURL if u else _t('#6c68b4', '#ccc0ec'), 6, 5, .55, (math.sin(a), 0, -math.cos(a)), 60))
f.add('head', blob([ball((0, 46.0, -27.4), (3.0, 2.9, 3.3), FUR), tube([(0, 45.4, -28.6), (0, 43.6, -32.0), (0, 42.0, -34.6)], [2.7, 2.05, 1.6], lambda p, n: mix(FUR(p, n), FURL(p, n), smooth(-30.4, -33.0, p[2])), 12, 6), ball((1.7, 46.3, -28.9), (1.3, 1.1, 1.5), FUR), ball((-1.7, 46.3, -28.9), (1.3, 1.1, 1.5), FUR)], .36, 1500, 3)); f.add('jaw', tube([(0, 43.0, -28.4), (0, 41.2, -31.4), (0, 40.4, -33.8)], [1.9, 1.5, 1.1], FURL, 10, 6, .6, (1, 0, 0)))
f.add('beard', blob([tube([(x, 40.6, z), (x * 1.3, 37.4, z - .4), (x * .4, 33.6 + abs(x), z + .5)], [.8, 1.05, .06], FURL, 7, 7, .8, (1, 0, 0)) for x, z in ((0, -32.4), (.7, -31.6), (-.7, -31.6))], .2, 420, 2)); [f.add('head', ball((q * .75, 42.75, -35.45), (.42, .28, .3), INKM, None, 1)) for q in (1, -1)]
for q, sg in ((1, 'R'), (-1, 'L')):
    MQ = rot(6, -q * 44, 0); C = Vector((q * 2.35, 45.7, -30.2)); put(f, 'head', eye(tuple(C), 1.15, MQ, (-q * .1, -.1), '#e8a030', INKM)); f.segs['lid' + sg]['pivot'] = tuple(C); LF = lambda u, v: C + MQ @ Vector((math.sin(u) * math.cos(v) * 1.3, math.sin(v) * 1.36, -math.cos(u) * math.cos(v) * .92)); f.add('lid' + sg, surf(outward([[LF(u, v), LF(u + .35, v), LF(u + .35, v + .32), LF(u, v + .32)] for u in [-1.75 + .35 * j for j in range(10)] for v in (.1, .42, .74, 1.06)], C), _t('#383a8c', '#98a0ec'), 60))
    f.add('ear' + sg, tube([(q * 2.4, 46.8, -26.2), (q * 5.0, 46.6, -26.2), (q * 7.6, 45.4, -26.8)], [.7, 1.3, .06], FUR, 8, 6, .4, (0, .3, -1))); f.add('ear' + sg, tube([(q * 3.0, 46.7, -26.6), (q * 5.0, 46.5, -26.75), (q * 7.0, 45.5, -27.2)], [.3, .8, .04], _t('#b86478', '#ffc4b8'), 7, 6, .3, (0, .3, -1)))
    HN = Limb([(q * 1.5, 48.0, -27.2), (q * 3.6, 54.0, -26.6), (q * 8.4, 59.0, -22.6), (q * 14.2, 60.0, -16.0), (q * 18.4, 56.6, -10.6), (q * 19.4, 51.6, -8.6)], [1.75, 1.7, 1.5, 1.2, .75, .1], (0, 0, 1), 1, 10); hc = lambda p, n: mix(rgb('#a05c10'), rgb('#ffe08c'), .5 + .42 * n[1] - .14 * n[2])
    f.add('head', tube([tuple(HN.pos(j / 12)) for j in range(13)], [HN.r(j / 12) for j in range(13)], hc, 10, 26, 1, V3)); [f.add('head', ring(HN.r(u) * 1.02, HN.r(u) * .2, _t('#c07c18', '#fff0b0'), tuple(HN.pos(u)), turn_to(HN.pos(u + .02) - HN.pos(u - .02)), 11, 4)) for u in [.06 + .066 * j for j in range(12)]]
    for F_, z, zk in (('F', -9.5, -12.0), ('B', 10.0, 7.2)):
        ZF = z + (-.2 if F_ == 'F' else 1.6); lc = lambda p, n: mix(mix(FURL(p, n), FUR(p, n), smooth(4, 13, p[1])), FUR(p, n), .0)
        f.add('leg' + F_ + sg, tube([(q * 14.0, 33.0, z), (q * 14.9, 28.6, (z + zk) / 2 - .2), (q * 15.4, 23.4, zk * .8 + z * .2), (q * 15.6, 18.6, zk)], [3.9, 2.8, 1.8, 1.5], FUR, 12, 9, 1, V3))
        f.add('shin' + F_ + sg, blob([ball((q * 15.6, 18.6, zk), (1.7, 2.0, 1.75), FUR), tube([(q * 15.6, 18.6, zk), (q * 15.6, 11.0, (zk + ZF) / 2 + .3), (q * 15.6, 3.6, ZF)], [1.55, 1.05, 1.2], lc, 11, 9, 1, V3), ball((q * 15.6, 3.4, ZF), (1.45, 1.4, 1.5), FURL)], .3, 520, 3))
        [f.add('shin' + F_ + sg, tube([(q * 15.6 + math.cos(a) * .9, 4.4, ZF + math.sin(a) * .9), (q * 15.6 + math.cos(a) * 1.9, 2.9, ZF + math.sin(a) * 1.9), (q * 15.6 + math.cos(a) * 2.1, 1.3, ZF + math.sin(a) * 2.1)], [.5, .7, .05], FURL, 5, 4, .6)) for a in [j / 7 * math.tau for j in range(7)]]
        [f.add('shin' + F_ + sg, tube([(q * 15.6 + d, 2.6, ZF - .1), (q * 15.6 + d * 1.2, 1.2, ZF - .5), (q * 15.6 + d * 1.25, .0, ZF - .7)], [.75, .95, 1.05], GOLDM, 8, 3, 1.3, V3)) for d in (-.85, .85)]
for i in range(6): # clouds that belong to the mountain
    a = i / 6 * math.tau + .3; c = Vector((math.cos(a) * 17.5, 48.5 + 3.2 * math.sin(i * 2.1), math.sin(a) * 13)); mr = rot(0, -math.degrees(a) + 90, 0); k = .8 + .25 * (i % 3); f.add('clouds', blob([ball(tuple(c + mr @ Vector((x * k, y * k, 0))), (rx * k, ry * k, 1.3 * k), _t('#c8b4d8', '#fffaf4')) for x, y, rx, ry in ((0, 0, 3.0, 1.0), (1.4, .7, 1.7, 1.1), (-1.6, .5, 1.6, .9), (3.0, -.1, 1.6, .6), (-3.2, -.1, 1.6, .55))], .3, 150, 2, .2))
f.add('moon', moon((9.6, 17.5, -13), 2.5, rot(0, 0, 150), '#e8b850', .8), 'g'); f.add('moon', rod((9.6, 34, -13), (9.6, 19.8, -13), .08, GOLDM, 4)); f.segs['moon']['pivot'] = (9.6, 34, -13)
out['FataMorgana'] = f
finish(out, dict(NobodysReflection=22, MolaMola=26, FataMorgana=62), sys.argv, (.42, .38, .52))
