"""The Clockwork City's first three.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_clock1.py [-- look back TeaPage]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from clock_kit import *
out = {}
def adds(a, sg, shapes, mt='m'): [a.add(sg, s, mt) for s in shapes]

# ------------------------------------------------------------------ Tea Page: takes you for a guest. Spill the tea and his other face comes round
t = Asset('TeaPage').seg('cart', (0, 1.0, 0)).seg2('wheel', (1.75, .95, .1), 'cart').seg('robe', (0, 1.4, 0), 'cart').seg('head', (0, 6.1, 0), 'robe').seg('lid', (0, 9.1, .1), 'head').seg('steam', (0, 6.6, -3.4), 'robe').seg('tray', (0, 4.6, -1.0), 'robe').seg('key', (0, 3.9, 1.5), 'robe').seg2('sleeve', (1.3, 4.9, -.4), 'robe')
kimono = lambda p, n: mix(CORAL(p, n), rgb('#ffb48a'), .5 * smooth(5.4, 1.6, p[1]))
t.add('robe', lathe([(.3, .75), (2.45, .75), (2.55, 1.0), (2.42, 1.5), (2.42, 1.52), (2.05, 2.6), (1.62, 3.9), (1.3, 5.0), (.95, 5.8), (.3, 5.95)], kimono, 34, hard=60)); adds(t, 'robe', [ring(2.5, .13, BRASS, (0, 1.42, 0), None, 34, 5), lathe([(1.68, 3.55), (1.8, 3.7), (1.62, 4.55), (1.48, 4.65)], TEAL, 26, hard=30), ring(1.66, .1, BRASS, (0, 4.12, 0), None, 26, 5)])
for q in (1, -1): t.add('robe', strip([(q * 1.15, 5.9, -.35), (q * .62, 5.2, -1.12), (-q * .12, 4.5, -1.5)], [.55, .6, .55], .2, CREAM))
t.add('robe', lathe([(2.5, .72), (2.6, 1.0), (2.47, 1.4), (2.3, 1.4)], TEAL, 34, hard=60)); adds(t, 'robe', [sh for i in range(12) for a_ in [(i + .5) / 12 * math.tau] for sh in [star4((math.cos(a_) * 2.14, 2.55 + .55 * (i % 2), math.sin(a_) * 2.14) if i % 2 == 0 else (math.cos(a_) * 1.98, 3.0, math.sin(a_) * 1.98), .34, '#ffe6bc', rot(0, 90 - math.degrees(a_) + 180, 0) @ rot(-20, 0, 0), 5, .5, .3)] if abs(math.sin(a_) + 1) > .1])
adds(t, 'robe', gear((0, 4.1, -1.86), .62, .22, 9, BRASS, None, .5, 3)); adds(t, 'cart', [lathe([(1.95, .55), (2.1, .7), (2.1, .95), (.2, .95)], DARKW, 24, hard=25)]); [t.add('cart', ball((0, .42, z), .42, BRASS, sub=2)) for z in (-1.35, 1.5)]
adds(t, 'wheelR', gear((1.9, .95, .1), .95, .5, 12, BRASS, rot(0, 90, 0), .55, 4)); adds(t, 'wheelL', [mirror(s) for s in gear((1.9, .95, .1), .95, .5, 12, BRASS, rot(0, 90, 0), .55, 4)])
# the head: porcelain, a kind face in front and the other one behind
t.add('robe', tube([(0, 5.7, 0), (0, 6.5, 0)], [.55, .5], BRASS, 10, 2, 1, V3)); hair = tone('#241c3c', '#6a5a94')
def face_c(p, n): return mix(PORC(p, n), mix(rgb('#a81f2c'), rgb('#ff6a58'), .5 + .45 * n[1]), smooth(-.1, .5, p[2]))
t.add('head', ball((0, 7.75, 0), (1.95, 1.75, 1.8), face_c, sub=3)); t.add('head', lathe([(1.98, 7.95), (2.12, 8.2), (2.0, 8.95), (1.3, 9.5), (.02, 9.7)], hair, 26, m=Matrix.Diagonal((1, 1, .94)), wob=lambda a, h: 1 + .03 * math.cos(a * 13) * smooth(8.9, 8.1, h)))
for q in (1, -1):
    both = lambda sh, mt='m': t.add('head', sh if q > 0 else mirror(sh), mt)
    both(ball((1.98, 7.75, 0), (.5, 1.0, .62), hair, sub=2)); both(tube([(2.1, 7.1, 0), (2.25, 6.4, 0)], [.3, .02], hair, 6, 2, 1, V3)); both(ring(.36, .1, CORAL, (2.14, 7.15, 0), None, 10, 4))
    both(ball((.72, 7.72, -1.58), (.34, .46, .2), '#241c3c', rot(0, -20, 0), 2)); both(ball((.62, 7.9, -1.76), .12, '#ffffff', sub=1), 'g'); both(ball((1.22, 7.3, -1.36), (.32, .2, .14), '#ff8f86', rot(0, -40, 0), 2)); both(tube([(.42, 8.32, -1.66), (.76, 8.42, -1.6), (1.05, 8.3, -1.48)], [.03, .07, .03], hair, 5, 5))
    # behind: angry
    both(plate([(-.42, .1), (.1, .34), (.52, .62), (.42, -.06), (0, -.26), (-.36, -.16)], .16, AMBER, rot(0, 158, 0) @ Matrix.Diagonal((-1, 1, 1)), (.74, 7.42, 1.82)), 'g'); both(tube([(.14, 7.6, 1.98), (.7, 7.86, 1.9), (1.4, 8.1, 1.5)], [.1, .22, .05], '#3a0c1c', 6, 6)); both(spike((.52, 6.5, 1.56), (.6, 7.12, 1.76), .15, '#fffaf0', (0, 0, 0), 1, 5, 2, V3))
t.add('head', tube([(-.3, 7.12, -1.68), (0, 6.98, -1.72), (.3, 7.12, -1.68)], [.04, .09, .04], '#c03a4a', 5, 6)); t.add('head', tube([(-.8, 6.5, 1.45), (0, 6.82, 1.72), (.8, 6.5, 1.45)], [.05, .22, .05], '#3a0c1c', 6, 8)); t.add('head', ball((0, 7.2, 1.88), (.26, .18, .2), '#ff8a70', sub=1))
adds(t, 'lid', [lathe([(1.25, 9.35), (1.35, 9.5), (1.05, 9.85), (.4, 10.1), (.02, 10.14)], TEAL, 20, hard=30), ring(1.3, .1, BRASS, (0, 9.45, 0), None, 20, 5), ball((0, 10.36, 0), .3, BRASS, sub=2)])
# sleeves, tray, one very full bowl
t.add2('sleeve', tube([(1.15, 5.2, -.2), (1.75, 4.9, -1.2), (1.35, 4.75, -2.5)], [.62, .78, 1.0], lambda p, n: mix(CORAL(p, n), rgb('#ffe2b0'), smooth(-2.05, -2.2, p[2])), 10, 7)); t.add2('sleeve', ball((1.2, 4.72, -2.8), (.36, .3, .42), PORC, sub=2))
adds(t, 'tray', [box((0, 4.52, -3.3), (3.3, .2, 2.0), DARKW, None, .08), box((0, 4.68, -4.24), (3.3, .32, .16), BRASS), box((0, 4.68, -2.36), (3.3, .32, .16), BRASS), lathe([(.42, 4.62), (.5, 4.8), (1.0, 5.35), (1.12, 5.8), (1.02, 5.82), (.9, 5.5)], lambda p, n: mix(TEAL(p, n), rgb('#fff6e0'), smooth(5.5, 5.62, p[1])), 20, (0, 0, -3.3), hard=40)]); t.add('tray', lathe([(1.0, 5.62), (.02, 5.66)], '#8ad060', 16, (0, 0, -3.3)), 'g')
[t.add('steam', tube([(x, 5.8, -3.4), (x + .24, 6.2, -3.6), (x - .2, 6.6, -3.8), (x + .1, 6.95 + h, -4.0)], [.08, .17, .12, .01], '#f4fffa', 5, 9, 1, V3), 't') for x, h in ((-.4, 0), (.38, .3))]
adds(t, 'key', windkey((0, 3.9, 1.35), 1.15))
out['TeaPage'] = t

# ------------------------------------------------------------------ Wooden Ox: built two thousand years ago to carry rice over the mountains. Nobody ever told it the war was over
o = Asset('WoodenOx').seg('body', (0, 5.0, 0)).seg('neck', (0, 6.6, -3.8), 'body').seg('head', (0, 7.8, -5.4), 'neck').seg('jaw', (0, 7.0, -6.0), 'head').seg2('gear', (2.9, 5.6, .2), 'body').seg2('ear', (1.4, 8.8, -5.2), 'head').seg('load', (0, 7.6, .4), 'body').seg('lamp', (0, 12.2, 3.6), 'load').seg('tail', (0, 6.6, 4.6), 'body').seg('key', (0, 5.6, 4.4), 'body')
o.seg2('legF', (1.75, 4.6, -2.6)).seg2('shinF', (1.75, 2.5, -2.85), 'legF').seg2('legB', (1.75, 4.6, 3.0)).seg2('shinB', (1.75, 2.5, 3.35), 'legB')
for a_ in ('shinF', 'shinB'): o.segs[a_ + 'L']['parent'] = a_.replace('shin', 'leg') + 'L'; o.segs[a_ + 'R']['parent'] = a_.replace('shin', 'leg') + 'R'
def planks(p, n):
    a = math.atan2(p[1] - 5.6, p[0]); u = (a / math.tau * 14) % 1; k = int(a / math.tau * 14 + 14) % 3; c = mix(WOOD(p, n), rgb(('#8c4c28', '#f0b478', '#c07c48')[k]), .3); return mix(c, rgb('#5a3018'), .55 * smooth(.1, .03, min(u, 1 - u)) * smooth(4.35, 4.0, abs(p[2])))
o.add('body', lathe([(.3, -4.5), (1.75, -4.4), (2.35, -3.5), (2.72, -1.6), (2.78, .4), (2.6, 2.6), (2.1, 4.2), (1.5, 4.7), (.3, 4.8)], planks, 42, (0, 5.6, 0), rot(90, 0, 0), 60)); [o.add('body', ring(r, .2, BRASS, (0, 5.6, z), rot(90, 0, 0), 34, 5, squash=1.5)) for r, z in ((2.5, -3.1), (2.84, -1.0), (2.84, 1.7), (2.42, 3.5))]
for q in (1, -1):
    adds(o, 'gearR' if q > 0 else 'gearL', [s if q > 0 else mirror(s) for s in gear((2.95, 5.6, .3), 1.35, .4, 12, BRASS, rot(0, 90, 0), .55, 4)]); o.add('body', ball((q * 2.5, 5.6, .3), (.5, .95, .95), '#2a1a2a', sub=2)); adds(o, 'body', rivets([(q * 2.45, 6.9 - .0 * i, z) for i, z in enumerate((-2.3, .1, 2.6))], .16))
    o.add('body', ball((q * 1.7, 4.7, -2.6), (.95, 1.0, .95), DARKW, sub=2)); o.add('body', ball((q * 1.7, 4.7, 3.0), (.95, 1.0, .95), DARKW, sub=2))
for f, z, s_ in (('F', -2.6, -1), ('B', 3.0, 1)):
    zk = z + s_ * .25 if f == 'F' else z + .35; o.add2('leg' + f, box((1.8, 3.7, (z + zk) / 2), (1.05, 2.6, 1.15), WOOD, rot(-6 if f == 'F' else 8, 0, 0), .14)); [o.add2('leg' + f, s) for s in joint((1.8, 2.5, zk), .62, BRASS, rot(0, 0, 90))]
    o.add2('shin' + f, box((1.8, 1.55, zk + (.06 if f == 'F' else -.08)), (.86, 1.9, .92), WOOD, None, .12)); o.add2('shin' + f, box((1.8, .95, zk), (.98, .24, 1.04), BRASS)); o.add2('shin' + f, box((1.8, .4, zk - .1), (1.2, .8, 1.35), DARKW, None, .14, .82))
o.add('neck', box((0, 6.9, -4.5), (2.1, 2.3, 2.4), WOOD, rot(28, 0, 0), .22)); o.add('neck', ring(1.45, .22, CORAL, (0, 6.7, -4.3), rot(118, 0, 0) @ Matrix.Diagonal((.95, 1, 1.05)), 22, 5)); [o.add('neck', s) for s in rivets([(q * 1.08, 6.5 + y, -4.6 - .4 * y) for q in (1, -1) for y in (0, .9)], .15)]
o.add('neck', ball((0, 5.2, -5.35), .5, BRASS, sub=2)); o.add('neck', ring(.5, .09, BRASS, (0, 5.2, -5.35), None, 14, 4)); o.add('neck', tube([(0, 5.9, -5.2), (0, 5.5, -5.3)], [.1, .1], CORAL, 5, 1, 1, V3))
hm = rot(-14, 0, 0); H = lambda x, y, z: tuple(Vector((0, 8.0, -5.6)) + hm @ Vector((x, y, z))); o.add('head', box(H(0, .1, 0), (2.7, 2.2, 2.1), WOOD, hm, .28)); o.add('head', box(H(0, -.35, -1.6), (1.75, 1.45, 1.9), lambda p, n: mix(WOOD(p, n), rgb('#ffd8a0'), .35), hm, .26)); o.add('head', box(H(0, .55, -1.0), (.5, .2, 2.6), CORAL, hm, .05)); o.add('head', star4(H(0, .6, -1.12), .5, BRASS, hm @ rot(0, 0, 0), 4, .5, .4))
for q in (1, -1):
    b = lambda sh, mt='m': o.add('head', sh if q > 0 else mirror(sh), mt)
    b(tube([H(1.2, .95, .1), H(2.5, 1.5, .1), H(3.0, 2.8, -.5), H(2.3, 3.9, -1.0)], [.5, .44, .3, .03], BRASS, 9, 12)); b(ring(.5, .1, CORAL, H(1.55, 1.12, .1), rot(0, 0, 66), 12, 4)); b(ball(H(1.28, .25, -.95), (.24, .42, .42), '#2a1a2a', None, 2)); b(ball(H(1.36, .25, -1.08), (.2, .27, .27), AMBER, None, 2), 'g'); b(box(H(1.2, .78, -.95), (.42, .2, 1.0), DARKW, hm @ rot(12, 0, 10), .05)); b(ball(H(.5, -.2, -2.56), (.2, .22, .1), '#2a1a2a', None, 1))
    b(tube([H(1.36, -.1, .9), H(1.0, .2, -1.4), H(.95, -.2, -2.2)], [.09] * 3, CORAL, 5, 6))
o.add('head', ring(.42, .1, BRASS, H(0, -.62, -2.66), hm @ rot(80, 0, 0), 14, 5)); o.add2('ear', plate([(0, -.35), (.9, -.45), (1.35, 0), (.8, .4), (0, .3)], .22, WOOD, rot(0, 14, -14), (1.4, 8.7, -5.1)))
o.add('jaw', box(H(0, -1.25, -1.35), (1.4, .4, 1.9), WOOD, hm @ rot(4, 0, 0), .1)); o.add('jaw', strip([H(0, -1.0, -1.0), H(0, -1.02, -2.4), H(0, -1.5, -2.95)], [.7, .8, .5], .18, CORAL, (1, 0, 0), 7))
# the load: rice, crates, a rolled tent, a lamp for the night road
adds(o, 'load', [box((0, 8.35, .3), (4.6, .3, 5.4), DARKW, None, .08), box((1.15, 9.4, -.9), (1.9, 1.8, 1.9), WOOD, rot(0, 6, 0), .08), box((1.15, 9.4, -.9), (2.0, .3, 2.0), BRASS, rot(0, 6, 0)), box((-1.1, 9.2, -1.0), (2.0, 1.4, 1.7), lambda p, n: mix(TEAL(p, n), rgb('#ffffff'), .06), rot(0, -8, 0), .1), box((-1.1, 9.2, -1.0), (.3, 1.5, 1.8), BRASS, rot(0, -8, 0)), tube([(-2.4, 9.1, 2.5), (0, 9.2, 2.6), (2.4, 9.1, 2.5)], [.72, .78, .72], CORAL, 12, 4)]); [o.add('load', ring(.8, .1, BRASS, (x, 9.16, 2.55), rot(0, 0, 90), 14, 4)) for x in (-1.5, 1.5)]
for x, y, z, r in ((-1.0, 9.3, .95, 1.05), (1.0, 9.25, .95, 1.0), (.1, 10.7, -.2, 1.05)): o.add('load', blob([ball((x, y, z), (r, r * .82, r * .9), CREAM), ball((x, y + r * .8, z), (.35, .4, .35), CREAM)], .16, 260, 3)); o.add('load', ring(.36, .11, CORAL, (x, y + r * .72, z), None, 10, 4))
adds(o, 'load', [tube([(-1.9, 8.4, 3.0), (-1.9, 12.9, 3.0)], [.14, .12], DARKW, 6, 1, 1, V3), tube([(-1.9, 12.7, 3.0), (-1.0, 13.3, 3.2), (0, 12.9, 3.5)], [.12, .12, .09], DARKW, 5, 6)]); o.segs['lamp']['pivot'] = (0, 12.9, 3.5)
adds(o, 'lamp', [tube([(0, 12.9, 3.5), (0, 12.4, 3.5)], [.05, .05], NAVY, 4, 1, 1, V3), lathe([(.25, 12.5), (.85, 12.1), (.8, 11.95), (.2, 12.0)], BRASS, 6, (0, 0, 3.5), hard=20), lathe([(.7, 10.45), (.78, 10.3), (.3, 10.2)], BRASS, 6, (0, 0, 3.5), hard=20)]); o.add('lamp', lathe([(.55, 10.45), (.66, 11.2), (.55, 11.95)], AMBER, 6, (0, 0, 3.5), hard=20), 'g')
adds(o, 'tail', [tube([(0, 6.9, 4.5), (0, 6.6, 5.6), (0, 5.0, 6.1), (0, 3.8, 6.0)], [.16, .15, .14, .12], CREAM, 6, 9, 1, (1, 0, 0)), tube([(0, 4.0, 6.0), (0, 3.2, 6.05), (0, 2.4, 5.9)], [.16, .42, .02], CORAL, 7, 5, 1, (1, 0, 0)), ring(.22, .1, BRASS, (0, 3.9, 6.0), None, 10, 4)]); adds(o, 'key', windkey((0, 5.5, 4.7), 1.2))
out['WoodenOx'] = o

# ------------------------------------------------------------------ Cog Peacock: a birthday present for an emperor. It has been waiting for applause ever since
p_ = Asset('CogPeacock').seg('body', (0, 6.6, .2)).seg('neck', (0, 7.8, -2.0), 'body').seg('head', (0, 12.2, -3.0), 'neck').seg('crest', (0, 13.4, -2.9), 'head').seg2('wing', (1.7, 7.6, -.6), 'body')
FANS = [('fanM', 0)] + [(f'fan{q}{i}', (1 if q == 'R' else -1) * i * 22) for i in (1, 2, 3, 4) for q in 'RL']; [p_.seg(nm, (0, 6.9, 2.5), 'body') for nm, _ in FANS]
p_.seg2('leg', (1.0, 5.4, .2)).seg2('shin', (1.0, 3.2, 1.0), 'leg'); p_.segs['shinL']['parent'] = 'legL'
enamel = lambda p, n: mix(mix(rgb('#0d4f86'), rgb('#2ed0c4'), .5 + .5 * n[1]), rgb('#ffd98a'), .75 * smooth(-.1, -.8, n[1]) * smooth(9, 7, p[1]))
p_.add('body', blob([ball((0, 6.6, .2), (2.0, 1.8, 2.7), enamel), ball((0, 7.0, -1.4), (1.6, 1.6, 1.5), enamel), ball((0, 7.0, 2.3), (1.0, .95, 1.1), enamel)], .22, 900, 4)); p_.add('body', ring(1.02, .2, BRASS, (0, 7.0, 2.7), rot(100, 0, 0), 20, 5)); p_.add('body', ball((0, 6.2, -2.35), (.62, .62, .3), CORALG, rot(-24, 0, 0), 2), 'g'); p_.add('body', ring(.66, .14, BRASS, (0, 6.2, -2.4), rot(66, 0, 0), 16, 5))
adds(p_, 'body', gear((0, 6.9, 3.05), 1.5, .3, 14, BRASS, rot(-10, 0, 0), 0))
p_.add('neck', tube([(0, 7.4, -1.9), (0, 9.0, -3.1), (0, 10.6, -2.6), (0, 12.2, -3.0)], [1.15, .82, .62, .56], enamel, 13, 12, 1, (1, 0, 0))); [p_.add('neck', ring(r, .12, BRASS, c, rot(a, 0, 0), 16, 5)) for r, c, a in ((1.0, (0, 8.2, -2.62), 32), (.76, (0, 9.6, -3.0), -4), (.62, (0, 11.1, -2.68), -14))]
p_.add('head', blob([ball((0, 12.75, -3.1), (.86, .84, .98), enamel), ball((0, 12.55, -3.8), (.5, .45, .5), CREAM)], .12, 420, 3)); p_.add('head', tube([(0, 12.62, -3.9), (0, 12.62, -4.7), (0, 12.3, -5.35)], [.36, .25, .02], BRASS, 7, 6, .9, (1, 0, 0))); p_.add('head', tube([(0, 12.35, -3.9), (0, 12.28, -4.5), (0, 12.15, -4.95)], [.24, .17, .02], COPPER, 6, 4, .6, (1, 0, 0)))
for q in (1, -1):
    b = lambda sh, mt='m': p_.add('head', sh if q > 0 else mirror(sh), mt)
    b(ball((.68, 12.85, -3.45), (.2, .4, .4), CREAM, None, 2)); b(ball((.8, 12.85, -3.5), (.14, .24, .24), '#241c3c', None, 1)); b(ball((.92, 12.98, -3.6), .09, '#ffffff', sub=1), 'g'); b(ring(.42, .07, BRASS, (.74, 12.85, -3.47), rot(0, 0, 90), 14, 4)); b(tube([(.6, 13.25, -3.7), (.82, 13.4, -3.3), (.8, 13.2, -2.8)], [.05, .11, .03], NAVY, 5, 5))
for x, z in ((0, -2.9), (.42, -2.6), (-.42, -2.6), (.2, -2.3), (-.2, -2.3)): p_.add('crest', tube([(x * .6, 13.3, z), (x * 1.5, 14.6, z + .3 + abs(x) * .4)], [.07, .05], BRASS, 4, 1)); [p_.add('crest', s) for s in gear((x * 1.6, 14.95, z + .38 + abs(x) * .4), .42, .16, 7, CORAL if x else TEAL, rot(-10, 0, 0), 0)]
for i, (r0, L, c) in enumerate(((0, 3.9, COPPER), (.28, 3.3, BRASS), (.56, 2.6, TEAL))): p_.add2('wing', plate([(-.7, .6), (.5, .7), (1.5, .2), (L, -1.1), (L * .72, -1.25), (L * .5, -1.0), (.8, -.8), (-.4, -.6)], .24, c, rot(0, 90, 0) @ rot(0, 0, 0) @ Matrix.Diagonal((-1, 1, 1)), (1.95 + r0 * .6, 7.6 - r0 * .3, -.8 + r0 * .4), .3))
adds(p_, 'wingR', gear((2.35, 7.5, -.7), .72, .3, 9, BRASS, rot(0, 90, 0), 0)); adds(p_, 'wingL', [mirror(s) for s in gear((2.35, 7.5, -.7), .72, .3, 9, BRASS, rot(0, 90, 0), 0)])
# nine tail feathers; each turns about the same axle, so the fan can shut
for nm, deg in FANS:
    L = 9.0 - abs(deg) * .012; M_ = rot(-16, 0, 0) @ Matrix.Rotation(math.radians(-deg), 3, 'Z'); z_ = .1 * abs(deg) / 22 + (.05 if deg < 0 else 0); P = lambda x, y, z=0: tuple(Vector((0, 6.9, 2.9 + z_)) + M_ @ Vector((x, y, z)))
    odd = round(abs(deg) / 22) % 2; c0, c1 = (('#0f5f96', '#38c8e8') if odd else ('#0d7a62', '#5ef0b0'))
    p_.add(nm, plate([(-.16, .8), (.16, .8), (.72, L * .45), (1.25, L * .74), (1.18, L * .92), (.62, L * 1.06), (0, L * 1.12), (-.62, L * 1.06), (-1.18, L * .92), (-1.25, L * .74), (-.72, L * .45)], .26, lambda q, n, c0=c0, c1=c1, P0=Vector(P(0, 0)), L=L: mix(mix(rgb(c0), rgb(c1), smooth(.2, 1, (Vector(q) - P0).length / L)), rgb('#ffd56a'), smooth(1.02, 1.09, (Vector(q) - P0).length / L)), M_, P(0, 0), .3)); p_.add(nm, tube([P(0, .2, -.14), P(0, L * .5, -.2), P(0, L * .8, -.2)], [.17, .12, .08], BRASS, 5, 2, 1, (1, 0, 0)))
    adds(p_, nm, gear(P(0, L * .84, -.24), .86, .2, 10, BRASS if odd else COPPER, M_, 0)); p_.add(nm, ball(P(0, L * .84, -.36), (.44, .44, .2), CORALG if odd else AMBER, M_, 2), 'g')
p_.add2('leg', tube([(1.0, 5.9, .2), (1.05, 4.6, .3), (1.0, 3.2, 1.0)], [.85, .6, .26], lambda p, n: enamel(p, n) if p[1] > 4.5 else BRASS(p, n), 9, 7)); [p_.add2('leg', s) for s in joint((1.0, 3.2, 1.0), .36, COPPER, rot(0, 0, 90))]; p_.add2('shin', tube([(1.0, 3.2, 1.0), (1.0, 1.7, .5), (1.0, .4, 0)], [.24, .2, .24], BRASS, 7, 4))
for a_, L in ((-24, 1.35), (0, 1.6), (24, 1.35), (180, .8)): d = rot(0, a_, 0) @ Vector((0, 0, -1)); p_.add2('shin', tube([Vector((1.0, .42, 0)), Vector((1.0, .34, 0)) + d * L * .6, Vector((1.0, .06, 0)) + d * L], [.22, .2, .06], BRASS, 6, 4))
p_.add2('shin', spring((1.0, 2.7, .84), (1.0, 1.5, .44), .34, .07, COPPER, 3, 4))
out['CogPeacock'] = p_
finish(out, dict(TeaPage=11, WoodenOx=14, CogPeacock=18), sys.argv, (.30, .42, .50))
