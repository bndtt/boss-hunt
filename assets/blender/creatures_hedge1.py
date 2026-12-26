"""The Hedge Fund's first three.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_hedge1.py [-- look back GrassHopper]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from hedge_kit import *
from hedge_kit import _t, _shape
out = {}
BG = (.62, .72, .84)

# ------------------------------------------------------------------ Grass Hopper: a piece of the croquet lawn that would rather not be mown
g = Asset('GrassHopper').seg('body', (0, 4.2, .4)).seg('head', (0, 5.0, -2.7), 'body').seg('tail', (0, 4.6, 2.2), 'body').seg2('ant', (.55, 6.5, -3.9), 'head').seg2('thigh', (1.7, 4.4, .9), 'body').seg2('shin', (3.0, 8.6, 4.4), 'thigh').seg2('armA', (1.1, 3.6, -1.9), 'body').seg2('armB', (1.2, 3.5, -.3), 'body')
# the body is a roll of lawn: mown in stripes on top, earth underneath
B0 = Limb([(0, 5.2, -3.0), (0, 5.0, -.6), (0, 4.8, 2.2), (0, 5.1, 5.4), (0, 5.8, 7.6)], [1.45, 1.8, 1.75, 1.3, .5], (1, 0, 0), 1.0, 12)
def striped(L, u0, u1, n, cap0=False, cap1=False, under=-.5):
    """A limb as rings of turf: each ring one stripe, its belly earth."""
    P, F = [], []; seg = 12
    for i in range(n):
        for u in (u0 + (u1 - u0) * i / n, u0 + (u1 - u0) * (i + .97) / n): P += [L.at(u, j, 1.0) for j in range(seg)]
        b = i * 2 * seg; c = i % 2
        for j in range(seg):
            j2 = (j + 1) % seg; q = [b + j, b + j2, b + seg + j2, b + seg + j]; mid = sum((P[k] for k in q), Vector()) / 4; d = (mid - L.pos(u0 + (u1 - u0) * (i + .5) / n)).normalized(); F.append((q, 2 if d.y < under else c))
            if i < n - 1: F.append(([b + seg + j, b + seg + j2, b + 2 * seg + j2, b + 2 * seg + j], 2 if d.y < under else c))
    if cap0: F.append((list(range(seg)), 2))
    if cap1: F.append((list(range(len(P) - seg, len(P))), 2))
    s = skin(P, F, [lambda p, n, k: LAWNL.base(p, n), lambda p, n, k: LAWND.base(p, n), lambda p, n, k: SOIL(p, n)], None, 60); ax = [B(L.pos(u0 + (u1 - u0) * k / 40)) for k in range(41)]
    mid_ = B(L.pos((u0 + u1) / 2))
    for f in s.bm.faces:
        c = f.calc_center_median(); a = mid_ if len(f.verts) > 4 else min(ax, key=lambda x: (x - c).length)
        if f.normal.dot(c - a) < 0: f.normal_flip()
    s.bm.normal_update(); return s
b1, b2 = striped(B0, .02, .52, 5, True), striped(B0, .50, .99, 6, True, True)
adds(g, 'body', [b1, leaves(b1, 90, .55, LAWNL, 1, 0, (45, 80), keep=lambda p: p[1] > 5.0)]); adds(g, 'tail', [b2, leaves(b2, 70, .5, LAWNL, 2, 0, (45, 80), keep=lambda p: p[1] > 5.2)])
g.add('tail', lathe([(.02, 0), (.16, .05), (.16, 1.7), (.02, 1.9)], CREAM, 7, (0, 5.9, 5.9), rot(14, 0, 0))); g.add('tail', _shape([[Vector((0, 7.55, 6.3)), Vector((0, 6.75, 6.12)), Vector((0, 6.95, 7.9))], [Vector((.03, 7.55, 6.3)), Vector((.03, 6.95, 7.9)), Vector((.03, 6.75, 6.12))]], CORAL)) # the hole is always where it has just been
hd = blob([ball((0, 6.0, -3.7), (1.45, 1.5, 1.35), LAWNL.base), ball((0, 4.75, -4.5), (.95, 1.35, .95), LAWNL.base), ball((0, 3.7, -4.7), (.62, .5, .6), LAWND.base)], .16, 620, 2); adds(g, 'head', [hd, leaves(hd, 46, .5, LAWNL, 3, 0, (35, 70), keep=lambda p: p[1] > 6.2)])
g.add('head', tube([(-.1, 3.75, -5.3), (1.0, 3.45, -5.75), (2.1, 3.7, -5.9)], [.09, .08, .02], GRASS, 4, 5)); g.add('head', tube([(-.5, 3.95, -5.18), (0, 3.78, -5.34), (.5, 3.95, -5.18)], [.05, .09, .05], INKG, 4, 5)) # chews a straw
for q, sg in ((1, 'R'), (-1, 'L')):
    TM = CORAL if q > 0 else BLUEF; e = Vector((q * 1.2, 6.35, -4.15)); g.add('head', ball(tuple(e), 1.02, TM, None, 2), 'c'); m = rot(0, -q * 28, 0) # croquet balls, not a pair
    g.add('head', ring(1.0, .085, CREAM, tuple(e), rot(0, 0, q * 62), 18, 4)); g.add('head', ball(tuple(e + m @ Vector((-q * .05, .06, -.86))), (.4, .52, .24), INKG, m, 2), 'c'); g.add('head', ball(tuple(e + m @ Vector((q * .1, .3, -1.05))), .13, '#ffffff', None, 1), 'g')
    g.add('ant' + sg, tube([(q * .5, 7.2, -4.1), (q * 1.0, 9.0, -4.7), (q * 2.2, 10.3, -3.6), (q * 3.2, 10.0, -2.2)], [.16, .13, .1, .02], LAWND.base, 5, 9)); g.add('head', tube([(q * .3, 3.6, -5.1), (q * .42, 3.05, -5.35), (q * .22, 2.75, -5.2)], [.16, .14, .05], LAWND.base, 5, 4))
    hipp, knee = Vector((q * 1.75, 4.5, .9)), Vector((q * 3.05, 8.9, 4.5)); foot = Vector((q * 2.75, .95, 3.1)); g.segs['thigh' + sg]['pivot'] = tuple(hipp); g.segs['shin' + sg]['pivot'] = tuple(knee)
    th = lathe([(.02, -.6), (.8, -.35), (1.18, .6), (1.12, 1.8), (.74, 3.6), (.44, 5.2), (.4, 5.9), (.02, 6.2)], BOXG.base, 10, tuple(hipp), turn_to(knee - hipp), 50); adds(g, 'thigh' + sg, clip(th, BOXG, 60, .5, 4 + q, rim=0)); g.add('thigh' + sg, ball(tuple(knee), .52, WOOD, None, 2))
    d = (foot - knee).normalized(); hm = turn_to((0, 0, 1)); g.add('shin' + sg, rod(tuple(knee), tuple(foot), .24, WOOD, 7)); g.add('shin' + sg, rod(tuple(knee + d * .5), tuple(knee + d * 2.4), .33, TM, 7)); g.add('shin' + sg, rod(tuple(knee + d * 2.9), tuple(knee + d * 3.4), .3, CREAM, 7)) # its shins are mallets
    g.add('shin' + sg, lathe([(.02, -2.3), (.88, -2.3), (.95, -2.1), (.95, 2.1), (.88, 2.3), (.02, 2.3)], WOOD, 12, tuple(foot), hm, 30)); [g.add('shin' + sg, lathe([(.94, z - .22), (1.0, z - .2), (1.0, z + .2), (.94, z + .22)], cc, 12, tuple(foot), hm, 30)) for z, cc in ((-1.75, CREAM), (-1.2, TM), (1.75, CREAM))]
    for sgm, a, b, c_ in (('armA', (1.1, 4.0, -2.0), (2.5, 3.5, -3.0), (2.7, .15, -3.4)), ('armB', (1.3, 3.9, -.5), (3.0, 3.3, -.6), (3.3, .15, -.4))):
        pt = lambda v: (q * v[0], v[1], v[2]); g.segs[sgm + sg]['pivot'] = pt(a); g.add(sgm + sg, tube([pt(a), pt(b)], [.36, .26], BOXG.base, 6, 2, 1, (0, .2, 1))); g.add(sgm + sg, ball(pt(b), .33, WOOD, None, 1)); g.add(sgm + sg, rod(pt(b), pt(c_), .17, CREAM, 6))
        for k, cc in ((.45, LEMON), (.7, CORAL)): u, v = Vector(pt(b)).lerp(Vector(pt(c_)), k - .07), Vector(pt(b)).lerp(Vector(pt(c_)), k + .07); g.add(sgm + sg, rod(tuple(u), tuple(v), .22, cc, 6))
out['GrassHopper'] = g

# ------------------------------------------------------------------ Box Jellyfish: box, and a jellyfish. Left its tub one evening and has not been down since
j = Asset('BoxJellyfish').seg('bell', (0, 10.4, 0)).seg('knob', (0, 14.0, 0), 'bell').seg('root', (0, 7.6, 0), 'bell')
CO = dict(FR=(1, -1), FL=(-1, -1), BR=(1, 1), BL=(-1, 1))
for k_, (x, z) in CO.items(): j.seg('vine' + k_, (x * 3.3, 7.8, z * 3.3), 'bell').seg('tip' + k_, (x * 3.9, 4.7, z * 3.9), 'vine' + k_)
S_ = 3.75; cube = slab((0, 10.9, 0), (S_ * 2, 6.4, S_ * 2), None, 8, .07, 0, 2, .93)
for v in cube.bm.verts: # a cushion of a roof, sides a hair hollow, as only a very good gardener gets them
    x, y, z = R(v.co); e = max(abs(x), abs(z)) / S_
    if y > 13.9: v.co = B((x, y + .75 * (1 - e * e), z))
adds(j, 'bell', clip(cube, BOXG, 560, .62, 5, rim=.5, tilt=(18, 55)))
under = slab((0, 7.75, 0), (S_ * 1.72, .5, S_ * 1.72), None, 2, 0); under.color = IVY.base; j.add('bell', under)
kn = ball((0, 15.7, 0), 1.45, BOXG.base, None, 2); adds(j, 'knob', clip(kn, BOXG, 90, .5, 6, rim=0)); j.add('knob', lathe([(.3, 13.8), (.3, 14.5), (.75, 14.6), (.75, 14.85), (.3, 14.95)], GILD, 10, (0, 0, 0), None, 30))
for q in (1, -1): # small eyes, wide apart: it has seen the palace from above and is not impressed
    j.add('bell', ball((q * 1.9, 9.6, -S_ - .02), (.44, .6, .26), INKG, None, 2), 'c'); j.add('bell', ball((q * 1.76, 9.86, -S_ - .25), .15, '#ffffff', None, 1), 'g'); j.add('bell', rose((q * 2.75, 8.75, -S_ - .05), .42, (0, .1, -1), ROSC, 2))
j.add('bell', tube([(-.5, 9.05, -S_ - .1), (0, 8.8, -S_ - .16), (.5, 9.05, -S_ - .1)], [.05, .11, .05], INKG, 5, 6))
qq = random.Random(4)
def garland(sg, pts, r, n, cols, rr, seed, out_, n_=9, start=.06, end=.96, layers=3):
    """A climbing rose without anything left to climb: a stem with leaves, roses all round it."""
    P = catmull(pts, 24); st = tube(pts, [r, r * .9, r * .8, r * .4], IVY.base, 5, n_, 1, (.3, .1, 1)); j.add(sg, st); j.add(sg, leaves(st, int(n * 7), .85, IVY, seed, 0, (20, 60), .42)); q = random.Random(seed)
    for i in range(n):
        u = start + (end - start) * i / max(1, n - 1); p = P[int(round(u * 24))]; a = i * 2.4 + seed; d = Vector((math.cos(a), .25, math.sin(a))) * .8 + Vector(out_); d.normalize(); j.add(sg, rose(p + d * r * .7, rr * 1.32 * q.uniform(.85, 1.15) * (1 - .25 * u), d, cols[i % len(cols)], layers if i % 2 == 0 else 2, q.uniform(0, 6)))
W3 = [ROSC, ROSL, ROSC, ROSW]
adds(j, 'bell', rosebush(cube, 15, .72, [ROSC, ROSL, ROSC, ROSW], 9, 3, lambda p, n: (p.y > 12.6 or abs(p.x) > 3.1 and abs(p.z) > 3.1) and p.y > 9 and (p.x + p.z * .4 > 2.2 or p.y > 14))) # one of the roses has climbed over the top
for a in range(4): # festoons from corner to corner
    m = rot(0, a * 90, 0); f_ = lambda x, y, z: tuple(m @ Vector((x, y, z))); pts = [f_(-3.5, 7.9, -4.0), f_(-1.8, 6.75, -4.25), f_(0, 6.35, -4.3), f_(1.8, 6.75, -4.25), f_(3.5, 7.9, -4.0)]
    if a % 2 == 0 or True: garland('bell', pts, .28, 7, W3 if a % 2 == 0 else [ROSL, ROSC, ROSW], .62, 10 + a, m @ Vector((0, .1, -1)), 8, .1, .9)
for k_, (x, z) in CO.items():
    c0 = Vector((x * 3.55, 8.0, z * 3.55)); j.add('vine' + k_, ball(tuple(c0), (.62, .7, .62), GILD, None, 2)); o = Vector((x, 0, z)) * .5
    for i, (dx, dz, L) in enumerate(((.5, .5, 1.0), (-1.2, .5, .74), (.5, -1.2, .82))):
        T = Vector((x * dx, 0, z * dz)); mid = Vector((x * 3.9, 4.7, z * 3.9)) + T * .8; end = Vector((x * (4.1 + dx), 8 - 7.4 * L, z * (4.1 + dz)))
        garland('vine' + k_, [tuple(c0), tuple(c0.lerp(mid, .45) + T * .5 + Vector((x * .3, 0, z * .3))), tuple(mid)], .24, 3, W3[i:] + W3[:i], .66, 20 + i * 4 + len(k_) + (x > 0) * 2 + (z > 0), o)
        garland('tip' + k_, [tuple(mid), tuple(mid.lerp(end, .5) + Vector((-x * .55, 0, z * .35))), tuple(end)], .19, 3, W3[i + 1:] + W3[:i + 1], .54, 40 + i * 4 + (x > 0) * 2 + (z > 0), o, 7, .15, 1)
        j.add('tip' + k_, lathe([(.02, -.75), (.24, -.35), (.3, 0), (.16, .3), (.02, .4)], W3[i][0], 6, tuple(end), None, 40))
j.add('root', tube([(0, 7.9, 0), (.12, 6.6, .1), (0, 5.6, 0)], [.62, .5, .6], BARK, 8, 5, 1, V3)); rb = blob([ball((0, 4.4, 0), (1.5, 1.35, 1.5), SOIL), ball((.5, 3.6, .3), (1.0, .8, 1.0), SOIL)], .18, 380, 1); j.add('root', rb)
for i in range(8): a = i / 8 * math.tau + .3; r = 1.15 + .3 * (i % 2); j.add('root', tube([(math.cos(a) * r * .8, 4.1 - .5 * (i % 3) * .6, math.sin(a) * r * .8), (math.cos(a) * r * 1.35, 3.4, math.sin(a) * r * 1.35), (math.cos(a + .5) * r * 1.0, 2.2 - .4 * (i % 3), math.sin(a + .5) * r * 1.0)], [.17, .13, .02], BARK, 4, 5))
resize(j, list(j.order), .82, (0, 0, 0), (0, 0, 0)); out['BoxJellyfish'] = j

# ------------------------------------------------------------------ Privet Detective: an anteater with a case. Somebody has been cutting corners in here
d = Asset('PrivetDetective').seg('body', (0, 6.2, 1.5)).seg('head', (0, 7.0, -3.4), 'body').seg('tongue', (0, 2.0, -10.6), 'head').seg('lens', (0, 2.6, -12.4), 'tongue').seg('cape', (0, 8.6, -3.0), 'body').seg('tail', (0, 6.6, 5.2), 'body').seg('plume', (0, 8.2, 9.6), 'tail').seg2('legF', (1.75, 5.6, -1.9)).seg2('shinF', (2.05, 3.1, -2.5), 'legF').seg2('legB', (1.7, 5.4, 3.7)).seg2('shinB', (2.0, 2.9, 3.3), 'legB')
bd = blob([ball((0, 6.6, 1.0), (2.55, 2.7, 4.3), PRIV.base), ball((0, 6.7, -1.9), (2.3, 2.5, 2.1), PRIV.base), ball((0, 6.4, 3.8), (2.35, 2.5, 2.0), PRIV.base), tube([(0, 7.0, -2.2), (0, 7.3, -3.8)], [1.9, 1.6], PRIV.base, 12, 2)], .22, 1300, 2); adds(d, 'body', clip(bd, PRIV, 210, .6, 7, rim=0, keep=lambda p: p[2] > .5))
hd = blob([tube([(0, 7.2, -3.4), (0, 7.1, -5.2), (0, 5.6, -7.6), (0, 3.6, -9.6), (0, 2.1, -11.0)], [1.6, 1.62, 1.12, .78, .56], PRIV.base, 12, 14, 1.05, (1, 0, 0))], .17, 900, 2)
adds(d, 'head', clip(hd, PRIV, 110, .5, 8, rim=0, keep=lambda p: p[1] < 6.4)); d.add('head', ball((0, 1.95, -11.15), (.52, .46, .4), INKG, None, 2), 'c')
TW, TWD, TWL, TWR = ('#8c5420', '#e4a45c'), ('#4c2818', '#94603c'), ('#c49c68', '#fff0cc'), ('#a42c28', '#f07858')
SETT = [(TW, 1.0), (TWL, .22), (TW, .5), (TWD, .8), (TWR, .2), (TWD, .8), (TW, .5)]
for q, sg in ((1, 'R'), (-1, 'L')):
    d.add('head', ball((q * 1.16, 6.3, -6.35), (.34, .42, .4), INKG, None, 2), 'c'); d.add('head', ball((q * 1.38, 6.5, -6.6), .13, '#ffffff', None, 1), 'g'); d.add('head', tube([(q * .85, 6.95, -6.75), (q * 1.4, 7.0, -6.2), (q * 1.6, 6.7, -5.6)], [.1, .2, .08], IVY.base, 5, 4))
    d.add('head', ball((q * 1.75, 7.5, -4.3), (.3, .62, .5), PRIV.base, rot(0, 0, -q * 25), 2))
    F0 = 'legF' + sg; adds(d, F0, clip(blob([ball((q * 1.7, 5.4, -1.8), (1.25, 1.7, 1.35), PRIV.base), tube([(q * 1.8, 5.0, -1.8), (q * 2.05, 3.0, -2.4)], [1.15, .92], PRIV.base, 10, 3)], .2, 380, 2), PRIV, 40, .5, 9, rim=0))
    sf = tube([(q * 2.05, 3.3, -2.45), (q * 2.05, 1.9, -2.2), (q * 2.0, .8, -2.1)], [.9, .82, .95], PRIV.base, 11, 4); adds(d, 'shinF' + sg, clip(sf, PRIV, 26, .45, 10, rim=0)); d.add('shinF' + sg, lathe([(.93, 1.0), (1.02, 1.1), (1.0, 1.75), (.9, 1.85)], CREAM, 11, (q * 2.02, 0, -2.15), None, 40)); d.add('shinF' + sg, ball((q * 2.0, .52, -2.2), (1.0, .5, 1.05), IVY.base, None, 2))
    for k in (-1, 0, 1): d.add('shinF' + sg, tube([(q * 2.0 + k * .55, .55, -2.9), (q * 2.0 + k * .6, .5, -3.6), (q * 2.0 + k * .5, .1, -3.25)], [.26, .2, .04], CREAM, 5, 5))
    adds(d, 'legB' + sg, clip(blob([ball((q * 1.6, 5.2, 3.8), (1.4, 1.95, 1.7), PRIV.base), tube([(q * 1.8, 4.6, 3.6), (q * 2.0, 2.8, 3.3)], [1.25, .9], PRIV.base, 10, 3)], .2, 400, 2), PRIV, 44, .5, 11, rim=0))
    sb = tube([(q * 2.0, 3.1, 3.3), (q * 2.05, 1.8, 3.8), (q * 2.05, .75, 3.7)], [.88, .74, .85], PRIV.base, 11, 4); adds(d, 'shinB' + sg, clip(sb, PRIV, 24, .45, 12, rim=0)); d.add('shinB' + sg, ball((q * 2.05, .45, 3.35), (.95, .46, 1.35), IVY.base, None, 2)); [d.add('shinB' + sg, ball((q * 2.05 + k * .5, .28, 2.1), (.2, .2, .32), CREAM, None, 1)) for k in (-1, 0, 1)]
CP = on_lathe([(1.75, -.5), (2.2, .8), (3.0, 2.6), (3.75, 4.6)], (0, 6.75, -3.9), rot(90, 0, 0), -128, 128, lambda a, v: 1 + .06 * v * math.cos(a * 7)); d.add('cape', tartan(CP, SETT, SETT, 3, 1, False, .22, (0, 6.75, -1), None, 1.0)) # half a coat: the other half is a hedge
CL = on_lathe([(1.5, -.9), (1.9, 0), (2.35, 1.3)], (0, 6.95, -3.9), rot(90, 0, 0), -150, 150); d.add('cape', tartan(CL, SETT[:4], [(TWD, .5), (TW, .6)], 4, 1, False, .24, (0, 6.95, -3), None, 1.0, lift=.2)); d.add('cape', ball((0, 4.95, -4.3), .36, GILD, None, 1))
# the hat: two peaks, because one cannot be too careful
HB = rot(-16, 0, 0); H0 = Vector((0, 8.45, -5.0)); HAT = on_lathe([(1.86, -.35), (1.84, .3), (1.55, 1.1), (.9, 1.65), (.05, 1.8)], tuple(H0), HB, 0, 360); d.add('head', tartan(HAT, SETT[:4], [(TW, .8), (TWD, .5), (TWL, .2), (TW, .8), (TWR, .2), (TWD, .7)], 4, 1, True, 0, tuple(H0), None, 1.0)); d.add('head', ball(tuple(H0 + HB @ Vector((0, 1.95, 0))), .34, TWR and _t(*TWR), None, 1))
for s_ in (1, -1):
    pk = on_quad((-1.5, 0, 0), (1.5, 0, 0), (1.5, 0, 0), (-1.5, 0, 0)); M_ = lambda u, v, s_=s_: H0 + HB @ Vector((math.sin((u - .5) * 2.5) * (1.8 + v * .75), -.18 - v * .42 - .3 * v * (2 * u - 1) ** 2, -s_ * math.cos((u - .5) * 2.5) * (1.74 + v * 1.25))); d.add('head', tartan(M_, SETT[:4], [(TWD, .4), (TW, .5)], 2, 1, False, .16, None, (0, 1, 0), .6))
    fl = plate([(0, 0), (.75, .3), (.95, 1.0), (.6, 1.7), (0, 1.95), (-.6, 1.7), (-.95, 1.0), (-.75, .3)], .24, _t(*TW), rot(0, 90, 0) @ rot(0, 0, 0), tuple(H0 + HB @ Vector((s_ * 1.86, -.3, 0))), .3); d.add('head', fl)
d.add('head', tube([tuple(H0 + HB @ Vector((1.7, 1.2, 0))), tuple(H0 + HB @ Vector((0, 2.05, 0))), tuple(H0 + HB @ Vector((-1.7, 1.2, 0)))], [.09, .1, .09], _t(*TWR), 5, 7))
# the tongue does the holding
tg = [(0, 2.0, -11.2), (0, 1.35, -11.9), (.42, 1.3, -12.75), (0, 1.75, -13.1), (-.42, 2.1, -12.7), (0, 2.4, -12.3), (.4, 2.75, -12.7), (0, 3.0, -13.05)]; d.add('tongue', tube(tg, [.3, .27, .25, .24, .22, .2, .17, .06], CORAL, 7, 26, 1, (.2, 1, .1)), 'c')
LC = Vector((0, 5.3, -12.75)); d.add('lens', rod((0, 3.55, -12.7), (0, .75, -12.7), .24, WOOD, 7)); d.add('lens', ball((0, .7, -12.7), .32, GILD, None, 1)); d.add('lens', rod((0, 3.4, -12.7), (0, 3.75, -12.72), .3, GILD, 7)); d.add('lens', ring(1.75, .22, GILD, tuple(LC), rot(90, 0, 0), 24, 6), 'c')
GL = lambda p, n: mix(rgb('#7cc4d8'), rgb('#e0f8f8'), smooth(-1.2, 1.4, (p[1] - LC.y) + (p[0]) * .6)); d.add('lens', lathe([(.02, -.05), (1.72, -.05), (1.72, .05), (.02, .05)], GL, 24, tuple(LC), rot(90, 0, 0), 20), 'c')
E_ = lambda r, y, th, col, mt='m', x=0, yy=0: d.add('lens', lathe([(.02, 0), (r, 0), (r, th), (.02, th)], col, 18, (LC.x + x, LC.y + yy, LC.z - y), rot(-90, 0, 0), 20), mt)
d.add('lens', ball((0, LC.y - .05, LC.z - .24), (1.42, 1.12, .3), CREAM, None, 2)); d.add('lens', ball((0, LC.y - .05, LC.z - .42), (.74, .8, .22), _t('#a85c10', '#f8b83c'), None, 2), 'c'); d.add('lens', ball((0, LC.y - .05, LC.z - .57), (.42, .5, .14), INKG, None, 2), 'c'); d.add('lens', ball((.28, LC.y + .3, LC.z - .7), .16, '#ffffff', None, 1), 'g')
d.add('lens', tube([(-1.4, LC.y + .5, LC.z - .2), (-.6, LC.y + 1.1, LC.z - .48), (.6, LC.y + 1.1, LC.z - .48), (1.4, LC.y + .5, LC.z - .2)], [.08, .17, .17, .08], IVY.base, 5, 8))
# the tail: the best hedge in the garden, cream along the edge
def TAILC(p, n): b = PRIV.base(p, n); w = .5 + .5 * math.sin(p[2] * 2.2 + p[1] * 1.1 + 1.6 * noise.noise(Vector(p) * .5)); return mix(mix(b, rgb('#1c4c28'), .75 * smooth(.6, .95, w)), rgb('#d4e094'), .8 * smooth(.3, .04, w))
def fan(O, th, n_=700, vox=.34): return blob([plate(O, th * .55, PRIV.base, rot(0, -90, 0), (0, 0, 0), 0), plate([(x * .97 + .3, y * .94 + .4) for x, y in O], th, PRIV.base, rot(0, -90, 0), (0, 0, 0), 0)], vox, n_, 3)
O1 = [(4.6, 7.9), (6.6, 9.2), (8.8, 10.4), (10.4, 10.9), (10.6, 2.6), (9.4, 1.7), (8.2, 2.1), (6.8, 3.6), (5.4, 5.2)]; O2 = [(9.4, 10.8), (11.4, 11.0), (13.6, 10.2), (15.2, 8.4), (16.0, 6.0), (15.8, 3.4), (14.8, 1.4), (13.2, .7), (11.6, .9), (10.4, 1.7), (9.4, 2.8)]
for sg, O, sd in (('tail', O1, 21), ('plume', O2, 22)):
    f_ = fan(O, 2.6); f_.color = TAILC; d.add(sg, f_); d.add(sg, leaves(f_, 210, .72, PRIV, sd, 0, (12, 45)))
    rm = [p for p in O if p[1] < 9.0 and (sg == 'plume' or p[0] < 10)]
    for k, P_ in enumerate(catmull([(0, y, z) for z, y in rm], 15)): # its lower edge hangs down in tassels
        for q in (.7, -.7): d.add(sg, lock((q, P_.y + .9, P_.z), (q * 1.15, max(.15, P_.y - 1.0), P_.z + .5), .5, CREAM if k % 2 else PRIV.tips[1], (0, 0, 0), 5, 3, .7, (1, 0, 0)))
out['PrivetDetective'] = d
finish(out, dict(GrassHopper=11, BoxJellyfish=16, PrivetDetective=17), sys.argv, BG)
