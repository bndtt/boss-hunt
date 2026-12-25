"""World boss: the Thunder God, a storm giant whose hair is a thunderhead, with eight drums hung on a hoop behind the back.
blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_thunder.py [-- look]
With "look", only pictures are made and no game file is touched. Each lit drum is one eighth of its health."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from world_kit import *
fresh()
def both(a, seg, sh, mat='m'): a.add(seg, sh, mat); a.add(seg, mirror(sh), mat)

SKIN = shade('#2a3aa8', '#6fa2ff'); CLOUD = shade('#a99fdc', '#ffffff', .55); CLOTH = shade('#3a145c', '#8d3fc0'); LACQ = shade('#4a1468', '#b445d8')
METAL = lambda p, n: mix(rgb('#a8580c'), rgb('#ffdc66'), .5 + .45 * n[1] + .2 * n[0] - .15 * n[2]); STRAW = shade('#d29a48', '#ffeab0')
VOLT = '#ffd21e'; HOT = '#fff0a0'; DARK = '#1b0f3a'; EYE = '#ffe23a'
DRUMS, RING, HUB = 8, 22.0, Vector((0, 38, 9.5))

g = Asset('ThunderGod').seg('body', (0, 17, 0)).seg('torso', (0, 20, 0), 'body').seg('head', (0, 37.5, -1.5), 'torso').seg('jaw', (0, 40, -5), 'head').seg('hair', (0, 46, -1), 'head').seg('shide', (0, 18, -8.6), 'body')
g.seg2('arm', (10.2, 33.4, 0), 'torso').seg2('fore', (15.6, 25.2, 0), 'arm').seg2('leg', (4.9, 16.5, 0), 'body').seg2('shin', (6.5, 8.4, -.3), 'leg').seg('hoop', tuple(HUB), 'torso')

# ------------------------------------------------------------------ Body
torso = blob([ball((0, 22.5, -.6), (8.2, 6.4, 6.8), SKIN), ball((0, 29.8, 0), (9.6, 6.2, 6.4), SKIN), ball((9.2, 33, 0), (4.4, 4.0, 4.3), SKIN), ball((-9.2, 33, 0), (4.4, 4.0, 4.3), SKIN), ball((4.1, 31, -4.4), (4.4, 3.5, 2.8), SKIN), ball((-4.1, 31, -4.4), (4.4, 3.5, 2.8), SKIN)], .6, 1300); g.add('torso', torso); tt = tree_of(torso)
spiral = lambda r0, k, n=13, a0=200: [(math.cos(a) * r, math.sin(a) * r) for a, r in ((math.radians(a0 - i * 42), r0 + i * k) for i in range(n))]
g.add('torso', stroke(spiral(.3, .24), [.1, .42, .5, .5, .05], Look((0, 24.2, -10)), tt, VOLT, .14, 30), 'g')
for k in (-1, 1):
    q = stroke([(-2.6, 1.5), (.4, 1.7), (-.9, .1), (1.9, .2), (.2, -2.2)], [.06, .42, .46, .4, .03], Look((4.6, 31.3, -9), 14), tt, VOLT, .14, 16); g.add('torso', q if k > 0 else mirror(q), 'g')

# A cloud lies on its shoulders
puff = [((0, 36.4, 4.6), 3.6), ((4.6, 36.7, 3.8), 3.5), ((8.4, 36.4, 1.8), 3.3), ((10.6, 35.4, -1.4), 2.7), ((7.6, 35.6, -4.4), 2.6), ((4.0, 34.6, -6.2), 2.4), ((12.2, 36.2, 2.2), 2.3)]
g.add('torso', blob([ball(c, (r, r * .82, r), CLOUD) for c, r in puff] + [ball((-c[0], c[1], c[2]), (r, r * .82, r), CLOUD) for c, r in puff if c[0]], .5, 1500, relax=3))

# Champion's rope, apron and paper
g.add('body', blob([ball((0, 17.4, 0), (7.6, 3.6, 6.4), CLOTH), ball((0, 15.4, .4), (6.4, 3.0, 5.2), CLOTH)], .6, 420))
rm = rot(6, 0, 0); rc = Vector((0, 19.2, -.3)); twist = lambda p, n: mix(rgb('#8a4f1c'), STRAW(p, n), smooth(1.0, 1.75, math.hypot(math.hypot((Vector(p) - rc).x, (Vector(p) - rc).z * 1.17) - 8.3, (rm.inverted() @ (Vector(p) - rc)).y)))
g.add('body', rope(8.3, 1.45, twist, rc, rm, 48, 8, 8, (1, .86)))
apron = lambda p, n: mix(rgb('#ffcf4a'), CLOTH(p, n), smooth(6.9, 8.3, p[1]))
for y, a in ((17.8, 0), (17.8, 52), (17.8, -52)):
    m = Matrix.Rotation(math.radians(a), 3, 'Y') @ rot(-8, 0, 0); w = 3.4 if not a else 2.9; L = 10.4 if not a else 8.4
    at = Matrix.Rotation(math.radians(a), 3, 'Y') @ Vector((0, y, -6.9)); g.add('body', plate([(-w, 0), (w, 0), (w * 1.18, -L * .8), (w * .6, -L * .93), (0, -L), (-w * .6, -L * .93), (-w * 1.18, -L * .8)], .7, (lambda p, n, y0=y - L: mix(rgb('#ffcf4a'), CLOTH(p, n), smooth(y0 + 1.5, y0 + 2.1, p[1]))), m, tuple(at)))
    b = [(-.4, 2.0), (1.0, 2.0), (.35, .5), (1.25, .5), (-.7, -2.4), (-.15, -.3), (-1.15, -.3)]
    g.add('body', plate([(x * 1.15, y_ * 1.15) for x, y_ in b], .5, VOLT, m, tuple(at + m @ Vector((0, -L * .5, -.45)))), 'g')
for x in (-5.2, 0, 5.2):
    for q in shide((x + .4, 18.2, -8.9 + abs(x) * .17), 1.7, 2.1, 3, shade('#f0ecff', '#ffffff'), rot(4, -x * 4, 0), .16): g.add('shide', q)
gb, db = bell((0, 19.0, -8.6), 1.7, METAL); [g.add('body', q, 'c') for q in gb]; [g.add('body', q) for q in db]

# ------------------------------------------------------------------ Head: a grin in a cloud
skull = blob([ball((0, 42.4, -3), (6.2, 6.0, 5.6), SKIN), ball((3.5, 40.6, -5.2), (3.2, 2.8, 3.0), SKIN), ball((-3.5, 40.6, -5.2), (3.2, 2.8, 3.0), SKIN), ball((0, 45.4, -6.6), (5.2, 1.7, 2.2), SKIN), ball((0, 42.0, -9.0), (1.55, 1.5, 1.5), SKIN), ball((1.45, 41.5, -8.3), (1.1, .95, 1.0), SKIN), ball((-1.45, 41.5, -8.3), (1.1, .95, 1.0), SKIN)], .36, 1300, soft=.4); g.add('head', skull); st = tree_of(skull)
el = Look((3.1, 43.5, -12), 16, 0)
both(g, 'head', paint([(-2.3, -1.0), (-1.9, .2), (-.6, .8), (1.0, 1.35), (2.9, 2.2), (2.6, .8), (1.9, -.6), (.6, -1.35), (-1.0, -1.4)], el, st, DARK, .12, .9))
both(g, 'head', paint([(-1.8, -.75), (-1.4, .0), (-.4, .45), (1.0, .95), (2.3, 1.45), (2.0, .55), (1.4, -.5), (.4, -1.0), (-.9, -1.05)], el, st, EYE, .3, .9), 'g')
both(g, 'head', paint([(-.15, .3), (.35, .35), (.5, -.2), (.2, -.65), (-.2, -.55), (-.35, -.1)], el, st, DARK, .44, .9))
both(g, 'head', stroke([(-1.4, -.2), (.3, -.55), (1.9, .25)], [.05, .3, .04], Look((4.6, 40.6, -12), 34), st, VOLT, .13, 8), 'g')
jag = Look((0, 45.8, -12), 0, 14); both(g, 'head', paint([(0, 1.7), (.75, .4), (.3, .35), (.55, -1.5), (0, -.5)], jag, st, VOLT, .2, .9), 'g')
# brows and moustache are cloud wisps that curl at the ends
both(g, 'head', tube([(.9, 44.5, -9.3), (3.0, 45.5, -9.3), (5.6, 47.0, -7.6), (7.9, 48.9, -6.3), (8.5, 50.6, -6.6), (7.5, 50.9, -7.1)], [.6, 1.15, 1.1, .8, .5, .05], CLOUD, 8, 14, .8, (0, 0, 1)))
both(g, 'head', tube([(.25, 40.9, -9.7), (2.5, 40.5, -9.9), (5.4, 40.3, -8.7), (8.2, 41.6, -7.4), (9.4, 43.4, -7.3), (8.5, 44.6, -7.7), (7.4, 43.9, -8.0)], [.5, .82, .9, .78, .62, .4, .05], CLOUD, 8, 18, .85, (0, 0, 1)))
both(g, 'head', tube([(5.6, 42.0, -2.0), (8.4, 43.0, -1.2), (11.4, 45.6, .2)], [1.7, 1.35, .03], SKIN, 8, 8, .5, (0, 0, 1)))
both(g, 'head', ring(1.0, .24, METAL, (8.7, 41.4, -1.2), rot(0, 90, 0), 14, 5), 'c')
# jagged horns, bent like a bolt
for k in (1, -1):
    q = Limb([(4.2, 46.0, -4.6), (7.0, 49.4, -5.6)], [1.35, 1.1]); pts = [(3.9, 46.0, -4.4), (7.6, 50.0, -5.4), (6.8, 52.4, -5.4), (11.2, 58.0, -4.8)]
    for (a, b), (r0, r1) in zip(zip(pts, pts[1:]), ((1.5, 1.2), (1.25, 1.15), (1.2, .02))): sh = tube([a, b], [r0, r1], lambda p, n: mix(METAL(p, n), rgb('#fff3b0'), smooth(51, 57, p[1])), 7, 3, .8, (0, 0, 1), 35); g.add('head', sh if k > 0 else mirror(sh), 'c')
both(g, 'head', ring(1.62, .4, shade('#7a1fa8', '#d06bff'), (4.6, 46.8, -4.6), rot(0, 0, -42), 14, 5))
# mouth: a dark gap with teeth above, tusks and beard on the jaw below
g.add('head', ball((0, 38.6, -6.9), (3.7, 1.7, 2.4), '#3a0a2c', sub=2)); g.add('head', tube([(-3.0, 39.7, -7.9), (0, 39.4, -9.3), (3.0, 39.7, -7.9)], [.45, .62, .45], '#ffffff', 6, 8, .8))
g.add('jaw', tube([(-3.4, 37.5, -7.0), (0, 36.7, -8.7), (3.4, 37.5, -7.0)], [.8, .9, .8], SKIN, 8, 8)); both(g, 'jaw', tube([(2.3, 37.0, -8.3), (2.7, 38.4, -9.1), (2.5, 39.9, -9.6)], [.55, .45, .02], '#fffbe8', 6, 5))
beard = [((0, 35.0, -7.4), 2.1), ((2.9, 35.9, -6.6), 2.1), ((-2.9, 35.9, -6.6), 2.1), ((5.2, 38.3, -4.6), 2.1), ((-5.2, 38.3, -4.6), 2.1), ((1.5, 33.4, -7.8), 1.9), ((-1.5, 33.4, -7.8), 1.9), ((0, 31.8, -8.2), 1.7)]
g.add('jaw', blob([ball(c, r, CLOUD) for c, r in beard] + [tube([(0, 32.4, -8.2), (.3, 29.9, -8.7), (1.4, 28.6, -9.1), (2.3, 29.5, -9.2)], [1.6, 1.15, .75, .2], CLOUD, 9, 8)], .36, 1000, relax=3))
# hair: a thunderhead, dark underneath, with light inside
thunder = lambda p, n: mix(mix(rgb('#5a48a8'), rgb('#a99fdc'), .5 + .5 * n[1]), CLOUD(p, n), smooth(45.5, 50.5, p[1] + 1.5 * n[1]))
hair = [((0, 47.6, -1.2), 5.2), ((4.4, 46.8, -.4), 3.7), ((-4.4, 46.8, -.4), 3.7), ((5.6, 43.4, 1.2), 3.2), ((-5.6, 43.4, 1.2), 3.2), ((0, 43.5, 3.0), 5.2), ((3.6, 50.6, -.6), 3.4), ((-3.0, 50.9, -.4), 3.3), ((.6, 53.0, -.2), 3.6), ((4.2, 54.4, .4), 2.5), ((-3.8, 54.2, .2), 2.7), ((.4, 56.1, 0), 2.5), ((0, 39.4, 4.0), 3.6)]
hr = blob([ball(c, r, thunder) for c, r in hair], .5, 1900, relax=3); g.add('hair', hr); ht = tree_of(hr)
for yaw, x, y, s in ((0, .4, 51.6, 1.25), (62, 4, 48.5, .95), (-62, -4, 48.5, .95), (180, 0, 48.5, 1.3)): g.add('hair', stroke([(-.5 * s, 2.2 * s), (.9 * s, .8 * s), (-.6 * s, .3 * s), (.6 * s, -1.9 * s)], [.05, .4, .42, .03], Look((x, y, 0), yaw), ht, VOLT, .16, 14), 'g')

# ------------------------------------------------------------------ Arms and drumsticks
up = Limb([(9.6, 34.0, 0), (13.2, 30.6, .2), (15.8, 25.0, 0)], [3.9, 4.1, 3.0], seg=12); g.add2('arm', up.band(0, .98, SKIN, 7)); g.add2('arm', ball((15.7, 25.2, .1), 2.95, SKIN, sub=2))
t_, _, _ = up.frame(.62); arm_m = Vector((0, 1, 0)).rotation_difference(t_).to_matrix(); g.add2('arm', ring(3.85, .55, METAL, tuple(up.pos(.62)), arm_m, 18, 6), 'c')
lo = Limb([(15.6, 25.6, .2), (17.6, 21.6, -4.0), (18.6, 18.4, -8.2)], [2.8, 3.3, 2.2], seg=12); g.add2('fore', lo.band(0, .5, SKIN, 5)); g.add2('fore', lo.band(.5, .9, CLOTH, 4, .06, 1.16)); g.add2('fore', lo.band(.86, 1, METAL, 2, 0, 1.2), 'c')
H = Vector((18.9, 17.2, -9.7)); d = Vector((.24, .80, -.55)).normalized(); sm = Vector((0, 1, 0)).rotation_difference(d).to_matrix(); S = lambda x, y, z: tuple(H + sm @ Vector((x, y, z)))
g.add2('fore', ball(tuple(H), (2.7, 2.5, 2.6), SKIN)); [g.add2('fore', tube([S(math.cos(a) * 2.2 - .2, y, math.sin(a) * 2.2) for a in (math.radians(q) for q in (200, 255, 310, 365))], [.8, .95, .9, .6], SKIN, 7, 6)) for y in (-1.6, 0, 1.6)]
g.add2('fore', tube([S(0, -5.2, 0), S(0, 3, 0), S(0, 10.4, 0)], [.85, .85, .95], shade('#7a1420', '#ff5a3c'), 8, 4)); g.add2('fore', lathe([(.02, -6.6), (1.1, -6.0), (1.2, -5.2), (.9, -4.8)], METAL, 9, tuple(H), sm), 'c')
g.add2('fore', lathe([(.95, 9.2), (1.7, 9.8), (1.5, 10.6), (1.0, 10.9)], METAL, 10, tuple(H), sm), 'c'); g.add2('fore', ball(S(0, 12.7, 0), 2.25, HOT, sub=2), 'g'); g.add2('fore', ring(2.35, .3, METAL, S(0, 12.7, 0), sm, 14, 5), 'c')

# ------------------------------------------------------------------ Legs
th = Limb([(4.4, 17.6, 0), (6.2, 12.4, -.6), (6.7, 7.4, -.3)], [4.2, 4.9, 3.5], seg=12); g.add2('leg', th.band(0, .97, CLOTH, 7)); q = Vector((6.7, 7.9, -.3)); g.add2('leg', ring(3.5, .5, METAL, tuple(q), None, 18, 6), 'c')
lt = tree_of(th.band(0, .97, CLOTH, 7)); g.add2('leg', stroke(spiral(.2, .2, 11), [.1, .36, .42, .4, .05], Look((8, 12.4, -3), 58), lt, VOLT, .16, 24), 'g')
sh = Limb([(6.6, 8.6, -.3), (6.8, 5.0, .1), (6.8, 1.6, .2)], [2.8, 2.75, 2.3], seg=10); g.add2('shin', sh.band(0, .98, SKIN, 5)); g.add2('shin', ring(2.75, .45, METAL, (6.8, 2.9, .1), None, 16, 5), 'c')
g.add2('shin', ball((6.9, 1.45, -1.9), (2.9, 1.5, 4.0), SKIN)); [g.add2('shin', ball((6.9 + x * 1.75, 1.05, -5.0 + abs(x) * .7), (1.05, 1.05, 1.35), SKIN, sub=2)) for x in (-1, 0, 1)]; [g.add2('shin', spike_, 'c') for spike_ in (tube([(6.9 + x * 1.75, 1.2, -5.8 + abs(x) * .7), (6.9 + x * 1.95, .55, -7.2 + abs(x) * .7)], [.55, .02], METAL, 6, 3) for x in (-1, 0, 1))]

# ------------------------------------------------------------------ Eight storm drums on a hoop
ang = lambda i: math.radians((i - (DRUMS - 1) / 2) * 33.5); on = lambda a, r=RING, z=0.0: HUB + Vector((math.sin(a) * r, math.cos(a) * r, z)); end = 3.5 * math.radians(33.5)
arc = [on(-end - .32 + (2 * end + .64) * i / 22, RING, 1.6) for i in range(23)]; curl = lambda s: [on(s * (end + .32), RING, 1.6), on(s * (end + .5), RING - .6, 1.6), on(s * (end + .55), RING - 3.4, 1.6), on(s * (end + .38), RING - 4.4, 1.6), on(s * (end + .33), RING - 2.6, 1.6)]
g.add('hoop', tube(arc, [.75] * 5, METAL, 7, 44, 1, (0, 0, 1)), 'c'); [g.add('hoop', tube(curl(s), [.75, .85, .8, .6, .08], METAL, 7, 14, 1, (0, 0, 1)), 'c') for s in (1, -1)]
for s in (1, -1): g.add('hoop', tube([(s * 3, 33.5, 5), (s * 9, 40, 9.5), tuple(on(s * math.radians(33.5), RING, 1.6))], [.7, .65, .6], METAL, 6, 8, 1, (0, 0, 1)), 'c')
face_ = rot(-90, 0, 0); bolt = [(-.55, 3.0), (1.5, 3.0), (.55, .75), (1.85, .75), (-1.0, -3.4), (-.25, -.5), (-1.7, -.5)]
for i in range(DRUMS):
    a = ang(i); c = on(a); nm = f'drum{i + 1}'; g.seg(nm, tuple(c), 'hoop').seg(f'light{i + 1}', tuple(c), nm)
    g.add(nm, lathe([(3.9, -2.9), (4.9, -1.5), (5.15, 0), (4.9, 1.5), (4.35, 2.7)], LACQ, 18, tuple(c), face_, 30))
    for z in (-2.35, 2.35): g.add(nm, lathe([(4.2, z - .5), (4.95, z - .42), (4.95, z + .42), (4.3, z + .5)], METAL, 18, tuple(c), face_, 30), 'c')
    g.add(nm, lathe([(4.25, 2.6), (4.2, 2.95), (.02, 2.95)], shade('#3d3560', '#5b5284'), 18, tuple(c), face_, 30))
    g.add(f'light{i + 1}', lathe([(3.85, 2.9), (3.75, 3.25), (.02, 3.3)], lambda p, n, c=c: mix(rgb('#fff2a8'), rgb('#ffbe1c'), smooth(.8, 3.9, math.hypot(p[0] - c.x, p[1] - c.y))), 18, tuple(c), face_, 30), 'g')
    g.add(nm, plate([(x * .85, y * .85) for x, y in bolt], .5, DARK, None, tuple(c + Vector((0, 0, -3.35)))))
    for k in range(9): b = k / 9 * math.tau; g.add(nm, lathe([(.42, 0), (.3, .4), (.02, .5)], '#ffe58a', 5, tuple(c + Vector((math.cos(b) * 4.55, math.sin(b) * 4.55, -2.8))), face_, 30))

# The face carries the design, so the head is larger than life
at = Vector((0, 37.5, -1.5)); KH = 1.12
for sn in ('head', 'jaw', 'hair'):
    s = g.segs[sn]; s['pivot'] = tuple(at + (Vector(s['pivot']) - at) * KH)
    for shapes in s['mats'].values():
        for i, q in enumerate(shapes):
            for w in q.bm.verts: w.co = B(at + (Vector(R(w.co)) - at) * KH)
            shapes[i] = Shape(q.bm, lambda p, n, c=q.color: c(tuple(at + (Vector(p) - at) / KH), n), q.hard)

if __name__ == '__main__':
    names = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    fresh(); g.bake()
    if 'look' not in names: g.export()
    P = np.concatenate([m['V'] for m in g.meshes]); print('ThunderGod', g.tris(), 'tris', len(g.meshes), 'meshes; low', P.min(0).round(1), 'high', P.max(0).round(1), 'radius', round(float(np.hypot(P[:, 0], P[:, 2]).max()), 1))
    pv = ROOT / 'assets/preview'
    def shot(file, *a, black=False, **k):
        fresh(); g.to_scene()
        if black: sheet_black()
        render(pv / file, *a, **k)
    shot('ThunderGod.png', (44, 34, -112), (0, 31, 2), lens=50, size=(900, 850))
    if 'one' in names: sys.exit()
    shot('ThunderGod_back.png', (-56, 46, 110), (0, 30, 4), lens=50, size=(900, 850))
    shot('ThunderGod_silhouette.png', (0, 28, -124), (0, 31, 0), lens=50, size=(900, 850), bg=(.8, .82, .88), ground=False, black=True)
    if 'face' in names: shot('../../.tmp/face.png', (12, 44, -54), (0, 42, -4), lens=50, size=(800, 800)); shot('../../.tmp/front.png', (0, 31, -124), (0, 31, 0), lens=50, size=(800, 750))
