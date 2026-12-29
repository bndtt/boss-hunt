"""What everything in the Crimson Pass is made of: black lacquer laced with cord, curved blades, war helmets, maple leaves, wind, spirit fire, tufts of silk. Use after `from kit import *`.
Every sign is invented (`rune()` in ragna_kit); no family crests, no shrine figures, no sun."""
from kit import *
from ragna_kit import *
from ragna_kit import _t, _shape, _arc, locks as _locks
def locks(L, cols, *a, **k): return _locks(L, [c if c.__code__.co_argcount - len(c.__defaults__ or ()) == 3 else (lambda p, n, u, c=c: c(p, n)) for c in cols], *a, **k) # plain tones are welcome too
LAC, LACL, LACD = _t('#1a1830', '#5c5a7c'), _t('#2a2844', '#7c7a9c'), _t('#100e1e', '#38364e')
CORD, CORDL, VIO = _t('#28187c', '#6c58dc'), _t('#503cb8', '#a090f8'), _t('#3c1c70', '#8c5cc8')
IVO, IVOD, MANE = _t('#a08c70', '#f6ead0'), _t('#6c5c54', '#b8a48c'), _t('#9c8c84', '#f8f0e0')
STL, STLL, STLD = _t('#5c6880', '#c4d0dc'), _t('#8c9cb0', '#f0f6fa'), _t('#30384c', '#707c94')
SF, SFL, SFD = '#2c50e8', '#58a8f8', '#5c24c0'            # spirit fire: middle, core, tips
GILT, GILTD = _t('#94540c', '#fcc850'), _t('#5c3408', '#b87c24')

def blade(P, W, N, th=.18, cols=(STLD, STL, STLL), edge=1, tip=True, spine=.3, temper=0.0, n=None):
    """A curved blade along the points P, W = widths, N = across it (its thickness lies along N). edge = which side is sharp. cols = back, flat, ground edge; temper > 0 lets the border between the last two run in waves."""
    P = catmull(P, n) if n else [Vector(p) for p in P]; k = len(P); N = Vector(N).normalized(); F = [[], [], []]; R_ = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, k - 1)] - P[max(i - 1, 0)]).normalized(); b = t.cross(N).normalized() * edge; w = lerp_list(W, i / (k - 1)); nn = b.cross(t).normalized(); wv = temper * w * math.sin(i * 1.9); h = min(th, w * .4)
        R_.append((p - b * w * spine, p - b * w * (spine - .18), p + b * w * (.24 + wv / max(w, .01)), p + b * w * (1 - spine), nn * h))
    for a, c in zip(R_, R_[1:]):
        for s in (1, -1):
            n_ = a[4] * s; m_ = c[4] * s
            F[0].append(facing([a[0], c[0], c[1] + m_, a[1] + n_], n_)); F[1].append(facing([a[1] + n_, c[1] + m_, c[2] + m_ * .8, a[2] + n_ * .8], n_)); F[2].append(facing([a[2] + n_ * .8, c[2] + m_ * .8, c[3], a[3]], n_))
    return [_shape(f, c) for f, c in zip(F, cols)]
def katana(at, m, L, k=1.0, wrap=CORD, bend=.06, cols=(STLD, STL, STLL), hilt=True, th=None):
    """A sword with its round guard at `at`, its blade along m's +y, its edge towards m's +x."""
    at = Vector(at); W = lambda x, y, z=0: at + m @ Vector((x, y, z)); o = blade([W(-bend * L * (1 - math.cos(u * 1.5)) * 1.1, L * u) for u in (0, .3, .6, .88, 1.0)], [.55 * k, .52 * k, .48 * k, .4 * k, .03], m @ Vector((0, 0, 1)), th or .12 * k, cols, 1, True, .4)
    if hilt: o += [lathe([(.02, -.07 * k), (.72 * k, -.07 * k), (.72 * k, .07 * k), (.02, .07 * k)], GILTD, 8, tuple(at), m, 30), tube([W(0, 0), W(.03 * L, -2.6 * k)], [.24 * k, .26 * k], wrap, 6, 2, 1, tuple(m @ Vector((0, 0, 1))), 40), ball(tuple(W(.03 * L, -2.65 * k)), .3 * k, GILTD, None, 1)]
    return o
def lacing(S, u0, u1, v0, v1, rows, cols_, tones=(LAC, LACL), cord=CORD, rim=GILT, lift=.12, gap=.1, out=None):
    """Rows of small lacquer plates over a surface S(u, v) -> point, v running down; every row hangs over the next, held by a line of cord. out = a point it looks away from."""
    F, C, E = [[] for _ in tones], [], []; out = Vector(out) if out is not None else None
    for j in range(rows):
        a, b = v0 + (v1 - v0) * j / rows, v0 + (v1 - v0) * (j + 1.12) / rows
        for i in range(cols_):
            p, q = u0 + (u1 - u0) * i / cols_, u0 + (u1 - u0) * (i + 1) / cols_; A, B_, C_, D = Vector(S(p, a)), Vector(S(q, a)), Vector(S(q, b)), Vector(S(p, b)); n = (B_ - A).cross(D - A).normalized(); mid = (A + B_ + C_ + D) / 4
            if out is not None and n.dot(mid - out) < 0: n = -n
            L = n * lift; F[j % len(tones)] += [facing([A, B_, C_ + L, D + L], n), facing([D + L, C_ + L, C_ - n * gap, D - n * gap], D - A)]
            for x in (.28, .72): c0, c1 = (A.lerp(B_, x) + (D - A) * .3 + L * .45), (A.lerp(B_, x) + (D - A) * .72 + L * .85); s_ = (B_ - A) * .07; C.append(facing([c0 - s_ + n * .06, c0 + s_ + n * .06, c1 + s_ + n * .06, c1 - s_ + n * .06], n))
            if j == rows - 1 and rim: g = (D - A).normalized(); w = (D - A).length * .16; E += [facing([D + L * 1.2 - g * w, C_ + L * 1.2 - g * w, C_ + L * 1.5 + g * .02, D + L * 1.5 + g * .02], n), facing([D + L * 1.5 + g * .02, C_ + L * 1.5 + g * .02, C_ - n * gap, D - n * gap], g)]
    return [_shape(f, c) for f, c in zip(F, tones) if f] + [_shape(C, cord)] + ([_shape(E, rim)] if E else [])
def antlers(at, m, h, w, k=.5, col=(GILTD, GILT, GILT), th=.16): # the two flat horns on a war helmet's brow, for the right side and the left
    at = Vector(at); o = []
    for q in (1, -1): o += blade([at + m @ Vector((q * x * w, y * h, 0)) for x, y in ((.1, -.05), (.62, .12), (.98, .42), (1.0, .74), (.86, 1.0))], [k, k * 1.15, k, k * .7, .03], m @ Vector((0, 0, 1)), th, col, q, True, .5, 0, 9)
    return o
def leafs(L, col, thick=.0): # maple leaves with five points: [(place, normal, size, turn)...], six triangles each, seen from both sides
    F = []
    for p, n, r, a in L:
        p, n = Vector(p), Vector(n).normalized(); s = n.orthogonal().normalized(); s = Matrix.Rotation(a, 3, n) @ s; t = n.cross(s); Q = []
        for i in range(5): b = (i - 2) * .92; k = (1.0, .92, .62)[abs(i - 2)]; Q.append((p + (t * math.cos(b) + s * math.sin(b)) * r * k + n * r * .1, p + (t * math.cos(b - .32) + s * math.sin(b - .32)) * r * .36, p + (t * math.cos(b + .32) + s * math.sin(b + .32)) * r * .36))
        for tip, a_, b_ in Q: F += [facing([p - t * r * .1, a_, tip, b_], n), facing([p - t * r * .1 - n * .03, a_ - n * .03, tip - n * .03, b_ - n * .03], -n)]
    return _shape(F, col)
def gust(P, w, col=None, n=14, up=(0, 1, 0), lift=.0): # a ribbon of wind along a path: broad in the middle, running out at both ends, seen from both sides
    Q = catmull(P, n); up = Vector(up); F = []; R_ = []
    for i, p in enumerate(Q): t = (Q[min(i + 1, n)] - Q[max(i - 1, 0)]).normalized(); o = (up - t * up.dot(t)).normalized(); k = w * math.sin(math.pi * (i / n * .94 + .03)) ** .8; R_.append((p - o * k * .5, p + o * k * .5, t.cross(o)))
    for a, b in zip(R_, R_[1:]): F += [facing([a[0], b[0], b[1], a[1]], a[2]), facing([v - a[2] * .05 for v in (a[0], b[0], b[1], a[1])], -a[2])]
    return _shape(F, col or _t('#6cbcb0', '#e0f8f0'))
def coil(r0, r1, y0, y1, turns, a0=0.0, c=(0, 0, 0), k=16): c = Vector(c); return [c + Vector((math.cos(a0 + u * turns * math.tau) * (r0 + (r1 - r0) * u), y0 + (y1 - y0) * u, math.sin(a0 + u * turns * math.tau) * (r0 + (r1 - r0) * u))) for u in [i / k for i in range(k + 1)]]
def skein(P, w, col, seed=1, n=3, spread=.4): # a few strands of hair or cord that lie side by side
    q = random.Random(seed); return [tube([Vector(p) + Vector((q.uniform(-1, 1), q.uniform(-1, 1), q.uniform(-1, 1))) * spread * (i > 0) for i, p in enumerate(P)], [w, w * 1.1, w * .8, .03], col, 5, 3 * len(P), .7, (.1, .2, 1)) for _ in range(n)]
def spirit(at, h, r, n=7, lean=(0, 0, 0), seed=1, m=None): return blaze(at, h, r, n, (SF, SFL, SFD), lean, seed, m)
def cloth(P, col, back=None, th=.08): # a hanging cloth over rows of points, seen from both sides
    F, G = [], []
    for a, b in zip(P, P[1:]):
        for i in range(len(a) - 1):
            f = [Vector(v) for v in (a[i], a[i + 1], b[i + 1], b[i])]; n = (f[1] - f[0]).cross(f[3] - f[0]); n = n.normalized() if n.length > 1e-6 else Vector((0, 0, -1)); F.append(facing(f, n)); G.append(facing([v - n * th for v in f], -n))
    return [_shape(F, col), _shape(G, back or col)]
def zig(p, d, L, w, n=5, seed=1, face=(0, 0, -1), col='#f0a818'): # a flash of lightning from p along d, flat, seen from both sides
    q = random.Random(seed); p, d, f = Vector(p), Vector(d).normalized(), Vector(face); f = (f - d * f.dot(d)).normalized(); s = d.cross(f); F = []; P = [p + d * L * i / n + s * (w * 1.1 * (1 if i % 2 else -1) * q.uniform(.7, 1.2) if 0 < i < n else 0) for i in range(n + 1)]
    for i, (a, b) in enumerate(zip(P, P[1:])):
        k0, k1 = w * (1 - i / n) * .55, w * (1 - (i + 1) / n) * .55; e = d * w * .3
        for z in (1, -1): F.append(facing([a - s * k0 - e * (i > 0) + f * .04 * z, a + s * k0 - e * (i > 0) + f * .04 * z] + ([b + s * k1 + f * .04 * z, b - s * k1 + f * .04 * z] if k1 > 1e-4 else [b + f * .04 * z]), f * z))
    return _shape(F, col)
def skin(L, u0, u1, n, col, seg=12, hard=50): # the skin of a Limb between u0 and u1
    from sculpt import loft
    return loft([[L.pos(u) + (L.frame(u)[1] * math.cos(j / seg * math.tau) + L.frame(u)[2] * math.sin(j / seg * math.tau) * L.flat) * L.r(u) for j in range(seg)] for u in [u0 + (u1 - u0) * i / n for i in range(n + 1)]], col, hard)
def web(at, m, r, n=11, rings=4, w=.1, sag=.12, inner=.16, seed=1): # a spider's web across m's z: [threads]
    at = Vector(at); q = random.Random(seed); A = [i / n * math.tau + q.uniform(-.08, .08) for i in range(n)]; R_ = [r * q.uniform(.86, 1.08) for _ in A]; W = lambda a, k: at + m @ Vector((math.cos(a) * k, math.sin(a) * k, 0)); f = m @ Vector((0, 0, 1)); F = []
    def line(a, b, w): s = (b - a).normalized().cross(f) * w; F.extend(facing([a - s + f * .02 * z, a + s + f * .02 * z, b + s + f * .02 * z, b - s + f * .02 * z], f * z) for z in (1, -1))
    for a, k in zip(A, R_): line(W(a, 0), W(a, k), w * 1.2)
    for j in range(rings):
        u = inner + (.94 - inner) * j / max(1, rings - 1)
        for i in range(n): a, b, ka, kb = A[i], A[(i + 1) % n] + (math.tau if i == n - 1 else 0), R_[i] * u, R_[(i + 1) % n] * u; c = W((a + b) / 2, (ka + kb) / 2 * (1 - sag * 1.3)); line(W(a, ka), c, w); line(c, W(b, kb), w)
    return _shape(F, '#8c98f8')
