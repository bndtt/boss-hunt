"""Thistledown Moor's two strongest and its boss.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_moor2.py [-- look back PlaidEagle]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from moor_kit import *
from moor_kit import _t
from circus_kit import resize
out = {}
BG = (.62, .64, .66)

# ------------------------------------------------------------------ Moohair: a hill of long red wool with a cow somewhere inside. The pompoms were not her idea
c = Asset('Moohair').seg('body', (0, 10.0, 1)).seg('head', (0, 11.4, -5.6), 'body').seg('jaw', (0, 8.6, -9.6), 'head').seg('fringe', (0, 13.6, -8.6), 'head').seg2('ear', (2.2, 12.4, -7.6), 'head').seg2('pom', (9.6, 17.6, -9.6), 'head').seg('bib', (0, 9.2, -5.2), 'body').seg('rump', (0, 11.6, 7.4), 'body').seg('tail', (0, 12.6, 7.9), 'body')
for k_, y in (('A', 14.0), ('B', 12.0), ('C', 9.0)): c.seg2('hair' + k_, (3.0, y, 1), 'body')
for F_, z in (('F', -3.2), ('B', 5.2)): c.seg2('leg' + F_, (2.6, 8.0, z)).seg2('shin' + F_, (2.75, 4.2, z + (-.5 if F_ == 'F' else .8)), 'leg' + F_)
GING, GINL, GIND, MUZZ, HORN = ('#96380c', '#f48c3c'), ('#b0580c', '#fcb458'), ('#66200c', '#bc5424'), ('#a86c5c', '#f8ccb0'), ('#a88c64', '#fcf0d4')
G3 = [GING, GINL, GIND, GING, GINL]; q_ = random.Random(3)
c.add('body', blob([ball((0, 10.4, -2.6), (3.9, 4.3, 3.9), t_(GIND)), ball((0, 10.3, 2.0), (4.2, 4.3, 5.0), t_(GIND)), ball((0, 10.7, 5.4), (3.8, 4.1, 3.0), t_(GIND))], .36, 620, 3))
hw = lambda z: 4.35 * math.sqrt(max(.05, 1 - ((z - 1.2) / 8.6) ** 2)) # half as wide as the cow at z
for q, sg in ((1, 'R'), (-1, 'L')):
    for k_, n, ya, xa, yb, xb, r in (('C', 12, 10.2, .92, 1.5, 1.12, .95), ('B', 12, 12.8, .72, 5.6, 1.3, .92), ('A', 12, 14.9, .1, 10.0, 1.2, .9)):
        for i in range(n):
            z = -5.2 + 12.4 * (i + (.5 if k_ == 'B' else .1)) / (n - .4); w_ = hw(z); L = q_.uniform(-.5, .7); c.add('hair' + k_ + sg, lock((q * xa * w_, ya, z * .96), (q * (xb * w_ + .25), yb + L, z * 1.03 + q_.uniform(-.5, .5)), r, G3[(i * 2 + 'CBA'.index(k_)) % 5], (q * (1.1 if k_ != 'A' else 1.5), .5 if k_ != 'C' else 0, 0), 5, 4, .55, None, .12))
for i in range(9): a = (i / 8 - .5) * 2.5; c.add('rump', lock((math.sin(a) * 2.6, 13.6 - abs(a) * .8, 6.6 + math.cos(a) * 1.2), (math.sin(a) * 4.3, 3.0 + .8 * (i % 2), 7.0 + math.cos(a) * 2.6), .95, G3[i % 5], (math.sin(a), .6, 1.2), 5, 4, .55))
for i in range(9): a = (i / 8 - .5) * 2.3; c.add('bib', lock((math.sin(a) * 2.6, 11.0, -4.6 - math.cos(a) * 1.0), (math.sin(a) * 3.6, 2.6 + .7 * (i % 2), -5.4 - math.cos(a) * 2.2), .92, G3[(i + 1) % 5], (math.sin(a), 0, -1.0), 5, 4, .55))
c.add('tail', tube([(0, 13.4, 7.6), (0, 14.0, 9.4), (0, 11.0, 11.0), (0, 8.0, 10.9)], [.5, .42, .36, .4], t_(GIND), 6, 9, 1, (1, 0, 0))); adds(c, 'tail', tassel((0, 8.2, 10.9), 4.2, .85, GINL, (0, -1, .1), 7, MUST))
c.add('head', blob([ball((0, 12.2, -7.4), (2.5, 2.4, 2.4), t_(GING)), ball((0, 10.6, -9.2), (2.0, 1.9, 1.9), t_(GING)), ball((0, 9.6, -10.7), (2.05, 1.5, 1.35), t_(MUZZ)), ball((0, 11.6, -5.4), (2.6, 2.7, 2.2), t_(GIND))], .22, 900, 3)); c.add('head', tube([(-1.5, 9.0, -11.6), (0, 8.72, -12.05), (1.5, 9.0, -11.6)], [.07, .12, .07], INKM, 4, 6))
c.add('jaw', blob([ball((0, 8.4, -10.3), (1.5, .85, 1.4), t_(MUZZ)), ball((0, 8.6, -8.8), (1.4, 1.0, 1.3), t_(GING))], .16, 220, 2)); c.add('jaw', strand([(.9, 8.7, -11.3), (2.2, 8.4, -12.3), (3.0, 7.2, -12.2), (2.7, 5.8, -12.6)], .2, MOSSL, 5, 10)); c.add('jaw', strand([(.7, 8.7, -11.4), (1.6, 8.0, -12.7), (1.7, 6.8, -12.9)], .18, HEATHL, 5, 8)) # breakfast
HN = Limb([(1.3, 13.6, -7.4), (4.2, 13.7, -8.2), (7.4, 14.3, -9.3), (9.2, 16.2, -9.8), (9.7, 18.2, -9.5)], [1.0, .95, .8, .6, .3], V3)
for q, sg in ((1, 'R'), (-1, 'L')):
    hs = tube([HN.pos(j / 8) for j in range(9)], [HN.r(j / 8) for j in range(9)], lambda p, n: mix(t_(HORN)(p, n), t_(PEAT)(p, n), smooth(7.6, 9.6, abs(p[0]))), 9, 13, 1, V3); c.add('head', hs if q > 0 else mirror(hs)); c.add('pom' + sg, pom((q * 9.75, 18.9, -9.5), 1.55, (MUST, CREAM) if q > 0 else (HEATH, HEATHL), 3 + q, 3, .1))
    c.add('head', ball((q * .95, 9.95, -11.75), (.32, .42, .25), INKM, rot(0, 0, -q * 24), 2)); c.add('head', ball((q * 1.75, 11.75, -9.35), (.34, .4, .3), INKM, None, 2)); c.add('head', ball((q * 1.85, 11.9, -9.62), .1, '#ffffff', None, 1), 'g')
    c.add('ear' + sg, tube([(q * 2.0, 12.6, -7.5), (q * 3.8, 12.2, -7.9), (q * 5.4, 11.2, -8.1)], [.5, .95, .12], t_(GING), 7, 5, .45, V3)); [c.add('ear' + sg, lock((q * (3.0 + .8 * j), 12.3 - .3 * j, -8.1), (q * (3.3 + .95 * j), 9.4 - .2 * j, -8.4), .42, G3[j + 1], (0, 0, -.2), 4, 3)) for j in range(3)]
    for F_, z in (('F', -3.2), ('B', 5.2)):
        zk = z + (-.5 if F_ == 'F' else .8); c.add('leg' + F_ + sg, tube([(q * 2.5, 9.0, z), (q * 2.7, 6.4, (z + zk) / 2), (q * 2.75, 4.2, zk)], [1.7, 1.4, 1.1], t_(GIND), 9, 4, 1, V3)); c.add('shin' + F_ + sg, tube([(q * 2.75, 4.6, zk), (q * 2.8, 2.4, z + .1), (q * 2.8, 1.1, z)], [1.1, .95, 1.1], t_(GIND), 9, 4, 1, V3))
        for d in (.55, -.55): c.add('shin' + F_ + sg, lathe([(.02, 0), (.78, 0), (.72, .7), (.5, 1.5), (.02, 1.6)], t_(CHAR), 8, (q * 2.8 + d, 0, z - .35), None, 30))
        for j in range(5): a = j / 5 * math.tau + .3; c.add('shin' + F_ + sg, lock((q * 2.8 + math.sin(a) * .8, 2.9, z - math.cos(a) * .8), (q * 2.8 + math.sin(a) * 1.5, .7, z - .2 - math.cos(a) * 1.6), .6, G3[j], (math.sin(a) * .4, 0, -math.cos(a) * .4), 4, 3))
for i in range(11): # she has never seen where she is going
    x = (i / 10 - .5) * 2; c.add('fringe', lock((x * 1.5, 14.5 - abs(x) * .5, -7.0 - .4 * (i % 2)), (x * 2.7, 9.9 + 1.1 * abs(x) + .5 * (i % 2), -11.3 + 1.7 * abs(x)), .62, G3[(i * 2) % 5], (x * .5, 1.0, -1.7 + .3 * (i % 2)), 5, 5, .6))
out['Moohair'] = c

# ------------------------------------------------------------------ Plaid Eagle: wears the whole moor round its shoulders, pinned with one brooch
e = Asset('PlaidEagle').seg('body', (0, 12.6, 0)).seg('head', (0, 17.4, -1.6), 'body').seg('jaw', (0, 18.6, -4.0), 'head').seg2('wing', (2.0, 16.2, -.4), 'body').seg2('tip', (9.6, 19.6, -.4), 'wing').seg('kilt', (0, 9.2, 2.2), 'body').seg2('talon', (1.7, 10.4, -.6), 'body').seg2('claw', (1.9, 6.6, -2.6), 'talon')
SE = [(RUST, 1.5), (CREAM, .35), (RUST, .75), (TEALD, 1.5), (MUST, .35), (TEALD, .75)]; TAWN, TAWNL = ('#5c2c18', '#b8703c'), ('#8c5418', '#eca84c')
BE = Limb([(0, 8.3, 2.3), (0, 10.3, 1.4), (0, 13.0, .2), (0, 15.6, -.8), (0, 17.6, -1.6), (0, 18.6, -2.0)], [1.5, 2.6, 3.2, 2.9, 1.9, 1.7], (1, 0, 0))
e.add('body', knit(on_limb(BE, 0, .93), 13, 9, lambda i, j: (PEAT, TAWN, TAWN, TAWNL)[(i * 5 + j * 3) % 4] if j < 6 else TAWNL, .32)) # its feathers are stitches
e.add('head', blob([ball((0, 19.3, -2.6), (1.75, 1.6, 1.9), t_(TAWNL)), ball((0, 18.0, -1.9), (1.7, 1.5, 1.6), t_(TAWNL)), ball((0, 19.1, -4.0), (1.05, 1.0, .9), t_(TAWNL)), ball((0, 20.1, -2.1), (1.25, .5, 1.5), t_(MUST))], .15, 520, 3))
for i in range(15): a = i / 15 * math.tau; e.add('head', lock((math.sin(a) * 1.3, 18.7 - .5 * (i % 2), -1.7 - math.cos(a) * 1.2), (math.sin(a) * 3.5, 15.2 + .7 * (i % 2) + .5 * math.cos(a), -1.3 - math.cos(a) * 3.3), .72, (MUST, TAWNL, TAWN)[i % 3], (math.sin(a) * .5, 0, -math.cos(a) * .5), 5, 3, .5))
e.add('head', tube([(0, 19.3, -4.2), (0, 19.42, -5.5), (0, 18.7, -6.7), (0, 17.2, -6.9)], [.9, .72, .44, .04], lambda p, n: mix(t_(MUST)(p, n), t_(CHAR)(p, n), smooth(-6.0, -6.9, p[2])), 9, 9, 1.1, (1, 0, 0))); e.add('jaw', tube([(0, 18.6, -4.2), (0, 18.4, -5.4), (0, 18.1, -6.1)], [.66, .5, .1], t_(MUST), 7, 5, .7, (1, 0, 0)))
MW = [(0, 15.8, -.5), (0, 12, 0)]
LEAD = catmull([(1.2, 16.4, -1.2), (5.6, 19.4, -1.5), (9.8, 20.2, -.7), (13.6, 21.6, .3), (17.2, 24.4, 1.8)], 48)
def wing(u, v): # v = 1 along the front edge, 0 where the cloth hangs down
    x = max(0, min(1, u)) * 48; i = min(int(x), 47); p = LEAD[i].lerp(LEAD[i + 1], x - i); L = lerp_list([7.2, 8.8, 9.4, 7.6, 3.2], u) * (1 + .05 * math.cos(u * 40)); d = Vector((-.05 + .42 * u, -.92 + .2 * u, .40 + .1 * u)).normalized(); f = (1 - v); return p + d * L * f + Vector((.1, .2, -1)).normalized() * (.75 * math.sin(u * 21) * f ** 1.2 * (1 - .5 * u) - 1.1 * math.sin(math.pi * f) * .8)
def feather(p0, p1, w, sett, up, bend, n=4): # one cut from the cloth
    p0, p1, up, b = Vector(p0), Vector(p1), Vector(up).normalized(), Vector(bend); s = (p1 - p0).cross(up).normalized(); return tartan(lambda u, v: p0.lerp(p1, v) + b * 4 * v * (1 - v) + s * (u - .5) * w * (1 if v < .62 else max(.12, 1 - ((v - .62) / .38) ** 1.6 * .9)) + up * .16 * w * (1 - (2 * u - 1) ** 2), sett, [(sett[0][0], 1), (sett[1][0], .3)], 1, n, False, .16, None, tuple(up), 1.0)
for q, sg in ((1, 'R'), (-1, 'L')):
    M = (lambda s_: s_) if q > 0 else mirror
    for seg_, u0, u1, ru in (('wing', 0, .53, 2), ('tip', .5, 1, 2)): e.add(seg_ + sg, M(tartan(lambda u, v, a=u0, b=u1: wing(a + (b - a) * u, v), SE, SE, ru, 2, False, .2, None, (0, .1, -1), 1.0))); e.add(seg_ + sg, M(strand([wing(u0 + (u1 - u0) * j / 5, 1) for j in range(6)], .5, RUST, 6, 14, .1, 2, V3, False)))
    for seg_, us in (('wing', [.03 + .06 * k for k in range(9)]), ('tip', [.55 + .055 * k for k in range(6)])): adds(e, seg_ + sg, [M(x) for x in fringe([wing(u, .01) for u in us], (.12, -1, .3), 1.7, .19, [CREAM, RUST])])
    for k in range(5): u = .99 - .075 * k; p = wing(u, .62 - .06 * k); a = math.radians(66 - 21 * k); d = Vector((math.cos(a), math.sin(a) * .95, .28)); e.add('tip' + sg, M(feather(p - d * 1.2, p + d * (6.4 - .35 * k), 1.55, [(RUST, 1), (CREAM, .3), (RUST, 1)] if k % 2 else [(TEALD, 1), (MUST, .3), (TEALD, 1)], (.1, .1, -1), (0, -.35, .3))))
    e.add('body', M(tartan(lambda u, v: Vector((3.3, 16.6 - 1.9 * u, .5 - .6 * u)).lerp(Vector((.15, 14.6 - 1.1 * u, -3.5)), v) + Vector((.6, .55, -2.6)) * 4 * v * (1 - v) * .8, SE[:4], SE, 1, 1, False, .18, None, (.4, .3, -1), .8))) # the plaid runs over its shoulders to the brooch
    p = Vector((q * 1.42, 19.75, -3.75)); m = rot(0, -q * 48, 0); e.add('head', ball(tuple(p), (.5, .46, .36), '#f0a81c', m, 2)); e.add('head', ball(tuple(p + m @ Vector((0, 0, -.25))), (.22, .26, .18), INKM, m, 1)); e.add('head', ball(tuple(p + m @ Vector((.1, .14, -.42))), .08, '#ffffff', None, 1), 'g'); e.add('head', tube([(q * .6, 19.75, -4.85), (q * 1.45, 20.3, -4.1), (q * 2.15, 20.75, -2.7)], [.2, .46, .14], t_(TAWN), 6, 5, .7))
    TL = Limb([(q * 1.5, 11.2, -.3), (q * 1.9, 9.0, -2.0), (q * 1.9, 6.7, -2.6)], [1.9, 1.55, .8], (1, 0, 0)); e.add('talon' + sg, knit(on_limb(TL, 0, 1), 8, 4, lambda i, j: MUST if j == 3 else HEATHD if (i + j) % 2 else HEATH, .24, fine=False)) # long socks, with a turnover
    e.add('claw' + sg, tube([(q * 1.9, 7.0, -2.5), (q * 1.95, 5.8, -3.2)], [.5, .6], t_(MUST), 7, 2, 1, (1, 0, 0)))
    for dx, dz, L in ((.95, -1, 2.3), (0, -1.15, 2.6), (-.95, -1, 2.3), (.1, 1, 1.7)): b = Vector((q * 1.95, 5.7, -3.2)); d = Vector((dx, -.35, dz)).normalized(); e.add('claw' + sg, tube([b, b + d * L * .6 + Vector((0, .25, 0)), b + d * L + Vector((0, -.4, 0))], [.4, .36, .3], t_(MUST), 6, 4)); t_0 = b + d * L + Vector((0, -.35, 0)); e.add('claw' + sg, tube([t_0 - d * .2, t_0 + d * .6 + Vector((0, -.35, 0)), t_0 + d * .65 + Vector((0, -1.25, 0))], [.32, .24, .03], t_(CHAR), 6, 4))
def kilt(u, v): # a fan of pleats
    k = u * 9; f = k - math.floor(k) if u < 1 else 1.0; o = .75 * (f / .7 if f < .7 else (1 - f) / .3); a = math.radians(-58 + 116 * u); r = 1.0 + 7.2 * (1 - v); return Vector((0, 9.4, 2.0)) + Vector((math.sin(a) * r, -math.cos(a) * r * .93 + .0, 1.4 + (1 - v) * 2.6 + .5 * abs(math.sin(a)) * r * .3)) + Vector((0, .15, -1)) * o * (1 - v * .7)
e.add('kilt', tartan(kilt, [(TEALD, .7), (RUST, .3)], [(TEALD, .5), (CREAM, .16), (TEALD, .5), (RUST, .6), (MUST, .16), (RUST, .6), (TEALD, .5)], 9, 1, False, .2, None, (0, 0, -1), 1.2)); adds(e, 'kilt', fringe([kilt(u / 17, 0) for u in range(18)], (0, -1, .3), .9, .16, [CREAM]))
PB_ = Vector((0, 14.1, -4.0)); mb = rot(-8, 0, 0); e.add('body', ring(1.15, .27, t_(SILVER, .34, .2), tuple(PB_), mb @ rot(90, 0, 0), 18, 5)); e.add('body', tube([PB_ + Vector((-1.9, -1.5, -.25)), PB_ + Vector((1.9, 1.5, -.25))], [.05, .2], t_(SILVER), 6, 1, 1, V3)); [e.add('body', ball(tuple(PB_ + Vector((q * 1.1, .5, -.2))), .42, t_(HEATH), None, 2)) for q in (1, -1)]
out['PlaidEagle'] = e

# ------------------------------------------------------------------ The Loch Mess Monster: every thread that ever got lost on the moor, in one piece, and it has kept the needles
b = Asset('LochMess').seg('pool', (0, 0, 0)).seg('body', (0, 11, 8)).seg('neckA', (0, 18, -1), 'body').seg('neckB', (0, 27, -8.8), 'neckA').seg('neckC', (0, 37, -9), 'neckB').seg('head', (0, 51.5, -8.5), 'neckC').seg('jaw', (0, 50.4, -12), 'head').seg('crestA', (0, 30, -5), 'neckB').seg('crestB', (0, 40, -5), 'neckC').seg('crestC', (0, 48, -7), 'neckC').seg('humpR', (24, 0, 13)).seg('humpL', (-21, 0, 15)).seg('tail', (-33, 0, 10)).seg('tuft', (-35, 27.5, 5.5), 'tail').seg2('flip', (12, 11, -3), 'body').seg2('mitt', (22, 6, -11), 'flip').seg('horns', (0, 58.6, -9.5), 'head')
SK, SKD, SKL = ('#0e4c50', '#4cb4a0'), ('#0a3040', '#2c7c84'), ('#2c7c74', '#9ce0c0')
q_ = random.Random(12); BC, BR = Vector((0, 11.5, 8)), Vector((16.5, 13, 16)); on = lambda d, k=1.0: BC + Vector((d.x * BR.x, d.y * BR.y, d.z * BR.z)) * k
b.add('body', ball(tuple(BC), tuple(BR * .95), t_(SKD), None, 3)); MESS = [SK, SKL, SK, MOSS, SK, RUST, SKL, SK, HEATH, SK, MUST, SKL, SK, CREAM]
for i in range(34): # wound round and round, by somebody in a temper
    k = rot(q_.uniform(-90, 90), q_.uniform(0, 180), 0); a0 = q_.uniform(0, 6.28); sp = math.radians(q_.uniform(150, 270)); d = q_.uniform(-.55, .55); rr = math.sqrt(1 - d * d); P = []
    for j in range(9): w_ = k @ Vector((math.cos(a0 + sp * j / 8) * rr, d + .06 * math.sin(j * 1.7 + i), math.sin(a0 + sp * j / 8) * rr)); w_.normalize(); P.append(on(w_, .8 if j in (0, 8) else 1.0 + .035 * (i % 3)))
    if sum(p.y for p in P) / 9 < 8: continue
    b.add('body', tube(P, [1.15] + [1.5] * 7 + [1.1], t_(MESS[i % 14]), 5, 15, 1, tuple(k @ Vector((0, 1, 0))), 80))
for d0, d1, h_, col in (((-.6, .55, -.5), (-.15, .75, -.55), 7, MUST), ((.75, .45, -.2), (.5, .8, .1), 8, RUST), ((-.8, .5, .1), (-.55, .75, .5), 8, HEATH), ((.45, .5, -.72), (.8, .2, -.5), 5, CREAM)): # loops that came out
    p0, p1 = on(Vector(d0).normalized(), .95), on(Vector(d1).normalized(), .95); n_ = ((p0 + p1) / 2 - BC).normalized(); b.add('body', tube([p0, p0 + n_ * h_ * .8 + (p0 - p1) * .25, (p0 + p1) / 2 + n_ * h_ * 1.15, p1 + n_ * h_ * .7 + (p1 - p0) * .3, p1], [.75] * 5, t_(col), 5, 14, 1, (.2, .3, 1), 80))
NL = Limb([(0, 14, 1), (0, 19.5, -5), (0, 27, -9), (0, 35.5, -9.4), (0, 43, -8), (0, 49, -8.6)], [9.6, 8.6, 6.6, 5.4, 4.8, 4.4], (1, 0, 0))
BAND = {4: [MUST, SK], 5: [SK, MUST], 9: [CREAM, HEATH], 10: [HEATH, CREAM], 15: [RUST, SK], 16: [SK, RUST]}
def nk(o): return lambda i, j: BAND[j + o][i % 2] if j + o in BAND else (SK if (j + o) % 7 else SKL)
for sg, u0, u1, nv, o in (('neckA', 0, .4, 7, 0), ('neckB', .37, .7, 7, 7), ('neckC', .67, .985, 6, 13)): b.add(sg, knit(on_limb(NL, u0, u1), 12, nv, nk(o), .75))
for sg, u0, u1, tr in (('neckA', .1, .4, 1.4), ('neckB', .39, .7, 1.5), ('neckC', .69, .95, 1.35)): # the great cable down its throat
    K = [NL.pos(u0 + (u1 - u0) * j / 6) - NL.frame(u0 + (u1 - u0) * j / 6)[1] * NL.r(u0 + (u1 - u0) * j / 6) * 1.08 * (1 if NL.frame(.5)[1].z > 0 else -1) for j in range(7)]; adds(b, sg, cable(K, 2.3, 1.4, CREAM, tr, 3, 5, 14, (0, .15, -1), 1.0))
b.add('head', blob([ball((0, 55, -10), (4.9, 4.5, 5.2), t_(SK)), ball((0, 53.4, -16), (3.7, 2.5, 5.4), t_(SK)), ball((0, 53.2, -20.4), (3.5, 2.2, 2.4), t_(SK)), ball((2.5, 57.2, -12.4), (1.9, 1.5, 2.4), t_(SKD)), ball((-2.5, 57.2, -12.4), (1.9, 1.5, 2.4), t_(SKD)), ball((0, 52.4, -9), (4.3, 4.0, 4.3), t_(SK))], .42, 1500, 3))
b.add('jaw', blob([ball((0, 50.0, -13), (3.5, 1.5, 4.0), t_(SKD)), ball((0, 49.6, -18.4), (3.1, 1.2, 3.0), t_(SKD))], .4, 420, 2)); b.add('jaw', tube([(0, 51.0, -11), (0, 50.8, -15), (0, 50.6, -19.6)], [2.3, 2.4, 1.6], t_(ROSE), 8, 5, .34, (0, 1, .01)))
for q in (1, -1):
    for j in range(6): z = -21.8 + 1.9 * j; x = 1.5 + 1.75 * min(1, j / 2.2); b.add('head', lathe([(.62, .5), (.55, -.3), (.03, -1.7)], t_(CREAM), 6, (q * x, 51.9 + .06 * j, z), rot(-6, 0, -q * 8), 50))
    for j in range(4): z = -20.4 + 2.0 * j; x = 1.6 + 1.1 * min(1, j / 1.6); b.add('jaw', lathe([(.55, -.5), (.48, .3), (.03, 1.4)], t_(CREAM), 6, (q * x, 50.3, z), rot(0, 0, q * 6), 50))
    p = Vector((q * 3.75, 56.4, -13.6)); m = rot(4, -q * 52, 0); b.add('head', ball(tuple(p), (1.35, 1.25, .8), lambda p, n: mix(rgb('#d07c08'), rgb('#ffd850'), .5 + .5 * n[1]), m, 2)); b.add('head', ball(tuple(p + m @ Vector((0, 0, -.62))), (.42, 1.0, .34), INKM, m, 2)); b.add('head', tube([(q * 2.0, 57.1, -16.4), (q * 4.0, 58.5, -14.4), (q * 5.2, 57.9, -11.6)], [.6, 1.15, .4], t_(SKD), 7, 6, .75)); b.add('head', ball((q * 1.3, 55.0, -22.0), (.5, .42, .4), INKM, None, 1))
    b.add('horns', tube([(q * 2.1, 58.4, -9.6), (q * 3.0, 60.8, -9.4), (q * 4.4, 62.6, -9.2)], [.95, .7, .6], t_(SK), 8, 5, 1, V3)); b.add('horns', pom((q * 4.8, 63.6, -9.2), 1.75, (MUST, CREAM), 5 + q, 3, .12))
resize(b, ['head', 'jaw', 'horns'], 1.2, (0, 51.5, -8.5), (0, 46.8, -8.5))
NC = [RUST, MUST, HEATH, LOCHL, CREAM]; NS = [SILVER, WOODM, SILVER, MUST]
def nd(sg, u, side, tilt, L, i): # a needle stuck in from behind, knob outside
    p = NL.pos(u) + Vector((0, 0, 1.5)); d = Vector((math.sin(math.radians(side)), math.cos(math.radians(side)), tilt)).normalized(); s_ = needle(p + d * L, p - d * 2, .62, SILVER if i % 2 else ('#8c5424', '#e8b878'), NC[i % 5], 2.5, 7); adds(b, sg, s_)
for i, (sg, u, side, tilt, L) in enumerate((('crestA', .5, 74, .35, 17), ('crestA', .5, -78, .4, 18), ('crestA', .6, 60, .3, 18.5), ('crestA', .6, -62, .3, 17), ('crestB', .74, 50, .25, 18.5), ('crestB', .74, -47, .3, 19), ('crestB', .84, 36, .3, 17), ('crestB', .84, -34, .3, 17.5), ('crestC', .95, 21, .5, 15), ('crestC', .95, -19, .5, 15.5), ('crestC', .97, 1, .75, 15))): nd(sg, u, side, tilt, L, i)
ARC = lambda *P: Limb(P[0], P[1], (0, 0, 1))
HR = ARC([(11.5, .3, 15), (15, 11.5, 14.5), (23.8, 20.4, 13.5), (32.4, 11, 12), (35, .3, 11)], [5.6, 6.1, 6.3, 5.6, 4.8]); HL = ARC([(-12.5, .3, 16), (-15, 7.5, 16), (-20.5, 14.4, 15), (-26, 7.5, 13.6), (-27.5, .3, 13)], [5.6, 5.7, 5.4, 4.9, 4.4])
def hc(cs): return lambda i, j: cs[j][i % len(cs[j])] if j in cs else SK
b.add('humpR', knit(on_limb(HR, .0, 1), 11, 13, hc({2: [CREAM], 3: [CREAM, RUST], 4: [CREAM], 6: [SKL], 8: [MUST], 9: [HEATH, MUST], 10: [MUST]}), .6)); b.add('humpL', knit(on_limb(HL, .0, 1), 9, 10, hc({2: [HEATH], 3: [HEATH, CREAM], 4: [HEATH], 7: [RUST], 8: [MUST, RUST]}), .55))
adds(b, 'humpL', needle((-30, 27, 9), (-13, 6.5, 19), .62, SILVER, RUST, 2.5, 7))
TLB = ARC([(-31, .2, 11), (-32.5, 9, 10.4), (-32.5, 18, 8.4), (-34, 26, 6), (-36.6, 30.4, 4.4)], [3.7, 3.4, 2.7, 2.0, 1.3]); b.add('tail', knit(on_limb(TLB, 0, .8), 8, 9, hc({2: [CREAM], 3: [MUST], 4: [CREAM], 7: [RUST]}), .5)); b.add('tuft', tube([tuple(TLB.pos(.76 + .06 * j)) for j in range(5)], [1.9, 1.75, 1.6, 1.4, 1.2], t_(SKD), 8, 4, 1, V3)); b.add('tuft', ring(1.75, .55, t_(RUST), tuple(TLB.pos(.93)), turn_to(TLB.pos(.97) - TLB.pos(.89)), 12, 5))
DT = (TLB.pos(1) - TLB.pos(.9)).normalized(); mt = turn_to(DT)
for i in range(9): a = i / 9 * math.tau; r_ = Vector((math.cos(a), 0, math.sin(a))); b.add('tuft', lock(TLB.pos(.98), TLB.pos(1) + mt @ (r_ * (3.6 if i % 2 else 2.2)) + DT * (6.6 if i % 2 else 8.4) + Vector((0, -1.6, 0)), .95, MESS[(i * 3 + 1) % 14], mt @ r_ * 1.5, 5, 4, .8)) # frayed
def mitten(sg, q, MC, MD, AR, MI, TH, up, inner): # flippers get cold. These were found, one at a time
    b.add('flip' + sg, knit(on_limb(AR, 0, 1), 9, 5, SK, .6)); MI.flat = TH.flat = .56; tip = lambda v: .6 * min(1, 1.35 * (1.06 - v) ** .5)
    b.add('mitt' + sg, tube([MI.pos(j / 8) for j in range(9)], [MI.r(j / 8) * .95 for j in range(9)], t_(MC), 10, 10, .54, up)); b.add('mitt' + sg, knit(on_limb(MI, .17, 1), 12, 7, lambda i, j: MD if j in (1, 5) or (j == 3 and i % 2) else MC, tip)); b.add('mitt' + sg, knit(on_limb(TH, 0, 1), 7, 4, MC, tip))
    CU = Limb([MI.pos(-.0), MI.pos(.12), MI.pos(.24)], [MI.r(0) * .92, MI.r(.12) * .98, MI.r(.24) * .9], up); b.add('mitt' + sg, ribs(on_limb(CU, 0, 1), 11, 0, 1, [MD], .55, rows=2))
mitten('R', 1, RUST, CREAM, Limb([(9.5, 12.5, 0), (17, 11.6, -6), (21.6, 15.4, -10), (22.4, 20, -11)], [5.4, 4.6, 3.7, 3.2], V3), Limb([(22.3, 19, -11), (22.9, 23.5, -11.2), (23.6, 29, -11), (24.2, 34.4, -10.4), (24.5, 37.4, -10)], [3.7, 4.7, 5.4, 4.6, .5], V3), Limb([(20.2, 24.6, -11.3), (16.8, 27.4, -11.8), (15.4, 31.6, -11.8), (15.2, 33, -11.8)], [2.5, 2.4, 2.0, .4], V3), V3, -1)
mitten('L', -1, HEATH, MUST, Limb([(-9.5, 12, 0), (-16.5, 10.6, -6), (-21.4, 6.2, -11)], [5.4, 4.4, 3.5], V3), Limb([(-20.8, 7.0, -10.2), (-22.8, 4.4, -14), (-24.2, 3.1, -19), (-24.8, 2.8, -24), (-25, 2.7, -27)], [3.8, 4.8, 5.6, 4.8, .5], (0, 1, 0)), Limb([(-20.4, 3.6, -15.6), (-16.6, 3.2, -18), (-14.6, 2.6, -21.6), (-14.4, 2.6, -23)], [2.5, 2.4, 2.0, .4], (0, 1, 0)), (0, 1, 0), 1)
b.segs['flipR']['pivot'], b.segs['flipL']['pivot'], b.segs['mittR']['pivot'], b.segs['mittL']['pivot'] = (11, 12.4, -1.5), (-11, 11.8, -1.5), (22.3, 19.5, -11), (-21, 6.6, -10.6)
WV = [LOCHL, LOCH, LOCHD, LOCHL, LOCH]
for i, (rx, rz, h_, n_, w_, r_) in enumerate(((19.5, 18, 3.4, 7, 1.3, 2.2), (23.6, 21.6, 2.9, 9, 1.2, 2.2), (27.8, 24.6, 2.4, 8, 1.2, 2.1), (31.8, 27.4, 2.0, 11, .9, 1.9), (35.6, 30, 1.7, 9, .9, 1.5))): # the loch itself came along
    P = []; m_ = 44
    for j in range(m_ + 1): a = j / m_ * math.tau; k = 1 + .045 * math.sin(a * n_ + i) + .03 * math.sin(a * 3 + i * 2); P.append((math.sin(a) * rx * k, h_ + .8 * w_ * math.sin(a * n_ + i * 2.1) * .7, 6 - math.cos(a) * rz * k))
    b.add('pool', tube(P, [r_] * 9, t_(WV[i]), 5, m_, 1, (0, 1, 0), 80, 9 * math.tau, .1))
for a, h_, L, col in ((-150, 9, 10, LOCHL), (-112, 8, 9, LOCH), (150, 9, 10, LOCHL), (108, 8, 9, LOCH), (-66, 8, 9, LOCHL), (62, 8, 9, LOCH)): # waves that break
    an = math.radians(a + 180); c0 = Vector((math.sin(an) * 29, 1.6, 6 - math.cos(an) * 26)); s_ = Vector((math.cos(an), 0, math.sin(an))); o_ = Vector((math.sin(an), 0, -math.cos(an))); b.add('pool', tube([c0 - s_ * L, c0 - s_ * L * .3 + Vector((0, h_ * .75, 0)), c0 + s_ * L * .25 + Vector((0, h_, 0)) + o_ * .8, c0 + s_ * L * .55 + Vector((0, h_ * .72, 0)) + o_ * 1.4, c0 + s_ * L * .4 + Vector((0, h_ * .42, 0)) + o_ * 1.4, c0 + s_ * L * .22 + Vector((0, h_ * .58, 0)) + o_ * 1.2], [1.2, 1.9, 1.8, 1.5, 1.2, .7], t_(col), 5, 15, 1, tuple(o_), 80))
out['LochMess'] = b
finish(out, dict(Moohair=19, PlaidEagle=27, LochMess=66), sys.argv, BG)
