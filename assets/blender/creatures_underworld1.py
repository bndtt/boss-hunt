"""The Underworld's first three.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_underworld1.py [-- look back CandleImp]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'creatures_heaven2.py').read_text(); exec(compile(_src[:_src.index('# ----')], 'creatures_heaven2.py', 'exec'))
from underworld_kit import *
out = {}

# ------------------------------------------------------------------ Candle Imp: a grave candle that got up and left, still wearing its holder
c = Asset('CandleImp').seg('body', (0, 2.3, 0)).seg('flame', (0, 6.2, 0), 'body').seg2('arm', (1.6, 4.2, 0), 'body').seg('spark', (-3.0, 4.6, -1.9), 'armL').seg2('leg', (.85, 2.1, 0))
wax = lambda p, n: mix(mix(rgb('#8e6fb4'), rgb('#ffeccb'), smooth(1.6, 4.6, p[1]) * .7 + .3 * n[1] + .16), rgb('#b8fff0'), .75 * smooth(5.4, 6.7, p[1]))
rnd = random.Random(4); drips = []
for i in range(11):
    a = i / 11 * math.tau + .25; L = (1.0, 2.5, 1.5, 3.0, .8, 2.0)[i % 6]; front = math.sin(a) < -.55; L = min(L, .85) if front else L; r0, r1 = 1.42, 1.72
    drips.append(tube([(math.cos(a) * r0, 6.35, math.sin(a) * r0), (math.cos(a) * r1, 6.1 - L * .45, math.sin(a) * r1), (math.cos(a) * (r1 + .1), 6.1 - L, math.sin(a) * (r1 + .1))], [.36, .27, .34], wax, 7, 5, 1, (0, 1, .01)))
c.add('body', blob([ball((0, 2.9, 0), (1.95, 1.2, 1.85), wax), ball((0, 4.5, 0), (1.72, 1.9, 1.62), wax), ring(1.18, .42, wax, (0, 6.2, 0), None, 20, 8)] + drips, .15, 1700, 3, .2))
c.add('body', ball((0, 6.15, 0), (1.05, .28, 1.05), FIRE2, sub=2), 'g')
for q in (1, -1):
    for sh, mt in ((eye(.72, 4.75, -1.62, 1.35, 1.2, 14, DARK, -22), 'm'), (eye(.74, 4.7, -1.76, .95, .8, 14, FIRE, -22), 'g')): c.add('body', sh if q > 0 else mirror(sh), mt)
grin = [(-1.05, .42), (-.74, .05), (-.48, .24), (-.2, -.02), (.08, .22), (.36, -.02), (.62, .22), (.84, .04), (1.05, .42), (.74, -.42), (.46, -.3), (.2, -.62), (-.06, -.4), (-.34, -.64), (-.6, -.34), (-.84, -.36)]
c.add('body', plate([(x * 1.16, y * 1.3 - .02) for x, y in grin], .3, DARK, rot(6, 0, 0), (0, 3.62, -1.68))); c.add('body', plate(grin, .34, FIRE, rot(6, 0, 0), (0, 3.62, -1.74)), 'g')
for sh, mt in flame((0, 6.0, 0), 3.7, 1.02, (.1, 0, .5)): c.add('flame', sh, mt)
for x, z, h, r in ((.75, .1, 1.7, .42), (-.72, .2, 2.1, .46)):
    for sh, mt in flame((x, 6.1, z), h, r, (x * .3, 0, .2)): c.add('flame', sh, mt)
# the holder
c.add('body', lathe([(1.0, 1.75), (2.5, 1.85), (3.2, 2.45), (3.35, 2.95), (3.15, 2.95), (2.75, 2.45), (1.7, 2.3)], IRON, 22)); c.add('body', ring(3.27, .2, GOLD, (0, 2.95, 0), None, 26, 5)); c.add('body', ring(1.95, .22, GOLD, (0, 2.5, 0), None, 22, 5))
c.add('body', ring(.95, .24, GOLD, (0, 2.9, 4.1), rot(0, 0, 90), 18, 6)); c.add('body', ball((0, 2.75, 3.25), (.4, .36, .4), GOLD, sub=2))
for i in range(5): a = -math.pi / 2 + (i - 2) * .52; x, z = math.cos(a) * 3.05, math.sin(a) * 3.05; c.add('body', ball((x, 2.45, z), (.24, .24, .24), FIRE, sub=1), 'g')
c.add2('leg', blob([tube([(.82, 2.3, 0), (.95, 1.4, -.05), (.95, .6, 0)], [.58, .5, .55], wax, 9, 4), ball((1.0, .42, -.42), (.68, .42, 1.0), wax)], .13, 260, 3)); [c.add2('leg', ball((1.0 + d, .2, -1.32), (.2, .2, .22), '#ffeccb', sub=1)) for d in (-.36, 0, .36)]
c.add2('arm', tube([(1.35, 4.3, 0), (2.2, 3.95, -.35), (2.85, 3.5, -1.2)], [.48, .38, .36], wax, 9, 6)); c.add2('arm', ball((2.98, 3.5, -1.45), (.52, .5, .52), wax, sub=2))
c.add('armR', tube([(3.05, .5, -1.6), (3.05, 4, -1.6), (3.05, 7.4, -1.6)], [.15, .15, .15], GOLD, 7, 3)); c.add('armR', lathe([(.12, 1.9), (.4, 1.75), (.62, 1.15), (1.0, 0), (1.12, -.08), (.86, -.05), (.4, .9)], IRON, 12, (3.05, 6.9, -1.6), None, 28)); c.add('armR', ring(1.05, .13, GOLD, (3.05, 6.88, -1.6), None, 16, 5)); c.add('armR', ball((3.05, 8.95, -1.6), .27, GOLD, sub=1)); c.add('armR', ball((3.05, .4, -1.6), .28, GOLD, sub=1))
for sh, mt in flame((-3.0, 4.2, -1.75), 1.5, .5): c.add('spark', sh, mt)
out['CandleImp'] = c

# ------------------------------------------------------------------ Grave Toad: sat still so long that a graveyard grew on its back
t = Asset('GraveToad').seg('body', (0, 3.0, .4)).seg('jaw', (0, 3.6, -2.2), 'body').seg('sac', (0, 2.4, -4.2), 'body').seg('graves', (0, 5.6, 1.4), 'body').seg('lamp', (2.3, 11.0, 2.0), 'graves').seg2('legF', (2.6, 2.9, -2.4)).seg2('legB', (2.6, 2.7, 2.6))
hide = lambda p, n: mix(mix(rgb('#1f2a5e'), rgb('#6f86d8'), .42 + .5 * n[1] + .12 * math.sin(p[0] * 2.2) * math.cos(p[2] * 1.9)), rgb('#9ff0c8'), .95 * smooth(.05, -.75, n[1]) * smooth(4.6, 3.2, p[1]))
pale = lambda p, n: mix(rgb('#5fb8a8'), rgb('#e2ffe0'), .55 + .3 * n[1] - .4 * n[2])
t.add('body', blob([ball((0, 3.3, .9), (3.7, 2.5, 3.9), hide), ball((0, 4.0, -2.7), (3.35, 1.75, 2.5), hide), ball((0, 2.6, -1.0), (3.2, 1.7, 3.0), hide), ball((2.0, 5.5, -3.0), (1.15, 1.1, 1.15), hide), ball((-2.0, 5.5, -3.0), (1.15, 1.1, 1.15), hide)], .27, 1500, 5, .4))
t.add('body', ball((0, 3.42, -3.05), (2.85, .55, 2.2), '#8ffbe0', sub=2), 'g')
t.add('jaw', blob([ball((0, 2.75, -3.0), (3.1, .72, 2.35), pale), ball((0, 2.5, -1.6), (2.7, .8, 1.8), hide)], .2, 420, 4)); t.add('sac', ball((0, 2.05, -4.1), (1.75, 1.15, 1.35), lambda p, n: mix(rgb('#3fd6bc'), rgb('#d8ffe8'), .5 - .4 * n[2]), sub=3), 't')
for q in (1, -1):
    for sh, mt in ((ball((2.2, 5.75, -3.55), (.86, .84, .82), '#ffd94a', sub=2), 'g'), (ball((2.32, 5.72, -4.12), (.5, .2, .34), DARK, rot(0, -14, 0), sub=2), 'm'), (tube([(1.15, 6.15, -4.0), (2.1, 6.75, -3.95), (3.2, 6.1, -3.3)], [.18, .46, .16], hide, 8, 8), 'm'), (ball((.5, 4.75, -5.0), (.17, .13, .12), DARK, sub=1), 'm')): t.add('body', sh if q > 0 else mirror(sh), mt)
rnd = random.Random(3)
for i in range(15): a = rnd.uniform(-.5, 3.6); u = rnd.uniform(.35, .95); x, z = math.cos(a) * 3.55 * u, .9 + math.sin(a) * 3.7 * u; y = 3.3 + 2.5 * math.sqrt(max(.03, 1 - u * u)); r = rnd.uniform(.2, .4); t.add('body', ball((x, y, z), (r, r * .8, r), FIRE if i % 3 == 0 else '#8aa0ea', sub=1), 'g' if i % 3 == 0 else 'm')
stone = lambda p, n: mix(rgb('#5a5480'), rgb('#d9d4ee'), .5 + .42 * n[1] - .22 * n[2]); moss = lambda p, n: mix(rgb('#2f7a62'), rgb('#a6eeb0'), .5 + .5 * n[1])
def grave(x, y, z, w, h, m, seg='graves'):
    o = [(-w, 0), (w, 0), (w, h * .72), (w * .72, h * .93), (0, h), (-w * .72, h * .93), (-w, h * .72)]; stamp(t, seg, [(plate(o, .75, stone), 'm'), (ring(w * .42, .1, FIRE, (0, h * .62, -.4), rot(90, 0, 0), 14, 4), 'g'), (box((0, h * .28, -.38), (w * .9, .14, .1), DARK), 'm'), (box((0, h * .16, -.38), (w * .6, .14, .1), DARK), 'm')], (x, y, z), m); t.add(seg, ball((x, y + .3, z - .1), (w * 1.3, .5, .95), moss, sub=2))
grave(-1.6, 5.2, .7, 1.0, 3.2, rot(-6, 12, 13)); grave(1.75, 5.0, 2.3, .85, 2.6, rot(-4, -20, -17)); grave(-1.5, 4.5, 3.4, .75, 2.1, rot(10, 24, 16))
for sh in (box((0, .6, 0), (1.9, 1.2, 1.9), stone, None, .1), ball((0, 1.95, 0), (.95, .85, .95), stone, sub=2), lathe([(1.75, 2.7), (1.6, 2.95), (.55, 3.7), (.3, 3.75)], stone, 4, m=rot(0, 45, 0), hard=20), ball((0, 4.05, 0), (.42, .4, .42), stone, sub=2), spike((0, 4.2, 0), (0, 5.4, 0), .3, stone, (0, 0, 0), 1, 6, 3, (0, 0, 1))): stamp(t, 'graves', [(sh, 'm')], (.35, 5.5, .9), rot(-3, 8, -4))
t.add('graves', ball((.35, 7.45, -.1), (.36, .36, .2), FIRE, sub=1), 'g')
bark = lambda p, n: mix(rgb('#2a1a3a'), rgb('#7c5a80'), .5 + .5 * n[1])
t.add('graves', tube([(.9, 5.2, 3.0), (1.3, 7.4, 3.4), (.7, 9.4, 3.2), (1.6, 11.4, 2.5), (2.4, 11.9, 1.9)], [.42, .32, .26, .18, .05], bark, 7, 12)); t.add('graves', tube([(.9, 9.0, 3.2), (-.2, 10.3, 3.7), (-.9, 11.6, 3.5)], [.2, .14, .03], bark, 5, 6))
t.add('lamp', tube([(2.35, 11.8, 1.95), (2.35, 10.9, 1.95)], [.05, .05], DARK, 4, 1, 1, (0, 0, 1))); t.add('lamp', lathe([(.45, .85), (.85, .5), (.98, 0), (.85, -.5), (.45, -.85)], lambda p, n: mix(rgb('#ff2f3c'), rgb('#ffb05a'), .5 + .4 * math.sin(p[1] * 9)), 10, (2.35, 10.0, 1.95), hard=60), 'g'); [t.add('lamp', lathe([(.5, y - .1), (.5, y + .1)], IRON, 10, (2.35, 10.0, 1.95))) for y in (.92, -.92)]; t.add('lamp', tube([(2.35, 9.0, 1.95), (2.35, 8.2, 1.95)], [.13, .05], RED, 5, 1, 1, (0, 0, 1)))
for x, y, z, k, tn, ln in ((-2.6, 4.3, 1.9, .62, 0, (-.5, 0)), (2.7, 4.1, .6, .55, 1, (.6, -.1)), (-.4, 5.2, 3.4, .5, 2, (0, .5))): [t.add('graves', sh, mt) for sh, mt in lily((x, y, z), k, tn, ln, petals=5)]
def toes(seg, x, z, r=.32, n=4, L=1.5, yaw=0):
    for i in range(n): a = math.radians(yaw - 90 + (i - (n - 1) / 2) * 32); t.add2(seg, tube([(x, .5, z), (x + math.cos(a) * L * .6, .5, z + math.sin(a) * L * .6), (x + math.cos(a) * L, .26, z + math.sin(a) * L)], [r * 1.3, r * .75, r * .9], pale, 6, 4, .8)); t.add2(seg, ball((x + math.cos(a) * L, .27, z + math.sin(a) * L), (r * 1.15, .27, r * 1.15), FIRE, sub=1), 'g')
t.add2('legF', blob([ball((2.8, 2.9, -2.3), (1.1, 1.2, 1.1), hide), tube([(2.8, 2.9, -2.4), (4.4, 2.5, -2.6), (4.3, .7, -3.2)], [1.0, .75, .62], hide, 9, 7)], .2, 420, 4)); toes('legF', 4.3, -3.4, yaw=-12)
t.add2('legB', blob([ball((3.2, 2.7, 2.6), (1.5, 1.75, 2.3), hide), tube([(3.4, 3.2, .9), (4.7, 2.0, 1.9), (4.5, .75, 3.4)], [.95, .8, .6], hide, 9, 7), tube([(4.5, .7, 3.5), (4.8, .55, 2.0), (4.9, .5, .8)], [.65, .55, .5], hide, 9, 4)], .2, 520, 4)); toes('legB', 4.9, .9, .34, 4, 1.7, 16)
out['GraveToad'] = t

# ------------------------------------------------------------------ Ferryman: rows a boat of ribs over dry land, and the mist under it carries him
f = Asset('Ferryman').seg('boat', (0, 1.6, 0)).seg('mist', (0, .7, 0)).seg('robe', (0, 2.4, 1.6), 'boat').seg('head', (0, 9.6, 1.0), 'robe').seg('hem', (0, 3.6, 2.2), 'robe').seg('oar', (2.2, 7.0, .2), 'robe').seg('lamp', (0, 7.6, -7.9), 'boat').seg('jaw', (0, 3.0, -6.6), 'boat').seg2('wisp', (2.4, 3.2, 4.4), 'boat')
wood = lambda p, n: mix(rgb('#22163f'), rgb('#7a5aa8'), .46 + .4 * n[1] + .1 * math.sin(p[1] * 7 + p[2] * .5)); cloak = lambda p, n: mix(rgb('#141a48'), rgb('#4f63c0'), .42 + .4 * n[1] - .25 * n[2] + .1 * math.sin(math.atan2(p[0], p[2] - 1.5) * 9)); hay = lambda p, n: mix(rgb('#9a5f22'), rgb('#ffd98a'), .52 + .35 * n[1] + .16 * math.sin(math.atan2(p[0], p[2] - .9) * 26))
def hull(z, inset=0):
    """Half breadth, keel height and side height of the boat at z."""
    u = z / 7.4; w = 2.75 * max(0, 1 - abs(u) ** 2.6) ** .7 + .12; lift = 2.0 * abs(u) ** 3; return max(.08, w - inset), 1.0 + lift + inset * .8, 2.9 + lift * 1.35
rows = []
for i in range(17):
    z = -7.3 + i * 14.6 / 16; w, k, s = hull(z); w2, k2, _ = hull(z, .34); rows.append([(-w, s, z), (-w * .86, (s + k) / 2 - .1, z), (-w * .42, k + .06, z), (0, k - .12, z), (w * .42, k + .06, z), (w * .86, (s + k) / 2 - .1, z), (w, s, z), (w2, s, z), (w2 * .8, (s + k2) / 2, z), (0, k2 + .1, z), (-w2 * .8, (s + k2) / 2, z), (-w2, s, z)])
f.add('boat', loft(rows, wood, 45))
for q in (1, -1): f.add('boat', tube([(q * hull(z)[0], hull(z)[2] + .08, z) for z in [-7.3 + i * 14.6 / 10 for i in range(11)]], [.2] * 11, GOLD, 5, 26))
for i in range(7):
    z = -4.8 + i * 1.6; w, k, s = hull(z); L = 1.2 - .1 * abs(i - 3); both(f, 'boat', tube([(.1, k - .2, z), (w * .62, k + .02, z), (w * 1.09, (s + k) / 2, z), (w * 1.1, s + .1, z), (w * .8, s + L, z)], [.22, .3, .3, .26, .04], BONE, 6, 12, 1, (0, 0, 1)))
H_, J_ = skull(900); stamp(f, 'boat', H_, (0, 4.6, -7.4), rot(-6, 0, 0), 1.6); stamp(f, 'jaw', J_, (0, 4.5, -7.3), rot(4, 0, 0), 1.6)
for q in (1, -1): f.add('boat', (lambda sh: sh if q > 0 else mirror(sh))(tube([(1.1, 5.7, -6.9), (2.3, 6.6, -6.4), (2.5, 8.0, -6.7), (2.0, 9.0, -7.5)], [.5, .42, .26, .02], IRON, 8, 10)))
f.add('boat', tube([(0, 5.8, -6.6), (0, 8.4, -6.4), (0, 9.4, -7.2), (0, 9.0, -8.1)], [.2, .17, .14, .08], IRON, 6, 10, 1, (1, 0, 0)))
f.add('lamp', tube([(0, 9.0, -8.1), (0, 8.3, -8.1)], [.05, .05], IRON, 4, 1, 1, (0, 0, 1))); f.add('lamp', lathe([(.12, 1.1), (.75, .75), (.8, .62), (.1, .55)], IRON, 6, (0, 7.4, -8.1), hard=15)); f.add('lamp', lathe([(.7, -.72), (.8, -.6), (.5, -.55)], IRON, 6, (0, 7.4, -8.1), hard=15)); f.add('lamp', lathe([(.5, -.55), (.66, 0), (.5, .58)], FIRE, 6, (0, 7.4, -8.1), hard=30), 'g')
for i in range(6): a = i / 6 * math.tau; f.add('lamp', tube([(math.cos(a) * .7, 6.75, -8.1 + math.sin(a) * .7), (math.cos(a) * .72, 8.05, -8.1 + math.sin(a) * .72)], [.06, .06], GOLD, 4, 1, 1, (0, 0, 1)))
f.add('boat', tube([(0, 4.6, 6.7), (0, 6.2, 7.2), (0, 7.4, 6.6), (0, 7.2, 5.6), (0, 6.5, 5.9)], [.5, .44, .34, .24, .06], wood, 8, 12, 1, (1, 0, 0)))
R1 = [(2.05, 2.6), (1.95, 3.6), (1.62, 5.6), (1.5, 7.2), (1.72, 8.4), (1.2, 9.3), (.5, 9.7)]
f.add('robe', lathe(R1, cloak, 26, (0, 0, 1.6), None, 60, wob=lambda a, h: 1 + .07 * math.sin(a * 9) * smooth(8.6, 4, h))); f.add('robe', ring(1.62, .24, RED, (0, 5.9, 1.6), None, 22, 5, squash=1.6)); f.add('robe', strip([(.5, 5.9, -.05), (.7, 4.8, -.3), (.65, 3.7, -.5)], [.5, .6, .8], .16, RED)); f.add('robe', strip([(-.1, 5.9, -.05), (-.25, 5.0, -.3), (-.2, 4.2, -.45)], [.5, .6, .7], .16, RED))
for i in range(9): a = i / 9 * math.tau; d = Vector((math.cos(a), 0, math.sin(a))); f.add('hem', tube([Vector((0, 4.0, 1.6)) + d * 1.7, Vector((0, 2.9, 1.7)) + d * 2.1, Vector((0, 1.9, 2.0)) + d * 2.35], [.75, .55, .03], cloak, 6, 5, .5, tuple(d)))
f.add('robe', lathe([(2.6, 7.4), (2.7, 7.6), (1.9, 8.9), (.9, 9.6)], hay, 24, (0, 0, 1.5), None, 40, wob=lambda a, h: 1 + (.09 if int(a * 24 / math.tau + .5) % 2 else -.03) * smooth(8.6, 7.4, h)))
f.add('head', ball((0, 10.5, .9), (1.12, 1.25, 1.1), DARK, sub=2)); [f.add('head', sh, 'g') for sh in (eye(.44, 10.45, -.2, .85, .55, 12, FIRE, -20), mirror(eye(.44, 10.45, -.2, .85, .55, 12, FIRE, -20)))]
f.add('head', lathe([(.06, 13.9), (.5, 13.5), (1.9, 12.4), (3.75, 11.0), (3.85, 10.8), (3.5, 10.95), (1.6, 11.9), (.4, 12.4)], hay, 26, (0, 0, .9), rot(9, 0, 0), 40)); f.add('head', ring(3.75, .15, RED, (0, 10.8, 2.6), rot(9, 0, 0), 30, 5)); f.add('head', ball((0, 13.87, 3.07), .3, GOLD, sub=1))
for x, L in ((0, 4.6), (.5, 3.2), (-.5, 3.6), (.85, 2.2), (-.85, 2.3)): f.add('head', tube([(x, 10.0, -.1), (x * 1.5, 9.8 - L * .35, -.95), (x * 1.2, 9.8 - L * .7, -1.0), (x * 1.9, 9.8 - L, -1.5)], [.3, .46, .3, .01], lambda p, n: mix(rgb('#5f8fd0'), rgb('#f2ffff'), smooth(5.6, 9.6, p[1]) + .2 * n[1]), 7, 9, 1, (0, 0, 1)))
[f.add('robe', tube(P, [.75, .85, 1.0], cloak, 9, 7)) for P in ([(1.2, 8.4, 1.5), (2.5, 7.6, .7), (2.3, 7.4, -.4)], [(-1.2, 8.4, 1.5), (-1.6, 6.9, .1), (.3, 5.9, -.9)])]
top, low = Vector((1.3, 11.6, -1.3)), Vector((5.4, .3, 1.6)); at_ = lambda u: tuple(top + (low - top) * u); od = (low - top).normalized()
f.add('oar', tube([at_(0), at_(.5), at_(.8)], [.17, .17, .17], wood, 7, 3)); f.add('oar', ring(.24, .1, GOLD, at_(.04), None, 10, 4)); om = Matrix((Vector((0, 0, 1)).cross(-od).normalized(), -od, Vector((0, 0, 1)))).transposed()
stamp(f, 'oar', [(plate([(-.25, 1.6), (.25, 1.6), (.75, .5), (.8, -1.4), (.35, -2.1), (-.35, -2.1), (-.8, -1.4), (-.75, .5)], .36, wood, ridge=.5), 'm'), (ring(.4, .1, FIRE, (0, -.6, -.2), rot(90, 0, 0), 12, 4), 'g')], at_(.86), om)
for u in (.34, .56): f.add('oar', ball(at_(u), (.5, .45, .5), BONE, sub=2)); [f.add('oar', tube([Vector(at_(u)) + Vector((-.3 + d * .24, .3 - d * .26, -.4)), Vector(at_(u)) + Vector((.1 + d * .24, .1 - d * .26, -.6))], [.15, .12], BONE, 5, 1)) for d in range(3)]
mistc = lambda p, n: mix(rgb('#3aa9b8'), rgb('#dcfff6'), .4 + .5 * n[1]); rnd = random.Random(9)
for i in range(12): a = i / 12 * math.tau; f.add('mist', ball((math.cos(a) * rnd.uniform(1.9, 2.9), rnd.uniform(.45, .8), math.sin(a) * rnd.uniform(4.6, 6.4)), (rnd.uniform(1.2, 1.7), rnd.uniform(.4, .65), rnd.uniform(1.4, 2.0)), mistc, sub=2), 't')
for i in (1, -1):
    for sh, mt in flame((2.5, 3.4, 4.4), 1.6, .5): f.add('wispR' if i > 0 else 'wispL', sh if i > 0 else mirror(sh), mt)
out['Ferryman'] = f
finish(out, dict(CandleImp=10, GraveToad=13, Ferryman=15), sys.argv)
