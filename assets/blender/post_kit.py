"""What everything in The Night Post is made of: envelopes, stamps, sealing wax, brown paper, baker's twine, brass tubes, quills, lanterns. Use after `from kit import *`."""
from kit import *
from broth_kit import grid, sheet, facing, turn_to, beam, pole, grain, _t, V3, UP
from baize_kit import mark, disc, HEART, DIAM, P_, BRASS, BRASS2, COPPER, COPPER2, INKC, shift
from region_kit import star
PAPER, PAPER2, PAPER3 = _t('#ccb084', '#fff0ce', .32), _t('#b8986a', '#efd6a4', .36), _t('#9c7c54', '#d8b884', .36)
WAX, WAXD, WAXL, WAXM = _t('#7c0a1c', '#ee3438'), _t('#4a0818', '#a41c30'), _t('#e07868', '#ffd0bc'), _t('#800c1e', '#e23238')
KRAFT, KRAFT2, KRAFTD = _t('#8a5630', '#e0a868', .46, .2), _t('#744424', '#c48a50', .46, .2), _t('#4a2a1a', '#8a5838')
INKB, INKD, INKL, SLATE = _t('#16225c', '#4660c4'), _t('#0c1238', '#2c3a84'), _t('#3450a8', '#86a8f4'), _t('#26304c', '#6c7ca4')
STRING, STRW, STRR = _t('#a07c4c', '#f0d8a4'), _t('#ccb084', '#fff0d0', .3), _t('#9c1020', '#f44040')
LEATH, LEATH2, WOODP, WOODP2 = _t('#6c3818', '#c88448'), _t('#46220f', '#8c5428'), grain('#5a3020', '#b0744a', .9), grain('#38201c', '#7a5040', .9)
TEAL, MUST, GREENS, ROSES, LILAC = _t('#0c5a6a', '#3cb4b8'), _t('#b4700c', '#ffc83c'), _t('#1c6a3c', '#68c070'), _t('#b83c58', '#ff94a0'), _t('#5c4a9c', '#a898ec')
GLOW, GLOW2, GLASSB = '#d8780e', '#e8901c', _t('#3c6cb0', '#c4e8ff', .3)
def adds(a, sg, shapes, mt='m'): [a.add(sg, s, mt) for s in shapes]
def face(N, U=(0, 1, 0)):
    """The turn for a mark on a surface that looks along N, its top towards U."""
    z = -Vector(N).normalized(); y = Vector(U); y = (y - z * y.dot(z)).normalized(); return Matrix((y.cross(z), y, z)).transposed()
def rect(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

# ---- wax
def wax(at, r, m=None, emblem='h', col=WAX, seg=16, seed=0, h=.24, hi=None):
    """A blob of sealing wax pressed onto m's -z side, with a picture raised in its hollow."""
    m = m or Matrix.Identity(3); P = P_(at, m); R0 = m @ rot(-90, 0, 0); w = lambda a, y: 1 + .075 * math.sin(3 * a + seed) + .05 * math.sin(5 * a + 2.1 * seed + 1)
    out = [lathe([(r * .98, 0), (r, h * .4 * r), (r * .9, h * r), (r * .76, h * 1.04 * r)], col, seg, at, R0, 50, w), lathe([(r * .765, h * 1.04 * r), (r * .7, h * .55 * r), (.02, h * .55 * r)], WAXM if col is WAX else col, seg, at, R0, 40)]
    for s in out: _open(s)
    z = -h * r * .58; k = hi or (WAXL if col is WAX else col)
    if emblem == 'h': out.append(plate([(x * r * .6, y * r * .6) for x, y in HEART[::-1]], .2 * r, k, m, tuple(P(0, .02 * r, z - .06 * r)), .4, 50))
    if emblem == 's': out.append(plate(star(r * .52, .45, 5), .2 * r, k, m, tuple(P(0, 0, z - .06 * r)), .4, 50))
    if emblem == 'm': out += [plate([(q * x * r * .5, y * r * .5) for x, y in ((.1, .3), (1.05, .8), (1.0, .1), (.55, -.15), (.62, -.85), (.1, -.35))][::q], .16 * r, k, m, tuple(P(0, 0, z - .05 * r))) for q in (1, -1)] + [ball(tuple(P(0, .02 * r, z - .08 * r)), (.09 * r, .36 * r, .1 * r), k, m, 1)]
    return out
def _open(s):
    """Takes the closing discs off a lathe."""
    f = [f for f in s.bm.faces if len(f.verts) > 4]
    if f: bmesh.ops.delete(s.bm, geom=f, context='FACES'); s.bm.normal_update()
    return s
def drips(pts, L, r, col=WAX, seg=6):
    """Wax that ran down and set: at every point a run ending in a drop."""
    return [s for i, p in enumerate(pts) for l in [L * (.55 + .45 * math.sin(i * 2.4 + 1))] for s in [tube([tuple(p), tuple(Vector(p) + Vector((0, -l * .5, 0))), tuple(Vector(p) + Vector((0, -l, 0)))], [r * .9, r * .7, r * .8], col, seg, 4, 1, V3), ball(tuple(Vector(p) + Vector((0, -l, 0))), (r * 1.15, r * 1.35, r * 1.15), col, None, 1)]]

# ---- twine
def twine(pts, r, n=16, ca=STRW, cb=STRR, seg=6, run=2, smooth_=True, up=V3):
    """Red and white baker's twine along a path."""
    C = catmull(pts, n) if smooth_ else [Vector(p) for p in pts]; n = len(C) - 1; R_ = []; F_ = ([], [])
    s = None
    for i, p in enumerate(C):
        t = (C[min(i + 1, n)] - C[max(i - 1, 0)]).normalized(); s = (s - t * s.dot(t)).normalized() if s is not None else (t.cross(Vector(up)) if t.cross(Vector(up)).length > .05 else t.cross(Vector((1, 0, .1)))).normalized(); o = t.cross(s); R_.append([p + (s * math.cos(a) + o * math.sin(a)) * r for a in [j / seg * math.tau for j in range(seg)]])
    for i in range(n):
        for j in range(seg): k = (j + 1) % seg; q = [R_[i][j], R_[i][k], R_[i + 1][k], R_[i + 1][j]]; F_[((j + i) % seg) // (seg // 2) % 2].append(facing(q, sum(q, Vector()) / 4 - (C[i] + C[i + 1]) / 2))
    return [sheet(F_[0], ca, 70), sheet(F_[1], cb, 70)]
def bow(at, k, m=None, r=.12, ca=STRW, cb=STRR, tails=True, n=9):
    """A bow of twine, its loops to m's left and right."""
    P = P_(at, m); out = [ball(tuple(P(0, 0, 0)), (.2 * k + r, .17 * k + r, .16 * k + r), cb, m, 1)]
    for q in (1, -1):
        out += twine([P(0, 0, 0), P(q * .7 * k, .55 * k, -.1 * k), P(q * 1.25 * k, .38 * k, -.14 * k), P(q * 1.1 * k, -.12 * k, -.1 * k), P(0, 0, 0)], r, n, ca, cb)
        if tails: out += twine([P(0, 0, 0), P(q * .4 * k, -.5 * k, -.12 * k), P(q * .75 * k, -1.15 * k, -.04 * k)], r, n // 2 + 1, ca, cb)
    return out
def tag(at, k, m=None, col=PAPER, emblem='h', string=None):
    """A luggage label hanging from its eye at `at`."""
    m = m or Matrix.Identity(3); P = P_(at, m); O = [(-.55, -2.5), (.55, -2.5), (.55, -.5), (.25, -.05), (-.25, -.05), (-.55, -.5)]; out = [plate([(x * k, y * k) for x, y in O], .07 * k, col, m, at), ring(.14 * k, .05 * k, BRASS, tuple(P(0, -.32 * k, 0)), m @ rot(90, 0, 0), 8, 4)]
    if emblem == 'h': out += [mark(HEART, tuple(P(0, -1.45 * k, s * .05 * k)), m @ rot(0, 0 if s < 0 else 180, 0), .36 * k, WAX) for s in (1, -1)]
    if emblem == 'l': out += [mark(rect(-.36, y, .36 - .2 * (i == 2), y + .09), tuple(P(0, 0, -.05 * k)), m, k, INKB) for i, y in enumerate((-1.1, -1.5, -1.9))]
    return out

# ---- envelopes
def slants(at, L, h, m, n, a=WAX, b=INKB, lean=.5):
    """The slanted red and blue bars along the rim of a night letter, L long, middle at `at`, flat on m's -z side."""
    p = L / n; return [mark([(-p * .27 - lean * h / 2, -h / 2), (p * .27 - lean * h / 2, -h / 2), (p * .27 + lean * h / 2, h / 2), (-p * .27 + lean * h / 2, h / 2)], tuple(P_(at, m)(-L / 2 + p * (i + .5), 0, 0)), m, 1, a if i % 2 else b) for i in range(n)]
def rim(at, w, h, m, t, nx, ny):
    """Bars all the way round a w by h letter, t wide."""
    P = P_(at, m); return slants(tuple(P(0, h / 2 - t * .7, 0)), w - t, t, m, nx) + slants(tuple(P(0, -h / 2 + t * .7, 0)), w - t, t, m, nx) + slants(tuple(P(w / 2 - t * .7, 0, 0)), h - 3 * t, t, m @ rot(0, 0, 90), ny) + slants(tuple(P(-w / 2 + t * .7, 0, 0)), h - 3 * t, t, m @ rot(0, 0, 90), ny)
def smudge(at, w, m, col=INKL, seed=0, n=3):
    """An address the rain got to: nobody can read it any more."""
    P = P_(at, m); out = []
    for i in range(n):
        y = -i * w * .24; L = w * (.5, .42, .3)[i % 3]; O = [(-w * .5, y - .035 * w)] + [(-w * .5 + L * 2 * j / 5, y + w * (.035 + .02 * math.sin(j * 2.3 + i + seed))) for j in range(1, 6)][::1]; low = [(-w * .5 + L * 2 * j / 5, y - w * (.035 + (.12 if (j + i + seed) % 3 == 0 else .01))) for j in range(5, 0, -1)]
        out.append(mark([(-w * .5, y + .035 * w)] + O[1:] + low + [O[0]], at, m, 1, col))
    return out
def postmark(at, r, m, col=INKB, waves=True):
    """Two rings and three wavy lines. No name in it, that is the trouble."""
    P = P_(at, m); out = []
    for R0, w in ((r, .1), (r * .62, .07)): out.append(sheet([facing([P(math.cos(a) * k, math.sin(a) * k) for a, k in ((a0, R0), (a1, R0), (a1, R0 - w * r), (a0, R0 - w * r))], m @ Vector((0, 0, -1))) for a0, a1 in [(i / 14 * math.tau, (i + 1) / 14 * math.tau) for i in range(14)]], col))
    if waves: out += [sheet([facing([P(r * (1.0 + .36 * j), y + .1 * r * math.sin(j * 1.6)), P(r * (1.36 + .36 * j), y + .1 * r * math.sin(j * 1.6 + 1.6)), P(r * (1.36 + .36 * j), y + .1 * r * math.sin(j * 1.6 + 1.6) + .1 * r), P(r * (1.0 + .36 * j), y + .1 * r * math.sin(j * 1.6) + .1 * r)], m @ Vector((0, 0, -1))) for j in range(6)], col) for y in (-.45 * r, 0, .45 * r)]
    return out
def letter(c, w, h, d, m=None, col=PAPER, flapc=PAPER2, seal='h', sealr=.13, bars=True, stamp=None, addr=True, bevel=.0, back=True, nx=8, ny=5):
    """An envelope: its flap and seal towards m's -z, address and stamp on the far side. Returns shapes."""
    m = m or Matrix.Identity(3); P = P_(c, m); z = -d / 2 - .012 * w; out = [box(c, (w, h, d), col, m, bevel, 1.0, 50)]
    if flapc: out.append(plate([(-w / 2 * .97, h / 2 * .97), (0, -h * .1), (w / 2 * .97, h / 2 * .97)], .03 * w, flapc, m, tuple(P(0, 0, z)), 0, 20)); out += [mark([(q * w * .485, -h * .485), (q * w * .455, -h * .485), (q * w * .02, -h * .06), (q * w * .05, -h * .03)], tuple(P(0, 0, z * 1.0)), m, 1, PAPER3) for q in (1, -1)]
    if seal: out += wax(tuple(P(0, -h * .07, z - .014 * w)), sealr * w, m, seal, WAX, 12)
    mb = m @ rot(0, 180, 0); o = tuple(P(0, 0, -z))
    if bars: out += rim(o, w, h, mb, .06 * w, nx, ny)
    if back and addr: out += smudge(tuple(P(.2 * w, -.02 * h, -z)), .46 * w, mb, INKL)
    if back and stamp: out += stamp_(tuple(P(-.3 * w, .2 * h, -z - .005 * w)), .22 * w, .27 * w, mb, stamp, None, 4, 5)
    return out

# ---- stamps, all invented: a picture each and not one word
def perf(w, h, nx, ny, fine=False):
    """The toothed outline of a stamp."""
    O = []
    for (x0, y0), (x1, y1), n in (((-w / 2, -h / 2), (w / 2, -h / 2), nx), ((w / 2, -h / 2), (w / 2, h / 2), ny), ((w / 2, h / 2), (-w / 2, h / 2), nx), ((-w / 2, h / 2), (-w / 2, -h / 2), ny)):
        dx, dy = (x1 - x0) / n, (y1 - y0) / n; L = math.hypot(dx, dy); ix, iy = -dy / L, dx / L; O.append((x0, y0))
        for i in range(n):
            for u, v in (((.2, 0), (.34, .22), (.66, .22), (.8, 0)) if fine else ((.24, 0), (.5, .3), (.76, 0))): O.append((x0 + dx * (i + u) + ix * L * v, y0 + dy * (i + u) + iy * L * v))
    return O
CRES = [(math.cos(a) * .3, math.sin(a) * .3) for a in [math.radians(50 + 26 * i) for i in range(11)]] + [(math.cos(a) * .25 + .11, math.sin(a) * .25 + .07) for a in [math.radians(300 - 28 * i) for i in range(8)]]
def _wave(y, h, n=8, amp=.03): return [(-.42, y - h)] + [(.42, y - h)] + [(.42 - .84 * i / n, y + (amp if i % 2 else -amp)) for i in range(n + 1)]
W_, YL, OR = '#fff2d4', '#ffcf58', '#f07a2c'
PICS = dict(
    moon=('#1c2c78', [(CRES, W_), (_wave(-.24, .24), '#3c78c8'), (_wave(-.36, .12), '#8cc4f0')]),
    fish=('#0e6a78', [([(-.34, 0), (-.16, .19), (.08, .16), (.2, .04), (.38, .2), (.38, -.2), (.2, -.04), (.08, -.16), (-.16, -.19)], OR), (disc(.035, 6, -.2, .04), '#17121c'), (_wave(-.4, .06, 6, .02), '#7cd0d0')]),
    bird=('#c43a34', [([(-.4, .3), (-.1, .12), (.02, .2), (.12, .16), (.2, .1), (.12, .06), (.2, -.2), (.04, -.1), (-.2, -.36), (-.14, -.1), (-.28, -.08), (-.12, .0)], W_)]),
    flower=('#2c7a4c', [([(-.03, 0), (.03, 0), (.05, -.46), (-.02, -.46)], '#a4dc6c'), (disc(.15, 8, 0, .3), '#ff8a98'), (disc(.15, 8, .17, .17), '#ff8a98'), (disc(.15, 8, .11, -.02), '#ff8a98'), (disc(.15, 8, -.11, -.02), '#ff8a98'), (disc(.15, 8, -.17, .17), '#ff8a98'), (disc(.1, 7, 0, .13), YL)]),
    peak=('#7a68c0', [([(-.42, -.46), (.42, -.46), (.42, -.2), (.1, .3), (-.12, .0), (-.24, .12), (-.42, -.2)], '#34407c'), ([(.1, .3), (-.0, .15), (.06, .1), (.12, .15), (.2, .14)], W_), (disc(.08, 8, -.22, .36), YL)]),
    house=('#22306c', [([(-.26, -.42), (.26, -.42), (.26, .02), (0, .28), (-.26, .02)], '#d0604c'), (rect(-.1, -.24, .1, -.02), YL), ([(-.42, -.42), (.42, -.42), (.42, -.5), (-.42, -.5)], '#5a8a6c')]),
    boat=('#d08a1c', [([(-.3, -.2), (.3, -.2), (.18, -.36), (-.18, -.36)], '#8a2c2c'), ([(.0, -.16), (.0, .4), (.3, -.1)], W_), ([(-.04, -.16), (-.04, .3), (-.26, -.1)], '#fbd9a0'), (_wave(-.4, .08, 6, .02), '#2c6c9c')]),
    whale=('#bfd4e8', [([(-.38, -.02), (-.3, .14), (-.04, .18), (.16, .06), (.3, .08), (.4, .24), (.42, .08), (.34, -.06), (.16, -.16), (-.12, -.2), (-.32, -.16)], '#2c4a9c'), (disc(.03, 6, -.24, .0), W_), ([(-.18, .22), (-.3, .42), (-.2, .38), (-.14, .46), (-.08, .36), (.02, .4)], '#5a8ad8')]),
    heart=('#f0b4a4', [([(x * .33, y * .33) for x, y in HEART], '#d02838')]),
    key=('#3c8a7c', [(disc(.17, 9, 0, .24), YL), (disc(.08, 7, 0, .24), '#2c6a60'), (rect(-.045, -.4, .045, .1), YL), (rect(.04, -.38, .2, -.3), YL), (rect(.04, -.22, .16, -.14), YL)]))
def stamp_(at, w, h, m, kind, th=None, nx=5, ny=6, fine=False, rimc=PAPER, both=False):
    """A stamp on m's -z side, or standing free when it has a thickness."""
    P = P_(at, m); O = perf(w, h, nx, ny, fine); bg, L = PICS[kind]; k = w * .8; e = (th / 2 if th else 0) + .004 * w; out = [plate(O, th, rimc, m, at) if th else mark(O, at, m, 1, rimc)]
    for mm, s in ((m, -1), (m @ rot(0, 180, 0), 1)) if both else ((m, -1),):
        out.append(mark(rect(-.4 * w, -.41 * h, .4 * w, .41 * h), tuple(P(0, 0, s * (e + .008 * w))), mm, 1, bg)); yk = h / w / 1.2
        out += [mark([(x * k * 1.0, y * k * 1.15 * yk) for x, y in o], tuple(P(0, 0, s * (e + (.018 + .009 * i) * w))), mm, 1, c) for i, (o, c) in enumerate(L)]
    return out

# ---- parcels, tubes, quills, light
def parcel(c, size, m=None, col=KRAFT, r=.11, stamp='moon', bow_=True, cross=True, bevel=.0, n=1):
    """A parcel in brown paper, twine round it both ways, a bow on top, a stamp in front."""
    m = m or Matrix.Identity(3); P = P_(c, m); w, h, d = size; out = [box(c, size, col, m, bevel, 1.0, 20)]; e = r * .5
    if cross:
        L1 = [P(x, y, 0) for x, y in ((0, h / 2 + e), (w / 2 + e, h / 2 + e), (w / 2 + e, -h / 2 - e), (-w / 2 - e, -h / 2 - e), (-w / 2 - e, h / 2 + e), (0, h / 2 + e))]; L2 = [P(0, y, z) for y, z in ((h / 2 + e, 0), (h / 2 + e, d / 2 + e), (-h / 2 - e, d / 2 + e), (-h / 2 - e, -d / 2 - e), (h / 2 + e, -d / 2 - e), (h / 2 + e, 0))]
        for L in (L1, L2):
            Q = [L[0]]
            for a, b in zip(L, L[1:]): k = max(1, round((b - a).length / (r * 5) / n)); Q += [a + (b - a) * (i + 1) / k for i in range(k)]
            out += twine(Q, r, 0, STRW, STRR, 4, 2, False)
    if bow_: out += bow(tuple(P(0, h / 2 + r * 2, 0)), min(w, d) * .3, m @ rot(-60, 0, 0) if False else m @ rot(62, 0, 0), r)
    if stamp: out += stamp_(tuple(P(-w * .29, h * .22, -d / 2 - .02)), min(w, h) * .26, min(w, h) * .32, m, stamp, None, 4, 5)
    return out
def pipe(pts, r, n=12, seg=10, col=BRASS, bands=(), glass=None, up=V3):
    """A brass tube along a path. bands = places (0..1) of its collars."""
    C = catmull(pts, 60); out = [tube(pts, [r] * 3, col, seg, n, 1, up)]
    for u in bands: i = int(u * 60); p = C[i]; t = (C[min(i + 1, 60)] - C[max(i - 1, 0)]).normalized(); out.append(lathe([(r * 1.0, -.3 * r), (r * 1.24, -.26 * r), (r * 1.24, .26 * r), (r * 1.0, .3 * r)], BRASS2, seg, tuple(p), turn_to(t), 40))
    return out
def horn(at, r, d, col=BRASS, seg=12, dark='#120c20'):
    """The bell mouth of a tube, opening along d."""
    m = turn_to(d); return [lathe([(r, -r * 1.4), (r * 1.02, -r * .5), (r * 1.3, r * .2), (r * 1.8, r * .6), (r * 1.86, r * .7), (r * 1.7, r * .72), (r * 1.2, r * .3), (r * .9, -r * .2), (.02, -r * .3)], lambda p, n, o=Vector(at), mi=m.inverted(): rgb(dark) if math.hypot((mi @ (Vector(p) - o)).x, (mi @ (Vector(p) - o)).z) < r * .95 and (mi @ (Vector(p) - o)).y > -r * .35 else col(p, n), seg, at, m, 45)]
def capsule(at, L, r, d=(0, 1, 0), seg=10, a=TEAL):
    """What travels in the tubes: a brass and leather cartridge."""
    m = turn_to(d); P = P_(at, m); return [lathe([(.02, -L / 2), (r * .7, -L / 2), (r, -L * .42), (r, -L * .3), (r * .86, -L * .28), (r * .86, L * .28), (r, L * .3), (r, L * .42), (r * .7, L / 2), (.02, L / 2)], lambda p, n, o=Vector(at), mi=m.inverted(): BRASS(p, n) if abs((mi @ (Vector(p) - o)).y) > L * .285 else a(p, n), seg, at, m, 40)]
def quill(p0, p1, w, bend=(0, 0, 0), side=(1, 0, 0), col=PAPER, tip=INKB, n=10, nib=True, cut=5, thick=.12, spine=BRASS):
    """A feather from its nib p0 to its tip p1, w wide on either side, notched like a real one; its flat side looks across `side`."""
    p0, p1 = Vector(p0), Vector(p1); C = catmull([p0, (p0 + p1) / 2 + Vector(bend), p1], n); s = Vector(side).normalized(); L = (p1 - p0).length; out = [tube([tuple(p0), tuple(C[n // 2]), tuple(p1)], [L * .014, L * .011, .01], spine, 5, n, 1, tuple(s))]; T = lambda i: (C[min(i + 1, n)] - C[max(i - 1, 0)]).normalized()
    F_ = []
    for q in (1, -1):
        for i in range(int(n * .2), n):
            u, v = i / n, (i + 1) / n; f = lambda x: w * (math.sin(min(1, max(0, (x - .16) / .84)) ** .62 * math.pi) ** .7 if .16 < x < 1 else 0); a, b = C[i], C[i + 1]; notch = .72 if (i + (q > 0)) % cut == 0 else 1; ea, eb = a + s * q * f(u) * notch + T(i) * f(u) * .35, b + s * q * f(v) + T(i + 1) * f(v) * .35
            o = s.cross(T(i)).normalized(); F_.append([facing([x + o * sg * L * .002 for x in (a, b, eb, ea)], o * sg) for sg in (1, -1)])
    lo = (p0 - p1).normalized(); return out + [sheet([f[j] for f in F_ if (f[j][1] - f[j][0]).cross(f[j][2] - f[j][0]).length > 1e-6], lambda p, nn, o=p0, d=(p1 - p0) / L: mix(col(p, nn), tip(p, nn), smooth(.56, .8, (Vector(p) - o).dot(d) / L)), 60) for j in (0, 1)] + ([lathe([(.02, 0), (L * .022, L * .05), (L * .018, L * .1), (.02, L * .11)], BRASS, 6, tuple(p0 + lo * L * .06), turn_to(-lo))] if nib else [])
def lantern(at, r, h, glow=GLOW2, metal=BRASS2, seg=6, m=None, hook=True):
    """A lantern hanging from `at`. Returns (matte shapes, glowing shapes)."""
    m = m or Matrix.Identity(3); P = P_(at, m); y0 = -h; L = lambda pr, c, hd=30: lathe([(a * r, y0 + b * h) for a, b in pr], c, seg, at, m, hd); M = [L([(.02, 0), (.86, 0), (1.0, .05), (.92, .12), (.02, .12)], metal), L([(.02, .74), (1.04, .74), (1.1, .78), (.62, .93), (.3, .97), (.02, 1.0)], metal)] + [pole(tuple(P(math.cos(a) * r * .86, y0 + .1 * h, math.sin(a) * r * .86)), tuple(P(math.cos(a) * r * .86, y0 + .76 * h, math.sin(a) * r * .86)), r * .07, metal, 4) for a in [i / seg * math.tau for i in range(seg)]]
    if hook: M.append(ring(r * .26, r * .07, metal, tuple(P(0, r * .2, 0)), m @ rot(90, 0, 0), 8, 4))
    return M, [L([(.02, .12), (.72, .12), (.76, .3), (.72, .72), (.02, .74)], glow, 50)]
def pigeon(at, k, turn=0, col=SLATE, seg=8, head=True, low=False):
    """A small round pigeon, asleep or not."""
    m = rot(0, turn, 0); P = P_(at, m); out = [ball(tuple(P(0, .62 * k, .1 * k)), (.52 * k, .56 * k, .8 * k), col, m @ rot(-18, 0, 0), 1), plate([(-.3 * k, 0), (.3 * k, 0), (.38 * k, .9 * k), (-.38 * k, .9 * k)], .1 * k, INKD, m @ rot(76, 0, 0), tuple(P(0, .52 * k, .6 * k)))]
    return out + [ball(tuple(P(0, 1.2 * k, -.42 * k)), .34 * k, INKL, None, 1), plate([(-.08 * k, 0), (.08 * k, 0), (0, .3 * k)], .1 * k, MUST, m @ rot(-100, 0, 0), tuple(P(0, 1.18 * k, -.7 * k)))] + [ball(tuple(P(q * .24 * k, 1.26 * k, -.62 * k)), .075 * k, GLOW, None, 1) for q in (1, -1)]
