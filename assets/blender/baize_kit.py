"""What everything in The Long Game is made of: ivory, ebony, brass, lacquer, leather, mahogany, card and baize. Use after `from kit import *`."""
from kit import *
from broth_kit import grid, sheet, facing, turn_to, beam, pole, grain, _t, V3, UP
IVORY, IVORY2, IVORY3 = _t('#ccb084', '#fbeac6', .34), _t('#bc9c6c', '#f0dcb0', .38), _t('#a88858', '#dcc090', .38)
EBONY, EBONY2, EBONY3 = _t('#1c1722', '#5e5468'), _t('#2c2432', '#84768a'), _t('#120e18', '#3c3446')
BRASS, BRASS2, COPPER, COPPER2 = _t('#9a6010', '#ffda6c'), _t('#6e4410', '#d09a3c'), _t('#8a3818', '#ffb078'), _t('#5c2414', '#c86c40')
REDL, WINE, OXBL, OXBL2 = _t('#920e1e', '#f43c38'), _t('#480e20', '#a03048'), _t('#6a1418', '#c84a3c'), _t('#4a0e14', '#96342c')
MAHOG, MAHOG2, WALNUT = grain('#5a2416', '#b8643a', .9), grain('#3e1810', '#8c4a2a', .9), grain('#2c1814', '#6e4834', .9)
FELTG, FELTD, FELTL, GLASSG = _t('#0e4c32', '#34985e'), _t('#0a3424', '#1f6c46'), _t('#2c7c4c', '#74cc88'), _t('#0a5a3c', '#40c488')
CARDW, BLUEB, BLUED, STITCH = _t('#dac69c', '#fdf3da', .28), _t('#16287c', '#4a70e8'), _t('#0e1a54', '#2c48ac'), _t('#d8b878', '#ffeec0')
VELV, VELV2, INKC, LAMPG = _t('#16141e', '#4c4658'), _t('#0e0c14', '#302a3a'), '#17121c', '#e8901c'
def adds(a, sg, shapes, mt='m'): [a.add(sg, s, mt) for s in shapes]
def P_(at, m): at, m = Vector(at), m or Matrix.Identity(3); return lambda x, y, z=0: at + m @ Vector((x, y, z))

# ---- marks: flat shapes that lie on something, seen from m's -z only
def mark(outline, at, m, r, col):
    """A flat outline (any turning, may be hollow on one side) a hair above a surface."""
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(outline, outline[1:] + outline[:1])); P = P_(at, m); return sheet([[P(x * r, y * r) for x, y in (outline[::-1] if area > 0 else outline)]], col)
def disc(r=1.0, n=8, x=0.0, y=0.0): return [(x + r * math.cos(i / n * math.tau + .4), y + r * math.sin(i / n * math.tau + .4)) for i in range(n)]
HEART = [(16 * math.sin(t) ** 3 / 16.5, (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t) + 2.4) / 15.5) for t in [i / 16 * math.tau for i in range(16)]]
DIAM = [(0, 1.05), (.72, 0), (0, -1.05), (-.72, 0)]; STEM = [(-.1, .1), (.1, .1), (.16, -.6), (.42, -1.0), (-.42, -1.0), (-.16, -.6)]
def suit(kind, at, m, r, col=None):
    """h, d, s or c: hearts and diamonds red, spades and clubs black."""
    c = col or (REDL if kind in 'hd' else EBONY3)
    if kind == 'h': return [mark(HEART, at, m, r, c)]
    if kind == 'd': return [mark(DIAM, at, m, r, c)]
    if kind == 's': return [mark([(x, -y * .92 + .16) for x, y in HEART], at, m, r, c), mark(STEM, at, m, r, c)]
    return [mark(disc(.44, 9, x, y), at, m, r, c) for x, y in ((0, .5), (-.5, -.12), (.5, -.12))] + [mark(STEM, at, m, r, c), mark(disc(.24, 6), at, m, r, c)]
PIPS = {1: [(0, 0)], 2: [(-1, 1), (1, -1)], 3: [(-1, 1), (0, 0), (1, -1)], 4: [(-1, 1), (1, 1), (-1, -1), (1, -1)], 5: [(-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)], 6: [(-1, 1), (1, 1), (-1, 0), (1, 0), (-1, -1), (1, -1)]}
def pips(n, at, m, s, col, r=.105, k=.27, sides=8): return [mark(disc(r * s, sides, x * k * s, y * k * s), at, m, 1, col) for x, y in PIPS[n]]

# ---- the pieces
FACES = (rot(0, 0, 0), rot(0, -90, 0), rot(0, 90, 0), rot(90, 0, 0), rot(0, 180, 0), rot(-90, 0, 0)) # front, right, left, top, back, below
def die(c, s, m=None, col=IVORY, pip=INKC, nums=(5, 3, 4, 6, 2, 0), size=None, bevel=.13, r=.105, sides=8):
    """A die with round edges. nums: front, right (+x), left, top, back, below; 0 leaves a side empty."""
    m = m or Matrix.Identity(3); sz = size or (s, s, s); out = [box(c, sz, col, m, s * bevel, 1.0, 50)]
    for n, f in zip(nums, FACES):
        if n: d = f @ Vector((0, 0, -1)); L = abs(d.x) * sz[0] + abs(d.y) * sz[1] + abs(d.z) * sz[2]; out += pips(n, tuple(Vector(c) + m @ (d * (L / 2 + .012 * s))), m @ f, s, pip, r, .27, sides)
    return out
def domino(at, w, h, d, a, b, m=None, face=IVORY, back=EBONY, pip=INKC, sides=8, bevel=.12, spin=True, eyes=False):
    """A tile standing on `at`, its ivory side towards m's -z, a above and b below the line."""
    m = m or Matrix.Identity(3); P = P_(at, m); mi = m.inverted(); o = Vector(at)
    def c(p, n): return face(p, n) if (mi @ (Vector(p) - o)).z < d * .12 else back(p, n)
    f = lambda z0, z1: box(tuple(P(0, h / 2, (z0 + z1) / 2)), (w, h, z1 - z0), face if z0 < 0 else back, m, bevel * w * .5, 1.0, 50)
    out = [f(-d / 2, d * .14), f(d * .1, d / 2)]; z = -d / 2 - .02 * w
    out.append(mark([(-.4 * w, -.022 * w), (.4 * w, -.022 * w), (.4 * w, .022 * w), (-.4 * w, .022 * w)], tuple(P(0, h / 2, z)), m, 1, pip))
    if spin: out.append(lathe([(.085 * w, 0), (.07 * w, .05 * w), (.02, .06 * w)], BRASS, 8, tuple(P(0, h / 2, -d / 2)), m @ rot(-90, 0, 0), 60))
    for n, y in ((a, h * .75), (b, h * .25)):
        if n: out += pips(n, tuple(P(0, y, z)), m, w, pip, .1, .27, sides)
    return out
def card(c, w, m=None, kind='h', back=BLUEB, hh=None, th=None, big=.24, corner=True, pattern=True):
    """A playing card, w wide, 1.4 w high; its face towards m's -z, a pattern of diamonds on its back."""
    m = m or Matrix.Identity(3); h = hh or w * 1.4; th = th or w * .035; k = w * .1; P = P_(c, m); O = [(-w / 2 + k, -h / 2), (w / 2 - k, -h / 2), (w / 2, -h / 2 + k), (w / 2, h / 2 - k), (w / 2 - k, h / 2), (-w / 2 + k, h / 2), (-w / 2, h / 2 - k), (-w / 2, -h / 2 + k)]
    out = [plate(O, th, CARDW, m, c)]; z = th / 2 + .012 * w
    if kind: out += suit(kind, tuple(P(0, 0, -z)), m, w * big)
    if kind and corner: out += suit(kind, tuple(P(-w * .36, h * .39, -z)), m, w * .09) + suit(kind, tuple(P(w * .36, -h * .39, -z)), m @ rot(0, 0, 180), w * .09)
    mb = m @ rot(0, 180, 0); out.append(mark([(-.41 * w, -.435 * h), (.41 * w, -.435 * h), (.41 * w, .435 * h), (-.41 * w, .435 * h)], tuple(P(0, 0, z)), mb, 1, back))
    if pattern: out += [mark(DIAM, tuple(P(x * w, y * h, z * 1.6)), mb, w * r, CARDW) for x, y, r in ((0, 0, .17), (-.22, .24, .08), (.22, .24, .08), (-.22, -.24, .08), (.22, -.24, .08), (0, .31, .06), (0, -.31, .06))]
    return out
BASE = [(.02, 0), (.3, 0), (.32, .02), (.32, .055), (.27, .08), (.28, .11), (.21, .15)]
PIECE = dict(
    pawn=BASE + [(.13, .3), (.1, .5), (.2, .55), (.2, .59), (.1, .62), (.17, .7), (.19, .79), (.16, .9), (.08, .98), (.02, 1)],
    bishop=[(r * .84, y * .8) for r, y in BASE] + [(.1, .3), (.075, .56), (.17, .6), (.17, .625), (.08, .65), (.13, .72), (.135, .79), (.075, .91), (.05, .935), (.06, .96), (.02, 1)],
    rook=[(r * 1.1, y * .95) for r, y in BASE] + [(.19, .26), (.16, .6), (.26, .68), (.27, .72), (.27, .86), (.21, .86), (.21, .78), (.02, .78)],
    queen=[(r * .84, y * .72) for r, y in BASE] + [(.1, .28), (.07, .6), (.16, .64), (.16, .665), (.075, .69), (.1, .78), (.17, .91), (.13, .9), (.06, .93), (.02, .95)])
def piece(kind, at, h, col=IVORY, trim=BRASS, seg=12, m=None, felt=True):
    """A chess piece h high: pawn, bishop, rook or queen (no king: his cross stays out of the game)."""
    m = m or Matrix.Identity(3); P = P_(at, m); out = [lathe([(r * h, y * h) for r, y in PIECE[kind]], col, seg, at, m, 40)]
    k = {'pawn': (.2, .57), 'bishop': (.17, .612), 'rook': (.27, .7), 'queen': (.16, .652)}[kind]; trim and out.append(ring(k[0] * h, .022 * h, trim, tuple(P(0, k[1] * h, 0)), m, seg, 4))
    if kind == 'rook': out += [box(tuple(P(math.sin(a) * .235 * h, .915 * h, math.cos(a) * .235 * h)), (.13 * h, .13 * h, .075 * h), col, m @ rot(0, math.degrees(a), 0)) for a in [i / 6 * math.tau for i in range(6)]]
    if kind == 'queen': out += [ball(tuple(P(0, .975 * h, 0)), .035 * h, trim or col, sub=1)] + [ball(tuple(P(math.sin(a) * .17 * h, .93 * h, math.cos(a) * .17 * h)), .026 * h, trim or col, sub=1) for a in [i / 8 * math.tau for i in range(8)]]
    if kind == 'bishop': out.append(box(tuple(P(.052 * h, .82 * h, -.052 * h)), (.13 * h, .018 * h, .13 * h), EBONY3 if col is not EBONY else BRASS, m @ rot(0, 45, 0) @ rot(-38, 0, 0)))
    return out
def draught(at, r, h, col=REDL, seg=14, m=None, low=False): return lathe([(.02, 0), (r * .95, 0), (r, h * .16), (r, h * .84), (r * .95, h)] + ([(.02, h)] if low else [(r * .78, h), (r * .72, h * .84), (r * .46, h * .84), (r * .4, h), (.02, h)]), col, seg, at, m, 34)
def cup(at, r, h, m=None, col=COPPER, trim=BRASS, seg=16, inside=EBONY3):
    """An upturned cup, its mouth (r wide) at `at`, open below."""
    out = [lathe([(.02, .93 * h), (.4 * r, .94 * h), (.52 * r, h), (.62 * r, .98 * h), (.66 * r, .9 * h), (.7 * r, .62 * h), (.74 * r, .54 * h), (.84 * r, .16 * h), (.96 * r, .08 * h), (r, .02 * h), (.93 * r, 0)], col, seg, at, m, 40), lathe([(.93 * r, .001 * h), (.76 * r, .2 * h), (.58 * r, .84 * h), (.02, .85 * h)], inside, seg, at, m, 50)]
    # the inside is seen from inside
    s = out[1]; bmesh.ops.delete(s.bm, geom=[f for f in s.bm.faces if len(f.verts) > 4], context='FACES'); bmesh.ops.reverse_faces(s.bm, faces=s.bm.faces); s.bm.normal_update()
    P = P_(at, m); return out + [ring(.74 * r, .07 * r, trim, tuple(P(0, .57 * h, 0)), m, seg, 5), ring(.98 * r, .075 * r, trim, tuple(P(0, .04 * h, 0)), m, seg, 5)]
def marble(at, r, a=REDL, b=IVORY, sub=2, turn=0.0):
    def c(p, n): q = math.sin(math.atan2(n[2], n[0]) * 2 + n[1] * 3.4 + turn); return mix(a(p, n), b(p, n), smooth(.1, .5, q))
    return ball(at, r, c, rot(20, 40 * turn, 30), sub, 80)
def smoke(P, r, col, n=9, seg=5, flat=.7, up=(1, 0, 0), tip=.02): return tube(P, [r * .55, r, r * .8, r * .42, tip], col, seg, n, flat, up, 80)
def checks(path, radii, around, along, ca=IVORY, cb=EBONY, up=(1, 0, 0)):
    """A tube of alternating squares: trousers, stockings, a chequered pole. Open at both ends."""
    C = catmull(path, along); R = []; F_ = ([], [])
    for i, p in enumerate(C): t = (C[min(i + 1, along)] - C[max(i - 1, 0)]).normalized(); a = t.cross(Vector(up)).normalized(); b = t.cross(a); r = lerp_list(radii, i / along); R.append([p + (a * math.cos(w) + b * math.sin(w)) * r for w in [j / around * math.tau for j in range(around)]])
    for i in range(along):
        for j in range(around): k = (j + 1) % around; q = [R[i][j], R[i][k], R[i + 1][k], R[i + 1][j]]; F_[(i + j) % 2].append(facing(q, sum(q, Vector()) / 4 - (C[i] + C[i + 1]) / 2))
    return [sheet(F_[0], ca, 60), sheet(F_[1], cb, 60)]
def shift(a, sg, about, k=1.0, by=(0, 0, 0), pivot=True):
    """Makes a finished segment larger round a point and moves it."""
    o, d = Vector(about), Vector(by)
    for shapes in a.segs[sg]['mats'].values():
        for sh in shapes:
            for v in sh.bm.verts: p = Vector(R(v.co)); v.co = B(o + (p - o) * k + d)
            sh.color = lambda p, n, c=sh.color: c(tuple(o + (Vector(p) - d - o) / k), n)
    if pivot: a.segs[sg]['pivot'] = tuple(o + (Vector(a.segs[sg]['pivot']) - o) * k + d)
