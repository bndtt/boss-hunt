"""The Mirror Flats' first three.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_mirror1.py [-- look back Skipstone]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from mirror_kit import *
from mirror_kit import _t
from circus_kit import resize
out = {}

# ------------------------------------------------------------------ Skipping Stone: a pebble that was thrown across the lake once, and liked it
s = Asset('Skipstone').seg('body', (0, 5.6, 0)).seg2('ear', (1.1, 7.7, -.4), 'body').seg2('arm', (.9, 4.7, -2.2), 'body').seg('tailA', (0, 4.6, 2.2), 'body').seg('tailB', (0, 3.0, 5.4), 'tailA').seg('tailC', (0, 5.7, 7.6), 'tailB').seg2('leg', (1.6, 4.6, .8)).seg2('shin', (1.75, 3.5, -1.5), 'leg').seg2('foot', (1.75, 1.0, 1.2), 'shin').seg('ripA', (0, 0, 0)).seg('ripB', (0, 0, 0)).seg('ripC', (0, 0, 0))
SL, SLD, BEL = _t('#454a78', '#a4aede'), _t('#22264e', '#5a64a0'), _t('#b898a8', '#fff4e6'); C0, MB = Vector((0, 5.9, 0)), rot(-14, 0, 0); RB = Vector((2.5, 2.3, 2.85))
def stone(p, n): q = MB.inverted() @ (Vector(p) - C0); return mix(SL(p, n), BEL(p, n), smooth(.42, .66, -q.z / RB.z * .62 - q.y / RB.y * .72))
s.add('body', ball(tuple(C0), tuple(RB), stone, MB, 3)) # smooth, and with the white ring that lucky stones have
G_ = [] 
for j in range(33):
    a = j / 32 * math.tau; row = []
    for d, o in ((-.34, 0), (-.26, .1), (.26, .1), (.34, 0)): v = Vector((math.cos(a) * math.sqrt(1 - .02), math.sin(a), 0)); z = .95 + d; k = math.sqrt(max(0, 1 - (z / RB.z) ** 2)); row.append(C0 + MB @ Vector((v.x * (RB.x * k + o), v.y * (RB.y * k + o), z)))
    G_.append(row)
s.add('body', surf(outward([[G_[j][i], G_[j + 1][i], G_[j + 1][i + 1], G_[j][i + 1]] for j in range(32) for i in range(3)], C0), '#fffaf0', 60))
s.add('body', blob([ball((0, 5.2, -2.6), (.95, .72, .8), BEL), ball((0, 5.3, -3.1), (.55, .46, .5), BEL)], .1, 260, 2)); s.add('body', ball((0, 5.62, -3.52), (.28, .22, .22), '#c8586c', None, 1))
for q, sg in ((1, 'R'), (-1, 'L')):
    e = Vector((q * 1.52, 6.35, -2.05)); s.add('body', ball(tuple(e), (.5, .66, .5), INKM, rot(0, -q * 40, 0), 2)); s.add('body', ball(tuple(e + Vector((q * .1, .26, -.44))), .18, '#ffffff', None, 1), 'g')
    for j in range(3): s.add('body', tube([(q * .6, 5.3, -3.0), (q * 1.7, 5.3 + .3 * j, -3.3 - .1 * j), (q * 3.0, 5.0 + .66 * j, -2.9)], [.05, .04, .01], '#fff4e6', 3, 4))
    m = rot(-10, -q * 22, -q * 30); E = lambda x, y, z: tuple(Vector((q * 1.15, 7.6, -.5)) + m @ Vector((x, y, z))); s.add('ear' + sg, tube([E(0, 0, 0), E(0, 1.3, 0), E(0, 2.7, .1), E(0, 3.5, .25)], [.45, 1.15, 1.1, .3], SL, 10, 9, .26, tuple(m @ Vector((0, 0, 1))), 60)); s.add('ear' + sg, tube([E(0, .4, -.22), E(0, 1.4, -.28), E(0, 2.5, -.16), E(0, 3.1, .02)], [.25, .84, .78, .15], _t('#b86478', '#ffc4b8'), 9, 8, .2, tuple(m @ Vector((0, 0, 1))), 60))
    s.add('arm' + sg, tube([(q * 1.0, 4.7, -2.1), (q * 1.15, 4.1, -2.9), (q * .55, 4.35, -3.5)], [.36, .27, .2], BEL, 7, 6)); s.add('arm' + sg, ball((q * .5, 4.4, -3.6), (.24, .22, .28), BEL, None, 1))
    s.add('leg' + sg, blob([ball((q * 1.75, 4.7, .7), (.85, 1.35, 1.35), SL, rot(20, 0, 0)), tube([(q * 1.8, 4.5, .2), (q * 1.8, 3.5, -1.5)], [.95, .5], SL, 9, 3)], .13, 380, 3)); s.add('shin' + sg, tube([(q * 1.8, 3.55, -1.55), (q * 1.8, 2.3, -.2), (q * 1.75, .95, 1.25)], [.5, .34, .26], SL, 8, 6)); s.add('foot' + sg, blob([tube([(q * 1.75, 1.0, 1.3), (q * 1.78, .42, .3), (q * 1.8, .32, -1.6)], [.3, .34, .36], BEL, 8, 6)] + [ball((q * 1.8 + d, .25, -2.2), (.24, .24, .52), BEL) for d in (-.36, 0, .36)], .1, 300, 2))
TS = Limb([(0, 4.7, 2.2), (0, 3.6, 4.0), (0, 3.6, 6.2), (0, 5.6, 8.0), (0, 8.4, 8.2), (0, 10.6, 7.2)], [.36, .27, .24, .22, .2, .18], (1, 0, 0)); s.segs['tailB']['pivot'] = tuple(TS.pos(.34)); s.segs['tailC']['pivot'] = tuple(TS.pos(.68))
for sg, u0, u1 in (('tailA', 0, .36), ('tailB', .33, .7), ('tailC', .67, 1)): s.add(sg, tube([tuple(TS.pos(u0 + (u1 - u0) * j / 4)) for j in range(5)], [TS.r(u0 + (u1 - u0) * j / 4) for j in range(5)], SL, 7, 7, 1, (1, 0, 0)))
TE = TS.pos(1); s.add('tailC', tube([TS.pos(.8), TS.pos(.9), TE, TE + Vector((0, 1.0, -1.2))], [.2, .6, .74, .6], SLD, 7, 6, .5, (1, 0, 0))); s.add('tailC', tube([TE + Vector((0, .45, -.5)), TE + Vector((0, 1.3, -1.5)), TE + Vector((0, 2.0, -3.0))], [.64, .8, .05], '#fff8ec', 7, 6, .5, (1, 0, 0)))
adds(s, 'ripA', [lathe([(.02, .14), (1.7, .14), (1.9, .02), (.02, -.02)], lambda p, n: mix(rgb('#1a1e5c'), rgb('#3c48a0'), math.hypot(p[0], p[2]) / 1.9), 22), ring(2.0, .13, AQUA, (0, .1, 0), None, 24, 4)]); adds(s, 'ripA', [octa((x, .2, z), .13, STARM, 1) for x, z in ((.6, -.9), (-1.0, .3), (.2, .8), (1.2, .4), (-.4, -.4))], 'g')
for sg, r, w in (('ripB', 3.2, .34), ('ripC', 4.6, .24)): s.add(sg, ring(r, w, lambda p, n: mix(rgb('#2a3488'), rgb('#7cc8dc'), .5 + .5 * n[1]), (0, .08, 0), None, 32, 5, 70, .35))
out['Skipstone'] = s

# ------------------------------------------------------------------ Early Riser: the sun comes up out of the lake on its back. Every few minutes, because it likes it so much
e = Asset('EarlyRiser').seg('body', (0, 2.8, 0)).seg('sun', (0, 6.6, .4), 'body').seg('glow', (0, 4.5, .4), 'body').seg('neck', (0, 3.2, -5.0), 'body').seg('head', (0, 3.9, -7.6), 'neck').seg('jaw', (0, 3.3, -8.0), 'head').seg2('lid', (1.55, 4.9, -9.0), 'head').seg('tailA', (0, 2.9, 5.6), 'body').seg('tailB', (0, 2.3, 9.8), 'tailA').seg('tailC', (0, 1.9, 13.4), 'tailB')
for F_, z in (('F', -3.6), ('B', 4.2)): e.seg2('leg' + F_, (2.9, 2.7, z))
SK = lambda p, n: mix(mix(rgb('#1c1e5c'), rgb('#4c5cb4'), .5 + .42 * n[1] - .1 * n[2]), rgb('#c890c0'), .85 * smooth(.3, .9, -n[1]))
e.add('body', blob([ball((0, 2.7, .3), (4.5, 1.75, 5.6), SK), ball((0, 2.9, -3.6), (3.2, 1.5, 2.8), SK), ball((0, 2.7, 5.0), (2.7, 1.35, 3.2), SK), ring(4.0, .75, SK, (0, 3.9, .4), None, 24, 7)], .24, 1700, 4))
e.add('body', lathe([(.02, 4.5), (1.4, 4.56), (2.4, 4.46), (3.2, 4.56), (3.9, 4.5), (3.9, 3.6), (.02, 3.6)], lambda p, n: mix(rgb('#e8783c'), rgb('#ffd890'), .5 + .5 * math.cos(math.hypot(p[0], p[2] - .4) * 3.2)), 30, (0, 0, .4), None, 40))
q_ = random.Random(3) # the shore is a mountain range
for i in range(15):
    a = (i + .5) / 15 * math.tau; h = q_.uniform(1.5, 2.6) * (1.25 if i % 3 == 0 else .85); front = abs(math.sin(a / 2)); c = Vector((math.sin(a) * 4.45, 4.0, .4 - math.cos(a) * 4.55)); m = rot(0, -math.degrees(a), 0); w = q_.uniform(1.1, 1.5)
    e.add('body', surf(outward([[c + m @ Vector(v) for v in f] for f in ([(-w, 0, -.5), (0, h, 0), (w, 0, -.5)], [(-w, 0, .5), (0, h, 0), (w, 0, .5)], [(-w, 0, -.5), (0, h, 0), (-w, 0, .5)], [(w, 0, -.5), (0, h, 0), (w, 0, .5)])], c + Vector((0, h * .3, 0))), lambda p, n, y=4.0, h=h: mix(mix(rgb('#2c2c78'), rgb('#8078c8'), .5 + .4 * n[1] - .2 * n[2]), rgb('#fff0e6'), smooth(.52, .6, (p[1] - y) / h)), 20))
    if i % 2: e.segs['body']['mats']['m'][-1] = Shape(e.segs['body']['mats']['m'][-1].bm, _t('#34307c', '#a08cd4'), 20)
SUNS = [('#b85c9c', '#d87cb0'), ('#d8607c', '#f08890'), ('#e8703c', '#ff9c5c'), ('#f09028', '#ffb848'), ('#f8b030', '#ffd860'), ('#ffc848', '#ffec98')]
def sun(p, n): u = (p[1] - 3.2) / 6.8 * 6; lo, hi = SUNS[max(0, min(5, int(u)))]; return mix(rgb(lo), rgb(hi), .5 + .3 * n[1] - .2 * n[2])
YS = [-3.4 + 6.8 * k / 6 for k in range(7)]; PR = []
for k in range(6):
    for y in (YS[k] + .02, (YS[k] + YS[k + 1]) / 2, YS[k + 1] - .02): PR.append((max(.02, math.sqrt(max(0, 11.56 - y * y))), y))
e.add('sun', lathe(PR, sun, 32, (0, 6.6, .4), None, 60)); e.add('glow', ring(3.42, .2, '#d0700c', (0, 4.6, .4), None, 32, 4), 'g')
e.add('neck', tube([(0, 3.0, -4.4), (0, 3.3, -6.0), (0, 3.9, -7.8)], [2.0, 1.55, 1.35], SK, 11, 6, .85, (1, 0, 0)))
e.add('head', blob([ball((0, 4.2, -8.2), (1.95, 1.15, 1.9), SK), tube([(0, 4.0, -9.0), (0, 3.8, -10.6), (0, 3.7, -11.6)], [1.5, 1.2, .8], SK, 10, 5, .66, (0, 1, .01)), ball((1.35, 4.7, -8.8), (.8, .75, .85), SK), ball((-1.35, 4.7, -8.8), (.8, .75, .85), SK)], .16, 900, 3)); e.add('jaw', tube([(0, 3.4, -7.8), (0, 3.05, -9.8), (0, 3.15, -11.5)], [1.3, 1.15, .65], lambda p, n: mix(rgb('#a87cb8'), rgb('#ecc0d8'), .5 + .4 * n[1]), 10, 6, .4, (0, 1, .01)))
for q, sg in ((1, 'R'), (-1, 'L')):
    ME = rot(0, -q * 50, 0); put(e, 'head', eye((q * 1.72, 5.05, -9.2), .82, ME, (0, 0), '#e8981c', INKM)); e.segs['lid' + sg]['pivot'] = (q * 1.62, 5.05, -9.12); LC = Vector((q * 1.72, 5.05, -9.2)); LF = lambda u, v: LC + ME @ Vector((math.sin(u) * math.cos(v) * .93, math.sin(v) * .97, -math.cos(u) * math.cos(v) * .78)); e.add('lid' + sg, surf(outward([[LF(u, v), LF(u + .35, v), LF(u + .35, v + .32), LF(u, v + .32)] for u in [-1.75 + .35 * j for j in range(10)] for v in (.05, .37, .69, 1.01)], LC), _t('#34388c', '#7c88dc'), 60)); e.add('head', ball((q * .42, 4.1, -11.5), (.16, .14, .18), INKM, None, 1))
    for F_, z, fz in (('F', -3.6, -5.2), ('B', 4.2, 5.0)): e.add('leg' + F_ + sg, blob([tube([(q * 2.7, 2.8, z), (q * 4.8, 2.9, (z + fz) / 2), (q * 5.8, .8, fz)], [1.25, .95, .7], SK, 9, 7), ball((q * 5.9, .5, fz - .4), (.95, .5, 1.1), SK)] + [ball((q * (5.9 + d), .34, fz - 1.4 + abs(d) * .3), (.3, .3, .6), DUSK) for d in (-.7, 0, .7)], .17, 440, 2))
TL = Limb([(0, 2.8, 5.2), (0, 2.6, 7.6), (0, 2.0, 10.0), (0, 1.8, 12.0), (0, 2.7, 14.0)], [2.1, 1.35, .95, .6, .12], (1, 0, 0)); e.segs['tailB']['pivot'] = tuple(TL.pos(.36)); e.segs['tailC']['pivot'] = tuple(TL.pos(.68))
for sg, u0, u1 in (('tailA', 0, .38), ('tailB', .34, .7), ('tailC', .66, 1)):
    e.add(sg, tube([tuple(TL.pos(u0 + (u1 - u0) * j / 5)) for j in range(6)], [TL.r(u0 + (u1 - u0) * j / 5) for j in range(6)], SK, 10, 7, .9, (1, 0, 0)))
    for j in range(3): u = u0 + (u1 - u0) * (.2 + .3 * j); c = TL.pos(u); r = TL.r(u); h = r * 1.0 + .35; e.add(sg, surf(outward([[c + Vector((x * r * .5, r * .55, -r * .9)), c + Vector((0, r * .6 + h, .1)), c + Vector((x * r * .5, r * .55, r * .9))] for x in (1, -1)] + [[c + Vector((-r * .5, r * .55, s_ * r * .9)), c + Vector((0, r * .6 + h, .1)), c + Vector((r * .5, r * .55, s_ * r * .9))] for s_ in (1, -1)], c + Vector((0, r * .7, 0))), _t('#34307c', '#a08cd4'), 20))
ST = []; q_ = random.Random(8); TB = BVHTree.FromBMesh(e.segs['body']['mats']['m'][0].bm)
for i in range(20): a = i * 2.4; h = TB.ray_cast(B((math.cos(a) * 9, 2.4 + 1.1 * math.sin(i * 1.3), .4 + math.sin(a) * 7)), B((-math.cos(a), 0, -math.sin(a) * .7)).normalized()); ST += [R(h[0])] if h[0] else []
adds(e, 'body', stars(ST, .2), 'g'); adds(e, 'tailA', stars([(q * 1.5, 2.9, z) for q in (1, -1) for z in (6.6, 8.0)], .17), 'g'); adds(e, 'neck', stars([(q * 1.55, 3.4, z) for q in (1, -1) for z in (-5.6, -6.9)], .17), 'g')
out['EarlyRiser'] = e

# ------------------------------------------------------------------ Swan Another: every now and then the lake turns over, and the other one is the real one
w = Asset('SwanAnother'); Y = 10.8; w.seg('pane', (0, Y, 0))
adds(w, 'pane', pane((0, Y, 0), 6.4, None, .34, 40, waves=3)); adds(w, 'pane', stars([(math.cos(i * 2.4) * (4.9 + .22 * i % 1.2), Y - .3, math.sin(i * 2.4) * (4.9 + .22 * i % 1.2)) for i in range(12)], .16), 'g')
WH, WHD, BK, BKL = _t('#a494c0', '#f2eaf2'), _t('#9484b4', '#e8dcec'), _t('#100e2c', '#40427c'), _t('#24245c', '#6c74bc')
def swan(tag, M, body, under, bill, knob, tip):
    P = lambda x, y, z: tuple(Vector((0, Y, 0)) + M @ Vector((x, y, z))); up = tuple(M @ Vector((0, 1, 0))); fw = M
    C = lambda f: (lambda p, n: f(p, tuple(M.inverted() @ Vector(n)))); body_, under_, tip_ = C(body), C(under), C(tip)
    for nm, pv, pr in (('body', (0, .3, 0), 'pane'), ('neckA', (0, 1.8, -2.5), 'body' + tag), ('neckB', (0, 4.6, -3.9), 'neckA' + tag), ('head', (0, 7.2, -2.6), 'neckB' + tag), ('wingR', (.9, 2.2, -1.2), 'body' + tag), ('wingL', (-.9, 2.2, -1.2), 'body' + tag)): w.seg(nm + tag, P(*pv), pr)
    w.add('body' + tag, blob([ball(P(0, 1.35, .3), (1.95, 1.6, 3.4), body_, M), ball(P(0, 1.7, -1.9), (1.45, 1.5, 1.6), body_, M), tube([P(0, 1.5, 2.6), P(0, 2.2, 4.0), P(0, 3.0, 4.9)], [1.2, .75, .12], body_, 9, 5, .55, up)], .17, 800, 4)); [w.add('body' + tag, feather(P(x * .4, 1.7, 2.8), P(x, 3.3 - abs(x) * .3, 5.1), .55, tip_, up=up)) for x in (-1.0, -.35, .35, 1.0)]
    NK = Limb([P(0, 1.7, -2.2), P(0, 2.9, -3.7), P(0, 4.6, -3.9), P(0, 6.2, -2.8), P(0, 7.5, -2.5), P(0, 7.9, -3.4)], [.95, .66, .52, .46, .46, .5], (1, 0, 0))
    for sg, u0, u1 in (('neckA', 0, .43), ('neckB', .39, .86)): w.add(sg + tag, tube([tuple(NK.pos(u0 + (u1 - u0) * j / 5)) for j in range(6)], [NK.r(u0 + (u1 - u0) * j / 5) for j in range(6)], body_, 10, 9, 1, (1, 0, 0)))
    w.segs['neckB' + tag]['pivot'] = tuple(NK.pos(.41)); w.segs['head' + tag]['pivot'] = tuple(NK.pos(.84))
    w.add('head' + tag, blob([tube([NK.pos(.82), NK.pos(.92), P(0, 7.9, -3.4)], [.46, .5, .5], body_, 9, 4, 1, (1, 0, 0)), ball(P(0, 7.85, -3.4), (.62, .62, .85), body_, M)], .1, 380, 2)); w.add('head' + tag, tube([P(0, 7.8, -3.9), P(0, 7.6, -4.7), P(0, 7.2, -5.6)], [.42, .34, .16], bill, 8, 5, .7, up)); w.add('head' + tag, ball(P(0, 8.05, -4.15), (.27, .3, .36), knob, M, 1))
    for q in (1, -1):
        w.add('head' + tag, tube([P(q * .34, 7.7, -4.3), P(q * .5, 7.95, -3.9), P(q * .6, 8.05, -3.5)], [.14, .22, .04], knob, 5, 4)); w.add('head' + tag, ball(P(q * .58, 8.06, -3.62), .13, '#ffffff' if tag == 'B' else INKM, None, 1), 'g' if tag == 'B' else 'm')
        sg = ('wingR' if q > 0 else 'wingL') + tag # the wings held up like an open book: three rows of feathers
        for r_, (n_, L, wd, c_) in enumerate(((7, 5.2, 1.02, tip_), (6, 3.8, 1.0, body_), (5, 2.5, .95, under_))):
            for j in range(n_):
                u = j / (n_ - 1); p0 = Vector((q * (1.2 + .2 * r_), 1.9 + .4 * u + .15 * r_, -1.6 + 2.3 * u)); d = Vector((q * (.62 - .34 * u), .96 - .42 * u, .02 + 1.0 * u)).normalized() * L * (.78 + .3 * math.sin(math.pi * (.12 + .7 * u))); bend = Vector((q * 1.0, .1, .3)) * L / 5; Q = [p0, p0 + d * .5 + bend, p0 + d]
                w.add(sg, tube([P(*v) for v in Q], [wd * .5, wd, wd * .98, wd * .3], c_, 6, 5, .16, tuple(M @ Vector((q, .15, .1))), 60))
        w.add(sg, blob([ball(P(q * 1.25, 2.2, -1.0), (.62, 1.0, 1.5), body_, M @ rot(-20, 0, 0))], .15, 160, 1))
swan('A', Matrix.Identity(3), WH, WHD, DAWN, INKM, WH); swan('B', rot(180, 0, 0), BK, BKL, _t('#8c1030', '#f04858'), _t('#c03048', '#ff8080'), BKL)
resize(w, [g for g in w.segs if g != 'pane'], 1.16, (0, Y, 0), (0, Y, 0))
out['SwanAnother'] = w
finish(out, dict(Skipstone=11, EarlyRiser=14, SwanAnother=19), sys.argv, (.42, .38, .52))
