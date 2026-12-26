"""What everything in Simmerwater is made of: dough, noodles, bamboo, lacquer, spring onions, eggs, steam. Use after `from kit import *`."""
from kit import *
V3 = (0, 0, 1); UP = (0, 1, 0)
def _t(lo, hi, k=.4, z=.12): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .52 + k * n[1] - z * n[2])
def grain(lo, hi, f=1.1): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .5 + .34 * n[1] - .12 * n[2] + .1 * math.sin(p[1] * f + p[0] * .7 * f + 1.3 * math.sin(p[2] * f)))
DOUGH = _t('#e2ac80', '#fff6e2', .34); DOUGH2 = _t('#cf9266', '#ffe6c4', .36); SEAR = _t('#8a3c10', '#e89a3c'); INSIDE = _t('#b8603c', '#ffc890')
LACR, LACB, GOLDM = _t('#9c1022', '#f2463a'), _t('#1a1424', '#5c4a60'), _t('#b06a10', '#ffdf78')
TEALW, CREAMW, MUSTW, WOODC, WOODD = grain('#0c5c6c', '#3cc4b8', .8), grain('#d4b48c', '#fff2d4', .8), grain('#c47c10', '#ffd052', .8), grain('#6e4630', '#c8966a', 1.3), grain('#3e2834', '#86605c', 1.1)
BAMB, BAMB2, ROPEC = grain('#b88438', '#f8dc98', 1.8), grain('#96642a', '#e0b468', 1.8), grain('#8a6236', '#e8c484', 3)
INDIGO, CLOTHR, CLOTHW = _t('#1c2866', '#5672dc'), _t('#b41c28', '#ff5e4c'), _t('#e6cda8', '#fffaea', .3)
CHILLI, CHILLY, STEMG = _t('#b00c1c', '#ff5630'), _t('#e07c0c', '#ffd23c'), _t('#2e6a20', '#8cc83c')
SCAL, SCAL2, SCALW = _t('#2a8a34', '#a8ec64'), _t('#1c6a34', '#5cc04c'), _t('#c4dc98', '#fbffec', .3)
YOLK, EGGW, EGGT = _t('#ea7a06', '#ffcc34'), _t('#ecd4b8', '#fffdf6', .28), _t('#b0703c', '#eebc84')
BROTHC, NOOD, NOOD2 = _t('#b8661c', '#f6b454'), _t('#dc9c34', '#ffec9e', .36), _t('#c88424', '#ffdc7c', .36)
NORI, SALM, SALW, RICE, PRAWN = _t('#0e2a22', '#3e7454'), _t('#e4562a', '#ffa26c'), _t('#ffc0a0', '#fff0e2', .3), _t('#dcc4a8', '#fffdf4', .3), _t('#e65a3c', '#ffb890')
NARP, STEAMC, INKC, EMBER = _t('#e0386c', '#ff86a4'), _t('#f2dcd0', '#ffffff', .2), '#1a1018', '#e85a10'
def turn_to(d, up=V3):
    d = Vector(d).normalized(); s = d.cross(Vector(up))
    if s.length < 1e-3: s = d.cross(Vector((1, 0, 0)))
    s.normalize(); return Matrix((s, d, s.cross(d))).transposed()
def grid(rows, color, hard=60, to=None, around=None, inside=False):
    """A skin over rows of points of equal length. Roblox draws only the front of a face, so an open skin says where it looks:
    to = a direction, or around = a point it looks away from (inside: towards it)."""
    bm = bmesh.new(); V_ = [[bm.verts.new(B(p)) for p in r] for r in rows]
    for a, b in zip(V_, V_[1:]):
        for i in range(len(a) - 1): bm.faces.new((a[i], a[i + 1], b[i + 1], b[i]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.normal_update()
    if to or around:
        t = sum(f.normal.dot(B(to) if to else f.calc_center_median() - B(around)) * f.calc_area() for f in bm.faces)
        if (t < 0) != inside: bmesh.ops.reverse_faces(bm, faces=bm.faces); bm.normal_update()
    return Shape(bm, color, hard)
def pole(p0, p1, r, col=BAMB, sides=6, taper=1.0): return tube([p0, p1], [r, r * taper], col, sides, 1, 1, V3)
def beam(p0, p1, w, col=WOODC): p0, p1 = Vector(p0), Vector(p1); return box(tuple((p0 + p1) / 2), (w, (p1 - p0).length, w), col, turn_to(p1 - p0))
def chopstick(p0, p1, r, col=LACR, band=GOLDM, seg=5):
    """A lacquered chopstick, thick end at p0, its point at p1, two gold bands near the thick end."""
    p0, p1 = Vector(p0), Vector(p1); d = p1 - p0; q = lambda u: tuple(p0 + d * u); w = lambda u: r * (1 - .66 * u); B_ = lambda a, b: tube([q(a), q(b)], [w(a) * 1.12, w(b) * 1.12], band, seg, 1, 1, V3)
    return [tube([q(0), q(1)], [r, r * .34], col, seg, 1, 1, V3), B_(.05, .1), B_(.13, .15)]
def noodle(pts, r=.16, col=NOOD, seg=4, n=9, up=(.3, .1, 1)): return tube(pts, [r] * 4, col, seg, n, 1, up)
def onion(at, r, m=None, seg=10): return [ring(r, r * .24, SCAL, at, m, seg, 4), ring(r * .62, r * .2, SCALW, at, m, seg, 4)] # a slice of spring onion
def naruto(at, r, th, m=None, seg=14, turns=1.7):
    """A slice of fish cake: toothed edge, pink swirl on the side m turns up."""
    m = m or Matrix.Identity(3); at = Vector(at); n = int(9 * turns); P = [tuple(at + m @ Vector((math.cos(a) * k, th / 2 + .02 * r, math.sin(a) * k))) for i in range(n + 1) for a, k in ((i / n * turns * math.tau, r * (.08 + .62 * i / n)),)]
    return [lathe([(.02, -th / 2), (r, -th / 2), (r, th / 2), (.02, th / 2)], EGGW, seg, tuple(at), m, 40, lambda a, h: 1 + .07 * math.cos(a * seg / 2)), tube(P, [r * .1] * 3, NARP, 4, n, .5, tuple(m @ Vector((0, 1, 0))))]
def egghalf(at, r, m=None, seg=14, yolk=YOLK):
    """Half a marinated egg, cut side towards m's +y."""
    m = (m or Matrix.Identity(3)) @ Matrix.Diagonal((1, 1, 1.26)); return [lathe([(.02, -r), (r * .62, -.78 * r), (r * .95, -.32 * r), (r, 0)], EGGT, seg, at, m, 60), lathe([(r, -.02 * r), (r * .96, .05 * r), (r * .55, .05 * r)], EGGW, seg, at, m, 40), lathe([(r * .6, .04 * r), (r * .5, .16 * r), (.02, .24 * r)], yolk, seg, at, m, 60)]
def wisp(at, h, w, lean=0, r=.3, n=8, turn=0):
    """A curl of steam."""
    at = Vector(at); d = Vector((math.cos(turn), 0, math.sin(turn))); return tube([tuple(at), tuple(at + d * w + Vector((0, h * .3, 0))), tuple(at - d * w * .8 + Vector((lean * .5, h * .62, 0))), tuple(at + d * w * .5 + Vector((lean, h, 0)))], [r * .3, r, r * .8, .02], STEAMC, 5, n, .6, tuple(d.cross(Vector(UP))))
def chilli(at, L, r, d=(0, -1, 0), bend=.25, col=CHILLI, seg=7, n=6, cap=True):
    """A chilli pepper hanging or standing along d, from its stalk to its point."""
    at, d = Vector(at), Vector(d).normalized(); m = turn_to(d); s = m @ Vector((0, 0, 1)); q = lambda u, b: tuple(at + d * L * u + s * bend * L * b); out = [tube([q(0, 0), q(.3, .05), q(.68, .3), q(1, .9)], [r * .7, r, r * .66, .02], col, seg, n, 1, tuple(m @ Vector((1, 0, 0))))]
    return out + ([lathe([(r * .98, .14 * L), (r * .84, -.02 * L), (r * .26, -.08 * L), (r * .2, -.24 * L)], STEMG, seg, tuple(at), m, 40)] if cap else [])
def steamer(at, r, h, lid=False, n=16, tiers=1):
    """Bamboo steamer baskets, `tiers` high, the top one open unless it has a lid. Returns shapes."""
    at = Vector(at); out = []; k = 1.05
    def c(p, n_, y0=at.y): v = ((p[1] - y0) / h) % 1.04; return BAMB2(p, n_) if v < .2 or v > .8 else BAMB(p, n_)
    for i in range(tiers): last = i == tiers - 1 and not lid; y = i * h * 1.04; out.append(lathe([(r * k, y), (r * k, y + .17 * h), (r, y + .21 * h), (r, y + .79 * h), (r * k, y + .83 * h), (r * k, y + h), (r * .88, y + h)] + ([(r * .88, y + h * .5), (.02, y + h * .48)] if last else []), c, n, tuple(at), None, 30))
    if lid: o = at + Vector((0, tiers * h * 1.04, 0)); out += [lathe([(r * 1.07, 0), (r * 1.07, h * .3), (r * .7, h * .54), (.02, h * .68)], lambda p, nn, c=o: BAMB(p, nn) if math.sin((p[0] - c.x) * 7 / r) * math.sin((p[2] - c.z) * 7 / r) > 0 else BAMB2(p, nn), n, tuple(o), None, 30), ring(r * .13, h * .07, LACR, tuple(o + Vector((0, h * .78, 0))), rot(90, 0, 0), 7, 3)]
    return out
def baskets(at, r, h, tiers, n=7):
    """The same from far away: a stack with a lid for 14 n triangles."""
    P = [q for i in range(tiers) for q in ((r, i * h), (r * .94, i * h + h * .5), (r, i * h + h * .96))]; return [lathe(P + [(r * .7, tiers * h + h * .4), (.02, tiers * h + h * .5)], lambda p, n_: BAMB2(p, n_) if ((p[1] - at[1]) / h) % 1 < .3 else BAMB(p, n_), n, at, None, 30)]
def bao(at, r, m=None, seg=18, h=.78, pleats=9, col=DOUGH, knot=1.0):
    """A steamed bun: round, its pleats turning into a knot on top."""
    def wob(a, y): k = smooth(.25 * r, h * r, y); return 1 + .09 * k * math.cos((a + 1.1 * k) * pleats)
    def c(p, n, at_=Vector(at), mi=(m or Matrix.Identity(3)).inverted()): q = mi @ (Vector(p) - at_); k = smooth(.25 * r, h * r, q.y); return mix(col(p, n), rgb('#cc8a60'), .85 * k * (.5 - .5 * math.cos((math.atan2(q.z, q.x) + 1.1 * k) * pleats)))
    return lathe([(.02, -.5 * r), (.62 * r, -.48 * r), (.94 * r, -.2 * r), (r, .1 * r), (.86 * r, .42 * r), (.56 * r, .66 * r), (.26 * r, h * r), (.2 * r, (h + .1 * knot) * r), (.02, (h + .16 * knot) * r)], c, seg, at, m, 70, wob)
def nigiri(at, k, m=None, belt=True, top='salmon'):
    """A block of rice with a slice of salmon (or prawn) on it, 2k long along m's z."""
    at, m = Vector(at), m or Matrix.Identity(3); P = lambda x, y, z: tuple(at + m @ Vector((x, y, z)) * k)
    mi = m.inverted()
    def fish(p, n): q = (mi @ (Vector(p) - at)) / k; return SALW(p, n) if math.sin(q.z * 9.4 + abs(q.x) * 3.4) > .58 and q.y > .5 else SALM(p, n)
    out = [ball(P(0, .36, 0), (.55 * k, .5 * k, 1.02 * k), RICE, m, 2, 30)]; rows = []
    for i in range(23):
        z = -1.26 + 2.52 * i / 22; e = 1 - .34 * abs(i / 11 - 1) ** 6; dip = .3 * max(0, abs(z) - .7) ** 1.5; rows.append([Vector(P(x * .66 * e, y - dip, z)) for x, y in ((-1, .48), (-.94, .7), (-.6, .9), (0, .97), (.6, .9), (.94, .7), (1, .48), (.5, .64), (-.5, .64), (-1, .48))])
    out += [grid(rows, fish, 40, around=P(0, .6, 0))] + [grid([[Vector(P(x * .66 * .7, y - .17, z)) for x, y in ((-1, .52), (-.6, .88), (0, .95), (.6, .88), (1, .52))], [Vector(P(x * .4, .56, z * .95)) for x in (-1, -.6, 0, .6, 1)]], SALM, to=tuple(m @ Vector((0, 0, z)))) for z in (-1.26, 1.26)]
    belt and out.append(grid([[Vector(P(math.sin(a) * .71, .4 + math.cos(a) * .61, z)) for a in [j / 14 * math.tau for j in range(15)]] for z in (-.2, .2)], NORI, 50, around=P(0, .4, 0))); return out
CHK = lambda p, n: mix(_t('#8c3c10', '#f0a040')(p, n), rgb('#4a1c10'), .6 * smooth(.72, .95, math.sin((p[0] * .8 + p[1] + p[2]) * 3.4)))
def skewer(p0, d, r, n=5, start=1.4, thick=.24, tip=2.0, seg=9):
    """A skewer from p0 along d with grilled chicken and leek on it."""
    p0, d = Vector(p0), Vector(d).normalized(); m = turn_to(d); out = [pole(tuple(p0), tuple(p0 + d * (start + n * r * 1.86 + tip)), thick, BAMB, 5, .5)]
    for i in range(n):
        c = p0 + d * (start + (i + .5) * r * 1.86)
        if i % 2: out += [lathe([(.02, -.78 * r), (.8 * r, -.78 * r), (.84 * r, .78 * r), (.02, .78 * r)], lambda p, n_, c=c: mix(SCALW(p, n_), SCAL(p, n_), smooth(-.1, .5, (Vector(p) - c).dot(d) / r)), seg, tuple(c), m, 40), ring(.44 * r, .16 * r, SCAL, tuple(c + d * .8 * r), m, 8, 4)]
        else: k = r * (1.06 - .05 * i); out.append(box(tuple(c), (k * 2, k * 1.7, k * 1.9), CHK, m @ rot(0, 24 * i, 0), k * .42, .94))
    return out
def sheet(faces, color, hard=30):
    bm = bmesh.new()
    for f in faces: bm.faces.new([bm.verts.new(B(q)) for q in f])
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bm.normal_update(); return Shape(bm, color, hard)
def facing(f, o): n = (Vector(f[1]) - Vector(f[0])).cross(Vector(f[2]) - Vector(f[0])); return f if n.dot(Vector(o)) > 0 else f[::-1]
def awning(at, w, d, h, ca, cb, n=8, lip=1.0, m=None):
    """A striped awning: back edge in the middle of `at`, sloping towards m's -z, a round flap under every stripe."""
    at, m = Vector(at), m or Matrix.Identity(3); P = lambda x, y, z: at + m @ Vector((x, y, z)); F_ = ([], [], [])
    for i in range(n):
        x0, x1 = -w / 2 + w * i / n, -w / 2 + w * (i + 1) / n; xm = (x0 + x1) / 2; top = [P(x0, 0, 0), P(x1, 0, 0), P(x1, -h, -d), P(x0, -h, -d)]; flap = [P(x0, -h, -d), P(x1, -h, -d), P(x1, -h - lip * .55, -d), P(xm, -h - lip, -d), P(x0, -h - lip * .55, -d)]
        F_[i % 2].extend([facing(top, m @ Vector((0, 1, -.2))), facing(flap, m @ Vector((0, 0, -1)))]); F_[2].extend([facing([q - Vector((0, .06, 0)) for q in top], m @ Vector((0, -1, .2))), facing([q + m @ Vector((0, 0, .06)) for q in flap], m @ Vector((0, 0, 1)))])
    return [sheet(F_[0], ca), sheet(F_[1], cb), sheet(F_[2], _t('#c09a78', '#f0d8b4', .2))]
def noren(at, w, h, n, col, mark=None, m=None):
    """A shop curtain in n strips, a mark across the middle."""
    at, m = Vector(at), m or Matrix.Identity(3); P = lambda x, y, z: tuple(at + m @ Vector((x, y, z))); k = w / n; out = [box(P(-w / 2 + (i + .5) * k, -h / 2, .1 * (i % 2)), (k * .94, h, .16), col, m) for i in range(n)] + [pole(P(-w / 2 - .5, 0, 0), P(w / 2 + .5, 0, 0), .18, BAMB, 4)]
    return out + ([ring(h * .27, h * .06, mark, P(0, -h * .5, -.12), m @ rot(90, 0, 0), 12, 3)] if mark else [])
def heap(at, r, k, col, n=(5, 1), seed=0): at = Vector(at); q = random.Random(seed); return [ball(tuple(at + Vector((math.cos(a) * r, k * .7, math.sin(a) * r))), k * q.uniform(.9, 1.08), col, sub=1, hard=80) for a in [i / n[0] * math.tau + seed for i in range(n[0])]] + [ball(tuple(at + Vector((0, k * 1.7, 0))), k, col, sub=1, hard=80) for _ in range(n[1])]
def hull(at, L, w, h, col, trim=LACR, m=None, rise=.5, n=8):
    """A narrow boat along m's x, both ends curling up; its floor at .3h."""
    at, m = Vector(at), m or Matrix.Identity(3); out, ins, edge = [], [], ([], [])
    for i in range(n + 1):
        u = 2 * i / n - 1; k = max(.02, 1 - abs(u) ** 2.6); y = rise * h * abs(u) ** 3 * 2; x = u * L / 2; W_ = w / 2 * k; P = lambda z, yy: at + m @ Vector((x * (1 + .06 * yy / h), y * (.4 + .6 * yy / h) + yy, z))
        out.append([P(-W_, h), P(-W_ * .74, h * .36), P(-W_ * .3, 0), P(W_ * .3, 0), P(W_ * .74, h * .36), P(W_, h)]); ins.append([P(-W_ * .9, h), P(-W_ * .66, h * .34), P(W_ * .66, h * .34), P(W_ * .9, h)]); edge[0].append(tuple(P(-W_ * .96, h * 1.02))); edge[1].append(tuple(P(W_ * .96, h * 1.02)))
    c = tuple(at + m @ Vector((0, h * .8, 0))); o, i_ = grid(out, col, 40, around=c), grid(ins, WOODC, 40, around=c, inside=True)
    return [o, i_] + [tube(e, [h * .09] * 3, trim, 4, n, 1, tuple(m @ Vector((0, 0, 1)))) for e in edge]
def lantern(at, r, col='#e0660c', cap=WOODD, seg=8): at = Vector(at); return lathe([(.5 * r, -1.1 * r), (r, -.4 * r), (r, .4 * r), (.5 * r, 1.1 * r)], col, seg, tuple(at), None, 60), [lathe([(.02, .02), (.55 * r, 0), (.55 * r, .24 * r), (.02, .3 * r)], cap, seg, tuple(at + Vector((0, y * r, 0)))) for y in (1.05, -1.32)] # (glowing, matte)
def adds(a, sg, shapes, mt='m'): [a.add(sg, s, mt) for s in shapes]
