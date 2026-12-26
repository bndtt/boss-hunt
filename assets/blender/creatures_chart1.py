"""Off the Map, the first three.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_chart1.py [-- look back Topogopher]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from chart_kit import *
from chart_kit import _shape, _n
out = {}
BG = (.62, .60, .55)

# ------------------------------------------------------------------ Topogopher: comes up wherever a hill is missing on the map, and brings the hill
a = Asset('Topogopher')
L = contours((0, 0, .4), 5.6, 5.1, 4.9, 6, 5, 30, .15, lambda t: 1 - .5 * t ** .8); HC = [MOSSD, MOSS, MOSSL, OCHRE, TERRA, OX]
for i, k in enumerate('ABCDEF'):
    a.seg('ring' + k, (0, 0, 0)); O, y0, y1 = L[i]; a.add('ring' + k, steps_([(O, y0 - (.6 if i else 0), y1)], [HC[i]], .2, GOLD))
a.seg('body', (0, 4.4, .4)).seg('head', (0, 7.2, .2), 'body').seg('jaw', (0, 6.7, -1.2), 'head').seg2('ear', (1.15, 9.0, .5), 'head').seg2('paw', (2.0, 5.6, -.6), 'body').seg('flag', (3.7, 2.6, -.9), 'ringC')
FUR, BEL, SNT = ('#5a2c18', '#c07440'), ('#b08050', '#f4d8a4'), ('#94583c', '#e8b080')
a.add('body', engraved(on_lathe([(2.0, 2.6), (2.15, 4.6), (2.1, 6.2), (1.5, 7.3)], (0, 0, .5)), 14, 11, lambda i, j: BEL if i in (12, 13, 0, 1) else FUR, INKP, shade(.5, .36, .34)))
a.add('head', blob([ball((0, 8.0, .1), (1.85, 1.65, 1.75), t_(FUR)), ball((0, 7.55, -1.15), (1.15, .85, .9), t_(SNT)), ball((1.1, 7.25, -.7), (1.05, .95, .95), t_(BEL)), ball((-1.1, 7.25, -.7), (1.05, .95, .95), t_(BEL))], .14, 760, 3))
a.add('head', ball((0, 7.95, -2.05), (.36, .27, .25), INK, None, 2)); a.add('jaw', blob([ball((0, 6.55, -.85), (.85, .45, .75), t_(BEL)), ball((0, 6.6, -.2), (.95, .5, .8), t_(BEL))], .12, 150, 1))
for q in (1, -1):
    sg = 'R' if q > 0 else 'L'
    a.add('head', box((q * .33, 6.62, -1.75), (.6, 1.25, .26), t_(PARCHL), rot(-6, 0, 0), .08)) # the reason nobody lends it a pencil
    a.add('head', ball((q * .98, 8.35, -1.35), (.3, .34, .22), INK, rot(0, -q * 30, 0), 2)); a.add('head', ball((q * .93, 8.48, -1.54), .1, '#ffffff', None, 1), 'g')
    for d in (-.25, .1, .42): a.add('head', tube([(q * 1.3, 7.5 + d * .5, -1.35), (q * 2.2, 7.6 + d, -1.6), (q * 3.0, 7.45 + d * 1.7, -1.5)], [.05, .045, .015], t_(PARCHL), 3, 3, 1, V3))
    a.add('ear' + sg, ball((q * 1.35, 9.4, .5), (.62, .66, .3), t_(FUR), rot(0, 0, -q * 25), 2)); a.add('ear' + sg, ball((q * 1.35, 9.38, .3), (.4, .42, .2), t_(ROSE), rot(0, 0, -q * 25), 1))
    a.add('paw' + sg, tube([(q * 1.8, 5.8, -.3), (q * 2.7, 5.6, -1.3), (q * 2.35, 5.15, -2.3)], [.75, .62, .6], t_(FUR), 8, 5, 1))
    for d in (-.42, 0, .42): a.add('paw' + sg, tube([(q * 2.3 + d, 5.2, -2.5), (q * 2.3 + d * 1.2, 5.05, -3.1), (q * 2.3 + d * 1.25, 4.6, -3.35)], [.2, .19, .03], t_(PARCHL), 5, 4))
a.add('flag', tube([(3.7, 2.2, -.9), (3.8, 7.0, -1.0)], [.1, .08], t_(GOLD), 5, 1, 1, V3)); a.add('flag', plate([(0, 0), (0, 1.7), (2.3, .95)], .1, t_(OX), None, (3.8, 5.2, -1.0))); a.add('flag', ball((3.8, 7.1, -1.0), .2, t_(GOLD), None, 1))
out['Topogopher'] = a

# ------------------------------------------------------------------ Globetrotter: a dung beetle with higher aims
b = Asset('Globetrotter').seg('globe', (0, 5.2, 0)).seg('body', (0, 11.4, .6)).seg('head', (0, 12.9, -2.6), 'body').seg2('feel', (.9, 13.6, -3.7), 'head').seg2('shell', (.9, 14.6, -1.3), 'body')
R0, C0 = 5.2, Vector((0, 5.2, 0)); gl = on_lathe([(math.cos(math.radians(d)) * R0 if abs(d) < 90 else .02, math.sin(math.radians(d)) * R0) for d in range(-90, 91, 15)], tuple(C0), rot(0, 0, 90))
b.add('globe', engraved(gl, 24, 11, lambda i, j: TEAL if j not in (0, 10) else PARCH, ('#5cb8ac', '#c8f0dc'), lambda u, v: .17 if .05 < v < .95 else 0, inside=tuple(C0)))
for i in range(6): t_0 = i / 6 * math.tau; b.add('globe', tube([C0 + Vector((math.cos(s) * R0 * 1.004, math.sin(s) * math.cos(t_0) * R0 * 1.004, math.sin(s) * math.sin(t_0) * R0 * 1.004)) for s in [math.radians(14 + 152 * k / 8) for k in range(9)]], [.075] * 3, t_(('#5cb8ac', '#c8f0dc')), 3, 9, 1, tuple(Vector((0, -math.sin(t_0), math.cos(t_0)))), 80))
for i, (d, r, cs, sx) in enumerate((((.15, .35, -1), 2.5, [MOSS, OCHRE], 1.25), ((-.6, -.6, -.7), 1.7, [OCHRE, OX], 1), ((.45, -.75, -.45), 1.5, [ROSE, PARCH], 1.1), ((-.2, .55, .85), 2.3, [MOSSL, TERRA], 1.2), ((.45, -.35, .85), 1.8, [ROSE, OX], 1), ((-.5, -.8, .35), 1.6, [MOSS, OCHRE], 1), ((-.75, .35, -.5), 1.1, [PARCH], 1), ((.75, .5, .4), 1.2, [OCHRE], 1), ((.62, .1, -.8), .8, [MOSSL], 1))):
    b.add('globe', country(on_ball(C0, R0, d, i * 1.3), coast(i + 11, r, 22, .34, sx), cs, .09, .17, INKP, 1.5, .52)[0]); [b.add('globe', s) for s in country(on_ball(C0, R0, d, i * 1.3), coast(i + 11, r, 22, .34, sx), cs, .09, .17, INKP, 1.5, .52)[1:]]
for q in (1, -1): b.add('globe', lathe([(1.0, -.12), (1.05, .14), (.45, .3), (.42, .7), (.02, .8)], t_(GOLD), 10, (q * 5.1, 5.2, 0), rot(0, 0, -q * 90), 30))
BUG, WING, BRS = ('#2c1230', '#7c4470'), OX, GOLD; mb = rot(24, 0, 0); at_ = lambda x, y, z: tuple(Vector((0, 12.6, .4)) + mb @ Vector((x, y, z)))
b.add('body', ball(at_(0, -.35, .6), (2.75, 1.55, 3.5), t_(BUG), mb, 3)); b.add('body', blob([ball(at_(0, .35, -2.0), (2.45, 1.5, 1.55), t_(OXD)), ball(at_(0, -.2, -2.4), (2.0, 1.2, 1.3), t_(BUG))], .18, 420, 2)); b.add('body', tube([at_(-2.35, .3, -2.9), at_(0, 1.15, -3.45), at_(2.35, .3, -2.9)], [.12, .2, .12], t_(BRS), 5, 10))
sh = lambda u, v: Vector(at_(math.sin(math.radians(4 + 92 * u)) * 2.95 * (math.sin(math.pi * min(1, .14 + .8 * v)) ** .55), .35 + math.cos(math.radians(4 + 92 * u)) * 1.75 * (math.sin(math.pi * min(1, .14 + .8 * v)) ** .6), -1.1 + 5.3 * v))
wr = engraved(swap(sh), 9, 5, WING, GOLD, lambda u, v: .22 * min(1, 6 * u, 6 * (1 - u)), False, at_(0, -1, 1), None, 70); both2(b, 'body', ball(at_(0, 0, 0), .01, INK, None, 1)); b.add('shellR', wr); b.add('shellL', mirror(wr))
b.add('head', blob([ball((0, 13.3, -3.1), (1.65, 1.0, 1.25), t_(BUG)), ball((0, 12.95, -4.0), (1.75, .5, .95), t_(OXD))], .13, 420, 2)) # its shovel
for i in range(5): an = math.radians(-60 + 30 * i); p = Vector((math.sin(an) * 1.75, 12.9, -4.05 - math.cos(an) * .75)); b.add('head', tube([p, p + Vector((math.sin(an) * .75, .12, -math.cos(an) * .6))], [.34, .04], t_(OXD), 5, 1, .5))
for q in (1, -1):
    sg = 'R' if q > 0 else 'L'; b.add('head', ball((q * 1.25, 13.95, -3.7), (.52, .56, .45), '#f0c878', None, 2)); b.add('head', ball((q * 1.33, 14.0, -4.06), (.24, .32, .16), INK, None, 1)); b.add('head', ball((q * 1.24, 14.15, -4.2), .08, '#ffffff', None, 1), 'g')
    b.add('feel' + sg, tube([(q * .9, 13.6, -3.8), (q * 2.2, 14.9, -4.6), (q * 3.0, 15.9, -4.5)], [.14, .11, .11], t_(OXD), 5, 5))
    for k in range(3): d = Vector((q * (.35 + .5 * k), 1.0 - .22 * k, -.15)).normalized(); b.add('feel' + sg, tube([(q * 3.0, 15.9, -4.5), Vector((q * 3.0, 15.9, -4.5)) + d * .8, Vector((q * 3.0, 15.9, -4.5)) + d * 1.55], [.1, .27, .16], t_(GOLD), 5, 3, .6))
for i, (K, z0, fz, hx) in enumerate((('A', -1.7, -3.3, 2.5), ('B', .2, .1, 3.5), ('C', 1.9, 3.1, 2.7))):
    foot = Vector((hx * .86, 0, fz)); foot = C0 + Vector((foot.x, math.sqrt(max(1, 5.35 ** 2 - foot.x ** 2 - foot.z ** 2)), foot.z)); hip = Vector((1.8, 11.9 - .35 * (i - 1), z0)); knee = Vector((hx + 1.7, 12.7 - .5 * (i == 2), (z0 + fz) / 2 + (-.5, 0, .7)[i])); b.seg2('leg' + K, tuple(hip))
    for sh_ in (tube([hip, knee], [.55, .42], t_(BUG), 7, 2, 1, V3), ball(tuple(knee), .5, t_(GOLD), None, 1), tube([knee, knee.lerp(foot, .5) + Vector((.35, 0, 0)), foot], [.42, .46, .16], t_(BUG), 7, 4, 1, V3), *[tube([knee.lerp(foot, f), knee.lerp(foot, f) + Vector((.85, .1, 0))], [.26, .03], t_(GOLD), 4, 1, 1, V3) for f in (.35, .62)]): both(b, 'leg' + K, sh_) if False else b.add2('leg' + K, sh_)
out['Globetrotter'] = b

# ------------------------------------------------------------------ Frillseeker: opens its compass and runs, whatever it says
f = Asset('Frillseeker').seg('body', (0, 7.2, .6)).seg('head', (0, 13.6, -2.0), 'body').seg('jaw', (0, 13.4, -2.9), 'head').seg('tailA', (0, 6.6, 1.8), 'body').seg('tailB', (0, 6.4, 6.6), 'tailA').seg('tailC', (0, 9.4, 10.6), 'tailB').seg2('leg', (1.35, 7.2, .7)).seg2('shin', (2.5, 4.4, -1.6), 'leg').seg2('arm', (1.5, 11.0, -1.4), 'body').seg2('hand', (2.7, 8.9, -2.6), 'arm')
SKN, SKB = AQUA, PARCHL; F0 = Vector((0, 13.3, -1.4)); mf = rot(6, 0, 0)
BL = Limb([(0, 5.6, 1.9), (0, 7.2, 1.0), (0, 9.4, -.3), (0, 11.4, -1.2), (0, 13.6, -1.8)], [1.3, 1.85, 1.75, 1.45, 1.0], (1, 0, 0))
f.add('body', engraved(on_limb(BL, 0, 1), 14, 11, lambda i, j: SKB if i in (6, 7) or i in (5, 8) else SKN, TEALD, lambda u, v: .4 * max(0, 1 - (abs(u - .02 if u < .5 else 1.02 - u) / .3) ** 2)))
TLm = Limb([(0, 6.8, 1.2), (0, 6.0, 3.6), (0, 6.2, 6.6), (0, 8.4, 9.8), (0, 12.2, 11.6), (0, 15.6, 11.0)], [1.5, 1.15, .9, .66, .42, .08], (1, 0, 0))
for sg, u0, u1, nv in (('tailA', 0, .42, 7), ('tailB', .4, .72, 6), ('tailC', .7, 1, 6)): f.add(sg, engraved(on_limb(TLm, u0, u1), 9, nv, lambda i, j: SKN, OX, lambda u, v: .5))
f.add('head', blob([ball((0, 14.1, -2.6), (1.45, 1.15, 1.5), t_(SKN)), ball((0, 13.95, -4.3), (1.1, .72, 1.5), t_(SKN)), ball((0, 14.05, -5.4), (.75, .5, .6), t_(SKN)), ball((.95, 14.7, -3.0), (.6, .55, .8), t_(SKN)), ball((-.95, 14.7, -3.0), (.6, .55, .8), t_(SKN))], .13, 700, 3))
f.add('jaw', blob([ball((0, 13.1, -3.9), (1.02, .42, 1.6), t_(SKB)), ball((0, 13.2, -2.7), (1.1, .5, .9), t_(SKB))], .12, 220, 2)); f.add('jaw', tube([(0, 13.45, -2.8), (0, 13.5, -4.2), (0, 13.42, -5.2)], [.6, .55, .3], t_(ROSE), 6, 4, .3, (1, 0, 0)))
for q in (1, -1): f.add('head', ball((q * .34, 14.35, -5.8), (.12, .1, .1), INK, None, 1))
for q in (1, -1): # goggles: it has been into the wind before
    m = rot(0, -q * 38, 0); c = Vector((q * 1.18, 14.85, -3.75)); f.add('head', lathe([(.02, -.3), (.86, -.3), (.92, .18), (.74, .3), (.7, .14), (.02, .1)], t_(GOLD), 14, tuple(c), m @ rot(-90, 0, 0), 30)); f.add('head', ball(tuple(c + m @ Vector((0, 0, -.12))), (.68, .68, .2), lambda p, n: mix(rgb('#0c3c50'), rgb('#6ce0d0'), .5 + .9 * (n[1])), m, 2), 'c'); f.add('head', plate([(-.3, .1), (-.05, .42), (.1, .3), (-.12, -.05)], .06, '#f4fff8', m, tuple(c + m @ Vector((0, .05, -.36)))))
f.add('head', tube([(-.42, 15.0, -4.2), (0, 15.05, -4.35), (.42, 15.0, -4.2)], [.16] * 3, t_(GOLD), 5, 2)); f.add('head', tube([(-1.75, 14.75, -3.3), (-1.55, 14.75, -1.8), (0, 14.95, -1.15), (1.55, 14.75, -1.8), (1.75, 14.75, -3.3)], [.26] * 5, t_(OXD), 5, 12, .45))
for i in range(8): # the frill: a compass rose in eight pieces
    A0 = i * 45; nm = 'fr' + 'ABCDEFGH'[i]; r1 = 8.2 if i % 2 == 0 else 7.2; at0 = lambda ang, r, z=0.0: F0 + mf @ Vector((math.sin(math.radians(ang)) * r, math.cos(math.radians(ang)) * r, z)); f.seg(nm, tuple(at0(A0, 1.3)), 'body')
    lo, hi = -22.5, 22.5; N = 6; E = [at0(A0 + lo + 45 * k / N, 1.2, .1) for k in range(N + 1)]; r_ = lambda k: 4.9 + .55 * (1 - abs(2 * k / N - 1)) - (.35 if k in (0, N) else 0); O = [at0(A0 + lo + 45 * k / N, r_(k), .75 + .12 * (k % 2)) for k in range(N + 1)]; W0 = [at0(A0 + lo + 45 * k / N, r_(k) + .42, .72 + .12 * (k % 2)) for k in range(N + 1)]
    front = lambda G: face_(G, mf); back_ = lambda G: [[p + mf @ Vector((0, 0, .12)) for p in g][::-1] for g in front(G)]; Q1 = [[E[k], E[k + 1], O[k + 1], O[k]] for k in range(N)]; Q2 = [[O[k], O[k + 1], W0[k + 1], W0[k]] for k in range(N)]
    f.add(nm, _shape(front([q_ for k, q_ in enumerate(Q1) if k % 2]) + back_(Q1), t_(OX, .2, .3))); f.add(nm, _shape(front([q_ for k, q_ in enumerate(Q1) if not k % 2]), t_(OXD, .2, .3))); f.add(nm, _shape(front(Q2) + back_(Q2), t_(PARCHL, .2, .2)))
    T, C = at0(A0, r1, -.1), at0(A0, 1.25, -1.0); c1, c2 = (GOLD, ('#6c3410', '#c08030')) if i % 2 == 0 else (('#5cb0a8', '#c0f0dc'), TEAL); w_ = 1.95 if i % 2 == 0 else 1.75
    for s, cc in ((1, c1), (-1, c2)): Q = at0(A0 + s * 26, w_ * 1.12, -.05); f.add(nm, _shape(front([[T, C, Q]]) + [[p + mf @ Vector((0, 0, .5)) for p in g][::-1] for g in front([[T, at0(A0, 1.25, -.5), Q]])], t_(cc, .25, .3)))
f.add('body', ring(1.45, .3, t_(GOLD), tuple(F0 + Vector((0, 0, -.35))), mf @ rot(90, 0, 0), 16, 5))
for q in (1, -1):
    sg = 'R' if q > 0 else 'L'
    TH = Limb([(q * 1.2, 7.6, .8), (q * 2.2, 6.2, -.3), (q * 2.5, 4.4, -1.6)], [1.45, 1.2, .72], V3); SHN = Limb([(q * 2.5, 4.6, -1.6), (q * 2.45, 2.8, .2), (q * 2.3, 1.0, .9)], [.72, .62, .42], V3)
    f.add('leg' + sg, engraved(on_limb(TH, 0, 1), 9, 6, SKN, TEALD, shade(.5 + .25 * q, .5, .3))); f.add('shin' + sg, engraved(on_limb(SHN, 0, 1), 8, 6, SKN, TEALD, shade(.5 + .25 * q, .5, .3)))
    f.add('shin' + sg, ball((q * 2.3, .75, .7), (.55, .6, .6), t_(SKN), None, 1))
    for a_ in (-34, -8, 20): d = Vector((math.sin(math.radians(a_ * q)) , 0, -math.cos(math.radians(a_)))); p = Vector((q * 2.3, .5, .4)); f.add('shin' + sg, tube([p, p + d * 1.5 + Vector((0, .15, 0)), p + d * 2.7 + Vector((0, -.22, 0))], [.36, .3, .2], t_(SKN), 6, 4)); f.add('shin' + sg, tube([p + d * 2.6 + Vector((0, -.15, 0)), p + d * 3.3 + Vector((0, -.4, 0))], [.17, .02], t_(OXD), 4, 1))
    f.add('arm' + sg, tube([(q * 1.3, 11.2, -1.2), (q * 2.3, 10.2, -1.6), (q * 2.7, 8.9, -2.6)], [.62, .5, .42], t_(SKN), 8, 5, 1, V3)); f.add('hand' + sg, tube([(q * 2.7, 9.0, -2.5), (q * 2.6, 8.7, -3.8), (q * 2.5, 9.0, -4.6)], [.42, .34, .3], t_(SKN), 7, 4))
    for d in (-.5, 0, .5): f.add('hand' + sg, tube([(q * 2.5, 9.0, -4.5), (q * 2.5 + d * .8, 9.1, -5.1), (q * 2.5 + d, 8.7, -5.6)], [.17, .15, .03], t_(SKN), 5, 3))
resize(f, ['head', 'jaw'], 1.22, (0, 13.4, -1.6), (0, 13.4, -1.7))
out['Frillseeker'] = f
finish(out, dict(Topogopher=10, Globetrotter=17, Frillseeker=21), sys.argv, BG)
