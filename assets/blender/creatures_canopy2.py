"""Drizzletop's two strongest and its boss.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_canopy2.py [-- look back TouchUp]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from canopy_kit import *
from canopy_kit import _t
from world_kit import tree_of, Look, paint, stroke
out = {}
_s = (pathlib.Path(__file__).parent / 'creatures_canopy1.py').read_text(); exec(compile(_s[_s.index('def eye('):_s.index('# ----')], 'creatures_canopy1.py', 'exec'))

# ------------------------------------------------------------------ Touch-Up Chameleon: cannot change colour. Owns a brush
b = Asset('TouchUp').seg('body', (0, 7.4, .6)).seg('head', (0, 7.8, -4.6), 'body').seg2('eye', (1.7, 9.5, -7.1), 'head').seg('tongue', (.9, 7.0, -8.6), 'head').seg('tailA', (0, 7.4, 6.6), 'body').seg('tailB', (0, 12.6, 13.2), 'tailA').seg('tailC', (0, 17.6, 8.0), 'tailB').seg('pot', (0, 11, 5.0), 'body').seg('drips', (0, 12, 0), 'body')
for F_, z in (('F', -3.6), ('B', 4.6)): b.seg2('leg' + F_, (1.5, 6.6, z))
PINKC, GREENC, WET = _t('#c0245c', '#ff8a8e'), _t('#2a7c2c', '#a4e44c'), _t('#2f9422', '#b8f84c')
SPOT = _t('#e8a020', '#ffe270')
def half(p, n): # the line where it had to stop for lunch
    k = smooth(-.5, .5, p[2] - .2 - 1.1 * math.sin(p[1] * 1.5 + .6) - .5 * math.sin(p[1] * 3.7)); c = PINKC(p, n); c = mix(c, SPOT(p, n), .85 * smooth(.45, .8, math.sin(p[2] * 1.55 + .16 * (p[1] - 7) ** 2 * .3)) * smooth(-.5, .6, n[1] + .5)); return mix(GREENC(p, n), c, k)
BD = [ball((0, 8.2, .8), (2.9, 4.1, 5.8), half), ball((0, 7.6, -3.6), (2.3, 2.9, 2.5), half), ball((0, 7.4, 5.4), (2.3, 2.7, 2.7), half)]; BODY = blob(BD, .3, 1100, 4); TR = tree_of(BODY); b.add('body', BODY)
for i in range(12): z = -4.6 + i * .95; y = R(TR.ray_cast(B((0, 30, z)), B((0, -1, 0)), 60)[0])[1]; b.add('body', lathe([(.42, -.5), (.3, .35), (.01, 1.15)], GREENC if z < .2 else SPOT, 5, (0, y, z), rot(18, 0, 0), 30))
for q in (1, -1):
    L = Look((0, 7.4, 0), q * 90); u = lambda z: q * z # look axes: a runs along z
    for y, z0, z1, w in ((10.9, -1.6, 2.4, .56), (9.4, -1.6, 4.2, .74), (7.8, -1.6, 2.0, .7), (6.2, -1.4, 3.2, .6)): b.add('body', stroke([(u(z0), y - 7.4), (u((z0 + z1) / 2), y - 7.2), (u(z1), y - 7.55)], [w * .8, w, w * .75, .06], L, TR, WET, .1, 7))
    for y, z, a, k in ((9.4, -2.6, 30, 1.3), (7.0, -4.2, -20, 1.1), (6.6, -1.4, 40, 1.1), (10.0, .2, -30, 1.0)):
        c_, s_ = math.cos(math.radians(a)), math.sin(math.radians(a)); o = [(x * k, h * k) for x, h in ((-1.1, 0), (-.5, .46), (.3, .44), (1.15, 0), (.3, -.44), (-.5, -.46))]; b.add('body', paint([(u(z) + (x * c_ - h * s_), y - 7.4 + x * s_ + h * c_) for x, h in o], L, TR, _t('#14582a', '#3c9c3c'), .13, .9)); b.add('body', stroke([(u(z) - 1.0 * k * c_, y - 7.4 - 1.0 * k * s_), (u(z) + 1.05 * k * c_, y - 7.4 + 1.05 * k * s_)], [.09, .05], L, TR, _t('#b8f060', '#eaffb0'), .19, 3))
b.add('head', blob([ball((0, 8.5, -6.2), (1.9, 1.9, 2.3), GREENC), ball((0, 7.9, -8.3), (1.35, 1.1, 1.7), GREENC), tube([(0, 9, -6.4), (0, 11.2, -5.3), (0, 12.9, -3.9)], [1.5, 1.1, .3], GREENC, 8, 5), ball((0, 7.4, -4.8), (1.7, 1.7, 1.6), GREENC)], .2, 780, 3))
b.add('head', tube([(0, 9.4, -8.6), (0, 11.4, -6.6), (0, 13.1, -4.0)], [.2, .28, .12], SPOT, 5, 6, 1, (1, 0, 0))); [b.add('head', tube([(q * 1.36, 7.7, -6.3), (q * 1.32, 7.3, -7.6), (q * .8, 7.42, -9.4), (0, 7.5, -10.02)], [.05, .1, .1, .08], INKC, 4, 8)) for q in (1, -1)]; [b.add('head', ball((q * .4, 8.35, -9.8), .11, INKC, sub=1)) for q in (1, -1)]
b.add('tongue', tube([(1.0, 7.3, -8.6), (1.35, 7.1, -9.0), (1.5, 6.6, -9.2)], [.28, .36, .3], _t('#d03468', '#ff9ab4'), 6, 4, .5))
for q, sg in ((1, 'R'), (-1, 'L')): # each eye looks where it likes
    d = Vector((q * .8, .12, -.6)).normalized(); m = turn_to(d); c = Vector((q * 1.35, 9.5, -7.0)); [b.add('eye' + sg, lathe([(r0, 0), (r1, .42), (r1 * .92, .5)], co, 12, tuple(c + d * h), m, 50)) for r0, r1, h, co in ((1.38, 1.24, 0, GREENC), (1.2, 1.02, .42, SPOT), (.98, .76, .84, GREENC))]; b.add('eye' + sg, ball(tuple(c + d * 1.2), .68, '#fff6e0', None, 2)); b.add('eye' + sg, ball(tuple(c + d * 1.6), (.4, .3, .4), INKC, m, 1)); b.add('eye' + sg, ball(tuple(c + d * 1.84 + Vector((0, .2, 0))), .12, '#ffffff', sub=1), 'g')
for F_, z, zf, co in (('F', -3.6, -5.6, GREENC), ('B', 4.6, 6.0, PINKC)):
    for q, sg in ((1, 'R'), (-1, 'L')):
        nm = 'leg' + F_ + sg; b.add(nm, tube([(q * 1.5, 6.6, z), (q * 3.5, 6.9, (z + zf) / 2), (q * 4.7, 5.2, zf), (q * 5.0, 2.8, zf), (q * 5.2, .9, zf)], [1.35, 1.2, .98, .78, .66], co, 9, 9)); b.add(nm, ball((q * 4.55, 5.8, zf), 1.0, co, None, 1))
        for dz in (-1, 1): b.add(nm, tube([(q * 5.2, 1.0, zf), (q * 5.2, .62, zf + dz * .8), (q * 5.3, .36, zf + dz * 1.7)], [.5, .52, .4], co, 7, 4)); [b.add(nm, lathe([(.15, 0), (.01, .5)], '#fff2d0', 4, (q * 5.3 + dx, .28, zf + dz * 1.98), rot(90 * dz, 0, 0), 20)) for dx in (-.22, .22)]
b.add('tailA', tube([(0, 7.4, 6.0), (0, 7.2, 9.4), (0, 9.2, 12.4), (0, 12.8, 13.2)], [2.2, 1.6, 1.24, 1.0], lambda p, n: mix(PINKC(p, n), SPOT(p, n), .85 * smooth(.4, .7, math.sin((p[2] + p[1]) * 1.3))), 10, 11, 1, (1, 0, 0))); b.add('tailB', tube([(0, 12.3, 13.12), (0, 15.8, 12.6), (0, 18.0, 10.4), (0, 17.6, 7.8)], [1.04, .9, .76, .66], lambda p, n: mix(PINKC(p, n), SPOT(p, n), .85 * smooth(.4, .7, math.sin((p[1] - p[2]) * 1.3))), 10, 9, 1, (1, 0, 0)))
P0, P1 = Vector((0, 17.72, 8.1)), Vector((0, 15.9, 5.0)); D = (Vector((0, 12.6, .2)) - P1).normalized(); m = turn_to(D); b.add('tailC', tube([tuple(P0), (0, 17.0, 6.6), tuple(P1)], [.68, .62, .6], PINKC, 8, 5, 1, (1, 0, 0))); b.add('tailC', lathe([(.6, -.3), (.9, 0), (1.0, .6), (1.1, 1.2), (.9, 1.2)], _t('#9a5a10', '#ffe07a'), 10, tuple(P1), m, 30)); b.add('tailC', lathe([(.95, 1.1), (1.5, 2.3), (1.6, 3.2)], _t('#c89c68', '#fff0cc'), 9, tuple(P1), m, 40, lambda a_, h: 1 + .1 * math.cos(a_ * 4.5))); b.add('tailC', lathe([(1.64, 3.1), (1.5, 4.0), (.9, 5.0), (.02, 6.0)], WET, 9, tuple(P1), m, 40, lambda a_, h: 1 + .1 * math.cos(a_ * 4.5)))
b.add('pot', lathe([(.02, 10.5), (1.0, 10.7), (1.7, 11.6), (1.86, 12.6), (1.66, 12.7), (1.5, 12.2), (.02, 12.2)], grain('#5a3420', '#b87c4c', 2), 12, (0, 0, 5.6), None, 35)); b.add('pot', lathe([(1.56, 12.3), (.02, 12.42)], WET, 12, (0, 0, 5.6))); [b.add('pot', tube([(math.sin(a) * 1.7, 12.7, 5.6 - math.cos(a) * 1.7), (math.sin(a) * 2.02, 12.3, 5.6 - math.cos(a) * 2.02), (math.sin(a) * 1.96, 12.3 - L_, 5.6 - math.cos(a) * 1.96)], [.3, .3, .24], WET, 5, 4)) for a, L_ in ((.6, 1.3), (-1.1, 1.8), (2.4, 1.0), (1.7, 2.1), (-2.2, 1.4))]; b.add('pot', ring(2.74, .2, LIANA, (0, 7.8, 5.4), rot(90, 0, 0) @ Matrix.Diagonal((1, 1, 1.12)), 18, 4))
for q in (1, -1): b.add('body', stroke([(q * 5.0, 2.4), (q * 4.9, .8), (q * 5.1, -.8)], [.24, .18, .3], Look((0, 7.4, 0), q * 90), TR, WET, .1, 5))
[b.add('drips', drop((x, y, z), r, WET, 6)) for x, y, z, r in ((.9, 13.4, -1.2, .26), (-1.1, 14.6, -.4, .2), (.3, 15.2, -2.0, .16))]
out['TouchUp'] = b

# ------------------------------------------------------------------ Rosette Panther: a panther's spots are called rosettes. Hers are in bloom
b = Asset('Rosette').seg('body', (0, 9.2, 1)).seg('neck', (0, 10.0, -8.2), 'body').seg('head', (0, 9.9, -12.0), 'neck').seg('jaw', (0, 8.9, -13.0), 'head').seg2('ear', (1.35, 11.4, -12.1), 'head').seg('tailA', (0, 10.2, 9.4), 'body').seg('tailB', (0, 7.0, 15.4), 'tailA').seg('tailC', (0, 9.4, 20.6), 'tailB').seg('wings', (0, 14, 0), 'body').seg('petals', (0, 9, 0))
for F_, z, k in (('F', -5.8, (2.7, 4.9, -4.0)), ('B', 6.8, (2.8, 5.2, 5.0))): b.seg2('leg' + F_, (2.2, 9.0, z)); b.seg2('shin' + F_, k, 'leg' + F_)
NIGHT, NIGHT2 = _t('#1c1244', '#6c58b4'), _t('#2c1c58', '#8a74cc'); MAG, ORA, YEL, WHI = _t('#d0186c', '#ff74b0'), _t('#e05a10', '#ffac50'), _t('#e0a010', '#fff07a'), _t('#e0b0d0', '#fff4fa')
BODY = blob([ball((0, 9.6, -5.0), (2.9, 3.2, 3.9), NIGHT), ball((0, 9.6, 1.0), (2.35, 2.5, 5.2), NIGHT), ball((0, 9.8, 6.4), (2.8, 3.0, 3.6), NIGHT), ball((0, 10.4, -7.6), (2.1, 2.2, 2.4), NIGHT), ball((1.5, 11.6, -5.2), (1.0, 1.4, 1.7), NIGHT2), ball((-1.5, 11.6, -5.2), (1.0, 1.4, 1.7), NIGHT2)], .3, 1250, 4); TR = tree_of(BODY); b.add('body', BODY)
def rosette(a, sg, L, tr, x, y, r, col, heart, turn=0, lift=.1):
    for i in range(5):
        a_ = math.radians(turn) + i / 5 * math.tau; c, s = math.cos(a_), math.sin(a_); a.add(sg, paint([(x + (h * c - w * s) * r, y + (h * s + w * c) * r) for h, w in ((.3, 0), (.52, .3), (.84, .36), (1.04, .14), (1.04, -.14), (.84, -.36), (.52, -.3))], L, tr, col, lift, .9))
    a.add(sg, paint([(x + math.cos(i / 7 * math.tau) * r * .3, y + math.sin(i / 7 * math.tau) * r * .3) for i in range(7)], L, tr, heart, lift * 1.8, .9))
for q in (1, -1):
    L = Look((0, 9.6, 0), q * 90, 14)
    for i, (z, y, r) in enumerate(((-1.7, 1.3, 1.7), (1.7, -.6, 1.5), (9.2, 1.2, 1.05))): rosette(b, 'body', L, TR, q * z, y, r, (MAG, ORA, ORA)[i], YEL, (10, 40, 20)[i], .13)
for i, (x, z, k) in enumerate(((.4, -7.2, 1.6), (-.5, -1.6, 1.4), (.6, 3.4, 1.7))): y = R(TR.ray_cast(B((x, 30, z)), B((0, -1, 0)), 60)[0])[1]; adds(b, 'body', orchid((x, y + .3, z), k, rot(-64, (25, -40, 150)[i], 0), (PINKF, ORANF, PINKF)[i], YELF))
b.add('neck', blob([tube([(0, 10.2, -7.2), (0, 10.2, -9.8), (0, 10.0, -12.0)], [2.2, 1.85, 1.6], NIGHT, 10, 5, 1, UP)], .24, 240, 3))
b.add('head', blob([ball((0, 10.0, -12.6), (2.05, 1.85, 2.0), NIGHT), ball((0, 9.3, -14.3), (1.2, .95, 1.2), NIGHT2), ball((.95, 9.5, -13.6), (.9, .8, .8), NIGHT), ball((-.95, 9.5, -13.6), (.9, .8, .8), NIGHT)], .16, 760, 3)); b.add('head', ball((0, 9.75, -15.42), (.42, .26, .2), _t('#c8286c', '#ff8ab4'), None, 1)); b.add('jaw', ball((0, 8.6, -13.9), (.9, .42, 1.2), NIGHT2, None, 2)); b.add('head', tube([(0, 9.5, -15.5), (0, 9.05, -15.42)], [.05, .05], INKC, 4, 1))
for q, sg in ((1, 'R'), (-1, 'L')):
    b.add('head', tube([(0, 9.05, -15.4), (q * .5, 8.86, -15.1), (q * 1.05, 9.1, -14.5)], [.05, .08, .04], INKC, 4, 5)); b.add('head', lathe([(.17, 0), (.01, -.8)], '#fff6e4', 5, (q * .5, 8.86, -14.98), None, 20))
    m = rot(6, -q * 30, q * -16); c = Vector((q * .98, 10.45, -14.02)); b.add('head', ball(tuple(c), (.62, .4, .3), INKC, m, 2)); b.add('head', ball(tuple(c + m @ Vector((0, 0, -.12))), (.48, .3, .24), '#8ce01c', m, 2), 'g'); b.add('head', ball(tuple(c + m @ Vector((0, 0, -.32))), (.09, .27, .08), INKC, m, 1))
    b.add('ear' + sg, ball((q * 1.5, 11.9, -12.1), (.78, .82, .3), NIGHT, rot(0, -q * 22, -q * 26), 2)); b.add('ear' + sg, ball((q * 1.5, 11.86, -12.34), (.48, .54, .16), MAG, rot(0, -q * 22, -q * 26), 1))
    LK = Look((0, 10, -12.6), q * 62, 28); rosette(b, 'head', LK, tree_of(ball((0, 10.0, -12.6), (2.05, 1.85, 2.0), NIGHT)), q * -.5, .3, .62, MAG, YEL, 20, .1)
    for F_, z, k, f in (('F', -5.8, (2.7, 4.9, -4.0), -6.6), ('B', 6.8, (2.8, 5.2, 5.0), 8.0)):
        up_ = 'leg' + F_ + sg; lo_ = 'shin' + F_ + sg; kz = k[2]; b.add(up_, blob([ball((q * 1.7, 9.3, z), (1.7, 2.7, 2.5) if F_ == 'B' else (1.6, 2.5, 2.0), NIGHT), tube([(q * 1.9, 9.4, z), (q * 2.5, 7.2, (z * 2 + kz) / 3), (q * k[0], k[1] - .2, kz)], [1.9 if F_ == 'B' else 1.6, 1.5, 1.0], NIGHT, 10, 6, 1, V3)], .26, 330, 4))
        b.add(lo_, tube([(q * k[0], k[1] + .3, kz), (q * 2.75, 3.0, kz * .45 + f * .55), (q * 2.75, 1.0, f)] if F_ == 'F' else [(q * k[0], k[1] + .3, kz), (q * 2.85, 3.6, 7.6), (q * 2.8, 1.0, f)], [1.0, .74, .72], NIGHT, 9, 6, 1, V3)); b.add(lo_, ball((q * 2.76, .74, f - .55), (1.08, .74, 1.35), NIGHT2, None, 2)); [b.add(lo_, ball((q * 2.76 + dx, .5, f - 1.65), (.32, .42, .42), NIGHT2, None, 1)) for dx in (-.62, 0, .62)]; [b.add(lo_, lathe([(.1, 0), (.01, .42)], '#fff2e0', 4, (q * 2.76 + dx, .42, f - 1.98), rot(-104, 0, 0), 20)) for dx in (-.62, 0, .62)]
        L = Look((0, 8.6, z), q * 90, 6); rosette(b, up_, L, tree_of(b.segs[up_]['mats']['m'][0]), 0, .3, 1.75 if F_ == 'B' else 1.5, (ORA, MAG)[F_ == 'B'], YEL, 30, .13)
tc = lambda p, n: mix(NIGHT(p, n), MAG(p, n), .9 * smooth(.72, .86, math.sin(p[2] * 1.5)))
b.add('tailA', tube([(0, 10.4, 8.8), (0, 9.2, 11.6), (0, 7.4, 13.8), (0, 7.0, 15.4)], [1.1, .82, .7, .66], NIGHT, 9, 8, 1, (1, 0, 0))); b.add('tailB', tube([(0, 7.0, 15.3), (0, 6.8, 17.6), (0, 7.8, 19.5), (0, 9.4, 20.6)], [.66, .6, .56, .52], NIGHT, 8, 8, 1, (1, 0, 0))); b.add('tailC', tube([(0, 9.3, 20.5), (0, 11.4, 21.2), (0, 13.2, 20.8)], [.52, .48, .4], NIGHT, 8, 5, 1, (1, 0, 0)))
adds(b, 'tailC', orchid((0, 13.7, 20.7), 2.9, rot(-34, 0, 0), PINKF, YELF, 5)); adds(b, 'tailC', orchid((0, 13.5, 20.9), 2.3, rot(-20, 180, 0), PINKF, YELF, 4)); [adds(b, 'tail' + s_, orchid(p, k, m, kd, YELF)) for s_, p, k, m, kd in (('A', (.5, 9.9, 11.0), 1.2, rot(-50, 60, 0), ORANF), ('B', (-.4, 7.7, 17.4), 1.1, rot(-60, -60, 0), PINKF))]
for i, (x, y, z, k) in enumerate(((3.0, 15.4, -3, 1), (-3.4, 14.4, 2.4, .85), (1.6, 16.4, 4.6, .8))): # hummingbird moths, that fell for it
    for q in (1, -1): b.add('wings', plate([(0, 0), (.5 * q * k, .75 * k), (1.25 * q * k, .8 * k), (1.1 * q * k, .1 * k), (.45 * q * k, -.55 * k)][::q], .06, (YEL, WHI, ORA)[i], rot(-50, 30 * i, 0), (x, y, z)))
    b.add('wings', ball((x, y, z), (.12 * k, .12 * k, .5 * k), INKC, rot(0, 30 * i, 0), 1))
[adds(b, 'petals', leaf([(x - .45, y, z), (x, y + .22, z + .1), (x + .45, y, z + .3)], .3, k, OVAL, 3, -.3, rib=0)) for x, y, z, k in ((4.6, 5.0, -4, PINKF), (-5.2, 8.6, 5, ORANF), (4.4, 11.6, 9, PINKF), (-4.6, 3.4, -9, PINKF))]
out['Rosette'] = b

# ------------------------------------------------------------------ The Hundred-Year Nap: he lay down for a moment. A forest grew on him
b = Asset('LongNap').seg('body', (0, 13, 2)).seg('head', (0, 35, -7), 'body').seg2('lid', (3.6, 39.2, -14.4), 'head').seg('jaw', (0, 33.6, -13.0), 'head').seg('bubble', (1.4, 36, -17.4), 'head').seg2('armA', (11, 32, -1), 'body').seg2('armB', (19.5, 21.5, -5.5), 'armA').seg2('claw', (18.6, 8.0, -11.5), 'armB').seg2('leg', (7.6, 12, 1)).seg('groveR', (11, 35, 4), 'body').seg('groveL', (-11, 35, 4), 'body').seg('bridge', (0, 46, 8), 'body').seg('fall', (0, 30, 12), 'body').seg('crown', (0, 44, -5), 'head').seg('flock', (0, 50, 0)).seg('rain', (0, 30, 0))
FURS, FURL, FACES, STRIPE = mossy('#5a4238', '#c8a888', ('#2c7a34', '#a8dc50'), .62, .9), _t('#a88668', '#f4dcb8'), _t('#d8b490', '#fff2d8'), _t('#3c2428', '#80584c')
LOCK = (_t('#6a4c3e', '#c4a080'), _t('#7c5a48', '#d8b896'), _t('#4a6a34', '#a4c860'))
BODY = blob([ball((0, 22, 1), (12.6, 12, 10.6), FURS), ball((0, 31, 1), (12.4, 8, 8.6), FURS), ball((0, 13.6, 2), (11, 7, 9.4), FURS), ball((0, 21, -4.4), (8.6, 10.6, 7.2), FURL)], .95, 1500, 4); TR = tree_of(BODY); b.add('body', BODY)
def locks(a, sg, tr, axis, rows, L, r, skip=None, seed=1):
    """Fur hanging in rows round a vertical axis (x, z)."""
    q = random.Random(seed)
    for k, (y, n) in enumerate(rows):
        for i in range(n):
            t = (i + .5 * (k % 2)) / n * math.tau + q.uniform(-.06, .06); d = Vector((math.sin(t), 0, -math.cos(t)))
            if skip and skip(d, y): continue
            h = tr.ray_cast(B(Vector((axis[0], y, axis[1])) + d * 40), B(-d), 60)
            if not h[0]: continue
            p = Vector(R(h[0])); l = L * q.uniform(.8, 1.2); a.add(sg, tube([tuple(p - d * r * .5 + Vector((0, l * .16, 0))), tuple(p + d * r * .55 + Vector((0, -l * .4, 0))), tuple(p + d * r * .35 + Vector((0, -l, 0)))], [r * .85, r, .05], LOCK[2] if q.random() < .24 else LOCK[(i + k) % 2], 5, 3, .55, tuple(d)))
locks(b, 'body', TR, (0, 1), ((34, 18), (29.4, 18), (24.6, 19), (19.8, 18), (15, 16)), 6.4, 1.75, lambda d, y: d.z < -.62)
for q, sg in ((1, 'R'), (-1, 'L')):
    A_ = tube([(q * 9.5, 33, 0), (q * 15.4, 29.6, -2.6), (q * 19.5, 21.5, -5.5)], [5.0, 4.3, 3.5], FURS, 11, 7); B_ = tube([(q * 19.5, 22.4, -5.4), (q * 20.4, 14.6, -8.6), (q * 18.6, 7.6, -11.8)], [3.6, 3.3, 2.7], FURS, 11, 6); b.add('armA' + sg, A_); b.add('armB' + sg, B_); locks(b, 'armA' + sg, tree_of(A_), (q * 16, -3), ((30, 8), (26, 9)), 5.4, 1.4, None, 5); locks(b, 'armB' + sg, tree_of(B_), (q * 20, -8), ((20.4, 9), (16.4, 9), (12.4, 9)), 5.4, 1.3, None, 7)
    b.add('claw' + sg, ball((q * 18.5, 6.8, -12.2), (3.0, 2.5, 2.8), FURS, None, 2)); [b.add('claw' + sg, tube([(q * 18.5 + dx, 6.6, -13.6), (q * 18.5 + dx * 1.15, 5.4, -16.6), (q * 18.5 + dx * 1.15, 2.4, -17.4), (q * 18.5 + dx * 1.05, .1, -15.4)], [1.05, .98, .72, .06], _t('#b8987c', '#fff4dc'), 7, 8, 1, (1, 0, 0))) for dx in (-1.9, 0, 1.9)]
    L_ = tube([(q * 7.4, 14, 1), (q * 8.8, 7, -1.4), (q * 9.2, 2.2, -2.2)], [6.0, 4.7, 3.9], FURS, 11, 6, 1, V3); b.add('leg' + sg, L_); locks(b, 'leg' + sg, tree_of(L_), (q * 8.6, -1), ((9.6, 10), (6.4, 10)), 4.6, 1.3, None, 9); b.add('leg' + sg, ball((q * 9.3, 1.9, -3.6), (3.7, 1.9, 4.2), FURS, None, 2)); [b.add('leg' + sg, tube([(q * 9.3 + dx, 1.7, -6.6), (q * 9.3 + dx * 1.1, 1.9, -8.6), (q * 9.3 + dx * 1.1, .2, -10.2)], [.9, .8, .06], _t('#b8987c', '#fff4dc'), 6, 5, 1, (1, 0, 0))) for dx in (-2, 0, 2)]
H = [ball((0, 38, -6.6), (9.2, 8.6, 7.6), FURS), ball((0, 37.4, -10.4), (7.4, 6.6, 5.0), FACES), ball((0, 35.4, -13.6), (3.4, 2.6, 2.7), FACES)]; HEAD = blob(H, .6, 1500, 3); b.add('head', HEAD); TH = tree_of(HEAD)
b.add('head', ball((0, 36.9, -16.0), (1.9, 1.25, .9), INKC, None, 2)); b.add('head', ball((.5, 37.4, -16.7), (.5, .24, .16), '#8a7c98', None, 1))
b.add('head', stroke([(-4.6, -3.2), (-2.6, -4.7), (0, -5.0), (2.6, -4.7), (4.6, -3.2)], [.1, .3, .34, .3, .1], Look((0, 38.6, -10), 0), TH, INKC, .16, 12)); b.add('jaw', ball((0, 33.4, -12.9), (2.6, .7, 1.8), FACES, None, 2))
for q, sg in ((1, 'R'), (-1, 'L')):
    L = Look((0, 38, -10), q * 22); b.add('head', stroke([(q * .3, 1.7), (q * 3.2, .9), (q * 6.2, -2.2), (q * 7.4, -5.6)], [1.1, 2.3, 1.9, .5], L, TH, STRIPE, .16, 9)); c = Vector((q * 3.5, 38.9, -14.5)); m = rot(0, -q * 24, 0)
    b.add('head', ball(tuple(c), (1.7, 1.7, .9), '#fff6dc', m, 2)); b.add('head', ball(tuple(c + m @ Vector((0, -.1, -.74))), (.95, 1.0, .3), '#e08a10', m, 1)); b.add('head', ball(tuple(c + m @ Vector((0, -.1, -.95))), (.44, .56, .2), INKC, m, 1))
    b.add('lid' + sg, ball(tuple(c + m @ Vector((0, .1, -.1))), (2.05, 1.95, 1.3), _t('#5a3a38', '#a07868'), m, 2)); b.add('lid' + sg, tube([tuple(c + m @ Vector((x, y, z))) for x, y, z in ((-1.75, -.1, -.86), (-.9, -.8, -1.3), (0, -1.05, -1.4), (.9, -.8, -1.3), (1.75, -.1, -.86))], [.14, .24, .26, .24, .14], INKC, 5, 8)); [b.add('lid' + sg, tube([tuple(c + m @ Vector((x, -.8, -1.32))), tuple(c + m @ Vector((x * 1.5, -1.7, -1.7)))], [.16, .04], INKC, 4, 1)) for x in (-1, 0, 1)]
b.add('bubble', ball((2.6, 35.6, -18.2), 1.9, '#b8ecff', None, 2), 't'); b.add('bubble', ball((3.3, 36.6, -19.5), (.4, .3, .1), '#ffffff', None, 1), 'g')
def crown(a, sg, at, k, seed, col, leaves, n=9):
    """Umbrella crown: a cushion of blossom with giant leaves standing out all round."""
    q = random.Random(seed); at = Vector(at)
    for i, (x, y, z, r) in enumerate(((0, .2, 0, 1), (.62, -.12, .3, .62), (-.6, -.1, -.24, .66), (.05, -.06, -.62, .56))): a.add(sg, ball(tuple(at + Vector((x, y, z)) * k), (r * k * .92, r * k * .44, r * k * .88), col[i % 2], None, 2, 40))
    for i in range(n): t = i / n * math.tau + q.uniform(-.2, .2); d = Vector((math.cos(t), 0, math.sin(t))); r = k * q.uniform(1.2, 1.5); adds(a, sg, leaf([tuple(at + d * k * .55 + Vector((0, .06 * k, 0))), tuple(at + d * r * .8 + Vector((0, .2 * k, 0))), tuple(at + d * r + Vector((0, -.2 * k, 0)))], .3 * k, leaves[i % len(leaves)], OVAL, 4, .2, th=.1))
# an ipe in full pink on one shoulder, a golden one on the other: seen against all that green
CPINK, CGOLD = (_t('#b8286c', '#ff94c0'), _t('#d04488', '#ffb0d0')), (_t('#c87c0c', '#ffd84c'), _t('#d89418', '#ffe678'))
b.add('groveR', tube([(9.6, 32.6, 3), (12.6, 40, 4), (15.4, 45.6, 3.6), (17.6, 51, 3)], [2.6, 1.7, 1.3, 1.0], BARKM, 8, 8, 1, V3)); [b.add('groveR', tube([(12, 39, 4), (12 + dx, 35.6, 4 + dz), (12 + dx * 1.5, 31.4, 3.6 + dz * 1.4)], [1.0, .8, .4], BARKM, 6, 4, 1, V3)) for dx, dz in ((2.6, -1.6), (-1.6, -2.4), (.6, 3))]; crown(b, 'groveR', (18.2, 51.6, 3), 8.2, 2, CGOLD, (LIME, DEEP, LIME))
b.add('groveL', tube([(-9.6, 32.6, 3), (-13.4, 41, 4), (-15.6, 49, 3.6), (-18.4, 57, 3)], [2.8, 1.9, 1.45, 1.1], BARKM, 8, 8, 1, V3)); [b.add('groveL', tube([(-12.6, 39, 4), (-12.6 + dx, 35.6, 4 + dz), (-12.6 + dx * 1.5, 31.4, 3.6 + dz * 1.4)], [1.1, .85, .4], BARKM, 6, 4, 1, V3)) for dx, dz in ((-2.8, -1.4), (1.6, -2.6), (-.4, 3))]; crown(b, 'groveL', (-19, 57.4, 3), 9.0, 5, CPINK, (DEEP, LIME, TEALL), 10)
# somebody has moved in: a hut round the left trunk, a bridge to the right one
b.add('groveL', lathe([(4.0, 0), (4.1, .7), (.02, .7)], PLANK, 9, (-14.8, 45.0, 3.8), None, 30)); b.add('groveL', lathe([(2.7, .7), (2.6, 4.2), (.02, 4.2)], PLANK, 9, (-14.8, 45.0, 3.8), None, 30)); b.add('groveL', lathe([(4.0, 3.7), (3.6, 4.4), (.4, 7.4), (.02, 7.4)], LIME[1], 9, (-14.8, 45.0, 3.8), None, 24, lambda a_, h: 1 + (.1 if h < 4 else 0) * math.cos(a_ * 4.5))); b.add('groveL', box((-14.4, 47.6, 1.24), (1.5, 2.0, .3), '#dc780c', rot(0, -8, 0)), 'g'); b.add('groveL', box((-12.4, 47.8, 2.6), (.3, 1.4, 1.2), '#dc780c', rot(0, 20, 0)), 'g')
BR = [Vector((-11.0 + 25.4 * i / 14, 45.8 - 2.6 * math.sin(i / 14 * math.pi) + .6 * i / 14, 5.4)) for i in range(15)]; [b.add('bridge', box(tuple(p), (1.36, .26, 2.4), PLANK, rot(0, 0, (7 - i) * -2.6))) for i, p in enumerate(BR)]; [b.add('bridge', tube([tuple(p + Vector((0, 1.7, dz))) for p in BR[::2]], [.16] * 8, ROPEC, 4, 12)) for dz in (-1.2, 1.2)]; [b.add('bridge', tube([tuple(BR[i] + Vector((0, 0, dz))), tuple(BR[i] + Vector((0, 1.7, dz)))], [.1, .1], ROPEC, 3, 1, 1, V3)) for i in range(0, 15, 2) for dz in (-1.2, 1.2)]
for x, w, zz in ((3.6, 2.4, 9.6), (-4.6, 1.5, 9.4)): # the rain he caught runs off his back
    P_ = [Vector(p) for p in ((x, 37.6, 5.4), (x, 36.8, zz + .4), (x * 1.05, 30, zz + 2.2), (x * 1.1, 18, zz + 3.8), (x * 1.15, 3, zz + 4.4))]; adds(b, 'fall', leaf([tuple(p) for p in P_], w, (_t('#3cb8e0', '#c8f6ff'), _t('#58ccec', '#e8fdff'), _t('#2a98c8', '#8ce0f8'), '#ffffff'), [.7, .85, .9, 1, 1.15, 1.2], 9, .1, (0, .6, 1), sweep=0, rib=.12)); [b.add('fall', ball((x * 1.15 + math.cos(i * 1.3) * w, 1.0 + .4 * (i % 2), zz + 4.6 + math.sin(i * 1.3) * 1.2), 1.1, '#f0feff', None, 1)) for i in range(5)]
for i, (a, k) in enumerate(((-60, 1.5), (-20, 1.8), (24, 1.5), (62, 1.7))): d = Vector((math.sin(math.radians(a)), .9, -.2)).normalized(); adds(b, 'crown', leaf([tuple(Vector((0, 44.6, -5)) + d * 1), tuple(Vector((0, 44.4, -5)) + d * 4.4 + Vector((0, .6, 0))), tuple(Vector((0, 43.4, -5)) + d * 7.6 + Vector((d.x * 1.6, -1, 0)))], k, (LIME, DEEP, TEALL, LIME)[i], OVAL, 5, .2, (0, .4, -1)))
adds(b, 'crown', orchid((3.8, 45.6, -9.6), 4.0, rot(-24, -20, 10), PINKF, YELF, 5)); adds(b, 'crown', orchid((-1.4, 46.4, -9.8), 2.8, rot(-26, 14, -14), ORANF, PLUMF, 4))
for i, (x, y, z, k) in enumerate(((14.6, 37.4, -3.6, 2.6), (-15.0, 37.0, -3.8, 2.4), (-8.4, 38.6, -3.4, 2.0))): adds(b, 'body', orchid((x, y - 1.2, z), k, rot(-40, (-26, 24, 10)[i], 0), (PINKF, ORANF, PLUMF)[i], YELF, 4))
[adds(b, 'body', bromeliad(p, 4.6, LIME, PINKF, 9, i, 3)) for i, p in enumerate(((13.4, 35.6, 3.4), (-14.2, 35.4, 2.8)))]
[b.add(sg, liana([(x, y, z), (x + 1, (y + y2) / 2, z - .6), (x - .3, y2, z)], .2, None, 4, 5)) for sg, x, y, z, y2 in (('groveR', 23.4, 50, .4, 38), ('groveR', 13.6, 50, -1.6, 43), ('groveL', -25.6, 55.6, 0, 41), ('groveL', -13.4, 55.4, -2.6, 51))]
for i in range(6): # parrots, that take turns waking him
    a = i / 6 * math.tau; c = Vector((math.cos(a) * 17, 51 + 2 * math.sin(i * 2.2), math.sin(a) * 12 - 3)); m = rot(0, -math.degrees(a) + 180, 0); co = (_t('#c8201c', '#ff7a50'), _t('#1c58c8', '#6cc8ff'), GOLDL[0])[i % 3]; b.add('flock', tube([tuple(c + m @ Vector((0, .1, -1.3))), tuple(c), tuple(c + m @ Vector((0, -.2, 2.4)))], [.3, .56, .06], co, 6, 4)); [b.add('flock', plate([(0, .5), (q * 1.4, .7), (q * 3.0, -.3), (q * 1.2, -.6), (0, -.5)][::-q], .12, (_t('#1c58c8', '#6cc8ff'), GOLDL[0], _t('#c8201c', '#ff7a50'))[i % 3], m @ rot(-90, 0, 0) @ rot(0, q * 24, 0), tuple(c + Vector((0, .2, 0))))) for q in (1, -1)]
[b.add('rain', drop((math.cos(i * 2.4) * (15 + i % 3 * 5), 12 + (i * 7) % 34, math.sin(i * 2.4) * 13 - 4), .55, DROPC, 6), 'g') for i in range(9)]
out['LongNap'] = b
if __name__ == '__main__': finish(out, dict(TouchUp=19, Rosette=20, LongNap=63), sys.argv, (.30, .44, .36))
