"""World bosses.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_world.py [-- look]
With "look", only pictures are made and no game file is touched."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from world_kit import *
fresh()
def both(a, seg, sh, mat='m'): a.add(seg, sh, mat); a.add(seg, mirror(sh), mat)

WHITE = shade('#d6c8f0', '#fffcf4'); RED = shade('#a3141f', '#ff5a2e'); GOLD = shade('#d9820f', '#ffe06a'); METAL = lambda p, n: mix(rgb('#a8580c'), rgb('#ffdc66'), .5 + .45 * n[1] + .2 * n[0] - .15 * n[2])
STRAW = shade('#d29a48', '#ffeab0'); LINE = '#8a0f26'; HOT = '#ff5a1e'; EYE = '#ffd02e'
fireblue = lambda y0, h: (lambda p, n: mix(rgb('#a8f4ff'), rgb('#1a7dff'), smooth(y0 + h * .05, y0 + h * .8, p[1])))

# ------------------------------------------------------------------ Nine-Tailed Fox
f = Asset('NineTails').seg('body', (0, 7, 5)).seg('chest', (0, 13, 3), 'body').seg('neck', (0, 22, -2), 'chest').seg('head', (0, 27.5, -4), 'neck').seg('jaw', (0, 28.4, -8.5), 'head').seg2('ear', (3.6, 34.2, -5), 'head')
f.seg('bell', (0, 21.4, -8.4), 'neck').seg2('shide', (3.6, 21.6, -7), 'neck').seg2('legF', (3.6, 17, -2.6), 'chest').seg2('shinF', (3.8, 9.6, -4.3), 'legF').seg2('legB', (5.0, 8.5, 4.5), 'body').seg2('shinB', (6.4, 2.0, 4.5), 'legB')

# Body, chest, neck
f.add('body', blob([ball((0, 8.6, 5), (6.0, 7.4, 6.6), WHITE), tube([(0, 9, 4.5), (0, 14.5, 1.6), (0, 17, .2)], [5.8, 5.0, 4.2], WHITE, 12, 5), ball((0, 5, 8.5), (4.6, 4.2, 4.0), WHITE)], .6, 900))
chest = blob([ball((0, 18, -2.2), (5.0, 5.8, 4.8), WHITE), ball((0, 14, -.4), (4.6, 4.6, 4.8), WHITE), ball((3.2, 17.4, -2.4), (2.6, 3.4, 3.0), WHITE), ball((-3.2, 17.4, -2.4), (2.6, 3.4, 3.0), WHITE)], .5, 900); f.add('chest', chest)
neck = Limb([(0, 20, -1.6), (0, 23.6, -2.8), (0, 27, -4.2)], [4.4, 3.8, 3.6], seg=14); f.add('neck', neck.band(0, .98, WHITE, 6))
ct = tree_of(chest); front = Look((0, 17.5, -10))
def bib(k, dy=0): return [(k * 5.6 * math.sin(a), dy + 4.8 - k * 11.6 * (.5 + .5 * math.cos(a)) ** .85) for a in [math.radians(d) for d in range(-150, 151, 20)]]
f.add('chest', paint(bib(1.0), front, ct, METAL, .22, 1.8), 'c'); f.add('chest', paint(bib(.85, -.45), front, ct, shade('#9c1020', '#ff4a30'), .42, 1.8))
for k, (y, sc) in enumerate(((11.4, 1.0), (9.0, .8))): both(f, 'chest', tube([(1.2, y + 2, -4.6), (1.7 * sc, y, -5.6), (1.0 * sc, y - 2.8 * sc, -5.4)], [1.5 * sc, 1.2 * sc, .02], WHITE, 6, 5, .5, (0, 0, 1)))

# Back: a ridge of flame-coloured locks from the crown to the tails
for i in range(8):
    t = i / 7; p = Vector((0, 32.5 - 19 * t, .2 + 9.2 * t ** 1.25)); sg = 'head' if i < 1 else 'neck' if i < 3 else 'chest' if i < 5 else 'body'; c = lambda q, n, y=p.z: mix(WHITE(q, n), RED(q, n), smooth(.8, 2.6, q[2] - y))
    f.add(sg, tube([p, p + Vector((0, 1.3, 2.4)), p + Vector((0, .6, 5.4))], [1.7, 1.35, .02], c, 6, 6, .7, (0, 1, 0)))
    if i in (2, 3, 4): both(f, sg, tube([p + Vector((1.6, -.6, -.4)), p + Vector((3.0, .2, 1.8)), p + Vector((3.7, -.8, 4.4))], [1.5, 1.2, .02], c, 6, 6, .6, (0, 1, 0)))

# Head: the mask of a sly fox
skull = blob([ball((0, 31, -6), (4.9, 4.3, 4.6), WHITE), tube([(0, 30.4, -9), (0, 29.5, -12.4), (0, 29.15, -15.4)], [3.3, 2.3, 1.35], WHITE, 12, 6, .85), ball((3.3, 29.6, -6.4), (2.6, 2.5, 3.0), WHITE), ball((-3.3, 29.6, -6.4), (2.6, 2.5, 3.0), WHITE), ball((0, 33.2, -5.4), (3.6, 2.4, 3.4), WHITE)], .33, 1300, soft=.4); f.add('head', skull); st = tree_of(skull)
f.add('head', ball((0, 29.95, -16.45), (.85, .64, .62), '#1a0d18', sub=2), 'c')
el = Look((2.75, 31.5, -10), 28, 4)
both(f, 'head', paint([(-2.2, -1.0), (-1.7, -.2), (-.6, .7), (.8, 1.25), (2.3, 2.0), (3.9, 3.3), (3.2, 1.5), (2.1, .1), (.9, -.75), (-.6, -1.05)], el, st, LINE, .1, .9))
both(f, 'head', paint([(-1.7, -.72), (-.7, -.12), (.7, .32), (2.5, 1.35), (1.75, .1), (.8, -.55), (-.5, -.82)], el, st, EYE, .24, .9), 'g')
both(f, 'head', paint([(.42, .3), (.7, -.08), (.52, -.72), (.24, -.3)], el, st, '#2a0614', .36, .9))
both(f, 'head', stroke([(-1.5, 1.5), (-.4, 2.3), (1.0, 2.7)], [.05, .42, .05], el, st, RED, .12, 6))
fl = Look((0, 34, -9), 0, 28); f.add('head', paint([(0, -1.5), (.75, -.5), (.62, .5), (1.05, 1.4), (.35, 1.05), (0, 2.5), (-.35, 1.05), (-1.05, 1.4), (-.62, .5), (-.75, -.5)], fl, st, HOT, .16, .9), 'g')
sl = Look((3, 28.8, -12), 72)
both(f, 'head', stroke([(-3.4, -.35), (-1.2, -.6), (.9, -.25), (2.0, .4), (2.5, 1.5)], [.05, .16, .2, .18, .04], sl, st, LINE, .08, 12))
kl = Look((5.0, 29.5, -7.4), 56)
for dy, L in ((.55, 1.0), (-.55, .85)): both(f, 'head', stroke([(-1.0, dy - .25), (.4 * L, dy), (2.0 * L, dy + .75)], [.04, .3, .04], kl, st, RED, .12, 7))
for (x1, y1, z1, r) in ((9.6, 30.6, -1.6, 1.5), (9.0, 27.4, -2.4, 1.6), (6.8, 24.6, -3.6, 1.5)):
    both(f, 'head', tube([(3.6, 29.8 - (31 - y1) * .15, -5.6), ((3.6 + x1) / 2 + .3, (29.4 + y1) / 2 - .4, (-5.6 + z1) / 2 - .3), (x1, y1, z1)], [r, r * .95, .02], lambda p, n: mix(WHITE(p, n), RED(p, n), smooth(7.0, 8.2, abs(p[0]) + .35 * max(0, 29 - p[1]))), 6, 7, .55, (0, 0, 1)))
both(f, 'head', tube([(.82, 28.9, -14.9), (.86, 27.7, -15.1)], [.26, .02], '#ffffff', 5, 3))
f.add('jaw', tube([(0, 28.5, -8.4), (0, 27.75, -11.6), (0, 27.75, -14.5)], [2.1, 1.5, .75], WHITE, 10, 6, .55)); f.add('jaw', tube([(0, 28.7, -9), (0, 28.2, -11.8), (0, 28.1, -14.2)], [1.4, 1.05, .4], '#d02a48', 8, 5, .4))

# Ears
el_ = Limb([(3.0, 33.2, -5.0), (5.4, 38.0, -4.8), (8.2, 43.4, -4.0)], [2.0, 2.5, 2.1, 1.2, .02], flat=.5, seg=10); ear = el_.band(0, .56, WHITE, 5); cap = el_.band(.56, .82, RED, 3, .05); f.add2('ear', ear); f.add2('ear', cap); f.add2('ear', el_.band(.82, 1, GOLD, 3, .04))
et = tree_of(el_.band(0, 1, WHITE, 16)); il = Look((4.4, 37.4, -8), 8); f.add2('ear', paint([(-1.5, -2.9), (-1.15, -.5), (.25, 1.9), (2.2, 4.0), (2.1, 1.4), (1.6, -1.0), (.7, -2.9)], il, et, shade('#7a0f2c', '#ff6a6a'), .3, 1.4))

# Shrine gear: rope, bells, paper
rm = rot(16, 0, 0); rc = (0, 22.4, -2.9); twist = lambda p, n: mix(rgb('#8a4f1c'), STRAW(p, n), smooth(.72, 1.12, math.hypot(math.hypot(*[(rm.inverted() @ (Vector(p) - Vector(rc)))[q] for q in (0, 2)]) - 4.9, (rm.inverted() @ (Vector(p) - Vector(rc))).y)))
f.add('neck', rope(4.9, 1.0, twist, rc, rm, 48, 8, 8))
for x, y, z, r in ((0, 18.9, -8.9, 1.6), (4.5, 20.6, -6.6, .95), (-4.5, 20.6, -6.6, .95)):
    g_, d_ = bell((x, y, z), r, METAL); [f.add('bell', s, 'c') for s in g_]; [f.add('bell', s) for s in d_]
for s in shide((2.75, 20.7, -8.5), 1.35, 1.9, 3, shade('#f6f2ff', '#ffffff'), rot(4, 14, 0)): f.add2('shide', s)

# Legs
upF = Limb([(2.9, 20.2, -1.8), (3.6, 16.8, -2.9), (3.8, 13.0, -3.7), (3.8, 9.0, -4.4)], [1.2, 2.75, 2.35, 1.75], seg=12); loF = Limb([(3.8, 10.6, -4.2), (3.8, 5.6, -5.0), (3.8, .8, -5.4)], [1.7, 1.45, 1.75], seg=10)
up_ = upF.band(0, .98, WHITE, 7); f.add2('legF', up_); ul = Look((6.5, 15.0, -3.3), 70); ut = tree_of(up_)
for dy, L in ((1.5, 1.0), (0, .85), (-1.4, .65)): f.add2('legF', stroke([(-1.15 * L, dy - .35), (0, dy - .15), (1.25 * L, dy + .6)], [.04, .34 * L ** .5, .04], ul, ut, HOT, .2, 7), 'g')
f.add2('shinF', loF.band(0, .5, WHITE, 4)); f.add2('shinF', loF.band(.5, .98, RED, 4, .11, 1.1))
f.add2('shinF', ring(1.72, .3, METAL, (3.8, 7.6, -4.7), rot(8, 0, 0), 18, 6), 'c')
def paw(seg, x, z): f.add2(seg, ball((x, 1.15, z), (2.05, 1.15, 2.5), RED, sub=2)); [f.add2(seg, ball((x + d * 1.2, .8, z - 2.0 + abs(d) * .35), (.72, .8, 1.0), GOLD, sub=2)) for d in (-1, 0, 1)]
paw('shinF', 3.8, -6.4)
haunch = blob([ball((5.6, 7.2, 3.4), (3.1, 5.9, 6.0), WHITE), ball((5.4, 9.5, 5), (2.8, 5.0, 4.6), WHITE)], .5, 500); f.add2('legB', haunch); ht = tree_of(haunch)
spiral = [(math.cos(a) * r, math.sin(a) * r) for a, r in ((math.radians(200 - i * 42), .35 + i * .27) for i in range(13))]; hl = Look((9, 7.6, 2.8), 80)
f.add2('legB', stroke(spiral, [.1, .34, .4, .42, .05], hl, ht, HOT, .12, 30), 'g')
loB = Limb([(6.5, 2.0, 6.0), (6.7, 1.7, 1.0), (6.8, 1.3, -4.0)], [1.5, 1.6, 1.4], up=(0, 1, 0), seg=10); f.add2('shinB', loB.band(0, .42, WHITE, 3)); f.add2('shinB', loB.band(.42, .98, RED, 4, .11, 1.1)); paw('shinB', 6.9, -4.4)

# Nine tails: one shared outline, bent to its place in the fan
ROOT_ = Vector((0, 8.5, 8.6)); TAILR = [1.3, 1.35, 1.45, 1.7, 2.3, 3.2, 3.8, 3.6, 2.6, 1.3, .03]
far = lambda p: (Vector(p) - ROOT_).length
stemA = lambda p, n: mix(shade('#5a3f96', '#9a7fd6')(p, n), shade('#7a5fb6', '#b9a2ec')(p, n), smooth(4, 17, far(p))); stemB = lambda p, n: mix(shade('#a088d0', '#d0c0f4')(p, n), shade('#bdaae2', '#e8defc')(p, n), smooth(16, 28, far(p)))
for i in range(9):
    k = i - 4; sg = 1 if k >= 0 else -1; th = math.radians((0, 27, 49, 70, 90)[abs(k)]) * sg; L = 46 + (0, 0, .5, 0, -2)[abs(k)]; q = ROOT_ + Vector((math.sin(th) * 2.0 + (.8 if not k else 0), math.cos(th) * 1.0, .9 * (i % 2))); pts = [q.copy()]; N = 24
    for j in range(N):
        u = (j + .5) / N; h = th * (1.1 - .42 * u) + sg * (.5 if k else .2) * math.sin(math.tau * (u * 1.05 - .12)); q = q + Vector((math.sin(h), math.cos(h), .16 - .42 * u * u + .1 * (i % 2))) * (L / N)
        if j % 3 == 2: pts.append(q.copy())
    T = Limb(pts, TAILR, seg=10); nm = f'tail{i + 1}'; J1, J2 = .34, .62
    f.seg(nm + 'a', tuple(T.pos(0)), 'body').seg(nm + 'b', tuple(T.pos(J1)), nm + 'a').seg(nm + 'c', tuple(T.pos(J2)), nm + 'b')
    f.add(nm + 'a', T.band(0, J1 + .05, stemA, 4)); f.add(nm + 'b', T.band(J1, J2 + .05, stemB, 5, .035, 1.13)); f.add(nm + 'c', T.band(J2, .77, WHITE, 3, .035, 1.09)); f.add(nm + 'c', T.band(.74, .9, RED, 3, .035, 1.09)); f.add(nm + 'c', T.band(.89, 1, GOLD, 3, .025))
    tt = tree_of(T.band(0, 1, WHITE, 24))
    for yaw in (0, 180): g = Look((0, 0, T.pos(.5).z), yaw); X = 1 if yaw == 0 else -1; f.add(nm + 'b', stroke([(X * T.pos(u).x, T.pos(u).y) for u in (.43, .48, .53, .58)], [.05, .5, .42, .04], g, tt, HOT, .42, 8), 'g')
    e = T.pos(1) + (T.frame(.99)[0] + Vector((0, 1, 0))).normalized() * 1.3; fn = f'flame{i + 1}'; f.seg(fn, tuple(e), nm + 'c'); [f.add(fn, s, 'g') for s in fire(e, 5.6, 1.35, sg, fireblue(e.y, 5.6))]

# The face carries the design, so the head is larger than life
at = Vector((0, 28, -4)); KH = 1.16; DROP = Vector((0, -2.6, 0)); moved = {'head', 'jaw', 'earR', 'earL'}
for sn in moved:
    s = f.segs[sn]; s['pivot'] = tuple(at + DROP + (Vector(s['pivot']) - at) * KH)
    for shapes in s['mats'].values():
        for i, q in enumerate(shapes):
            for w in q.bm.verts: w.co = B(at + DROP + (Vector(R(w.co)) - at) * KH)
            shapes[i] = Shape(q.bm, lambda p, n, c=q.color: c(tuple(at + (Vector(p) - at - DROP) / KH), n), q.hard)

if __name__ == '__main__':
    names = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    fresh(); f.bake()
    if 'look' not in names: f.export()
    P = np.concatenate([m['V'] for m in f.meshes]); print('NineTails', f.tris(), 'tris', len(f.meshes), 'meshes; low', P.min(0).round(1), 'high', P.max(0).round(1), 'radius', round(float(np.hypot(P[:, 0], P[:, 2]).max()), 1))
    for n in f.order: print('  %-9s %-7s %s' % (n, f.segs[n]['parent'] or '-', tuple(round(x, 1) for x in f.segs[n]['pivot'])))
    pv = ROOT / 'assets/preview'
    def shot(file, *a, black=False, **k):
        fresh(); f.to_scene()
        if black: sheet_black()
        render(pv / file, *a, **k)
    shot('NineTails.png', (52, 32, -119), (-1.5, 29, 2), lens=50, size=(900, 800))
    if 'one' in names: sys.exit()
    shot('NineTails_back.png', (-56, 46, 116), (0, 28, 4), lens=50, size=(900, 800))
    shot('NineTails_silhouette.png', (0, 26, -128), (0, 30, 0), lens=50, size=(900, 800), bg=(.8, .82, .88), ground=False, black=True)
    if 'face' in names: shot('../../.tmp/face.png', (14, 34, -52), (0, 30, -6), lens=50, size=(800, 800)); shot('../../.tmp/front.png', (0, 30, -130), (0, 30, 0), lens=50, size=(800, 750))
