"""The Underworld's two strongest and its boss.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_underworld2.py [-- look back SoulJudge]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'creatures_heaven2.py').read_text(); exec(compile(_src[:_src.index('# ----')], 'creatures_heaven2.py', 'exec'))
from underworld_kit import *
out = {}

# ------------------------------------------------------------------ Skull Spider: it lives in a demon's skull, and its web still holds the last visitors
s = Asset('SkullSpider').seg('body', (0, 7.4, 0)).seg('jaw', (0, 6.6, -1.0), 'body').seg('abdomen', (0, 8.0, 3.4), 'body').seg('cocoon', (0, 8.6, 9.6), 'abdomen')
LEGS = (('A', 2.9, -2.2, -46, 9.4), ('B', 3.4, -.6, -16, 10.2), ('C', 3.4, 1.2, 14, 10.4), ('D', 2.8, 2.8, 44, 10.0))
for nm, x, z, yaw, L in LEGS: s.seg2('leg' + nm, (x, 7.0, z), 'body')
dusk = lambda p, n: mix(rgb('#2a1450'), rgb('#8a4fd0'), .45 + .5 * n[1]); plum = lambda p, n: mix(rgb('#190d38'), rgb('#6a3cb8'), .42 + .5 * n[1] - .1 * n[2])
H_, J_ = skull(1500, None); stamp(s, 'body', H_, (0, 8.4, -.6), rot(4, 0, 0), 3.7); stamp(s, 'jaw', J_, (0, 8.1, -.5), rot(10, 0, 0), 3.7)
# one great eye in each socket and four small ones over the brow
for q in (1, -1):
    for (x, y, z), r in (((1.52, 8.62, -3.15), .74), ((.62, 10.75, -3.7), .3), ((1.5, 11.15, -3.2), .36), ((2.3, 10.75, -2.75), .24)): s.add('body', ball((q * x, y, z), r, VIOLET, sub=2), 'g')
    s.add('body', (lambda sh: sh if q > 0 else mirror(sh))(tube([(2.3, 11.0, -1.6), (4.3, 12.4, -1.5), (5.0, 14.6, -2.6), (4.2, 16.6, -4.3)], [1.0, .82, .5, .02], plum, 9, 14)))
    for u in (.18, .36, .54): P = catmull([(2.3, 11.0, -1.6), (4.3, 12.4, -1.5), (5.0, 14.6, -2.6), (4.2, 16.6, -4.3)], 20); i = int(u * 20); d = (P[i + 1] - P[i]).normalized(); o = d.cross(Vector((0, 0, 1))).normalized(); s.add('body', ring(.98 - u * .7, .17, GOLD, (q * P[i].x, P[i].y, P[i].z), Matrix(((o.x * 1, d.x, 0), (o.y, d.y, 0), (o.z, d.z, 1))) if q > 0 else Matrix(((-o.x, -d.x, 0), (o.y, d.y, 0), (o.z, d.z, 1))), 14, 4))
    fang = tube([(1.0, 5.9, -4.0), (1.35, 4.7, -4.9), (.95, 3.4, -4.9), (.45, 2.6, -4.4)], [.55, .5, .3, .01], plum, 8, 9); s.add('jaw', fang if q > 0 else mirror(fang)); tip = tube([(.85, 3.25, -4.92), (.5, 2.65, -4.5), (.3, 2.3, -4.3)], [.27, .16, .01], VIOLET, 6, 3); s.add('jaw', tip if q > 0 else mirror(tip), 'g')
s.add('body', blob([ball((0, 7.0, .8), (3.2, 1.5, 3.3), dusk), ball((0, 7.6, 2.8), (2.1, 1.5, 1.8), dusk)], .25, 500, 4))
# the crack in the crown, with the thing inside glowing through
s.add('body', tube([(.2, 11.75, -2.6), (-.35, 12.05, -1.6), (.3, 12.2, -.7), (-.2, 12.05, .4), (.35, 11.7, 1.3)], [.03, .22, .16, .2, .03], VIOLET, 4, 12, .6), 'g')
silk = lambda p, n: mix(rgb('#1a0f3c'), rgb('#7a48cc'), .45 + .48 * n[1] + .08 * math.sin(p[2] * 3)); s.add('abdomen', blob([ball((0, 9.4, 6.4), (3.5, 3.3, 3.9), silk), ball((0, 8.2, 3.6), (1.3, 1.2, 1.5), silk), ball((0, 9.6, 9.6), (1.6, 1.6, 1.6), silk)], .3, 900, 4))
for a0 in (0, 1):
    for q in (1, -1): o_ = [(0, 0), (.95, .85), (.62, 1.55), (0, .7), (-.62, 1.55), (-.95, .85)]; s.add('abdomen', plate([(x * 1.25, y * 1.35 * q) for x, y in o_], .5, LILY, rot(-78 + a0 * 40, 0, 0), (0, 12.55 - a0 * .72, 6.3 + a0 * 2.35), .3), 'g')
for i in range(12): a = i / 12 * math.tau; x, y = math.cos(a), math.sin(a); s.add('abdomen', spike((x * 3.1, 9.4 + y * 2.9, 6.6), (x * 4.4, 9.5 + y * 4.2, 8.0), .34, BONE, (0, 0, 0), 1, 5, 3)) if y > -.6 else None
s.add('cocoon', tube([(0, 8.7, 10.6), (0, 7.4, 11.3), (0, 6.2, 11.2)], [.08, .06, .06], '#e8dcff', 4, 4, 1, (1, 0, 0))); s.add('cocoon', lathe([(.05, 6.4), (.55, 6.0), (.85, 5.0), (.7, 3.9), (.25, 3.2), (.02, 3.0)], lambda p, n: mix(rgb('#8a78b8'), rgb('#fbf4ff'), .5 + .4 * math.sin(p[1] * 8 + p[0] * 3) + .2 * n[1]), 11, (0, 0, 11.2))); s.add('cocoon', ball((0, 4.9, 10.5), (.42, .5, .3), FIRE, sub=2), 'g')
for nm, x, z, yaw, L in LEGS:
    d = rot(0, yaw, 0) @ Vector((1, 0, 0)); o = Vector((x, 7.0, z)); d = Vector((d.x, 0, -d.z)) if False else Vector((math.cos(math.radians(yaw)), 0, math.sin(math.radians(yaw)))); up = Vector((0, 1, 0)); K, E, F = o + d * L * .42 + up * 6.0, o + d * L * .78 + up * .4, o + d * L * .93 - up * 6.95
    for sh in bone(o - d * .5, K, .62, knob=1.5): s.add2('leg' + nm, sh)
    for sh in bone(K, E, .5, knob=1.5): s.add2('leg' + nm, sh)
    s.add2('leg' + nm, tube([E, (E + F) / 2 + d * .5, F], [.62, .42, .02], plum, 7, 6)); s.add2('leg' + nm, spike(K, K + up * 2.0 + d * .5, .42, plum, (0, 0, 0), 1, 6, 3)); s.add2('leg' + nm, ring(.68, .2, VIOLET, tuple(E), Matrix((d.cross(up), up, d)).transposed() @ rot(20, 0, 0), 12, 4), 'g')
out['SkullSpider'] = s

# ------------------------------------------------------------------ Soul Warden: half of him walks in daylight, half in the dark, and his chain has never lost anyone
w = Asset('SoulWarden').seg('robe', (0, 3.0, 0)).seg2('trail', (1.4, 5.0, 1.2), 'robe').seg('torso', (0, 9.4, 0), 'robe').seg('head', (0, 15.2, -.2), 'torso').seg('hat', (0, 18.2, 0), 'head').seg('charm', (0, 21.4, -1.7), 'hat').seg('tongue', (0, 15.9, -1.5), 'head')
w.seg2('arm', (2.5, 14.2, 0), 'torso').seg2('hand', (4.6, 10.4, -2.2), 'arm').seg('lamp', (-4.7, 10.0, -3.6), 'handL').seg('chainA', (4.7, 10.2, -3.0), 'handR').seg('chainB', (5.0, 6.6, -4.0), 'chainA').seg('wisps', (0, 10, 0))
def halves(p, n, k=0):
    """White on his right, black on his left, with a jagged seam down the middle."""
    seam = .42 * math.sin(p[1] * 1.9) + .2 * math.sin(p[1] * 4.3); L = .5 + .42 * n[1] - .22 * n[2] + k
    return mix(rgb('#8a7ec0'), rgb('#fdf8ff'), L + .12) if p[0] > seam else mix(rgb('#0e0b26'), rgb('#4a3f94'), L)
hem = [(3.9, .7), (3.5, 1.5), (2.75, 4.2), (2.2, 7.2), (1.85, 9.6)]
w.add('robe', lathe([(.6, 1.4)] + hem + [(.5, 9.9)], halves, 30, m=Matrix.Diagonal((1, 1, .86)), hard=60, wob=lambda a, h: 1 + (.1 * math.sin(a * 10)) * smooth(9, 1.5, h) + .06 * math.sin(a * 5 + 1) * smooth(4, .7, h)))
for i in range(13):
    a = i / 13 * math.tau; d = Vector((math.cos(a), 0, math.sin(a) * .86)); r = 3.55; w.add('robe', tube([d * r + Vector((0, 1.7, 0)), d * (r + .3) + Vector((0, .9, 0)), d * (r + .75) + Vector((0, .12 + .25 * (i % 2), .3))], [.85, .62, .03], halves, 6, 4, .45, tuple(d)))
w.add2('trail', strip([(1.2, 7.8, 1.6), (2.0, 5.0, 3.2), (1.8, 2.6, 5.0), (3.0, 1.2, 7.0)], [1.5, 1.8, 1.5, .2], .22, RED, (1, 0, .2), 12))
w.add('torso', blob([ball((0, 11.2, 0), (1.95, 2.4, 1.6), halves), ball((0, 13.4, 0), (2.5, 1.5, 1.7), halves), ball((2.2, 14.0, 0), (1.2, 1.05, 1.2), halves), ball((-2.2, 14.0, 0), (1.2, 1.05, 1.2), halves), tube([(0, 14, 0), (0, 15.6, -.2)], [1.0, .8], halves, 9, 3)], .24, 900))
w.add('torso', ring(1.98, .42, RED, (0, 9.7, 0), Matrix.Diagonal((1, 1, .86)), 24, 6, squash=1.5)); w.add('torso', plate([(-.8, .7), (.8, .7), (.65, -.75), (0, -1.05), (-.65, -.75)], .5, GOLD, None, (0, 9.7, -1.95), .4)); w.add('torso', ball((0, 9.75, -2.25), (.36, .36, .2), FIRE, sub=2), 'g'); w.add('torso', strip([(.5, 9.4, -1.95), (.75, 6.8, -2.5), (.6, 4.4, -3.05)], [.8, 1.0, 1.25], .2, RED)); w.add('torso', strip([(-.5, 9.4, -1.95), (-.8, 7.6, -2.35), (-.75, 6.0, -2.7)], [.8, 1.0, 1.2], .2, RED))
for i in range(9): a = math.radians(-160 + i * 40 + 180); w.add('torso', ball((math.sin(a) * 1.75, 14.0 - .9 * math.cos(a) * (1 if math.cos(a) > 0 else .35), -math.cos(a) * 1.75), .4, BONE if i % 3 else FIRE, sub=2), 'm' if i % 3 else 'g')
# a long mask: one eye open, one eye a slit, the same smile on both halves
w.add('head', carve(blob([ball((0, 17.2, -.3), (1.5, 1.85, 1.35), halves), ball((0, 16.0, -.6), (1.1, 1.2, 1.05), halves)], .13, 900, 3, .12), []))
for q, c1, c2 in ((1, '#1a1030', '#ff3a52'), (-1, '#d9ccff', FIRE)):
    for sh, mt in ((eye(.62, 17.3, -1.52, 1.2, 1.0, 16, c1, -18), 'm'), (eye(.64, 17.27, -1.64, .85, .62, 16, c2, -18), 'g')): w.add('head', sh if q > 0 else mirror(sh), mt)
smile = [(-1.0, .5), (-.55, .05), (0, -.12), (.55, .05), (1.0, .5), (.6, -.34), (0, -.62), (-.6, -.34)]; w.add('head', plate(smile, .3, '#7c0f2a', None, (0, 16.05, -1.55))); [w.add('head', box((x, 15.99 + .32 * x * x, -1.7), (.2, .3, .12), '#fff6e2', rot(0, 0, x * 28), .02)) for x in (-.6, -.36, -.12, .12, .36, .6)]
w.add('tongue', strip([(0, 15.75, -1.7), (0, 14.9, -2.3), (0, 13.2, -2.5), (0, 11.7, -2.35), (0, 11.1, -2.75)], [.5, .72, .8, .72, .1], .24, lambda p, n: mix(rgb('#b8103c'), rgb('#ff6a7a'), .5 + .4 * n[1] - .3 * n[2]), n=14))
both(w, 'head', tube([(1.25, 18.0, -.4), (1.75, 15.6, -.5), (1.6, 13.2, -1.0), (2.0, 11.2, -1.3)], [.4, .42, .3, .02], lambda p, n: mix(rgb('#0e0b26'), rgb('#4a3f94'), .5 + .5 * n[1]), 7, 10, .8, (0, 0, 1)))
tall = [(1.72, 18.0), (1.62, 18.4), (1.42, 20.6), (1.5, 22.8), (1.62, 24.0), (1.3, 24.5), (.05, 24.6)]
w.add('hat', lathe([(1.5, 17.9)] + tall, halves, 22, hard=45)); w.add('hat', lathe([(1.5, 18.05), (2.75, 18.0), (2.95, 18.35), (2.6, 18.3), (1.5, 18.45)], halves, 24)); w.add('hat', ring(1.66, .22, GOLD, (0, 18.7, 0), None, 22, 5)); w.add('hat', ring(1.52, .16, GOLD, (0, 23.2, 0), None, 22, 5))
w.add('charm', strip([(0, 22.7, -1.62), (0, 21.0, -1.85), (0, 19.2, -2.15), (0, 18.3, -2.75)], [1.2, 1.25, 1.25, 1.2], .12, '#ffdf7a'), 'g')
for y, ww in ((22.0, .7), (21.4, .4), (20.8, .75), (20.2, .3), (19.6, .6)): w.add('charm', box((0, y, -1.86 - (22.7 - y) * .1), (ww, .17, .1), '#c0102e', rot(8, 0, 0))); w.add('charm', box((.2 if y > 21 else -.2, y - .3, -1.9 - (22.7 - y) * .1), (.15, .45, .1), '#c0102e', rot(8, 0, 0)))
# sleeves that hang to the knees
for i_ in (0,):
    path = catmull([(2.3, 14.2, 0), (3.8, 12.9, -.5), (4.6, 11.0, -1.9), (4.7, 10.2, -3.1)], 10); SL = []
    for i, p in enumerate(path):
        t = i / 10; tan = (path[min(i + 1, 10)] - path[max(i - 1, 0)]).normalized(); sd = Vector((1, 0, .25)).normalized(); wd = 1.05 + .3 * t; tp = 1.05 - .1 * t; dr = 1.1 + 5.0 * t ** 1.7; SL.append([p + sd * math.cos(j / 16 * math.tau) * wd * (1 - .4 * max(0, -math.sin(j / 16 * math.tau)) * t) + Vector((0, 1, 0)) * math.sin(j / 16 * math.tau) * (tp if math.sin(j / 16 * math.tau) > 0 else dr) + Vector((0, 0, .9)) * max(0, -math.sin(j / 16 * math.tau)) * t for j in range(16)])
    cuff = SL[-1]; cc = sum((Vector(v) for v in cuff), Vector()) / 16; sl = loft(SL, lambda p, n: halves((9, *p[1:]), n), 60, cap1=False); w.add('armR', sl); sl = mirror(sl); sl.color = lambda p, n: halves((-9, *p[1:]), n); w.add('armL', sl); w.add2('arm', loft([[cc + (v - cc) * .88 + Vector((0, 0, -.06)) for v in cuff], [cc + (v - cc) * .1 + Vector((0, 0, .9)) for v in cuff]], RED, 60, cap0=False)); w.add2('arm', tube([tuple(v) for v in cuff] + [tuple(cuff[0])], [.2, .2], GOLD, 5, 32))
claw = lambda p, n: mix(rgb('#5a4a98'), rgb('#d8ccff'), .5 + .5 * n[1]); w.add2('hand', ball((4.7, 10.25, -3.5), (.55, .5, .7), claw, sub=2)); [w.add2('hand', tube([(4.45 + d * .22, 10.35, -3.95), (4.45 + d * .3, 10.2, -4.75), (4.5 + d * .3, 9.5, -4.8)], [.19, .16, .02], claw, 5, 6)) for d in range(-1, 3)]
# in one hand the chain and its hook, in the other a cage with somebody in it
for sh in chain([(4.75, 10.2, -4.2), (5.0, 8.8, -4.3), (5.0, 7.6, -4.2), (5.0, 6.6, -4.0)], .4, n=5): w.add('chainA', sh)
for sh in chain([(5.0, 6.6, -4.0), (5.05, 5.2, -4.1), (5.0, 4.0, -4.0)], .4, n=4): w.add('chainB', sh)
w.add('chainB', ring(.5, .17, GOLD, (5.0, 3.7, -4.0), rot(90, 0, 0), 12, 5)); w.add('chainB', tube([(5.0, 3.4, -4.0), (5.0, 2.3, -4.1), (5.0, 1.1, -4.9), (5.0, 1.0, -6.1), (5.0, 2.2, -6.8), (5.0, 3.3, -6.5)], [.3, .42, .46, .4, .28, .01], IRON, 7, 16, 1, (1, 0, 0))); w.add('chainB', tube([(5.0, 1.6, -4.5), (5.0, .6, -3.7), (5.0, .5, -2.9)], [.34, .24, .01], IRON, 6, 5, 1, (1, 0, 0))); w.add('chainB', ring(.52, .1, FIRE, (5.0, 2.4, -4.1), rot(5, 0, 0), 12, 4), 'g')
LX, LY, LZ = -4.7, 6.6, -4.3
for sh in chain([(LX, 9.9, LZ), (LX, 8.6, LZ)], .26, GOLD, 3): w.add('lamp', sh)
w.add('lamp', lathe([(.1, 2.0), (.5, 1.75), (1.35, 1.2), (1.4, 1.0), (.2, .95)], IRON, 8, (LX, LY, LZ), hard=15)); w.add('lamp', lathe([(1.1, -1.9), (1.35, -1.7), (1.3, -1.45), (.3, -1.4)], IRON, 8, (LX, LY, LZ), hard=15)); w.add('lamp', spike((LX, LY - 1.8, LZ), (LX, LY - 2.9, LZ), .35, GOLD, (0, 0, 0), 1, 6, 3, (0, 0, 1)))
for i in range(8): a = i / 8 * math.tau; w.add('lamp', tube([(LX + math.cos(a) * 1.2, LY - 1.5, LZ + math.sin(a) * 1.2), (LX + math.cos(a) * 1.42, LY - .2, LZ + math.sin(a) * 1.42), (LX + math.cos(a) * 1.2, LY + 1.05, LZ + math.sin(a) * 1.2)], [.09] * 3, GOLD, 4, 4, 1, (0, 0, 1)))
w.add('lamp', ball((LX, LY - .5, LZ), (.75, .7, .75), FIRE, sub=2), 'g'); w.add('lamp', tube([(LX, LY - .2, LZ), (LX + .2, LY + .4, LZ), (LX + .05, LY + .9, LZ)], [.55, .35, .02], FIRE, 7, 4, 1, (0, 0, 1)), 'g'); [w.add('lamp', ball((LX + q * .26, LY - .45, LZ - .7), (.13, .19, .1), DARK, sub=1)) for q in (1, -1)]
for i in range(4):
    a = i / 4 * math.tau + .5
    for sh, mt in flame((math.cos(a) * 6.2, 9.0 + (i % 2) * 5, math.sin(a) * 6.2), 1.9, .55): w.add('wisps', sh, mt)
out['SoulWarden'] = w

# ------------------------------------------------------------------ Soul Judge (boss): a skeleton as tall as a hill. He drags himself along on his hands, and the souls he has judged burn inside his ribs
j = Asset('SoulJudge').seg('root', (0, 12, 6)).seg('smoke', (0, 4, 8), 'root').seg('spine', (0, 16, 5), 'root').seg('soulsA', (0, 27, 0), 'spine').seg('soulsB', (0, 27, 0), 'spine').seg('robe', (0, 34, 5), 'spine').seg2('drape', (8, 33, 6), 'robe').seg('neck', (0, 38, -1), 'spine').seg('head', (0, 42.5, -5), 'neck').seg('jaw', (0, 41.0, -5.5), 'head').seg('hat', (0, 50, -4), 'head').seg2('wing', (4.6, 53.4, -2.4), 'hat').seg('beads', (0, 35, -4), 'spine')
j.seg2('leg', (12.2, 34.5, 0), 'root').seg2('shin', (18.2, 20.5, 7.5), 'legR').seg('scroll', (0, 22, 3))
j.segs['shinL']['parent'] = 'legL'
KB = lambda p, n: mix(rgb('#7f6fa2'), rgb('#fff1d6'), .54 + .42 * n[1] - .2 * n[2]); robe = lambda p, n: mix(rgb('#5c0a2c'), rgb('#f0324a'), .42 + .4 * n[1] - .2 * n[2] + .1 * math.sin(math.atan2(p[0], p[2]) * 14)); inkc = lambda p, n: mix(rgb('#0f0a26'), rgb('#4a3a8c'), .42 + .5 * n[1] - .15 * n[2])
# spine and ribs
SP = [(0, 9, 9), (0, 15, 7.4), (0, 22, 7.2), (0, 29, 6.6), (0, 35, 3.6), (0, 40, -1.4)]; PS = catmull(SP, 13)
for i, p in enumerate(PS[:-1]):
    d = (PS[i + 1] - p).normalized(); mm = rot(math.degrees(math.atan2(d.z, d.y)), 0, 0); r = 1.7 + .5 * math.sin(i / 12 * math.pi); sg = 'spine'
    j.add(sg, lathe([(r * .7, -1.15), (r, -.8), (r * .82, 0), (r, .8), (r * .7, 1.15)], KB, 11, tuple(p), mm)); j.add(sg, spike(p + mm @ Vector((0, 0, r * .6)), p + mm @ Vector((0, -.8, r + 2.3)), .7, KB, (0, 0, 0), .7, 6, 3)); i % 2 and both(j, sg, spike(p + mm @ Vector((r * .6, 0, .3)), p + mm @ Vector((r + 1.6, .3, .8)), .5, KB, (0, 0, 0), .8, 5, 3)) if i < 5 else None
for i, (y, wd, dp, rr) in enumerate(((35.2, 8.4, 9.6, .95), (31.8, 9.9, 11.4, 1.0), (28.2, 10.4, 12.2, 1.0), (24.6, 9.8, 11.4, .95), (21.2, 8.4, 9.4, .86))):
    z0 = 6.4 - .3 * i if i else 3.6; both(j, 'spine', tube([(.8, y + 1.2, z0), (wd * .72, y + 1.9, z0 - .6), (wd, y - .4, z0 - dp * .45), (wd * .74, y - 3.0, z0 - dp * .92), (1.6 + (i > 2) * 2.4, y - 3.2 - (i > 2) * .6, z0 - dp * 1.08)], [rr * .9, rr * 1.15, rr * 1.1, rr, rr * (.75 if i < 3 else .1)], KB, 7, 13, 1))
j.add('spine', blob([tube([(0, 33.6, -6.4), (0, 29, -7.4), (0, 24.2, -6.4)], [1.5, 1.35, .7], KB, 8, 8, .55, (1, 0, 0)), ball((0, 33.4, -6.4), (2.5, 1.4, 1.0), KB)], .4, 380))
both(j, 'spine', tube([(1.2, 35.2, -5.6), (6, 37.0, -4.4), (12, 36.2, -.4)], [.95, .85, 1.3], KB, 8, 10)); both(j, 'spine', plate([(-3.4, 3.6), (3.4, 3.0), (2.4, -2), (.4, -5.6), (-1.6, -2)], 1.3, KB, rot(-20, 24, 0), (7.4, 33.4, 7.4), .4))
# pelvis, and below it nothing but ghost fire
j.add('root', blob([ball((0, 10.5, 8.4), (3.4, 2.8, 2.6), KB), ball((4.6, 12.4, 7.6), (3.6, 3.4, 1.4), KB, rot(0, -28, 24)), ball((-4.6, 12.4, 7.6), (3.6, 3.4, 1.4), KB, rot(0, 28, -24)), ball((2.6, 8, 7.0), (1.6, 1.8, 1.4), KB), ball((-2.6, 8, 7.0), (1.6, 1.8, 1.4), KB)], .45, 900, 4))
rnd = random.Random(6)
for i in range(13):
    a = i / 13 * math.tau; R_ = 4.2 + 2.8 * (i % 2); h_ = 9.5 - 3.6 * (i % 2) + rnd.uniform(-1, 1)
    for sh, mt in flame((math.cos(a) * R_, -.1, 9 + math.sin(a) * R_ * 1.15), h_, 2.3, (math.cos(a) * 1.6, 0, 2 + math.sin(a) * 1.4)): j.add('smoke', sh, mt) if mt == 't' or i % 2 == 0 else None
mist = lambda p, n: mix(rgb('#2f9fb0'), rgb('#d8fff4'), .4 + .5 * n[1])
for i in range(12): a = i / 12 * math.tau; j.add('smoke', ball((math.cos(a) * 7.4, 1.0, 9 + math.sin(a) * 8.6), (3.0, 1.1, 3.2), mist, sub=1), 't')
# the souls in his ribs, each with a face
def soul(seg, c, r, col=FIRE):
    c = Vector(c); d = Vector((c.x, 0, c.z)); t = Vector((-c.z, 0, c.x)).normalized() if d.length > .1 else Vector((1, 0, 0)); f_ = d.normalized() if d.length > .1 else Vector((0, 0, -1)); j.add(seg, ball(tuple(c), (r, r * 1.08, r), col, sub=2), 'g'); j.add(seg, tube([c - t * r * .3, c - t * r * 1.9 + Vector((0, r * .5, 0)), c - t * r * 3.0 + Vector((0, r * 1.2, 0))], [r * .86, r * .5, .02], col, 7, 6), 'g')
    for q in (1, -1): j.add(seg, ball(tuple(c + f_ * r * .9 + t * q * r * .36 + Vector((0, r * .15, 0))), (r * .17, r * .25, r * .17), DARK, sub=1))
    j.add(seg, ball(tuple(c + f_ * r * .94 - Vector((0, r * .34, 0))), (r * .17, r * .22, r * .17), DARK, sub=1))
for i in range(4): a = i / 4 * math.tau; soul('soulsA', (math.cos(a) * 4.6, 25 + (i % 2) * 5.4, math.sin(a) * 4.6 - .6), 1.55)
for i in range(3): a = i / 3 * math.tau + .5; soul('soulsB', (math.cos(a) * 2.9, 21.6 + i * 4.6, math.sin(a) * 2.9 - .6), 1.15, '#b8fff0')
# a judge's mantle, torn along the hem
MR = []
for i in range(9):
    t = i / 8; row = []
    for k in range(25): a = math.radians(-128 + 256 * k / 24); x, z = math.sin(a), math.cos(a); fold = 1 + .05 * math.sin(k * 2.1) * t; row.append(Vector((x * (5.6 + 8.0 * t ** .7) * fold, 39.0 - 2.0 * t - 21 * t * t * (.72 + .28 * z) - (1.5 if k % 2 else -1.1) * (t > .99), 1.6 + z * (4.4 + 6.8 * t ** .8) * fold)))
    MR.append(row)
def sheet_(R_, th, col):
    bm = bmesh.new(); O = [[bm.verts.new(B(p)) for p in r] for r in R_]; cen = Vector((0, 26, 2)); I = [[bm.verts.new(B(p + (Vector((0, p.y, 2)) - p).normalized() * th)) for p in r] for r in R_]; n_, m_ = len(R_), len(R_[0])
    for a in range(n_ - 1):
        for b in range(m_ - 1): bm.faces.new((O[a][b], O[a][b + 1], O[a + 1][b + 1], O[a + 1][b])); bm.faces.new((I[a][b], I[a + 1][b], I[a + 1][b + 1], I[a][b + 1]))
    for a in range(n_ - 1): bm.faces.new((O[a][0], O[a + 1][0], I[a + 1][0], I[a][0])); bm.faces.new((O[a][-1], I[a][-1], I[a + 1][-1], O[a + 1][-1]))
    for b in range(m_ - 1): bm.faces.new((O[0][b], I[0][b], I[0][b + 1], O[0][b + 1])); bm.faces.new((O[-1][b], O[-1][b + 1], I[-1][b + 1], I[-1][b]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return Shape(bm, col, 60)
j.add('robe', sheet_(MR, .5, robe))
for k in (0, 24): j.add('robe', tube([tuple(r[k]) for r in MR], [.62] * 9, GOLD, 6, 16))
j.add('robe', tube([tuple(v + Vector((0, .4, 0))) for v in MR[0]], [.9] * 25, GOLD, 7, 40))
for q in (1, -1):
    for i in range(3): L = 7.6 - i * 1.6; sh = tube([(8.6 + i * .4, 37.6 - i * .5, 1.4 + i * 2.2), (13 + i * .5, 38.8, 1.6 + i * 2.6), (14.6 + L * .35, 40 + L * .55, 2 + i * 3.0)], [1.5, 1.35, .03], GOLD if i == 1 else inkc, 8, 9, .5, (0, 0, 1)); j.add('robe', sh if q > 0 else mirror(sh))
j.add2('drape', strip([(7, 33, 10), (10, 25, 13), (9, 16, 15.5), (12, 9, 18)], [3.4, 4.2, 3.6, .3], .4, lambda p, n: mix(rgb('#5c0a2c'), rgb('#ff5a5a'), smooth(8, 33, p[1]) * .8 + .2 * n[1]), (1, 0, -.2), 14))
# skull, hat, beard
H_, J_ = skull(1700, None, KB, 1.25); HM = rot(-9, 0, 0); stamp(j, 'head', H_, (0, 45.4, -6.6), HM, 6.0); stamp(j, 'jaw', J_, (0, 45.2, -6.5), rot(-3, 0, 0), 6.0)
for q in (1, -1):
    for sh, mt in ((ball((2.52, 45.1, -10.4), (1.15, 1.05, .9), FIRE, sub=2), 'g'), (tube([(2.5, 45.5, -11.0), (3.6, 47.4, -11.4), (4.6, 50.0, -10.6), (4.8, 53.0, -9.2)], [.75, .8, .5, .01], FIRE, 7, 9), 't'), (tube([(5.3, 41.6, -7.4), (6.2, 37, -9.2), (5.4, 32.6, -10.4), (6.6, 28.6, -11.6)], [.9, 1.0, .7, .02], inkc, 7, 12, .8, (0, 0, 1)), 'm')): j.add('head', sh if q > 0 else mirror(sh), mt)
for x, L in ((0, 15), (1.5, 11.5), (-1.5, 12.4), (2.8, 8), (-2.8, 8.6)): j.add('jaw', tube([(x, 38.9, -11.6), (x * 1.25, 38.6 - L * .35, -14.0), (x * 1.0, 38.6 - L * .72, -14.2), (x * 1.5, 38.6 - L, -15.6)], [.9, 1.15, .75, .02], inkc, 7, 12, .8, (0, 0, 1)))
hatm = rot(-8, 0, 0); hp = Vector((0, 49.6, -5.2)); hat = lambda q: tuple(hp + hatm @ Vector(q))
j.add('hat', lathe([(6.0, -.4), (6.3, .2), (6.0, 1.9), (5.6, 2.0)], GOLD, 26, tuple(hp), hatm)); j.add('hat', lathe([(5.7, 1.2), (5.8, 4.4), (5.0, 5.8), (.1, 6.4)], inkc, 24, tuple(hp), hatm, 45)); j.add('hat', blob([ball(hat((0, 7.2, 2.2)), (4.4, 4.6, 2.6), inkc), ball(hat((0, 5, 2.4)), (4.9, 2.6, 2.6), inkc)], .5, 420)); j.add('hat', plate([(-2.6, -1.0), (-3.2, 1.6), (-1.6, 1.2), (0, 4.6), (1.6, 1.2), (3.2, 1.6), (2.6, -1.0), (0, -1.7)], 1.0, GOLD, hatm, hat((0, 2.2, -6.0)), .45)); j.add('hat', ball(hat((0, 2.6, -6.7)), (1.0, 1.2, .5), LILY, sub=2), 'g')
wingp = [(0, -.8), (0, .8), (5, 1.6), (10.5, 2.4), (13.0, 1.9), (13.8, .2), (12.6, -1.4), (9.5, -1.8), (4.6, -1.3)]
j.add2('wing', plate(wingp, .7, inkc, rot(0, 8, 6), (4.8, 53.4, -2.4))); j.add2('wing', plate([(x * .92 + .5, y * .62) for x, y in wingp], .9, robe, rot(0, 8, 6), (4.8, 53.4, -2.4))); wm = rot(0, 8, 6); j.add2('wing', tube([tuple(Vector((4.8, 53.4, -2.4)) + wm @ Vector((x, y, 0))) for x, y in wingp + wingp[:1]], [.3] * 10, GOLD, 5, 34)); tipc = Vector((4.8, 53.4, -2.4)) + wm @ Vector((12.4, -1.4, 0)); j.add2('wing', tube([tipc, tipc - Vector((0, 2.2, 0))], [.09, .09], GOLD, 4, 1, 1, (0, 0, 1))); j.add2('wing', ball(tuple(tipc - Vector((0, 3.1, 0))), 1.0, FIRE, sub=2), 'g'); j.add2('wing', spike(tipc - Vector((0, 3.8, 0)), tipc - Vector((0, 7.4, 0)), .5, RED, (0, 0, 0), 1, 6, 4, (0, 0, 1)))
# prayer beads, every third one a skull
BP = catmull([(5.6, 38.2, 1), (7.0, 34.5, -6.6), (4.4, 29.4, -10.2), (0, 27.2, -11.2), (-4.4, 29.4, -10.2), (-7.0, 34.5, -6.6), (-5.6, 38.2, 1)], 14); h0, _ = skull(200, FIRE, KB, 1, False)
for i, p in enumerate(BP):
    if i % 3 == 1: stamp(j, 'beads', h0, tuple(p), rot(0, -math.degrees(math.atan2(p.x, -p.z)), 0), 1.35)
    else: j.add('beads', ball(tuple(p), 1.05, RED if i % 3 else GOLD, sub=1, hard=80))
# arms he walks on: upper arm, forearm, and a hand like a house
S_, E_, W_ = Vector((12.2, 34.5, 0)), Vector((18.2, 20.5, 7.5)), Vector((16.4, 5.6, -5.4))
for sh in bone(S_, E_, 1.5, KB, 1.65, 8, (1.0, 0, 1.2), 10): j.add2('leg', sh)
j.add2('leg', ball(tuple(S_), (2.4, 2.3, 2.3), KB, sub=2))
for o in ((-.95, 0, -.4), (1.0, 0, .5)): [j.add2('shin', sh) for sh in bone(E_ + Vector(o), W_ + Vector(o) * .8, .95, KB, 1.6, 7, (o[0] * .7, 0, .5), 8)]
j.add2('shin', spike(E_ + Vector((0, 0, .5)), E_ + Vector((1.6, 2.4, 5.2)), 1.4, KB, (0, 0, 0), .9, 7, 4)); E2 = E_ * .32 + W_ * .68; ax = (W_ - E_).normalized(); am = Matrix((ax.cross(Vector((0, 0, 1))).normalized(), ax, ax.cross(Vector((0, 0, 1))).normalized().cross(ax))).transposed(); j.add2('shin', lathe([(2.3, -1.6), (2.7, -1.3), (2.6, 1.3), (2.2, 1.6)], IRON, 14, tuple(E2), am)); [j.add2('shin', ring(2.66, .3, GOLD, tuple(E2 + ax * d), am, 20, 5)) for d in (-1.4, 1.4)]
for sh in chain([E2 + Vector((2.2, -.6, 1)), E2 + Vector((3.8, -3.4, 2)), E2 + Vector((4.0, -6.0, 2.6))], .75, n=5): j.add2('shin', sh)
j.add2('shin', blob([ball((16.4, 3.6, -7.4), (3.3, 1.5, 3.0), KB), ball((16.4, 5.0, -5.4), (2.2, 1.6, 1.8), KB)], .4, 420))
for i in range(4):
    a = math.radians(-90 + (i - 1.5) * 17 - 4); d = Vector((math.cos(a), 0, math.sin(a))); b0 = Vector((16.4 + (i - 1.5) * 1.6, 3.4, -9.4)); L = (5.4, 6.3, 6.1, 5.0)[i]; k1, k2, k3 = b0 + d * L * .45 + Vector((0, 1.5, 0)), b0 + d * L * .85 + Vector((0, -.4, 0)), b0 + d * L * 1.18 + Vector((0, -2.9, 0))
    for p0, p1 in ((b0, k1), (k1, k2)): [j.add2('shin', sh) for sh in [tube([p0, (p0 + p1) / 2, p1], [.7, .5, .7], KB, 7, 2), ball(tuple(p1), .92, KB, sub=1, hard=80)]]
    j.add2('shin', tube([k2, (k2 + k3) / 2 + d * .5, k3], [.72, .5, .03], inkc, 7, 5))
tb = Vector((13.6, 3.4, -6.8)); [j.add2('shin', sh) for sh in bone(tb, tb + Vector((-2.6, .6, -2.6)), .7, KB, 1.5, 3)]; j.add2('shin', tube([tb + Vector((-2.6, .6, -2.6)), tb + Vector((-3.6, -.8, -4.0)), tb + Vector((-3.7, -2.9, -5.0))], [.75, .55, .03], inkc, 7, 5))
# the scroll of names winds round him
N = 40; SC = []
for i in range(N + 1): t = i / N; a = math.radians(-78 + 372 * t); r = 17.5 - 1.5 * math.sin(t * 5); SC.append(Vector((math.sin(a) * r, 8.5 + 31 * t * t * (1.6 - .6 * t) + 1.3 * math.sin(t * 13), 3 - math.cos(a) * r)))
def band(lo, hi, off, col, i0=0, i1=N):
    rows = []
    for i in range(i0, i1 + 1): o_ = Vector((SC[i].x, 0, SC[i].z - 3)).normalized(); p = SC[i] + o_ * off; rows.append([p + Vector((0, lo, 0)) - o_ * .12, p + Vector((0, hi, 0)) - o_ * .12, p + Vector((0, hi, 0)) + o_ * .12, p + Vector((0, lo, 0)) + o_ * .12])
    return loft(rows, col, 30)
paper = lambda p, n: mix(rgb('#c9a06a'), rgb('#fff2cc'), .62 + .25 * n[1] - .1 * n[2]); j.add('scroll', band(-1.9, 1.9, 0, paper)); j.add('scroll', band(1.75, 2.15, 0, RED)); j.add('scroll', band(-2.15, -1.75, 0, RED))
rnd = random.Random(2)
for i in range(1, N, 1):
    o_ = Vector((SC[i].x, 0, SC[i].z - 3)).normalized(); mm = rot(0, math.degrees(math.atan2(-o_.x, -o_.z)), 0)
    for y in (.95, 0, -.95): j.add('scroll', box(tuple(SC[i] + o_ * .22 + Vector((0, y, 0))), (rnd.uniform(.5, 1.1), .3, .12), '#ff4a5e', mm), 'g') if rnd.random() < .8 else None
    j.add('scroll', box(tuple(SC[i] + o_ * .22 + Vector((0, rnd.uniform(-.4, .4), 0))), (.26, 2.0, .12), '#ff4a5e', mm), 'g') if i % 2 else None
for e_, i in ((1, 0), (1, N)): p = SC[i]; j.add('scroll', tube([p - Vector((0, 3.0, 0)), p + Vector((0, 3.0, 0))], [.75, .75], IRON, 9, 1, 1, (0, 0, 1))); [j.add('scroll', ball(tuple(p + Vector((0, q * 3.2, 0))), .95, GOLD, sub=2)) for q in (1, -1)]
out['SoulJudge'] = j
finish(out, dict(SkullSpider=17, SoulWarden=24, SoulJudge=60), sys.argv)
