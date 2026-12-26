"""The Weather Works' two strongest and its boss.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_weather2.py [-- look back RainbowsEnd]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from weather_kit import *
from weather_kit import _t, _shape
out = {}
BG = (.40, .56, .78)

# ------------------------------------------------------------------ Rainbow's End: found the pot of gold long ago. Has been running ever since
r = Asset('RainbowsEnd').seg('body', (0, 4.2, .6)).seg('chest', (0, 7.0, .2), 'body').seg('head', (0, 9.9, -.6), 'chest').seg2('ear', (1.3, 13.0, -.8), 'head').seg('pot', (0, 6.4, -3.6), 'chest').seg('coins', (0, 7.9, -3.7), 'pot').seg2('arm', (1.9, 8.4, -.7), 'chest').seg('tailA', (0, 4.0, 2.4), 'body').seg('tailB', (-4.6, 14.6, 5.0), 'tailA').seg('tailC', (4.6, 14.6, 2.0), 'tailB').seg2('leg', (1.8, 3.9, .5)).seg2('shin', (2.2, 2.5, -1.9), 'leg')
FOX, FOXD, CRM = _t('#a43c10', '#fc9c48'), _t('#702410', '#c8602c'), _t('#d0a078', '#ffeccc')
def pelt(p, n): return mix(FOX(p, n), CRM(p, n), smooth(.35, .75, -n[2] * .95 - abs(n[0]) * .25) * smooth(3.6, 4.8, p[1]))
PR = Limb([(0, 2.1, .7), (0, 4.4, .55), (0, 6.8, .2), (0, 9.0, -.3), (0, 10.6, -.8)], [1.5, 2.75, 2.35, 1.75, 1.5], (0, 0, 1)) # one pear: cut in two, the halves still fit
for sg, u0, u1 in (('body', 0, .6), ('chest', .42, 1)): r.add(sg, tube([tuple(PR.pos(u0 + (u1 - u0) * j / 6)) for j in range(7)], [PR.r(u0 + (u1 - u0) * j / 6) for j in range(7)], pelt, 18, 10, .96, (0, 0, 1), 70))
r.add('body', ball((0, 2.9, .7), (2.0, 1.5, 1.9), pelt, None, 2))
def face(p, n): return mix(FOX(p, n), CRM(p, n), max(smooth(10.9, 10.1, p[1]) * smooth(-1.4, -2.2, p[2]), .0))
r.add('head', blob([ball((0, 11.4, -1.0), (2.35, 2.15, 2.2), face), ball((0, 10.7, -2.7), (1.2, .95, 1.1), face), ball((1.15, 10.6, -2.0), (1.15, .95, 1.1), face), ball((-1.15, 10.6, -2.0), (1.15, .95, 1.1), face)], .16, 1100, 3)); r.add('head', ball((0, 11.15, -3.72), (.4, .3, .26), INKW, None, 2)); r.add('head', tube([(0, 10.9, -3.75), (0, 10.55, -3.78), (0, 10.4, -3.6)], [.06, .06, .06], FOXD, 4, 3))
for q in (.24, -.24): r.add('head', box((q, 9.95, -3.35), (.44, .85, .2), '#f6e8d0', rot(8, 0, 0), .05))
for q, sg in ((1, 'R'), (-1, 'L')):
    e = Vector((q * 1.68, 11.85, -2.35)); r.add('head', ball(tuple(e), (.72, .86, .62), CRM, rot(0, -q * 40, 0), 2)); r.add('head', ball(tuple(e + Vector((q * .1, 0, -.18))), (.58, .72, .55), INKW, rot(0, -q * 40, 0), 2)); r.add('head', ball(tuple(e + Vector((q * .16, .32, -.66))), .2, '#ffffff', None, 1), 'g'); r.add('head', ball(tuple(e + Vector((q * .42, -.24, -.6))), .1, '#ffffff', None, 1), 'g')
    r.add('ear' + sg, tube([(q * 1.15, 12.7, -.9), (q * 1.6, 14.2, -.8), (q * 1.85, 15.9, -.6)], [.62, .72, .03], FOX, 8, 6, .5, V3)); r.add('ear' + sg, tube([(q * 1.2, 12.9, -1.15), (q * 1.55, 13.9, -1.12), (q * 1.7, 14.7, -.95)], [.3, .42, .04], CRM, 7, 5, .3, V3)); r.add('ear' + sg, tube([(q * 1.7, 15.0, -.7), (q * 1.95, 16.0, -.6), (q * 2.35, 16.8, -.3)], [.26, .24, .02], FOXD, 5, 4, .6, V3)) # tufts
    r.add('arm' + sg, tube([(q * 1.7, 8.6, -.5), (q * 2.9, 7.4, -1.4), (q * 2.7, 6.3, -2.9), (q * 1.55, 5.7, -4.6)], [.7, .72, .58, .46], FOX, 9, 9)); r.add('arm' + sg, blob([ball((q * 1.35, 5.75, -4.75), (.55, .5, .42), FOXD)] + [tube([(q * 1.3, 5.7 + d, -4.75), (q * .7, 5.65 + d * 1.3, -5.3)], [.2, .13], FOXD, 5, 2) for d in (-.32, 0, .32)], .09, 260, 1))
    r.add('leg' + sg, blob([ball((q * 2.1, 3.7, .5), (1.35, 1.9, 2.0), FOX, rot(24, 0, 0)), tube([(q * 2.15, 3.3, -.4), (q * 2.2, 2.5, -1.9)], [1.05, .72], FOX, 9, 3)], .15, 480, 3)); r.add('shin' + sg, tube([(q * 2.2, 2.5, -1.9), (q * 2.2, 1.5, -.8), (q * 2.2, .6, .5)], [.68, .5, .45], FOX, 9, 6)); r.add('shin' + sg, ball((q * 2.2, 2.5, -1.88), (.8, .78, .78), FOX, None, 2)); r.add('shin' + sg, blob([tube([(q * 2.2, .62, .8), (q * 2.2, .42, -.8), (q * 2.2, .36, -2.4)], [.5, .55, .6], FOXD, 9, 5, .8)] + [ball((q * 2.2 + d, .3, -2.9), (.28, .3, .5), FOXD) for d in (-.42, 0, .42)], .11, 420, 2))
r.add('pot', lathe([(.02, 4.55), (1.0, 4.6), (1.75, 5.2), (1.98, 6.1), (1.8, 6.9), (1.52, 7.25), (1.75, 7.45), (1.75, 7.75), (1.5, 7.8), (1.35, 7.4), (.02, 7.4)], COPPER, 20, (0, 0, -3.6), None, 35)); [r.add('pot', ball((math.sin(a) * 1.0, 4.55, -3.6 - math.cos(a) * 1.0), (.26, .3, .26), COPPERD, None, 1)) for a in (0, 2.1, 4.2)]; r.add('pot', ring(1.93, .1, BRASSW, (0, 6.35, -3.6), None, 20, 4))
q_ = random.Random(4); coin = lambda at, m, k=.52: lathe([(.02, -.1), (k, -.1), (k, .1), (k * .72, .1), (k * .66, .05), (.02, .05)], _t('#c07c08', '#ffe468'), 10, at, m, 30)
r.add('coins', ball((0, 7.35, -3.6), (1.4, .85, 1.4), _t('#b87008', '#ffd850'), None, 2)); adds(r, 'coins', [coin((math.sin(a) * k, 8.12 - k * .42 + q_.uniform(0, .12), -3.6 - math.cos(a) * k), rot(q_.uniform(-38, 38), q_.uniform(0, 90), q_.uniform(-38, 38))) for a, k in [(j * 2.4, .34 + .1 * j) for j in range(11)]]); r.add('coins', coin((.1, 8.65, -3.7), rot(78, 20, 0), .62)); adds(r, 'coins', [octa(v, .2, '#ffe890', 1.7) for v in ((1.5, 8.9, -4.0), (-1.2, 9.2, -4.3), (.5, 9.9, -4.6))], 'g')
# the tail: a brush of fur that turns into a rainbow and ends in the cloud it came from
MT = rot(0, 18, 0); CT = Vector((0, 9.6, 3.8)); TP = lambda a, k: CT + MT @ Vector((math.cos(math.radians(a)) * k, math.sin(math.radians(a)) * k, 0)); RI, RO = 6.0, 9.7; RM = (RI + RO) / 2
r.add('tailA', tube([(0, 3.6, 2.0), (-1.7, 2.7, 3.7), tuple(TP(228, RM) + Vector((0, -.3, 0))), tuple(TP(212, RM))], [.8, 1.3, 1.75, 2.0], FOX, 11, 10, .72, tuple(MT @ Vector((0, 0, 1)))))
for j in range(7): a = 211 - 2.2 * (j % 2); k = RI + .1 + (RO - RI - .2) * j / 6; r.add('tailA', tube([TP(222, RM + (k - RM) * .8), TP(212, k), TP(200 - 3 * (j % 2), k)], [.75, .72, .03], FOX if j % 2 else FOXD, 7, 5, 1.25, tuple(MT @ Vector((0, 0, 1)))))
for sg, a0, a1, th, n in (('tailA', 210, 128, 1.5, 11), ('tailB', 132, 48, 1.4, 11), ('tailC', 52, -14, 1.5, 9)): adds(r, sg, bow(tuple(CT), RI, RO, a0, a1, th, MT, n))
r.segs['tailB']['pivot'], r.segs['tailC']['pivot'] = tuple(TP(130, RM)), tuple(TP(50, RM)); PC = TP(-22, RM); PX = MT @ Vector((1, 0, 0))
r.add('tailC', puffs([(*(PC + PX * x + Vector((0, y, z))), k) for x, y, z, k in ((0, 0, 0, (2.2, 1.7, 1.7)), (-1.9, -.5, .1, (1.3, 1.1, 1.2)), (1.9, -.4, 0, (1.4, 1.2, 1.3)), (.7, .9, .1, (1.4, 1.2, 1.2)), (-.9, .7, -.2, (1.2, 1.0, 1.1)), (.2, -1.2, 0, (1.7, .9, 1.2)))], .26, 620, CLOUDW, None, 2))
out['RainbowsEnd'] = r

# ------------------------------------------------------------------ Cold Draft: comes in under every door
h = Asset('ColdDraft').seg('body', (0, 13.4, 0)).seg('neck', (0, 15.6, -5.2), 'body').seg('head', (0, 21.4, -9.2), 'neck').seg('jaw', (0, 19.4, -10.4), 'head').seg2('ear', (.9, 23.2, -8.8), 'head').seg('fore', (0, 23.2, -9.6), 'head').seg('breath', (0, 17.2, -13.9), 'head').seg('collar', (0, 15.6, -5.0), 'body').seg('bell', (0, 11.4, -8.6), 'collar').seg('tailA', (0, 15.6, 7.6), 'body').seg('tailB', (0, 14.6, 11.4), 'tailA').seg('flakes', (0, 13, 0), 'body')
for k_ in 'ABCD': h.seg('mane' + k_, (0, 0, 0), 'neck')
for F_, z, zk in (('F', -4.4, -5.3), ('B', 5.0, 6.6)): h.seg2('leg' + F_, (2.3, 12.4, z)).seg2('shin' + F_, (2.45, 6.5, zk), 'leg' + F_)
COAT, COATD, FROST, HOOF = _t('#1c3866', '#6c9cd4'), _t('#122448', '#3c6498'), _t('#7c98cc', '#e4ecf6'), _t('#5c94bc', '#c4ecf8')
def coat(p, n):
    v = noise.noise(Vector((p[0] * .75, p[1] * .75, p[2] * .75))); c = mix(COAT(p, n), rgb('#9cc4ec'), .55 * smooth(.12, .34, v) * smooth(-2, 3, p[2]) * smooth(11, 13, p[1])); return mix(c, FROST(p, n), smooth(.52, .78, n[1] + .25 * v) * smooth(14.6, 16.4, p[1]) * smooth(-5.5, -3.4, p[2])) # snow has settled on its back
h.add('body', blob([ball((0, 13.6, -3.8), (3.5, 4.1, 3.4), coat), ball((0, 13.2, .4), (3.5, 3.6, 4.4), coat), ball((0, 14.1, 4.8), (3.7, 4.0, 3.6), coat), ball((1.7, 12.6, 5.2), (1.9, 2.8, 2.4), coat), ball((-1.7, 12.6, 5.2), (1.9, 2.8, 2.4), coat), ball((1.5, 12.6, -4.6), (1.8, 2.6, 2.1), coat), ball((-1.5, 12.6, -4.6), (1.8, 2.6, 2.1), coat)], .3, 1400, 4))
h.add('neck', tube([(0, 14.6, -4.6), (0, 17.6, -6.7), (0, 20.4, -8.0), (0, 22.0, -8.9)], [3.6, 2.75, 2.0, 1.7], COAT, 13, 10, .8, (1, 0, 0)))
h.add('head', blob([ball((0, 21.8, -9.4), (1.65, 1.75, 1.8), COAT), tube([(0, 21.4, -10.2), (0, 19.6, -11.8), (0, 17.9, -13.2)], [1.6, 1.2, 1.15], lambda p, n: mix(COAT(p, n), FROST(p, n), smooth(.55, .25, abs(p[0])) * smooth(-.2, .3, -n[2] + n[1] * .4)), 12, 6), ball((0, 17.7, -13.3), (1.25, 1.1, 1.05), COATD), ball((1.0, 20.6, -9.6), (.9, 1.5, 1.2), COAT), ball((-1.0, 20.6, -9.6), (.9, 1.5, 1.2), COAT)], .18, 1000, 3)); h.add('jaw', tube([(0, 19.4, -10.2), (0, 18.0, -11.7), (0, 16.9, -12.7)], [.95, .8, .75], COATD, 9, 5, .8, (1, 0, 0)))
def tuft(sg, P0, d, L, rr, u, wd, col=CLOUDW, **k): h.add(sg, curl(P0, d, L, rr, u, wd, col, **k))
for q, sg in ((1, 'R'), (-1, 'L')):
    e = Vector((q * 1.28, 21.5, -10.65)); m = rot(0, -q * 58, 0); h.add('head', ball(tuple(e), (.42, .5, .36), INKW, m, 2)); h.add('head', ball(tuple(e + Vector((q * .2, .2, -.22))), .13, '#ffffff', None, 1), 'g'); h.add('head', tube([(q * .85, 21.95, -11.25), (q * 1.5, 22.1, -10.6), (q * 1.65, 21.75, -9.9)], [.12, .24, .08], COATD, 6, 5, .8)); h.add('head', ball((q * .72, 17.9, -14.1), (.24, .34, .24), INKW, rot(0, -q * 30, 0), 1))
    h.add('ear' + sg, tube([(q * .85, 22.9, -8.7), (q * 1.15, 24.2, -8.7), (q * .95, 25.4, -9.0)], [.45, .52, .03], COAT, 8, 5, .6, V3)); h.add('ear' + sg, tube([(q * .9, 23.2, -9.0), (q * 1.12, 24.1, -9.05), (q * .98, 24.8, -9.15)], [.22, .3, .03], FROST, 6, 4, .4, V3))
    for F_, z, zk, zf in (('F', -4.4, -5.3, -4.6), ('B', 5.0, 6.6, 5.6)):
        h.add('leg' + F_ + sg, blob([ball((q * 2.0, 13.0, z + (.2 if F_ == 'F' else .1)), (1.9, 3.0, 2.4) if F_ == 'F' else (2.2, 3.5, 3.1), coat), tube([(q * 2.2, 12.4, z), (q * 2.45, 9.6, (z + zk) / 2 - (.3 if F_ == 'B' else 0)), (q * 2.45, 6.5, zk)], [1.9 if F_ == 'F' else 2.2, 1.5, 1.05], coat, 11, 7, 1, V3)], .24, 420, 3)); h.add('shin' + F_ + sg, blob([ball((q * 2.45, 6.5, zk), (1.1, 1.3, 1.15), COAT), tube([(q * 2.45, 6.4, zk), (q * 2.45, 4.0, (zk + zf) / 2), (q * 2.45, 2.2, zf)], [1.0, .82, .95], lambda p, n: mix(FROST(p, n), COAT(p, n), smooth(2.8, 4.4, p[1])), 10, 6, 1, V3)], .18, 280, 2))
        h.add('shin' + F_ + sg, lathe([(.02, 0), (1.75, 0), (1.7, .5), (1.3, 1.7), (.02, 1.8)], HOOF, 12, (q * 2.45, 0, zf - .35), None, 30))
        for j in range(7): a = j / 7 * math.tau + .3; dx, dz = math.sin(a), -math.cos(a); back_ = .5 + .5 * dz; h.add('shin' + F_ + sg, tube([(q * 2.45 + dx * .75, 3.9 + .5 * back_, zf + dz * .75), (q * 2.45 + dx * 1.7, 2.5, zf + dz * 1.7), (q * 2.45 + dx * (2.0 + .5 * back_), 1.0 + .3 * back_, zf + dz * (2.0 + 1.0 * back_))], [.6, .8, .04], FROST, 5, 4, .55, (dx, 0, dz), 60)) # the long hair on its feet is hoarfrost
CREST = Limb([(0, 17.6, -3.4), (0, 20.2, -5.4), (0, 22.4, -7.0), (0, 23.8, -8.6)], [1, 1, 1, 1]); q_ = random.Random(2)
for i in range(13): # the mane: every lock of it is a gust
    u = (i // 2) / 6.4 + .04 * (i % 2); q = 1 if i % 2 else -1; p = CREST.pos(u); k = 'ABCD'[min(3, int(u * 4))]; L = (5.4 + 2.6 * math.sin(math.pi * (.2 + .7 * u))) * q_.uniform(.9, 1.12); tuft('mane' + k, p + Vector((q * .3, -.6, -.3)), (q * (.2 + .24 * (i % 4 > 1)), .1 + .3 * u, 1), L, 1.55 + .45 * q_.random(), (q * .1, (1 if i % 3 else -1), 0), .92, CLOUDW if i % 4 < 2 else FROST, start=.7, bend=.2, turns=1.35, seg=5, n=20, flat=.3)
for n_, k in enumerate('ABCD'): h.segs['mane' + k]['pivot'] = tuple(CREST.pos((n_ + .5) / 4))
tuft('fore', (.2, 23.2, -9.5), (.3, .35, -1), 1.6, .75, (0, -1, 0), .5); tuft('fore', (-.3, 23.3, -9.3), (-.5, .7, -.7), 1.5, .6, (0, -1, 0), .42, FROST)
for q in (1, -1): tuft('breath', (q * .6, 17.7, -14.3), (q * .3, -.35, -1), 2.2, .7, (q * .3, 1, 0), .24)
for sg, P0, d, L, rr, u, wd, c in (('tailA', (0, 15.9, 7.2), (0, .3, 1), 6.0, 2.0, (0, -1, 0), 1.25, CLOUDW), ('tailA', (.4, 15.5, 7.4), (.42, -.1, 1), 7.0, 2.1, (.2, 1, 0), 1.15, FROST), ('tailA', (-.4, 15.3, 7.4), (-.42, -.35, 1), 6.6, 1.9, (-.2, 1, 0), 1.15, CLOUDW), ('tailB', (.1, 14.9, 9.8), (.14, -.85, 1), 7.4, 2.0, (0, -1, .3), 1.1, FROST), ('tailB', (-.2, 14.9, 9.8), (-.14, -.42, 1), 9.0, 2.3, (0, 1, 0), 1.2, CLOUDW)): tuft(sg, P0, d, L, rr, u, wd, c, start=.8, bend=.16, turns=1.4, seg=5, n=22, flat=.32)
MC = rot(-62, 0, 0); CC = Vector((0, 15.3, -4.9)); sq = Matrix.Diagonal((.86, 1, 1.2)); h.add('collar', ring(3.75, .72, ENRED, tuple(CC), MC @ sq, 26, 8, 70, 1.25)); h.add('collar', ring(3.95, .3, BRASSW, tuple(CC + MC @ Vector((0, .62, 0))), MC @ sq, 26, 5)); h.add('collar', ring(3.95, .3, BRASSW, tuple(CC - MC @ Vector((0, .62, 0))), MC @ sq, 26, 5))
h.add('bell', lathe([(.02, 1.5), (.45, 1.45), (.62, 1.0), (.95, .2), (1.3, -.2), (1.2, -.35), (.9, -.2), (.02, .3)], COPPER, 14, (0, 9.5, -8.7), None, 40)); h.add('bell', ball((0, 9.2, -8.7), .34, COPPERD, None, 1)); h.add('bell', rod((0, 11.6, -8.5), (0, 10.8, -8.7), .2, BRASSW, 5))
def flake(at, k, m): return [box(at, (.16 * k, 2 * k, .16 * k), '#dcecfa', m @ rot(0, 0, 60 * j)) for j in range(3)]
for i in range(9): a = i * 2.4; [h.add('flakes', s_) for s_ in flake((math.cos(a) * (5.6 + .5 * (i % 3)), 9.5 + 1.25 * ((i * 5) % 11), math.sin(a) * 7.6 + 1.5), .55, rot(0, 40 * i, 20 * i))]
out['ColdDraft'] = h

# ------------------------------------------------------------------ The Thunderhead (boss): ordered for Thursday, got out on Tuesday. The hoops of the barrel are still on it
t = Asset('Thunderhead'); SP = Limb([(0, 25.5, -17), (0, 26.8, -9), (0, 30.5, 1), (0, 36.5, 11), (0, 44.0, 18.5), (0, 50.5, 23)], [8.0, 10.2, 11.4, 8.8, 5.0, 3.0], (1, 0, 0), .94, 18)
t.seg('body', (0, 30, 0)).seg('head', tuple(SP.pos(.2)), 'body').seg('jaw', (0, 20.6, -9.5), 'head').seg('tower', (0, 40, 1), 'body').seg('tailA', tuple(SP.pos(.6)), 'body').seg('tailB', tuple(SP.pos(.83)), 'tailA').seg2('fin', (8.4, 27.0, -4), 'body').seg2('tip', (23, 21.2, 4), 'fin').seg('gauge', (0, 20.4, 1), 'body').seg('rainA', (0, 20, 0), 'body').seg('rainB', (0, 20, 0), 'body')
for k_ in 'ABCD': t.seg('bolt' + k_, (0, 20, 0), 'body')
SKIN, SKINL = _t('#1c183c', '#584a90', .42), _t('#4c4080', '#a894cc')
def hide_(p, n): return mix(SKIN(p, n), SKINL(p, n), smooth(.25, .8, -n[1]) * .75)
def billow(p, n): c = mix(rgb('#4c3f7c'), rgb('#b89cc4'), .5 + .5 * n[1]); return mix(c, rgb('#ffdcb8'), smooth(.12, .75, n[1] * .75 + n[0] * .3 - n[2] * .38)) # the sun still reaches its back
def span(sg, u0, u1, n): t.add(sg, tube([tuple(SP.pos(u0 + (u1 - u0) * j / 6)) for j in range(7)], [SP.r(u0 + (u1 - u0) * j / 6) for j in range(7)], hide_, 20, n, .94, (1, 0, 0), 60))
span('body', .15, .64, 14); span('tailA', .56, .87, 10); span('tailB', .81, 1.0, 6)
# the hammer: the flat top a thunderstorm grows when it reaches the ceiling
HM = [(-29, 27.2, -16.5), (-21, 27.0, -20.5), (-10, 26.2, -24.2), (0, 25.8, -25.4), (10, 26.2, -24.2), (21, 27.0, -20.5), (29, 27.2, -16.5)]
t.add('head', blob([tube(HM, [3.4, 4.6, 5.3, 6.2, 5.3, 4.6, 3.4], hide_, 14, 22, .66, (0, 1, 0)), ball((0, 26, -16), (9.4, 8.2, 9), hide_), ball((0, 27, -9.5), (9.6, 9.2, 7), hide_), ball((28.6, 27.2, -16.6), (3.4, 3.5, 4.4), hide_), ball((-28.6, 27.2, -16.6), (3.4, 3.5, 4.4), hide_)], .72, 3400, 4, .8))
q_ = random.Random(7); AP = [(x, 29.6 + 1.1 * math.cos(x * .09) + q_.uniform(-.3, .5), -20.5 + abs(x) * .2 + q_.uniform(-.8, .8), (3.6 - .035 * abs(x)) * q_.uniform(.85, 1.15)) for x in range(-26, 27, 4)] + [(x, 32.5 + q_.uniform(-.4, .8), -15.5 + abs(x) * .12, 4.6 - .1 * abs(x)) for x in range(-15, 16, 5)]
t.add('head', puffs(AP, .62, 2500, billow, None, 1))
for q in (1, -1): # its eyes sit where nobody expects them
    c = Vector((q * 28.6, 27.3, -20.3)); m = rot(0, -q * 27, 0); t.add('head', ring(2.75, .7, SKIN, tuple(c), m @ rot(90, 0, 0), 18, 6)); t.add('head', ball(tuple(c), (2.6, 2.6, 1.2), '#e8a018', m, 2), 'g'); t.add('head', ball(tuple(c + m @ Vector((-q * .5, 0, -.95))), (.62, 2.0, .5), INKW, m, 2)); t.add('head', tube([tuple(c + m @ Vector((x, y, z))) for x, y, z in ((-q * 3.2, .7, -.8), (0, 2.3, -1.5), (q * 3.2, 3.1, -.3))], [.6, 1.35, .5], SKIN, 8, 8, .8))
    for j in range(5): u = .165 + .032 * j; p, r_ = SP.pos(u), SP.r(u); t.add('head' if j < 2 else 'body', tube([p + Vector((q * r_ * math.cos(b) * 1.03, r_ * .94 * math.sin(b) * 1.03, .8 * math.cos(b * 1.5))) for b in [math.radians(d) for d in (24, 6, -14, -34)]], [.1, .42, .42, .1], '#e0901c', 5, 8, .6), 'g') # gills: one can see the lightning inside
def jag(n, wd, z0, z1, y0, y1, L, col): # a row of teeth on a bow
    F_ = []
    for i in range(n):
        a = lambda k: math.pi * (k - .5 * n) / n; P = lambda k, y, e=1: Vector((math.sin(a(k)) * wd * e, y, z0 + (z1 - z0) * math.cos(a(k)) * e)); p, q__, m_ = P(i + .06, y0), P(i + .94, y0), P(i + .5, y1, .97); bk = P(i + .5, y0, .82); F_ += outward([[p, q__, m_], [p, bk, m_], [q__, bk, m_], [p, q__, bk]], (p + q__ + m_ + bk) / 4)
    return _shape(F_, col)
t.add('head', blob([ball((0, 21.4, -15.5), (10.9, 3.9, 8.2), '#240c30')], .6, 500, 1)); t.add('head', jag(9, 11.2, -13.5, -24.6, 22.4, 17.0, 1, _t('#c8a890', '#fff0d8')))
JG = [(math.sin(a) * 11.6, 17.6 - .6 * math.cos(a), -12.6 - 11.0 * math.cos(a)) for a in [math.radians(-96 + 24 * j) for j in range(9)]]
t.add('jaw', tube(JG, [1.6] + [2.4] * 7 + [1.6], hide_, 10, 20, .85)); t.add('jaw', blob([ball((0, 16.6, -11.8), (11.0, 2.6, 9.4), hide_), ball((0, 18.4, -7.0), (9.4, 4.0, 5.6), hide_)], .6, 800, 3)); t.add('jaw', jag(8, 11.0, -12.6, -22.6, 18.4, 22.8, 1, _t('#c8a890', '#fff0d8'))); t.add('jaw', ball((0, 18.6, -14.0), (6.4, 1.4, 6.6), _t('#7c2048', '#e06888'), None, 2))
# the tower: a thundercloud grows upwards, and leans with the wind
TW = []
for x, z0, z1, y0, y1, r0, r1 in ((0, 1, 8.5, 40, 55.8, 7.4, 6.4), (-9, -1, 4.5, 38, 47.4, 6.4, 5.2), (8.6, 1, 7, 38, 50.2, 6.4, 5.2), (2.5, -7, -5, 38, 43.8, 6.4, 4.8), (-3, 9, 13, 41, 50.5, 6, 4.8)): # turrets of different heights: neither a hat nor a mushroom
    n = 4 if y1 > 52 else 3
    for i in range(n): u = i / (n - 1); r_ = r0 + (r1 - r0) * u; a = i * 2.2 + x; TW += [(x, y0 + (y1 - y0) * u, z0 + (z1 - z0) * u, r_), (x + math.sin(a) * r_ * .62, y0 + (y1 - y0) * u + r_ * .3, z0 + (z1 - z0) * u - math.cos(a) * r_ * .62, r_ * .62), (x - math.sin(a) * r_ * .66, y0 + (y1 - y0) * u + .8, z0 + (z1 - z0) * u + math.cos(a) * r_ * .5, r_ * .58)]
t.add('tower', puffs(TW, .78, 5000, billow, None, 1))
BK = []
for i in range(9): # and it goes on down the back
    u = .16 + .4 * i / 8; p, r_ = SP.pos(u), SP.r(u); BK += [(p.x + math.sin(a) * r_ * .9, p.y + math.cos(a) * r_ * .86, p.z - .3, r_ * .36 * q_.uniform(.8, 1.2)) for a in [math.radians(d + 12 * (i % 2)) for d in (-58, -30, 24, 50)]]
t.add('body', puffs([b_ for b_ in BK], .74, 3000, billow, None, 1)); t.add('tailA', puffs([(SP.pos(u).x + math.sin(a) * SP.r(u) * .72, SP.pos(u).y + math.cos(a) * SP.r(u) * .8, SP.pos(u).z, SP.r(u) * .48) for i, u in enumerate((.6, .67, .74, .8)) for a in [math.radians(d) for d in (-42, 0, 42)]], .6, 1300, billow, None, 1))
t.add('tailB', tube([(0, 47.5, 20.5), (0, 54, 25.0), (0, 62.5, 32.5)], [3.6, 4.6, .15], hide_, 14, 12, .3, (1, 0, 0))); t.add('tailB', tube([(0, 51, 21.5), (0, 45, 28.5), (0, 38, 34.5)], [3.6, 3.7, .15], hide_, 14, 11, .3, (1, 0, 0)))
for q, sg in ((1, 'R'), (-1, 'L')):
    FN = Limb([(q * 7.5, 27.4, -4.5), (q * 15, 25.0, -1.5), (q * 24, 20.8, 4.0), (q * 33, 17.2, 11), (q * 39, 15.6, 18)], [5.4, 5.8, 4.7, 3.0, .15], (0, 1, 0), .27, 14)
    for s_, u0, u1, n in (('fin', 0, .56, 9), ('tip', .5, 1, 8)): t.add(s_ + sg, tube([tuple(FN.pos(u0 + (u1 - u0) * j / 6)) for j in range(7)], [FN.r(u0 + (u1 - u0) * j / 6) for j in range(7)], hide_, 14, n, .27, (0, 1, 0), 60))
    t.segs['tip' + sg]['pivot'] = tuple(FN.pos(.53))
    for j in range(12): # rain runs off its fins
        u = .16 + .068 * j; p = FN.pos(u) + Vector((-q * .4, -1.0, FN.r(u) * .8)); L = q_.uniform(4.5, 9); t.add(('fin' if u < .52 else 'tip') + sg, tube([p, p + Vector((-q * .3, -L * .5, .8)), p + Vector((-q * .6, -L, 1.7))], [.15, .32, .05], RAINC, 4, 3))
for i in range(58): # the curtain of rain under it
    a, k = i * 2.39996, math.sqrt((i + .5) / 58); x, z = math.cos(a) * k * 10.5, math.sin(a) * k * 15 + 1; top = 21.5 + .12 * max(0, z) ** 1.35 - .03 * x * x * .5; L = q_.uniform(6, 12.5); t.add('rainA' if i % 2 else 'rainB', tube([(x, top, z), (x, top - L * .5, z + .9), (x, top - L, z + 1.8)], [.16, .34, .05], RAINC, 4, 3))
for k_, x, z, ex, ez, w_ in (('A', 5.5, -6, 9, -9, 3.0), ('B', -6, -3, -11, -4, 2.6), ('C', 4.5, 9, 8, 13, 2.4), ('D', -4, 8, -7, 13, 2.7)): t.segs['bolt' + k_]['pivot'] = (x, 21, z); t.add('bolt' + k_, bolt((x, 23.0 + (3 if z > 0 else 0), z), (ex, .1, ez), w_, BOLTC, 3, (1, 0, .35), .8), 'g')
for u, tilt, r1 in ((.36, 5, 1.05), (.55, -4, 1.06)): # what is left of the barrel
    p, r_ = SP.pos(u), SP.r(u); d = SP.pos(u + .02) - SP.pos(u - .02); m = turn_to(d, (1, 0, 0)) @ rot(tilt, 0, tilt); t.add('body', lathe([(r_ * r1, -1.0), (r_ * r1 + .45, -1.0), (r_ * r1 + .45, 1.0), (r_ * r1, 1.0), (r_ * r1, -1.0)][:4], COPPER, 32, tuple(p), m, 30)); adds(t, 'body', [ball(tuple(p + m @ Vector((math.cos(a) * (r_ * r1 + .5), s_ * .55, math.sin(a) * (r_ * r1 + .5)))), .3, BRASSW, None, 1) for a in [j / 12 * math.tau for j in range(12)] for s_ in (1, -1)])
t.segs['gauge'].update(pivot=(-17.5, 24, -20.5), parent='head'); t.add('gauge', tube([(-17.5, 25, -20.5), (-17.5, 21.6, -20.5), (-17.3, 20.4, -20.6)], [.75, .75, .75], COPPER, 9, 5, 1, V3)); [t.add('gauge', lathe([(.02, -.35), (1.1, -.35), (1.1, .35), (.02, .35)], COPPERD, 10, (-17.5, y, -20.5), None, 30)) for y in (23.2, 20.4)]; adds(t, 'gauge', gauge((-17.5, 17.2, -20.9), 2.9, rot(-4, 8, 0), 118, COPPER, 20)) # nobody managed to read it off in time
out['Thunderhead'] = t
finish(out, dict(RainbowsEnd=19, ColdDraft=26, Thunderhead=62), sys.argv, BG)
