"""The Labyrinth, the two strongest and the boss.   sh tools/blender.sh creatures_maze2.py [-- look back Minotaur | -- try Minotaur]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from maze_kit import *
from maze_kit import _t, _shape
out = {}
want = lambda n: 'try' not in sys.argv or n in sys.argv

# ------------------------------------------------------------------ Hundredhand: jailer of the titan. One day it tore out the gate it was told to guard, and has carried it ever since
if want('Hundredhand'):
    h = Asset('Hundredhand').seg('body', (0, 12, 1)).seg('head', (0, 12.6, -5.4), 'body').seg2('look', (5.4, 17.4, -1.6), 'body').seg('gate', (0, 21, 2.4), 'body').seg('door', (5.6, 31.0, 2.4), 'gate').seg2('grab', (4.2, 11.4, -4.6), 'body').seg2('claw', (9.8, 7.6, -8.4), 'grab').seg2('high', (4.4, 16.6, 3.4), 'body').seg2('fist', (10.8, 20.4, 5.4), 'high')
    BLK, BLKL = _t('#1c1218', '#64505a'), _t('#2c1c20', '#7c6468'); TER, TERL, TERD = _t('#8c2c0c', '#ec7c3c'), _t('#b04818', '#ffa868'), _t('#5c1c0c', '#b0502c'); ICE, ICEL = '#1498b4', '#58d0dc'
    HC_ = (BLK, TER, BLKL)
    bd = blob([ball((0, 12.2, .6), (5.6, 5.0, 5.4), BLK), ball((0, 14.6, 1.4), (5.0, 4.2, 4.4), BLK), ball((0, 11.0, -2.6), (4.2, 3.6, 3.4), BLK), ball((4.0, 13.4, -.6), (2.6, 3.0, 3.6), BLK), ball((-4.0, 13.4, -.6), (2.6, 3.0, 3.6), BLK)], .5, 520, 3); h.add('body', bd)
    # it is painted like an old jar: black figures, clay red, rings of waves
    def band(sg, L, u0, u1, k=1.05, n=7):
        """A clay-red band round a limb with a row of black waves on it."""
        add = (lambda s, mt='m': h.add2(sg, s, mt)) if sg + 'R' in h.segs else (lambda s, mt='m': h.add(sg, s, mt)); add(skin_(L, u0, u1, 2, TER, 12, k)); F = []; um, w = (u0 + u1) / 2, (u1 - u0)
        for i in range(n):
            a0 = i / n * math.tau; Q = [ring_at(L, um + w * y, a0 + q * math.tau / n, k + .05) for q, y in ((.0, -.3), (.26, .1), (.0, .34), (-.26, .1))]; F.append(facing(Q, Q[0] + Q[2] - L.pos(um) * 2))
        add(_shape(F, BLK)); [add(ring(L.r(u) * k * 1.0, L.r(u) * .055, TERL, tuple(L.pos(u)), turn_to(L.frame(u)[0]), 10, 3)) for u in (u0, u1)]
    # six arms to walk on
    ARMS = [('A', (4.4, 12.6, -3.0), (9.6, 17.4, -8.6), (10.8, 4.4, -13.6), -38), ('B', (5.0, 13.0, .8), (12.8, 18.0, .6), (17.2, 4.4, -.6), -84), ('C', (4.4, 13.0, 4.4), (10.0, 17.6, 9.6), (12.4, 4.4, 14.6), -140)]
    for k, s0, el, wr, yaw in ARMS:
        s0, el, wr = Vector(s0), Vector(el), Vector(wr); h.seg2('leg' + k, tuple(s0)); U_ = Limb([s0, s0.lerp(el, .5) + UP * .9, el], [2.0, 1.95, 1.45], (0, 0, 1) if k != 'B' else (0, 0, 1), 1, 12); FO = Limb([el, el.lerp(wr, .4) + (el - s0).normalized() * 1.0, wr], [1.5, 1.6, 1.05], (0, 0, 1), 1, 12)
        h.add2('leg' + k, skin_(U_, 0, 1, 4, BLK, 10)); h.add2('leg' + k, skin_(FO, 0, 1, 4, BLK, 10)); h.add2('leg' + k, ball(tuple(el), 1.62, BLK, None, 1)); band('leg' + k, U_, .4, .66); band('leg' + k, FO, .3, .52)
        two2(h, 'leg' + k, [skin_(FO, .8, .98, 1, BRZ, 12, 1.24), ring(FO.r(.8) * 1.26, .2, BRZL, tuple(FO.pos(.8)), turn_to(FO.frame(.8)[0]), 10, 4), ring(FO.r(.98) * 1.26, .2, BRZL, tuple(FO.pos(.98)), turn_to(FO.frame(.98)[0]), 10, 4)])
        # the hand stands on its fingers
        M = rot(0, yaw, 0) @ rot(-128, 0, 0); two2(h, 'leg' + k, [moved(s, M, tuple(wr), 1.62) for s in hand(HC_, ((-34, 42), (-38, 44), (-34, 42), (-26, 40)), (52, -6, 26), 15, TERL, 6, 3, 1.05, fine=False)])
    # the gate it stole: two columns, a beam, a gable with the sign of the maze, and one door that still hangs on
    G = lambda s, mt='m': h.add('gate', s, mt)
    for q in (1, -1): [G(s) for s in column((q * 7.0, 17.6, 2.6), 14.4, 1.45, MARL, MARD, 10)]
    G(box((0, 33.2, 2.6), (19.0, 2.3, 4.0), MAR)); G(box((0, 34.7, 2.6), (20.4, .7, 4.8), MARL)); [G(box((x, 33.2, .5), (1.0, 1.5, .3), BRZL)) for x in (-8, -4.8, -1.6, 1.6, 4.8, 8)]
    G(plate([(-10.2, 0), (6.4, 0), (5.2, 1.3), (5.8, 2.2), (4.0, 3.3), (0, 5.4)][::1], 3.0, MARD, None, (0, 35.0, 2.8))); G(tube([(-10.6, 35.2, 2.6), (0, 41.0, 2.6)], [.62, .62], MARL, 4, 1, 3.4, (0, 0, 1), 30)); G(tube([(3.9, 38.9, 2.6), (0, 41.0, 2.6)], [.62, .62], MARL, 4, 1, 3.4, (0, 0, 1), 30)); G(rock((8.4, 35.8, 2.4), (2.6, 1.7, 2.6), MARL, 4, 11)); G(maze(lambda x, y: (x, 37.0 + y, 1.2), (0, 0, -1), 1.6, 3, .15, ICEL, 4), 'g'); G(lathe([(.1, 0), (.8, .3), (.3, 1.2), (.9, 1.9), (.1, 2.8)], BRZL, 8, (0, 40.6, 2.6))); G(spike((-10.4, 35.6, 2.6), (-.5, 1, 0), 2.6, .55, BRZL, 5))
    G(box((0, 17.0, 2.6), (17.6, 1.0, 3.8), MARD, rot(0, 0, 0))); DR = rot(0, 24, -3); W = lambda x, y, z=0: Vector((5.5, 31.6, 1.6)) + DR @ Vector((x, y, z)); h.add('door', box(tuple(W(-2.4, -6.2)), (4.8, 12.4, .5), VERD, DR)); [h.add('door', box(tuple(W(-2.4, y, -.32)), (4.9, .7, .3), BRZL, DR)) for y in (-1.0, -6.2, -11.4)]; [h.add('door', ball(tuple(W(x, y, -.4)), .3, BRZL, None, 1)) for y in (-3.6, -8.8) for x in (-3.8, -1.0)]; h.add('door', ring(.9, .16, BRZL, tuple(W(-4.0, -6.2, -.9)), DR @ rot(80, 0, 0), 10, 4))
    # the arms that hold it, the arms that reach for you, the arms that wait their turn
    for p0, el, wr, sg in (((3.6, 16.4, 1.4), (10.6, 18.6, 3.6), (8.6, 24.0, 2.8), 'gate'),):
        U_ = Limb([p0, Vector(p0).lerp(Vector(el), .5) + UP * -.6, el], [1.9, 1.7, 1.2], V3, 1, 10); FO = Limb([el, Vector(el).lerp(Vector(wr), .5) + Vector((.6, 0, 0)), wr], [1.25, 1.35, .9], (1, 0, 0), 1, 10)
        for L in (U_, FO): two2(h, sg, [skin_(L, 0, 1, 5, BLK, 10)])
        two2(h, sg, [ball(el, 1.3, BLK, None, 2)]); two2(h, sg, [skin_(FO, .5, .8, 1, BRZ, 10, 1.22), skin_(U_, .3, .6, 1, TER, 10, 1.06)]); M = frame((-.55, .75, -.35), (-.8, -.4, -.1))
        two2(h, sg, [moved(s, M, wr, 1.35) for s in hand(HC_, ((40, 40), (42, 40), (44, 40), (46, 40)), (40, 40, 30), 6, TERL, 6, 3, fine=False)])
    def arm(a_sg, f_sg, p0, el, wr, r, k, M, pose, cl=0.0, bend=(0, 0, 0)):
        p0, el, wr = Vector(p0), Vector(el), Vector(wr); U_ = Limb([p0, p0.lerp(el, .5) + Vector(bend), el], [r * 1.15, r * 1.15, r * .9], V3, 1, 10); FO = Limb([el, el.lerp(wr, .45) - Vector(bend) * .3, wr], [r * .92, r, r * .62], V3, 1, 10); h.add2(a_sg, skin_(U_, 0, 1, 4, BLK, 9)); h.add2(f_sg, ball(tuple(el), r * .98, BLK, None, 1)); h.add2(f_sg, skin_(FO, 0, 1, 4, BLK, 9)); band(f_sg, FO, .22, .5, 1.05, 8); h.add2(a_sg, skin_(U_, .5, .74, 1, TER, 10, 1.06)); two2(h, f_sg, [skin_(FO, .74, .96, 1, BRZ, 10, 1.26)] + [ring(FO.r(u) * 1.3, .16, BRZL, tuple(FO.pos(u)), turn_to(FO.frame(u)[0]), 10, 4) for u in (.74, .96)] + [moved(s, M, tuple(wr), k) for s in hand(HC_, nail=TERL, seg=6, n=3, claws=cl, fine=False, **pose)])
    OPEN_ = dict(curl=((6, 26), (2, 28), (6, 26), (14, 28)), thumb=(54, 26, 16), spread=17)
    arm('grab', 'claw', (3.8, 11.2, -3.6), (9.8, 7.6, -8.4), (9.4, 8.8, -15.4), 1.5, 1.7, frame((-.12, .8, -.55), (-.3, -.45, -1)), OPEN_, .8, (0, -1.0, 0)); arm('high', 'fist', (4.2, 16.2, 3.0), (11.6, 19.8, 5.2), (15.8, 26.2, 2.8), 1.45, 1.6, frame((.3, 1, -.25), (-.2, -.2, -1)), OPEN_, .8, (0, -1.0, 0))
    # three helmets. Nobody knows what is inside them, only that it looks back
    CR = [P3('#6c1c0c', '#d85c20', '#ffb070'), P3('#1c1218', '#4c3c44', '#84707c')]
    def head(sg, at, m, k, cw, cl_, both_=False):
        A_ = lambda s, mt='m': (h.add2 if both_ else h.add)(sg, moved(s, m, at, k), mt)
        for s, mt in helm(BRZ, BRZD, BRZL, ICEL): A_(s, mt)
        for s in crest([(-3.0 * cw, 2.6, 1.0), (-1.9 * cw, 4.0, .9), (0, 4.6, .8), (1.9 * cw, 4.0, .9), (3.0 * cw, 2.6, 1.0)], lambda u: (math.sin((u - .5) * 2.7), math.cos((u - .5) * 2.7), .15), cl_, CR, 1.7, (0, 0, 0), 3, 1): A_(s)
        A_(tube([(0, -1.6, .4), (0, -4.6, 2.2)], [2.0, 2.2], BLK, 10, 2, 1, (1, 0, 0)))
    head('head', (0, 13.4, -7.4), rot(-6, 0, 0), 1.6, 1.0, 2.6); head('look', (6.4, 21.4, -2.6), rot(0, -20, 0) @ rot(-6, 0, -8), 1.0, .9, 2.4, True)
    out['Hundredhand'] = h

# ------------------------------------------------------------------ Minotaur: king of the maze. He could have left long ago. He carved the way out into his shield so that everybody can see it
if want('Minotaur'):
    b = Asset('Minotaur').seg('body', (0, 14.6, .6)).seg('torso', (0, 16.4, .6), 'body').seg('head', (0, 27.6, -4.4), 'torso').seg('jaw', (0, 26.0, -7.0), 'head').seg2('arm', (7.4, 25.6, .2), 'torso').seg2('fore', (11.8, 19.6, 1.4), 'arm').seg('axe', (12.9, 16.2, -6.6), 'foreR').seg('shield', (-12.9, 16.4, -6.2), 'foreL').seg('cape', (0, 26.4, 3.6), 'torso').seg('tail', (0, 14.0, 3.6), 'body')
    FB = [P3('#8c7c74', '#d4c6b4', '#f4ead8'), P3('#6c5c5c', '#b4a498', '#dccebc'), P3('#a4968a', '#e6dac8', '#fff6e4')]; MN = [P3('#2c1c24', '#6c5054', '#b08c80'), P3('#20141c', '#4c383c', '#84645c'), P3('#3c2828', '#846860', '#ccac98')]; FBS, FBD, FBL = _t('#8c7e78', '#dccebc'), _t('#2c1c28', '#6c5458'), _t('#a09084', '#ece0cc'); CRI, CRIL, CRID = _t('#6c0c18', '#cc2c34'), _t('#941824', '#f05048'), _t('#3c0814', '#841824'); RED, REDL = '#a80c18', '#e02018'
    pick = lambda p, r: 0 if r < .5 else 1 if r < .85 else 2
    b.add('body', blob([ball((0, 15.0, .6), (3.9, 2.6, 2.9), FBS), ball((2.0, 13.6, .6), (2.2, 2.4, 2.4), FBS), ball((-2.0, 13.6, .6), (2.2, 2.4, 2.4), FBS)], .36, 260, 2))
    t0 = blob([ball((0, 18.0, .4), (4.3, 3.1, 2.9), FBS), ball((0, 22.6, .2), (6.8, 4.6, 4.2), FBS), ball((3.4, 22.8, -2.2), (3.5, 2.6, 2.3), FBL), ball((-3.4, 22.8, -2.2), (3.5, 2.6, 2.3), FBL), ball((6.6, 25.4, .2), (3.0, 2.9, 3.0), FBS), ball((-6.6, 25.4, .2), (3.0, 2.9, 3.0), FBS), ball((0, 27.4, 1.6), (5.4, 3.6, 3.8), FBS), *[ball((q * 1.25, 18.9 - 1.7 * i, -2.0 + .12 * i), (1.4, .95, .9), FBL) for q in (1, -1) for i in range(3)]], .4, 760, 2); b.add('torso', t0)
    b.add('torso', pelt(t0, 120, 1.0, lambda p: (p.x * .12, -1, .3), lambda p: 2.6 if p.y > 25 else 1.9, pick, FB, 3, lambda p, n: (p.z > .6 or p.y > 24.6 or abs(p.x) > 6.4), .24, -.06, .56, .34))
    b.add('torso', locks([((x * 1.25, 29.4 - .1 * x * x + dy, -1.6 + 1.7 * k), (x * .16, .7 - .3 * k, .6 + .3 * k), (0, .6, -1), 5.4 - .2 * abs(x), 2.4, -.2, (i + k) % 3, .4) for k, dy in enumerate((0, .7, .3)) for i, x in enumerate((-3.6, -2.4, -1.2, 0, 1.2, 2.4, 3.6))], MN)); b.add('torso', locks([((x * 1.3, 26.6 - .5 * abs(x), -3.6 + .3 * abs(x)), (x * .12, -1, -.2), (0, 0, -1), 3.6 - .4 * abs(x), 1.7, .06, i % 3, .4) for i, x in enumerate((-2.4, -1.2, 0, 1.2, 2.4))], MN))
    # straps across the chest, a belt, a skirt of leather strips
    [b.add('torso', tube([(q * 6.2, 27.0, -1.4), (q * 3.8, 25.0, -4.6), (0, 22.0, -4.6), (-q * 3.8, 17.6, -2.4)], [.6, .7, .7, .55], BRZD, 5, 10, .5, (0, 0, 1))) for q in (1, -1)]; b.add('torso', lathe([(.1, .8), (1.8, .6), (2.5, 0), (.1, -.3)], BRZL, 14, (0, 21.6, -4.7), rot(-86, 0, 0), 30)); b.add('torso', maze(lambda x, y: (x, 21.6 + y, -5.66 + .16 * (x * x + y * y) * .5), (0, 0, -1), 1.6, 3, .15, REDL, 7), 'g')
    b.add('body', ring(4.0, .62, BRZ, (0, 16.4, .6), None, 18, 5, 50, 1.3)); [b.add('body', ring(4.1, .2, BRZL, (0, y, .6), None, 20, 4)) for y in (15.7, 17.1)]
    HIP = lambda a_, v, k=1.0: Vector((math.sin(a_) * (3.7 + 1.9 * v) * k, 16.2 - 6.4 * v, .6 - math.cos(a_) * (3.1 + 1.9 * v) * k)); [b.add('body', s) for s in cloth([[HIP(math.radians(18 * i), v, .97 + .035 * (i % 2)) for i in range(21)] for v in (0, .5, 1.1)], CRI, CRID)]
    for i in range(14):
        b0, b1 = [math.radians(360 * (i + q) / 14 + 12.86) for q in (-.4, .4)]; am = (b0 + b1) / 2; b.add('body', cloth([[HIP(b0, v, 1.07), HIP(b1, v, 1.07)] for v in (0, .5, .92)], BRZD, BRZD)[0]); rx = Vector((math.cos(am), .0, math.sin(am))); b.add('body', plate([(-.8, .5), (.8, .5), (.7, -.6), (0, -1.4), (-.7, -.6)], .24, BRZL, Matrix((rx, UP, rx.cross(UP))).transposed(), tuple(HIP(am, .92, 1.12)), .4))
    # legs of a bull
    HP, KN, HK, AN = Vector((3.0, 14.4, .8)), Vector((5.4, 9.2, -2.8)), Vector((5.9, 5.2, 2.6)), Vector((6.4, 1.4, .2)); b.seg2('leg', tuple(HP)).seg2('shin', tuple(KN), 'leg')
    L1 = blob([ball(tuple(HP + Vector((.6, -.9, -.2))), (3.1, 4.0, 3.5), FBS, rot(26, 0, 0)), tube([HP, HP.lerp(KN, .55) + Vector((.4, 0, -.4)), KN], [3.1, 2.9, 2.2], FBS, 10, 5)], .36, 280, 2); b.add2('leg', L1); b.add2('leg', pelt(L1, 62, .95, lambda p: (0, -1, .4), lambda p: 1.9, pick, FB, 5, lambda p, n: n.x > -.6, .22, -.06, .56, .34)); two2(b, 'leg', [greave(HP + Vector((.5, -1.2, -.6)), KN + Vector((0, .6, 0)), [3.5, 3.3, 2.5], (.35, .1, -1), 60, (.0, .12), .14, .2, BRZ, BRZL, 4, 5, .2)])
    L2 = tube([KN, KN.lerp(HK, .5) + Vector((0, 0, .5)), HK, HK.lerp(AN, .5), AN], [2.3, 2.2, 1.6, 1.3, 1.45], FBD, 10, 11); b.add2('shin', L2); b.add2('shin', pelt(L2, 60, .9, lambda p: (0, -1, .45), lambda p: 2.1, pick, MN, 9, lambda p, n: p.y > 2.4, .24, -.02, .52, .34)); b.add2('shin', locks([(AN + Vector((math.cos(a_) * .9, 1.3, math.sin(a_) * .9)), (math.cos(a_) * .5, -1, math.sin(a_) * .5), (math.cos(a_), 0, math.sin(a_)), 1.9, 1.0, .02, i % 3, .4) for i, a_ in enumerate([j / 9 * math.tau for j in range(9)])], MN))
    for dx in (-.95, .95): b.add2('shin', moved(carved([[(0, 1.9, -.9), (.66, 1.9, -.7), (.66, 1.9, .7), (0, 1.9, .8)], [(0, 0, -2.3), (.78, 0, -1.6), (.8, 0, 1.0), (0, 0, 1.2)]], [_t('#241820', '#746068')], None, 30), rot(0, -10, 0), (AN.x + dx, 0, AN.z), 1.22))
    [b.add2('shin', s) for s in [greave(KN + Vector((0, .2, 0)), HK + Vector((-.1, .6, -2.2)), [2.6, 2.5, 1.8], (.1, .2, -1), 66, (.2, .1), .14, .2, BRZ, BRZL, 4, 5, .2)]]
    b.add('tail', tube([(0, 14.6, 3.2), (0, 13.6, 6.2), (.8, 9.6, 7.6), (1.8, 6.6, 6.8)], [.7, .5, .4, .4], FBS, 7, 9, 1, (1, 0, 0))); b.add('tail', locks([((1.8, 7.0, 6.8), (math.cos(a_) * .4, -1, math.sin(a_) * .4), (math.cos(a_), 0, math.sin(a_)), 3.6, 1.3, .1, i % 3, .5) for i, a_ in enumerate((0, 1.26, 2.5, 3.8, 5.0))], MN))
    # the head: black skin, a face of bronze, and horns with the maze in them
    FA, FS = Vector((0, 28.6, -6.6)), 1.72; FM = rot(-20, 0, 0); H, X = head_of(b, 'head', FM, FA, FS); at_f = lambda sh: moved(sh, FM, FA, FS)
    X(carved([[(0, .1, -7.0), (.9, 0, -6.9), (1.5, -.5, -6.7), (1.45, -1.25, -6.5), (.9, -1.65, -6.4), (0, -1.45, -6.4)], [(0, .75, -5.9), (1.0, .6, -5.8), (1.8, -.2, -5.6), (1.75, -1.3, -5.4), (1.1, -1.8, -5.3), (0, -1.5, -5.3)], [(0, 1.2, -4.0), (.95, 1.1, -3.9), (1.65, .3, -3.7), (1.85, -.9, -3.5), (1.4, -1.6, -3.4), (0, -1.4, -3.4)], [(0, 2.0, -2.3), (1.4, 1.9, -2.2), (2.4, 1.0, -1.8), (2.6, -.4, -1.5), (2.0, -1.5, -1.3), (0, -1.4, -1.4)], [(0, 2.9, -.6), (1.9, 2.7, -.5), (3.0, 1.5, -.3), (3.0, -.2, 0), (2.3, -1.5, .2), (0, -1.5, 0)], [(0, 2.9, 1.6), (1.7, 2.6, 1.6), (2.6, 1.4, 1.6), (2.6, -.2, 1.6), (2.0, -1.4, 1.6), (0, -1.4, 1.6)]], [FBS, FBD, _t('#4c1424', '#a84050'), _t('#4c3c50', '#a08898')], lambda i, j: 2 if j == 4 else 3 if i == 0 else 0, 26, (3, 0))); X(ball((0, -1.7, -4.6), (1.0, .5, 1.6), REDL, None, 1), mt='g')
    X(carved([[(0, 1.05, -5.75), (.7, .85, -5.6), (.5, .6, -5.5), (0, .7, -5.5)], [(0, 1.75, -4.2), (.95, 1.45, -4.0), (.8, .9, -3.9), (0, 1.1, -3.9)], [(0, 2.7, -2.5), (1.5, 2.4, -2.3), (1.4, 1.6, -2.1), (0, 1.9, -2.1)], [(0, 3.7, -.9), (1.1, 3.2, -.8), (1.0, 2.5, -.6), (0, 2.8, -.5)], [(0, 4.5, .3), (.12, 4.3, .3), (.1, 4.0, .4), (0, 4.1, .5)]], [BRZ, BRZL], lambda i, j: 1 if j == 1 or (i % 2 and j == 0) else 0, 24)); X(maze(lambda x, y: (x, 2.3 + .8 * y, -3.72 + .72 * y + .5 * abs(x)), (0, .6, -1), .56, 3, .2, REDL, 9), mt='g')
    H([(s, mt) for s, mt in glare((1.95, 1.0, -2.75), rot(0, -32, 0) @ rot(0, 0, 22), .98, .72, RED, REDL)]); H(tube([(.9, 1.5, -4.1), (1.7, 1.9, -3.2), (2.7, 2.4, -1.8), (3.3, 3.0, -.4)], [.12, .44, .5, .05], BRZL, 6, 7, .8, (0, 1, 0), 26))
    H(plate([(-.34, -.1), (.05, -.26), (.4, .02), (.24, .3), (-.2, .2)], .3, INK, rot(0, -14, 10), (.72, -.5, -6.95))); H(plate([(-.18, -.04), (.04, -.13), (.22, .02), (.1, .16)], .3, REDL, rot(0, -14, 10), (.72, -.5, -7.02)), mt='g'); X(ring(.62, .17, BRZL, (0, -1.75, -7.05), rot(78, 0, 0), 12, 6)); H(tube([(2.6, .8, -.2), (4.6, 1.0, .2), (6.0, .2, .3)], [.5, .95, .05], FBS, 7, 6, .4, (0, 0, 1), 30))
    H(locks([((1.0 + .7 * i, 2.7 - .2 * i, -.4), (.5 * i, .9, .5), (0, .4, -1), 2.2, 1.2, -.1, i, .4) for i in range(3)] + [((2.4, -1.1 - .1 * i, -1.6 + 1.1 * i), (.5, -1, .3), (1, 0, -.2), 2.6, 1.3, 0, i, .4) for i in range(3)], MN))
    HP_ = [(2.2, 2.3, .2), (5.0, 3.0, .8), (8.2, 3.6, .2), (10.4, 6.0, -1.6), (10.2, 9.2, -3.0)]; HR_ = [1.25, 1.3, 1.1, .75, .04]; HL_ = Limb(HP_, HR_, (0, 0, 1), 1, 10); HC2 = lambda p, n: mix(_t('#1c1420', '#5c4c58')(p, n), _t('#8c7464', '#e4d0b0')(p, n), smooth(36.0, 42.0, p[1])); H(tube(HP_, HR_, HC2, 9, 14, 1, (0, 0, 1), 40)); H([(skin_(HL_, .0, .10, 1, BRZ, 10, 1.14), 'm')]); H(ring(HL_.r(.1) * 1.14, .18, BRZL, tuple(HL_.pos(.1)), turn_to(HL_.frame(.1)[0]), 12, 4))
    q_ = random.Random(6); F = [] # rings with gaps and the walls between them, cut into the horn and still hot
    U_ = [.18, .28, .38, .48, .58, .68]
    for i, u in enumerate(U_):
        g_ = q_.uniform(0, math.tau); A = [g_ + .5 + (math.tau - 1.0) * j / 9 for j in range(10)]
        for a0, a1 in zip(A, A[1:]): p, q = ring_at(HL_, u, a0, 1.05), ring_at(HL_, u, a1, 1.05); t = HL_.frame(u)[0] * .12; F.append(facing([p - t, q - t, q + t, p + t], (p + q) / 2 - HL_.pos(u)))
        if i % 2 == 0: p, q = ring_at(HL_, u, A[0], 1.05), ring_at(HL_, U_[i + 1], A[0], 1.06); nr = out_at(HL_, u, A[0]); s = (q - p).cross(nr).normalized() * .12; F.append(facing([p - s, q - s, q + s, p + s], nr))
    H(_shape(F, REDL), mt='g')
    at_j = lambda sh: at_f(moved(sh, rot(-15, 0, 0), (0, -.15, 0), 1, (0, -1.6, -.6))); [two2(b, 'head', [at_f(claw((x, -1.5, z), (.05, -1, -.05), L, .24, IVO, 0, 5))]) for x, z, L in ((.45, -6.3, .5), (1.15, -5.9, 1.0), (1.35, -5.0, .55))]; two2(b, 'jaw', [at_j(claw((x, -1.8, z), (.04, 1, -.05), L, .22, IVO, 0, 5)) for x, z, L in ((.4, -6.0, .5), (.8, -5.7, .9))]); b.add('jaw', at_j(carved([[(0, -1.75, -6.3), (.8, -1.75, -6.2), (.8, -2.3, -6.0), (0, -2.5, -5.9)], [(0, -1.75, -4.2), (1.3, -1.7, -4.0), (1.2, -2.6, -3.8), (0, -2.8, -3.8)], [(0, -1.6, -1.0), (2.0, -1.5, -.8), (1.8, -2.5, -.6), (0, -2.7, -.6)]], [FBS, FBD], lambda i, j: 1 if j == 0 else 0, 26))); b.add('jaw', at_j(locks([((x, -2.4, -4.8 + .4 * abs(x)), (x * .2, -1, .05), (0, 0, -1), 2.0 - .5 * abs(x), .9, .06, i % 3, .5) for i, x in enumerate((-1.2, -.6, 0, .6, 1.2))], MN)))
    # arms
    UA = Limb([(7.0, 25.6, .2), (10.4, 23.0, .8), (11.8, 19.6, 1.4)], [3.0, 2.9, 2.2], V3, 1, 11); FO = Limb([(11.8, 19.6, 1.4), (12.9, 17.4, -2.2), (12.9, 16.4, -5.6)], [2.2, 2.4, 1.5], (0, 1, 0), 1, 11)
    for sg, L in (('arm', UA), ('fore', FO)): s_ = skin_(L, 0, 1, 6, FBS, 11); b.add2(sg, s_); sg == 'arm' and b.add2(sg, pelt(s_, 46, .95, lambda p: (.1, -1, .3), lambda p: 2.0, pick, FB, 11, lambda p, n: n.x > -.4, .22, -.05, .56, .34))
    b.add2('fore', ball((11.8, 19.6, 1.4), 2.25, FBS, None, 2)); two2(b, 'fore', [skin_(FO, .3, .95, 4, BRZ, 11, 1.16)] + [ring(FO.r(u) * 1.2, .2, BRZL, tuple(FO.pos(u)), turn_to(FO.frame(u)[0]), 12, 5) for u in (.3, .62, .95)])
    two2(b, 'arm', lames((7.8, 26.0, .2), (4.0, 3.5, 3.9), (-90, 84), (74, -20), 4, (BRZ, BRZL), BRZL, 1.06, None, 7, .3)); two2(b, 'arm', [spike((10.0 + .6 * i, 29.2 - 1.3 * i, -.6 + .4 * i), (.7 + .3 * i, 1 - .3 * i, -.1), 3.0 - .3 * i, .7, IVO, 5) for i in range(3)])
    M = frame((0, 0, -1), (-1, 0, 0)); two2(b, 'fore', [moved(s, M, (12.9, 16.4, -5.7), 1.18) for s in [moved(x, None, (0, 0, 0), 1.24) for x in hand((FBL, FBD, FBS), nail=None, seg=7, n=4, fat=1.15, **dict(GRIP, thumb=(8, 78, 60)))]])
    # the axe that the maze is named after
    AX = Vector((12.4, 16.2, -8.4)); AM = rot(0, 0, -15) @ rot(-6, 0, 0); W = lambda x, y, z=0: AX + AM @ Vector((x, y, z)); b.add('axe', tube([W(0, -11), W(0, 19)], [.5, .46], _t('#3c1420', '#8c3c40'), 8, 1, 1, V3)); [b.add('axe', ring(.6, .2, BRZL, tuple(W(0, y)), AM, 10, 4)) for y in (-10.6, -7, -3, 3, 7, 10.6, 18.2)]; b.add('axe', tube([W(0, -11), W(0, -13.4)], [.55, .05], BRZL, 6, 1, 1, V3)); b.add('axe', spike(W(0, 19), AM @ UP, 4.2, .75, BRZL, 6))
    ST, STL_ = _t('#8c98a8', '#eef4f8'), _t('#5c6478', '#b4c0cc')
    for q in (1, -1):
        O = [(q * x, y) for x, y in ((.4, 1.5), (2.6, 2.4), (4.6, 5.0), (6.0, 3.6), (6.7, 1.2), (6.8, -1.2), (6.0, -3.8), (4.6, -5.0), (2.6, -2.4), (.4, -1.5))]; b.add('axe', plate(O[::q], .9, BRZ, AM, tuple(W(0, 14.4)), .55, 20, (q * 2.6, 0)))
        ed = [(5.1, 5.9), (6.7, 3.8), (7.6, 1.3), (7.6, -1.3), (6.7, -4.0), (5.1, -5.9)]; inn = [(4.5, 4.9), (5.7, 3.4), (6.4, 1.2), (6.4, -1.2), (5.7, -3.6), (4.5, -4.9)]; F = []
        for i in range(5):
            for z in (1, -1): F.append(facing([W(q * inn[i][0], 14.4 + inn[i][1], .22 * z), W(q * ed[i][0], 14.4 + ed[i][1], 0), W(q * ed[i + 1][0], 14.4 + ed[i + 1][1], 0), W(q * inn[i + 1][0], 14.4 + inn[i + 1][1], .22 * z)], AM @ Vector((q * .3, 0, z))))
        b.add('axe', _shape(F, ST))
        b.add('axe', maze(lambda x, y, q=q: W(q * 3.6 + x, 14.4 + y, -.52), AM @ Vector((0, 0, -1)), 1.5, 3, .16, REDL, 3 + q), 'g')
    # the shield: bronze, as wide as a door, and on it the way out
    SC, SM = Vector((-13.6, 16.8, -9.0)), rot(0, 14, 0); SW = lambda x, y, z=0: SC + SM @ Vector((x, y, z)); R0 = 6.6; bow = lambda r_: -1.5 * (1 - (r_ / R0) ** 2)
    b.add('shield', lathe([(.1, 1.5), (2.4, 1.32), (4.4, .85), (5.8, .3), (5.9, -.2), (.1, .9)], BRZ, 18, tuple(SC), SM @ rot(-90, 0, 0), 24)); b.add('shield', ring(6.2, .5, BRZL, tuple(SC), SM @ rot(90, 0, 0), 20, 5)); b.add('shield', ring(5.55, .16, CRIL, tuple(SW(0, 0, -.45)), SM @ rot(90, 0, 0), 20, 3))
    b.add('shield', lathe([(.1, 1.44), (2.4, 1.38), (4.4, .93), (5.4, .5), (5.4, .3), (.1, .8)], _t('#3c0814', '#94202c'), 18, tuple(SC), SM @ rot(-90, 0, 0), 24)); b.add('shield', maze(lambda x, y: SW(x, y, -1.62 + 1.62 * (math.hypot(x, y) / 6.6) ** 2 - .12), SM @ Vector((0, 0, -1)), 4.9, 5, .075, REDL, 12, True, 26), 'g'); [b.add('shield', ball(tuple(SW(math.cos(i / 10 * math.tau) * 6.2, math.sin(i / 10 * math.tau) * 6.2, -.45)), .42, BRZL, None, 1)) for i in range(10)]
    # a cape made of the banners of those who came to kill him
    MA = lambda u, v: Vector((math.sin(math.radians(u)) * (6.8 + 4.4 * v ** 1.2) * (1 + .05 * math.sin(u * .24) * v), 28.6 - 22.5 * v - (1.8 * math.sin(u * .21 + 1) * v * v), 1.6 - math.cos(math.radians(u)) * (2.0 + 5.4 * v) * (1 + .07 * math.sin(u * .24 + 2) * v)))
    [b.add('cape', s) for s in cloth([[MA(u, v) for u in range(106, 255, 14)] for v in (0, .22, .46, .72, 1)], CRI, CRIL)]; b.add('cape', tube([MA(u, 1) for u in range(106, 255, 14)], [.24] * 3, BRZL, 4, 20, 1, (0, 1, 0))); b.add('cape', maze(lambda x, y: MA(180 - x * 7, .55 - y / 21) + Vector((0, 0, .25)), lambda p: (0, .2, 1), 3.4, 4, .1, BRZL, 12)); two2(b, 'cape', [lathe([(.1, .5), (1.3, .35), (1.6, 0), (.1, -.2)], BRZL, 10, (5.4, 28.0, -3.0), rot(-80, 0, 0), 30)])
    out['Minotaur'] = b

SIZES = dict(Hundredhand=43, Minotaur=46, LastTitan=66)
if want('LastTitan') and (f := pathlib.Path(__file__).with_name('creatures_maze_boss.py')).exists(): exec(compile(f.read_text(), f.name, 'exec'))
if 'weigh' in sys.argv:
    for nm in sys.argv:
        if nm in out: print(nm, *heaviest(out[nm], 40), sep='\n')
    sys.exit()
if 'try' in sys.argv:
    for nm in [n for n in sys.argv[sys.argv.index('try') + 1:] if n in out]: paint(nm, out[nm], SIZES[nm])
    sys.exit()
finish(out, SIZES, sys.argv, BG)
