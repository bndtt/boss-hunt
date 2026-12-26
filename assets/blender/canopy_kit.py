"""What everything in Drizzletop is made of: giant leaves, orchids, bark with moss on it, lianas, rain. Use after `from kit import *`."""
from kit import *
V3 = (0, 0, 1); UP = (0, 1, 0)
def _t(lo, hi, k=.4, z=.12): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .52 + k * n[1] - z * n[2])
def grain(lo, hi, f=1.1): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .5 + .34 * n[1] - .12 * n[2] + .1 * math.sin(p[1] * f + p[0] * .7 * f + 1.3 * math.sin(p[2] * f)))
def mossy(lo, hi, moss=('#1f6a34', '#a6dc48'), at=.45, f=.5): # bark, green wherever rain can lie on it
    b, m = grain(lo, hi, f), _t(*moss); return lambda p, n: mix(b(p, n), m(p, n), smooth(at - .2, at + .2, n[1] + .16 * math.sin(p[0] * 1.3 + p[2] * .9)))
# leaves are (light half, dark half, underside, rib)
DEEP = (_t('#0e5236', '#3cae5c'), _t('#0a4230', '#2c9450'), _t('#0c3c34', '#2a7c60'), _t('#6cb43c', '#dcf88c'))
LIME = (_t('#3e9426', '#b4ec48'), _t('#2f8024', '#96d83c'), _t('#2a6a2c', '#78b84c'), _t('#a8d048', '#f8ffb4'))
TEALL = (_t('#0c6464', '#46d0b0'), _t('#0a5058', '#30b09c'), _t('#0a4048', '#2a8480'), _t('#7ad0a0', '#e4ffd8'))
PINKL = (_t('#a01c60', '#ff78ac'), _t('#8a1658', '#f05c9a'), _t('#1c5a3c', '#4ca868'), _t('#2c8a4a', '#8ce070'))
WINE = (_t('#5c1a54', '#b04c98'), _t('#481446', '#943c84'), _t('#3a1038', '#7c3070'), _t('#d85c9c', '#ffb4d8'))
GOLDL = (_t('#c07a10', '#ffe066'), _t('#a86408', '#f8c840'), _t('#8a5410', '#dca040'), _t('#fff0a0', '#fffce0'))
# petals: one light tone, so that a blossom stays bright in the shade
def petal(lo, hi, back=None): return (_t(lo, hi, .3, .2), _t(lo, hi, .26, .2), _t(back or lo, hi, .3), _t(hi, '#fffaf4', .3))
PINKF, ORANF, YELF, WHITF, PLUMF = petal('#e0357e', '#ffa4cc'), petal('#e8641c', '#ffb868'), petal('#e8a818', '#fff08a'), petal('#ecb4d0', '#fffafc'), petal('#8c2c9c', '#e08cf0')
BARKC = grain('#4c3c50', '#a892a0', .8); BARKM = mossy('#4a3a50', '#a08a9c'); ROPEC = grain('#8a6236', '#e8c484', 3); PLANK = grain('#7a5636', '#d8a870', 1.4); LIANA = grain('#3a5a30', '#8cb050', 1.6); MOSS = _t('#24702e', '#b4e448'); INKC = '#14101e'
OVAL, HEART, LANCE, BANANA, PADDLE = [.12, .66, .96, 1, .84, .5, 0], [.6, 1, .98, .84, .62, .36, 0], [.1, .55, .88, 1, .9, .58, 0], [.35, .88, 1, 1, .97, .82, .45, 0], [.14, .3, .6, .92, 1, .72, 0]
DROPC = '#7fe6ff'
def turn_to(d, up=V3):
    d = Vector(d).normalized(); s = d.cross(Vector(up))
    if s.length < 1e-3: s = d.cross(Vector((1, 0, 0)))
    s.normalize(); return Matrix((s, d, s.cross(d))).transposed()
def sheet(faces, color, hard=30):
    bm = bmesh.new()
    for f in faces: bm.faces.new([bm.verts.new(B(q)) for q in f])
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bm.normal_update(); return Shape(bm, color, hard)
def leaf(mid, w, kind=DEEP, prof=OVAL, n=7, sag=.22, up=UP, notch=0, sweep=.35, rib=.055, th=.05, back=True, ribs=1.0):
    """A leaf along the path `mid`, w studs to each side, its upper face towards `up`. sag bends the two halves down (negative: up), notch
    0..1 cuts it in between its lobes. Returns shapes."""
    P = catmull(mid, n); upv = Vector(up); R_ = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, n)] - P[max(i - 1, 0)]).normalized(); s = t.cross(upv); s = s.normalized() if s.length > 1e-3 else Vector((1, 0, 0)); o = s.cross(t).normalized(); R_.append((p, t, s, o, w * lerp_list(prof, i / n)))
    def edge(i, q, k=1.0): p, t, s, o, h = R_[i]; h *= k; return p + s * q * h - o * h * sag + t * h * sweep
    T = ([], []); U = []; F_ = []
    for i in range(n):
        o = (R_[i][3] + R_[i + 1][3]).normalized() * th
        for q in (1, -1):
            a, b, c, d = R_[i][0], R_[i + 1][0], edge(i + 1, q), edge(i, q)
            f_d = None
            if notch: e = (c - d) * .16 * notch; f = [a, b, b.lerp(c, 1 - .62 * notch), c - e, d + e, a.lerp(d, 1 - .62 * notch)]; f_d = d + e
            else: f = [a, b, c, d]
            f = [x for j, x in enumerate(f) if (x - f[j - 1]).length > 1e-4]
            if len(f) < 3: continue
            nn = sum(((f[j] - f[0]).cross(f[j + 1] - f[0]) for j in range(1, len(f) - 1)), Vector())
            if nn.dot(o) < 0: f = f[::-1]
            h = lambda x: (R_[i][3] if (x - a).length < (x - b).length or x == d or (notch and x == f_d) else R_[i + 1][3]) * th
            T[(i + (q > 0)) % 2].append([x + h(x) for x in f]); back and U.append([x - h(x) for x in f][::-1])
        if (i + 1) / n > ribs + .01: continue
        a, b = R_[i], R_[i + 1]; r0, r1 = rib * w * (1 - .8 * i / n), rib * w * (1 - .8 * (i + 1) / n); l0, l1 = a[3] * th * 2.6, b[3] * th * 2.6; f = [a[0] - a[2] * r0 + l0, a[0] + a[2] * r0 + l0, b[0] + b[2] * r1 + l1, b[0] - b[2] * r1 + l1]
        if (f[1] - f[0]).cross(f[2] - f[0]).dot(o) < 0: f = f[::-1]
        F_.append(f)
    return [sheet(f, c) for f, c in ((T[0], kind[0]), (T[1], kind[1]), (U, kind[2]), (F_ if rib else [], kind[3])) if f]
def petals(at, k, m, col, count=5, n=4, w=.42, curl=.3, turn=0, prof=OVAL, cup=.25, r0=.1):
    """`count` petals round `at`, in the plane that looks along m's -z."""
    at, m = Vector(at), m or Matrix.Identity(3); out = []
    for i in range(count): a = math.radians(turn) + i / count * math.tau; d = Vector((math.sin(a), math.cos(a), 0)); P = lambda r, z: tuple(at + m @ (d * r * k + Vector((0, 0, -z * k)))); out += leaf([P(r0, .02), P(.5, cup), P(1, cup - curl)], w * k, col, prof, n, -.18, tuple(m @ Vector((0, 0, -1))), rib=.08, th=.03 * k, sweep=.15, ribs=.7)
    return out
def orchid(at, k, m=None, kind=PINKF, lip=YELF, n=4, dot='#8a1450'):
    """An orchid about 2k across, looking along m's -z: three narrow leaves behind, two broad ones, a lip."""
    m = m or Matrix.Identity(3); at = Vector(at); fw = m @ Vector((0, 0, -1)); out = petals(at, k, m, kind, 3, n, .3, .2, 0, LANCE) ; q = at + fw * .06 * k
    for a in (76, -76): d = Vector((math.sin(math.radians(a)), math.cos(math.radians(a)), 0)); out += leaf([tuple(q + m @ (d * .08 * k)), tuple(q + m @ (d * .5 * k) + fw * .2 * k), tuple(q + m @ (d * .98 * k) + fw * .06 * k)], .5 * k, kind, OVAL, n, -.12, tuple(fw), rib=.06, th=.03 * k, sweep=.1, ribs=.7)
    out += leaf([tuple(q + fw * .1 * k), tuple(q + fw * .52 * k + m @ Vector((0, -.16 * k, 0))), tuple(q + fw * .5 * k + m @ Vector((0, -.62 * k, 0)))], .32 * k, lip, PADDLE, n, -.5, tuple(m @ Vector((0, .6, -.8))), rib=.16, th=.03 * k, sweep=0, ribs=.7)
    return out + [ball(tuple(q + fw * .2 * k + m @ Vector((0, .06 * k, 0))), .15 * k, dot, sub=1)]
def drop(at, r, color=DROPC, seg=8): return lathe([(.01, 2.1 * r), (.26 * r, 1.3 * r), (.7 * r, .5 * r), (.86 * r, -.1 * r), (.6 * r, -.68 * r), (.01, -.9 * r)], color, seg, at, None, 60)
def liana(pts, r=.16, color=None, seg=4, n=9): return tube(pts, [r, r * 1.1, r * .9, r], color or LIANA, seg, n, 1, (.3, .1, 1))
def bromeliad(at, k, kind=LIME, heart=PINKF, n=9, seed=1, seg=4):
    """A rosette of arching leaves, its heart in another colour."""
    q = random.Random(seed); at = Vector(at); out = []
    for i in range(n):
        inner = i >= n * 2 / 3; a = i * 2.4 + seed; d = Vector((math.cos(a), 0, math.sin(a))); L = k * (.62 if inner else 1) * q.uniform(.85, 1.1); h = (1.05 if inner else .72) * L
        out += leaf([tuple(at + d * .08 * k), tuple(at + d * .42 * L + Vector((0, h, 0))), tuple(at + d * L + Vector((0, h * (.95 if inner else .62), 0)))], .17 * k, heart if inner else kind, LANCE, seg, -.4, tuple(Vector((0, .5, 0)) - d), rib=0, th=.035 * k, sweep=.6)
    return out
def adds(a, sg, shapes, mt='m'): [a.add(sg, s, mt) for s in shapes]
def put(a, sg, things): [a.add(sg, s, mt) for s, mt in things]
