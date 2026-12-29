"""The Labyrinth, the first three.   sh tools/blender.sh creatures_maze1.py [-- look back Argus | -- try Argus]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from maze_kit import *
from maze_kit import _t, _shape
out = {}

# ------------------------------------------------------------------ Argus: the watchman of the maze. A bird of bronze with a hundred eyes in its tail, and never all of them asleep
a = Asset('Argus').seg('body', (0, 7.6, .8)).seg('neck', (0, 9.8, -1.4), 'body').seg('head', (0, 14.4, -3.0), 'neck').seg('jaw', (0, 14.0, -3.8), 'head').seg('fan', (0, 8.6, 3.6), 'body').seg2('fan', (.5, 8.6, 3.9), 'body').seg2('wing', (2.2, 10.0, -.4), 'body').seg2('wingB', (6.8, 11.0, .3), 'wing')
COB, COBL, VIOL = _t('#142c84', '#3c78e0'), _t('#1c48ac', '#68a8f4'), _t('#34148c', '#7848d8'); EYEC, EYEL = '#e88c08', '#ffd458'
BF = [P3('#84440c', '#e0982c', '#ffd878'), P3('#5c280c', '#b86c18', '#f0b048'), P3('#142c84', '#2c5cc4', '#6cacf4')]
bd = blob([ball((0, 8.0, .8), (2.3, 2.5, 3.3), BRZ, rot(24, 0, 0)), ball((0, 9.0, -.9), (2.0, 2.1, 2.0), BRZ), ball((1.4, 7.4, .6), (1.4, 1.7, 1.8), BRZ), ball((-1.4, 7.4, .6), (1.4, 1.7, 1.8), BRZ)], .3, 420, 3); a.add('body', bd)
a.add('body', pelt(bd, 150, .74, lambda p: (p.x * .1, -1, .5), lambda p: 1.5, lambda p, r: 2 if p.y > 9 and p.z < -1.2 and r < .75 else 0 if r < .6 else 1, BF, 2, lambda p, n: p.z < 3.4, .16, -.04, .7, .3))
NK = Limb([(0, 9.2, -1.2), (0, 11.2, -2.6), (0, 12.9, -2.3), (0, 14.4, -3.0)], [1.9, 1.35, 1.15, 1.35], (1, 0, 0), 1, 10); a.add('neck', skin_(NK, 0, 1, 7, COB, 10)); a.add('neck', scales(NK, .94, .04, 9, 9, 1.0, lambda i, j: 2 if (i + j) % 3 else 0, BF, -180, 180, .2, 4))
for u, r_ in ((.30, 1.0), (.36, 1.0)): a.add('neck', ring(NK.r(u) * 1.24, .2, BRZL, tuple(NK.pos(u)), turn_to(NK.frame(u)[0]), 12, 5))
# an eagle's skull in a mask of gold
FA, FS = Vector((0, 14.9, -3.5)), 1.16; FM = rot(-16, 0, 0); H, X = head_of(a, 'head', FM, FA, FS); at_f = lambda sh: moved(sh, FM, FA, FS)
X(carved([[(0, -1.5, -5.1), (.12, -1.45, -5.05), (.1, -1.7, -5.0), (.06, -1.8, -5.0), (0, -1.8, -5.0)], [(0, -.1, -5.25), (.36, -.2, -5.0), (.4, -.7, -4.7), (.2, -1.0, -4.6), (0, -.9, -4.6)], [(0, .95, -4.4), (.66, .7, -4.2), (.86, -.15, -3.9), (.6, -.5, -3.7), (0, -.4, -3.7)], [(0, 1.45, -3.0), (1.0, 1.15, -2.8), (1.35, .0, -2.4), (1.1, -.55, -2.2), (0, -.4, -2.2)]], [BRZL, _t('#7c4008', '#d08c28')], lambda i, j: 1 if j == 2 else 0, 24))
X(carved([[(0, 1.6, -3.0), (1.1, 1.3, -2.8), (1.45, .1, -2.4), (1.2, -.6, -2.2), (0, -.5, -2.2)], [(0, 2.15, -1.8), (1.5, 1.9, -1.6), (1.9, .5, -1.4), (1.6, -.8, -1.2), (0, -.8, -1.2)], [(0, 2.3, -.2), (1.5, 2.0, -.1), (2.0, .5, 0), (1.7, -1.0, .2), (0, -1.0, .2)], [(0, 1.7, 1.4), (1.0, 1.4, 1.4), (1.3, .3, 1.4), (1.1, -.9, 1.4), (0, -.9, 1.4)]], [COB, VIOL], lambda i, j: 1 if j == 0 else 0, 26))
H(tube([(.35, 1.35, -3.9), (1.1, 1.55, -3.0), (1.9, 1.75, -1.7), (2.3, 2.6, -.2)], [.14, .36, .4, .04], BRZL, 6, 7, .8, (0, 1, 0), 26)); H([(s, mt) for s, mt in glare((1.5, .85, -2.35), rot(0, -36, 0) @ rot(0, 0, 16), .78, .66, EYEC, EYEL)])
X(locks([((0, 1.9 + .1 * i, -1.6 + .6 * i), (0, 1, .35 + .12 * i), (0, .2, -1), 3.9 - .3 * abs(i - 1), 1.0, -.16, i % 2, .4) for i in range(5)] + [((q * (.7 + .1 * i), 1.8, -1.0 + .6 * i), (q * (.36 + .1 * i), 1, .4 + .15 * i), (0, .2, -1), 3.0 - .3 * i, .9, -.16, 2, .4) for q in (1, -1) for i in range(3)], BF))
at_k = lambda sh: at_f(moved(sh, rot(-20, 0, 0), (0, 0, 0), 1, (0, -.8, -1.6))); a.add('jaw', at_f(ball((0, -.75, -2.6), (.7, .3, 1.0), EYEC, None, 1)), 'g'); a.add('jaw', at_k(carved([[(0, -.75, -4.3), (.2, -.7, -4.2), (.14, -.95, -4.1), (0, -1.0, -4.0)], [(0, -.75, -3.4), (.62, -.65, -3.2), (.5, -1.15, -3.0), (0, -1.25, -3.0)], [(0, -.6, -1.8), (1.0, -.5, -1.6), (.9, -1.3, -1.4), (0, -1.4, -1.4)]], [BRZL, WINE], lambda i, j: 1 if j == 0 else 0, 24)))
# legs: feathers above, scales and daggers below
INK2 = _t('#181830', '#5c6088'); KN, AN = Vector((2.5, 4.6, 2.9)), Vector((2.9, 1.1, -.1)); HP = Vector((1.6, 7.8, .3)); a.seg2('leg', tuple(HP)).seg2('shin', tuple(KN), 'leg')
L1 = blob([ball(tuple(HP + Vector((.3, -.6, -.1))), (1.7, 2.3, 2.0), BRZ, rot(-20, 0, 0)), tube([HP, HP.lerp(KN, .5), KN], [1.7, 1.4, .9], BRZ, 9, 4)], .26, 190, 2); a.add2('leg', L1); a.add2('leg', pelt(L1, 40, .66, lambda p: (0, -1, .5), lambda p: 1.4, lambda p, r: 2 if r < .3 else r > .65, BF, 5, lambda p, n: n.x > -.6, .18, -.05, .66, .3))
L2 = Limb([KN, KN.lerp(AN, .5) + Vector((0, 0, .2)), AN], [.84, .62, .7], (1, 0, 0), 1, 8); a.add2('shin', skin_(L2, 0, 1, 4, BRZL, 8)); two2(a, 'shin', belly(L2, .06, .96, 6, 70, 0, 1.12, (BRZL, BRZD))); a.add2('shin', spike(KN + Vector((0, .1, .3)), (0, .2, 1), 1.9, .36, BRZD, 5))
for dx, L, w_ in ((-1.0, 3.1, .5), (.05, 3.8, .54), (1.1, 3.1, .5)):
    d = Vector((dx * .55, 0, -1)).normalized(); t0 = AN + Vector((dx * .3, -.35, -.2)); t1 = Vector((AN.x, .42, AN.z)) + d * L * .66; a.add2('shin', tube([t0, (t0 + t1) / 2 + UP * .3, t1], [.5, w_, .34], BRZ, 7, 4)); a.add2('shin', tube([t1 - d * .1, t1 + d * 1.0 + UP * .5, t1 + d * 2.0 - UP * .4], [.46, .34, .02], INK2, 5, 4, 1, (1, 0, 0), 30))
a.add2('shin', tube([AN + Vector((0, -.3, .2)), (AN.x, .5, 1.3), (AN.x, .1, 2.2)], [.44, .32, .02], INK2, 6, 4))
# wings: blades of bronze that it throws. Held like a shield on either side
BLD = (_t('#a86820', '#f8cc70'), _t('#7c4414', '#cc8c38'), COBL); BL2 = (_t('#1c3c94', '#4c88e4'), _t('#142868', '#2c5cb8'), BRZL)
AR = [Vector((2.0, 9.8, -.5)), Vector((4.4, 10.9, -.2)), Vector((6.8, 11.0, .3)), Vector((9.8, 9.2, -.4)), Vector((11.4, 6.6, -1.5))]
a.add2('wing', tube(AR[:3], [1.0, .9, .74], BRZ, 8, 6)); a.add2('wingB', tube(AR[2:], [.76, .58, .2], BRZ, 8, 6)); a.add2('wingB', ball(tuple(AR[2]), .92, BRZL, None, 1))
IN, OUT_ = Limb(AR[:3], [1, .8]), Limb(AR[2:], [.8, .2])
for i in range(5): u = .16 + .2 * i; p = IN.pos(u); two2(a, 'wing', plume(p + Vector((0, 0, .1)), (.34 + .10 * i, -1, .16), 4.0 + .5 * i, 1.7, (.3, .1, -1), BL2 if i % 2 else BLD, .12, .03))
for i in range(8): u = .04 + .13 * i; p = OUT_.pos(u); two2(a, 'wingB', plume(p + Vector((0, 0, .15)), (.60 + .20 * i, -1 + .075 * i, .02), 5.6 + (.9, 1.2, 1.4, 1.5, 1.3, 1.0, .6, 0)[i], 1.6, (.35, .1, -1), BLD if i % 2 else BL2, .12, .03))
for L, sg, n_ in ((IN, 'wing', 5), (OUT_, 'wingB', 6)): a.add2(sg, locks([(L.pos((i + .4) / n_) + Vector((0, .5 - .55 * k, -.55)), (.45 + .1 * i * (sg == 'wingB'), -1, -.1), (.2, .3, -1), 2.7 - .1 * i, 1.35, -.02, (i + k) % 2, .3) for i in range(n_) for k in range(2)], BF))
# the wheel: every feather carries an eye, and every eye looks at you
FC = Vector((0, 9.0, 3.6)); FAN = ((COB, _t('#101c60', '#2850b0'), BRZL), (VIOL, _t('#240c60', '#5030a8'), BRZL)); tilt = rot(10, 0, 0); q_ = random.Random(3)
def eyed(sg, ang, R0, L, w, cols, ew, z):
    d = Vector((math.cos(ang), math.sin(ang), 0)); p0 = FC + tilt @ (d * R0 + Vector((0, 0, z))); dt = tilt @ d; f = tilt @ Vector((0, 0, -1)); [a.add(sg, s) for s in plume(p0, dt, L, w, f, cols, .1, 0, ((.10, 0), (.2, .45), (.9, .74), (.74, .9), (0, 1)), .2)]; a.add(sg, tube([p0 + f * .1, p0 + dt * L * .72 + f * .25], [.2, .12], BRZL, 4, 1, 1, V3))
    side = 1 if d.x > .15 else -1 if d.x < -.15 else 0; m = tilt @ rot(0, 0, 12 * side)
    [a.add(sg, s, mt) for s, mt in eyeof(p0 + dt * L * .75 + f * .42, m, ew, ew * .56, EYEC, EYEL, BRZL)]; [a.add(sg, s, mt) for s, mt in eyeof(p0 + dt * L * .75 - f * .42, tilt @ rot(0, 180, 0) @ rot(0, 0, -12 * side), ew * .9, ew * .5, EYEC, EYEL, BRZL)]
for i in range(15): g = math.radians(-14 + 208 * i / 14); eyed('fan' if 5 <= i <= 9 else 'fanR' if i < 5 else 'fanL', g, 1.8, 15.6 if i % 2 else 14.8, 3.9, FAN[i % 2], 1.22, .6)
for i in range(12): g = math.radians(-8 + 196 * (i + .5) / 12); eyed('fan' if 4 <= i <= 7 else 'fanR' if i < 4 else 'fanL', g, 1.4, 10.4, 3.2, FAN[(i + 1) % 2], 1.04, 0)
a.add('body', lathe([(.1, .5), (1.5, .4), (1.9, 0), (1.6, -.3), (.1, -.4)], BRZL, 14, tuple(FC), tilt @ rot(-90, 0, 0), 30))
out['Argus'] = a

SIZES = dict(Argus=23, Gorgon=27, Chimera=26)
more = pathlib.Path(__file__).parent / 'creatures_maze1b.py'
for f in (more, more.with_name('creatures_maze1c.py')):
    if 'try' not in sys.argv or any(f"Asset('{n}')" in f.read_text() for n in sys.argv): exec(compile(f.read_text(), f.name, 'exec'))
if 'weigh' in sys.argv:
    for nm in sys.argv:
        if nm in out: print(nm, *heaviest(out[nm], 40), sep='\n')
    sys.exit()
if 'try' in sys.argv:
    for nm in [n for n in sys.argv[sys.argv.index('try') + 1:] if n in out]: paint(nm, out[nm], SIZES[nm])
    sys.exit()
finish(out, SIZES, sys.argv, BG)
