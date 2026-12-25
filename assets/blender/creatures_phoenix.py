"""World boss: the Phoenix.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_phoenix.py [-- look]
With "look", only pictures are made and no game file is touched.
Its ten great wing feathers are its health: each is a charred quill (quill1..5) under a burning one (lit1..5), 5 = outermost."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from world_kit import *
fresh()
def both(a, seg, sh, mat='m'): a.add(seg, sh, mat); a.add(seg, mirror(sh), mat)

CRIMSON = shade('#8c0a2c', '#ff3a3a'); DEEP = shade('#5e0a3c', '#c81e4e'); ORANGE = shade('#d8480f', '#ff9a2e'); GOLD = shade('#dc8a10', '#ffe06a'); CREAM = shade('#f0b052', '#fff2c0')
VIOLET = shade('#4a1a86', '#a050f0'); METAL = lambda p, n: mix(rgb('#a8580c'), rgb('#ffdc66'), .5 + .45 * n[1] + .2 * n[0] - .15 * n[2]); CHAR = shade('#241a26', '#574655'); TEAL = '#25e6cf'
def along(L_, *stops):
    """Colour by the distance along a limb: stops = (u, colour function)."""
    us = [i / 48 for i in range(49)]; P = [L_.pos(u) for u in us]
    def c(p, n):
        q = Vector(p); u = us[min(range(49), key=lambda i: (P[i] - q).length_squared)]
        for (a, ca), (b, cb) in zip(stops, stops[1:]):
            if u <= b: return mix(ca(p, n), cb(p, n), smooth(a, b, u))
        return stops[-1][1](p, n)
    return c
flat_ = lambda h: (lambda p, n, c=rgb(h): c)
def plume(p0, d, L, w, curl, up=(0, 0, 1), flat=.2, seg=8, prof=(.35, .7, 1, 1.05, .9, .55, .02)):
    """A feather from p0 along d; curl bends its tip sideways, like a flame."""
    p0, d = Vector(p0), Vector(d).normalized(); s_ = d.cross(Vector(up)).normalized()
    return Limb([p0 + d * L * t + s_ * curl * L * (t * t * 1.3 - .3 * math.sin(t * math.pi)) for t in (0, .25, .5, .75, 1)], [w * k for k in prof], up=up, flat=flat, seg=seg)

f = Asset('Phoenix').seg('body', (0, 17, 3)).seg('neckA', (0, 24, -2.8), 'body').seg('neckB', (0, 30.5, -6.6), 'neckA').seg('head', (0, 36, -6), 'neckB').seg('jaw', (0, 36.9, -10), 'head').seg('crest', (0, 41, -4.5), 'head').seg('gem', (0, 25.6, -8.4), 'neckA')
f.seg2('leg', (3.0, 15.5, 1.5), 'body').seg2('shin', (4.3, 8.4, 4.4), 'leg').seg2('foot', (4.5, 1.6, .4), 'shin')
S, E, W_ = Vector((3.8, 24, 1.5)), Vector((11.5, 28.5, 3.6)), Vector((14.5, 40, 3.4))
f.seg2('wing', tuple(S), 'body').seg2('wingB', tuple(E), 'wing')

# Body: rows of jagged plumage, like a fire burning towards the tail
bd = Limb([(0, 25.4, -4.2), (0, 22.4, -2.4), (0, 18.6, 1.6), (0, 15.6, 6.4), (0, 14.4, 11.6)], [3.9, 5.7, 6.5, 5.2, 1.9], seg=16)
chest = lambda p, n: mix(CRIMSON(p, n), CREAM(p, n), smooth(.15, .75, -n[2] * .8 - n[1] * .25 + .1)) 
for u0, u1, c, z in ((0, .3, chest, 0), (.27, .5, chest, .035), (.47, .7, CRIMSON, .035), (.67, .87, DEEP, .035), (.85, 1, GOLD, .03)): f.add('body', bd.band(u0, u1, c, 4, z, 1.07))
btree = tree_of(bd.band(0, 1, CRIMSON, 24))
for r_, (y, n_, w) in enumerate(((21.6, 5, 1.5), (18.6, 6, 1.45), (15.8, 5, 1.3))):
    lk = Look((0, y, -8), 0, -18)
    for i in range(n_):
        x = (i - (n_ - 1) / 2) * w * 1.36; f.add('body', paint([(x - w * .62, .9), (x - w * .66, -.2), (x - w * .34, -1.35), (x, -2.2), (x + w * .34, -1.35), (x + w * .66, -.2), (x + w * .62, .9)], lk, btree, (ORANGE, GOLD, ORANGE)[r_], .3 + .06 * (i % 2), 1.0))

# Neck and collar
nk = Limb([(0, 23.4, -2.6), (0, 27.2, -6.2), (0, 31.4, -7.0), (0, 35, -6.2), (0, 38, -6.4)], [4.5, 3.9, 3.05, 2.7, 2.6], seg=14)
f.add('neckA', nk.band(0, .3, CRIMSON, 4)); f.add('neckA', nk.band(.27, .52, ORANGE, 4, .035, 1.1)); f.add('neckB', nk.band(.47, .74, CRIMSON, 4, .035, 1.1)); f.add('neckB', nk.band(.7, 1, DEEP, 4, .03, 1.08))
f.add('neckA', ring(4.3, .5, METAL, (0, 25.0, -4.0), rot(38, 0, 0), 28, 7), 'c')
gz = Vector((0, 23.9, -8.6)); f.add('gem', ball(gz, (1.55, 1.75, .7), METAL, sub=2), 'c'); f.add('gem', ball(gz + Vector((0, 0, -.45)), (1.0, 1.2, .6), TEAL, sub=2), 'g')
f.segs['gem']['pivot'] = tuple(gz + Vector((0, 1.7, .3)))
for sg in (1, -1):
    for i, (a, k) in enumerate(((38, .8), (72, .65))):
        q = Vector((math.sin(math.radians(a)) * 4.6 * sg, 0, -math.cos(math.radians(a)) * 4.6)); q = Vector((0, 24.7, -4.0)) + rot(38, 0, 0) @ q; f.add('neckA', ball(q, (.62 * k + .2, .85 * k + .2, .5), VIOLET, sub=2), 'c')

# Head: proud, hooked beak, flame crest
skull = blob([ball((0, 38.6, -7.2), (3.3, 3.1, 3.7), CRIMSON), ball((1.7, 37.7, -7.9), (1.9, 1.9, 2.5), CRIMSON), ball((-1.7, 37.7, -7.9), (1.9, 1.9, 2.5), CRIMSON), tube([(0, 38.7, -8.6), (0, 38.4, -11.2)], [2.4, 1.5], CRIMSON, 12, 4)], .3, 900, soft=.4); f.add('head', skull); st = tree_of(skull)
bk = Limb([(0, 38.9, -9.8), (0, 39.1, -12.2), (0, 38.2, -14.8), (0, 36.1, -16.1)], [1.75, 1.55, .95, .02], up=(0, 1, 0), seg=10); f.add('head', bk.band(0, 1, along(bk, (0, GOLD), (.6, GOLD), (1, ORANGE)), 8))
f.add('jaw', tube([(0, 37.1, -9.6), (0, 36.75, -11.8), (0, 36.5, -13.6)], [1.2, .95, .03], GOLD, 8, 5, .7)); f.add('jaw', tube([(0, 37.35, -9.8), (0, 37.05, -12.6)], [.8, .3], '#8c1030', 6, 3, .5))
both(f, 'head', ball((.72, 39.5, -12.7), (.2, .16, .42), '#7a3a06', rot(-20, 0, 0), sub=1))
el = Look((2.5, 39.2, -9.4), 52, 4)
both(f, 'head', paint([(-1.75, -.55), (-1.1, .35), (0, .95), (1.3, 1.4), (3.4, 2.5), (2.3, .8), (1.3, -.35), (.1, -.85), (-1.0, -.85)], el, st, '#3a0636', .1, .8))
both(f, 'head', paint([(-1.35, -.42), (-.75, .22), (.15, .58), (1.45, .95), (.95, -.1), (.1, -.52), (-.75, -.6)], el, st, '#7dfff0', .22, .7), 'g')
both(f, 'head', paint([(-.16, .42), (.22, .52), (.34, 0), (.16, -.46), (-.1, -.46), (-.24, 0)], el, st, '#1a0420', .33, .7))
both(f, 'head', stroke([(-1.7, .75), (-.4, 1.55), (1.4, 2.1), (3.0, 3.2)], [.05, .4, .42, .04], el, st, GOLD, .3, 8))
kl = Look((3, 37, -8), 60)
for dy, L in ((-.3, 1.0), (-1.3, .8)): both(f, 'head', stroke([(-.6, dy), (.9 * L, dy + .05), (2.6 * L, dy + .7)], [.04, .34, .04], kl, st, GOLD, .14, 7))
for x, y, z, l in ((2.6, 38.2, -5.2, 5.0), (2.5, 36.8, -5.4, 4.2), (2.2, 35.6, -5.8, 3.4)):
    P_ = plume((x, y, z), (.75, -.12, .75), l, .95, .16, up=(-.6, .3, .7), flat=.45, seg=6); both(f, 'head', P_.band(0, 1, along(P_, (0, CRIMSON), (.55, ORANGE), (1, GOLD)), 6))
for i, (yaw, pit, L, w) in enumerate(((0, 62, 12.5, 1.35), (17, 50, 11, 1.2), (-17, 50, 11, 1.2), (34, 34, 9, 1.05), (-34, 34, 9, 1.05), (0, 28, 9.5, 1.2))):
    a, b = math.radians(yaw), math.radians(pit); d = Vector((math.sin(a) * math.cos(b), math.sin(b), math.cos(a) * math.cos(b))); up = Vector((math.cos(a), 0, -math.sin(a)))
    P_ = plume((math.sin(a) * 1.8, 40.4 - .5 * (i == 5), -5.8 + .7 * (i == 5)), d, L, w, -.17, up=tuple(up), flat=.5, seg=7, prof=(.6, .62, .55, .8, 1.1, .8, .02)); f.add('crest', P_.band(0, 1, along(P_, (0, CRIMSON), (.45, ORANGE), (.7, GOLD), (1, CREAM)), 8))
    if i < 5: f.add('crest', ball(P_.pos(.72), (.62, .95, .62), TEAL, sub=1), 'g')

# Legs and talons
th = Limb([(2.7, 17.4, 1.2), (3.6, 13.6, 2.0), (4.2, 9.8, 3.8), (4.3, 7.6, 4.6)], [2.6, 3.0, 1.9, 1.0], seg=11); f.add2('leg', th.band(0, .58, CRIMSON, 4)); f.add2('leg', th.band(.52, .82, ORANGE, 3, .05, 1.12)); f.add2('leg', th.band(.78, 1, GOLD, 3, .05, 1.12))
ts = Limb([(4.3, 8.6, 4.5), (4.4, 5.2, 2.8), (4.5, 1.3, .4)], [1.0, .82, 1.05], seg=8); f.add2('shin', ts.band(0, 1, GOLD, 5))
f.add2('shin', ring(1.15, .3, METAL, (4.42, 4.6, 2.45), rot(28, 0, 0), 14, 5), 'c'); f.add2('shin', plume((4.4, 7.4, 4.8), (.1, .15, 1), 3.8, .8, -.3, up=(1, 0, 0), flat=.4, seg=6).band(0, 1, CRIMSON, 5))
f.add2('foot', ball((4.5, 1.15, 0), (1.35, 1.1, 1.4), GOLD, sub=2))
for yaw, L in ((-32, 3.9), (0, 4.6), (32, 3.9), (180, 2.7)):
    a = math.radians(yaw); d = Vector((math.sin(a), 0, -math.cos(a))); o = Vector((4.5, 0, 0)); f.add2('foot', tube([o + Vector((0, 1.1, 0)) + d * .5, o + Vector((0, 1.35, 0)) + d * L * .5, o + Vector((0, .75, 0)) + d * L * .86], [.8, .72, .62], GOLD, 7, 4, up=(0, 1, .01)))
    f.add2('foot', tube([o + Vector((0, .85, 0)) + d * L * .78, o + Vector((0, 1.0, 0)) + d * L * 1.06, o + Vector((0, .08, 0)) + d * L * 1.32], [.58, .46, .02], '#3a1a3c', 6, 4), 'c')

# Wings, held high: arm, small coverts, long inner feathers with a violet heart, and the ten that burn
arm = Limb([S - Vector((1.4, .6, 0)), S.lerp(E, .5) + Vector((0, -.6, 0)), E, ], [2.7, 2.3, 1.6], seg=10); f.add2('wing', arm.band(0, 1, CRIMSON, 5))
fore = Limb([E - Vector((.5, .8, 0)), E.lerp(W_, .5) + Vector((1.0, 0, 0)), W_, W_ + Vector((1.0, 3.0, 0))], [1.75, 1.75, 1.6, .5], seg=10); f.add2('wingB', fore.band(0, 1, CRIMSON, 6))
f.add2('wingB', ring(1.95, .42, METAL, tuple(E.lerp(W_, .62) + Vector((.95, 0, 0))), rot(0, 0, -12), 16, 6), 'c')
dirv = lambda a, z: Vector((math.sin(math.radians(a)), math.cos(math.radians(a)), z))
def inner(seg, p, a, L, w, z, k): P_ = plume(p, dirv(a, z), L, w, -.13, flat=.2); f.add2(seg, P_.band(0, 1, along(P_, (0, DEEP), (.3, VIOLET), (.62, CRIMSON), (.82, ORANGE), (1, GOLD)), 8))
for i, (t, a, L) in enumerate(((.78, 97, 18.5), (.55, 109, 17.5), (.3, 121, 16), (.08, 133, 14.5))): inner('wingB', E.lerp(W_, t) + Vector((.6, 0, .5 + .3 * (i % 2))), a, L, 2.15, .12, i)
for i, (t, a, L) in enumerate(((.85, 146, 13), (.5, 158, 11), (.2, 169, 9))): inner('wing', S.lerp(E, t) + Vector((0, -.4, .6 + .3 * (i % 2))), a, L, 1.95, .12, i)
for i in range(6):
    t = i / 5; p = E.lerp(W_, .02 + .98 * t) + Vector((.7, 0, -.55 - .12 * (i % 2))); P_ = plume(p, dirv(128 - 84 * t, .02), 8.2 + 1.2 * t, 1.75, -.12, flat=.28); f.add2('wingB', P_.band(0, 1, along(P_, (0, CRIMSON), (.5, ORANGE), (1, GOLD)), 6))
    P_ = plume(p + Vector((-.5, .2, -.7)), dirv(128 - 88 * t, .0), 4.6, 1.35, -.1, flat=.36, seg=7); f.add2('wingB', P_.band(0, 1, along(P_, (0, DEEP), (.5, CRIMSON), (1, CRIMSON)), 5))
for i in range(4):
    t = i / 3; p = S.lerp(E, .1 + .85 * t) + Vector((0, 0, -.9 - .12 * (i % 2))); P_ = plume(p, dirv(168 - 32 * t, .02), 5.6 + t, 1.6, -.12, flat=.34, seg=7); f.add2('wing', P_.band(0, 1, along(P_, (0, CRIMSON), (.5, ORANGE), (1, GOLD)), 5))
burn = lambda L_: along(L_, (0, flat_('#ff3a1c')), (.45, flat_('#ff5a18')), (.72, flat_('#ff9420')), (1, flat_('#ffe27a')))
for i, (a, L, w) in enumerate(((3, 24.5, 2.25), (21, 25.5, 2.3), (40, 25, 2.3), (59, 23.5, 2.25), (78, 21, 2.15))):
    p = W_ + Vector((.5, .9 - i * .55, .7 + .34 * (i % 2))); P_ = plume(p, dirv(a, .1), L, w, -.15, flat=.2); n = i + 1
    f.seg2(f'quill{n}', tuple(p), 'wingB').seg2(f'lit{n}', tuple(p), f'quill{n}')
    f.add2(f'quill{n}', P_.band(0, .44, along(P_, (0, DEEP), (.4, CRIMSON), (1, CRIMSON)), 4)); f.add2(f'quill{n}', P_.band(.4, .97, CHAR, 6, .0, 1.0))
    Q_ = Limb([P_.pos(t) for t in (0, .25, .5, .75, 1)], [w * k * 1.17 for k in (.35, .7, 1, 1.05, .9, .55, .02)], up=(0, 0, 1), flat=.27, seg=8); f.add2(f'lit{n}', Q_.band(.36, 1, burn(Q_), 8, .05, 1.04), 'g')

# Tail: a train of seven plumes with an eye of cold fire in each
for i in range(7):
    k = i - 3; a = math.radians(k * 23); d = Vector((math.sin(a), 0, math.cos(a))); L = 40 - abs(k) * 1.6; hi = 21 - abs(k) * 2.2 + (4 if i % 2 else 0); r0 = Vector((math.sin(a) * 1.6, 14.4 + .3 * (i % 2), 10.4)); up = Vector((0, .8, -.6))
    T = Limb([r0, r0 + d * L * .26 + Vector((0, -4.6, 0)), r0 + d * L * .52 + Vector((0, -6.6, 0)), r0 + d * L * .78 + Vector((0, -2.2, 0)), r0 + d * L * .95 + Vector((0, hi - 13, 0)), r0 + d * L + Vector((0, hi - 5, 0))], [.9, 1.0, 1.15, 1.6, 2.5, 3.5, 3.7, 2.6, .02], up=tuple(up), flat=.26, seg=8)
    nm = f'tail{i + 1}'; f.seg(nm + 'a', tuple(T.pos(0)), 'body').seg(nm + 'b', tuple(T.pos(.42)), nm + 'a')
    f.add(nm + 'a', T.band(0, .46, along(T, (0, GOLD), (.2, CRIMSON), (.5, CRIMSON)), 6)); f.add(nm + 'b', T.band(.42, .68, CRIMSON, 4, .03, 1.12)); f.add(nm + 'b', T.band(.65, .9, ORANGE, 4, .03, 1.08)); f.add(nm + 'b', T.band(.88, 1, GOLD, 3, .02, 1.05))
    c0 = T.pos(.77); t_, s_, o_ = T.frame(.77); m = Matrix((s_, t_, o_)).transposed(); f.add(nm + 'b', ball(c0, (2.35, 4.0, 1.25), VIOLET, m, sub=2)); f.add(nm + 'b', ball(c0 - t_ * .3, (1.5, 2.7, 1.5), TEAL, m, sub=2), 'g'); f.add(nm + 'b', ball(c0 - t_ * .7, (.75, 1.35, 1.72), '#3a0a5e', m, sub=2))
for sg in (1, -1):
    for j in range(3): P_ = plume((sg * (1.6 + .9 * j), 16.4 - j * .5, 8.0 - j), (sg * (.35 + .3 * j), -.25, 1), 9 - j, 1.5, -.14 * sg, up=(0, .9, -.4), flat=.35, seg=7); f.add('body', P_.band(0, 1, along(P_, (0, CRIMSON), (.5, ORANGE), (1, GOLD)), 6))

# The face carries the design, so the head is larger than life
at = Vector((0, 36, -6)); KH = 1.3
for sn in ('head', 'jaw', 'crest'):
    s = f.segs[sn]; s['pivot'] = tuple(at + (Vector(s['pivot']) - at) * KH)
    for shapes in s['mats'].values():
        for i, q in enumerate(shapes):
            for w in q.bm.verts: w.co = B(at + (Vector(R(w.co)) - at) * KH)
            shapes[i] = Shape(q.bm, lambda p, n, c=q.color: c(tuple(at + (Vector(p) - at) / KH), n), q.hard)

if __name__ == '__main__':
    names = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    fresh(); f.bake()
    if 'look' not in names: f.export()
    P = np.concatenate([m['V'] for m in f.meshes]); print('Phoenix', f.tris(), 'tris', len(f.meshes), 'meshes; low', P.min(0).round(1), 'high', P.max(0).round(1), 'radius', round(float(np.hypot(P[:, 0], P[:, 2]).max()), 1))
    pv = ROOT / 'assets/preview'
    def shot(file, *a, black=False, out_=0, **k):
        fresh(); keep = f.meshes
        if out_: f.meshes = [m for m in keep if not (m['seg'].startswith('lit') and int(m['seg'][3]) > 5 - out_)]
        f.to_scene(); f.meshes = keep
        if black: sheet_black()
        render(pv / file, *a, **k)
    shot('Phoenix.png', (48, 34, -112), (0, 30, 2), lens=48, size=(900, 850))
    if 'one' in names: sys.exit()
    shot('Phoenix_back.png', (-60, 50, 112), (0, 26, 8), lens=46, size=(900, 850))
    shot('Phoenix_front.png', (0, 20, -118), (0, 31, 0), lens=46, size=(900, 850), out_=3)
    shot('Phoenix_silhouette.png', (0, 26, -128), (0, 31, 0), lens=50, size=(900, 800), bg=(.8, .82, .88), ground=False, black=True)
    if 'face' in names: shot('../../.tmp/face.png', (22, 42, -52), (0, 38, -8), lens=60, size=(900, 800))
