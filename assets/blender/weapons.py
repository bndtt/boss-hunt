import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import *
from parts import *
fresh()
m_z = Matrix(((0, 0, 1), (0, 1, 0), (1, 0, 0)))

# ================================================= JADE DRAGON SABER
s = Asset('JadeSaber').seg('hold', (0, 0, 0)).seg('float', (0, 6, 0), 'hold')
jd = two('#04523f', '#37d69a'); s.add('hold', tube([(0, -1.3, .1), (0, 0, 0), (0, .9, 0)], [.13, .15, .17], '#2b0a16', 8, 5)); wrap(s, -1.15, .75, .15, '#7a1228', '#c4243f')
s.add('hold', lathe([(.17, 0), (.3, .1), (.34, .3), (.2, .5), (.02, .55)], gold, 8, (0, -1.25, .1), rot(180, 0, 0), hard=20)); s.add('hold', ball((0, -1.62, .1), .2, '#5dffbf', hard=15), 'g')
def cl(t): return -(1.5 * t ** 2.0) + .35 * math.sin(t * math.pi)
N = 34; rows, spine = [], []
for i in range(N + 1):
    t = i / N; y = 1.35 + 7.0 * t; c = cl(t); w = .62 + .95 * math.sin(min(1, t * 1.08) * math.pi * .78) ** 1.1
    if t > .78: w *= max(.015, 1 - ((t - .78) / .22) ** 1.7)
    tooth = 0 if t > .8 else .34 * (1 - ((t * 6.2) % 1)) * smooth(0, .1, t); rows.append((y, c + w * .42 + tooth, c - w, t)); spine.append((0, y, c + .02))
bm = bmesh.new(); rr = []
for y, b_, e_, t in rows:
    mid = b_ + (e_ - b_) * .42; th = .13 * (1 - .75 * t); rr.append([bm.verts.new(B(v)) for v in ((0, y, b_), (th, y, mid), (th * .55, y, e_ + (mid - e_) * .3), (0, y, e_), (-th * .55, y, e_ + (mid - e_) * .3), (-th, y, mid))])
for a_, b_ in zip(rr, rr[1:]):
    for j in range(6): bm.faces.new((a_[j], a_[(j+1) % 6], b_[(j+1) % 6], b_[j]))
bm.faces.new(rr[0]); bm.faces.new(rr[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
def jade(p, n):
    t = (p[1] - 1.35) / 7; d = cl(max(0, t)) - p[2]; base = mix(rgb('#053b34'), rgb('#19b886'), smooth(-.7, 1.1, d)); return mix(base, rgb('#e6fff4'), smooth(.55, 1.35, d) * .95)
s.add('hold', Shape(bm, jade, 22), 'c')
s.add('hold', tube([(0, y, e - .02) for y, b, e, t in rows[::2]], [.03, .07, .075, .07, .05, .02], '#8dffd0', 5, 30), 'g')
for k in range(5):
    t = .1 + k * .135; y = 1.35 + 7 * t; c = cl(t) + .12; h = .3
    for x in (.155 - .1 * t, -.155 + .1 * t): s.add('hold', plate([(-.16, -h * .5), (.0, h * .1), (-.12, h * .25), (.1, h), (.2, h * .2), (.05, h * .05), (.16, -h * .6)], .05, '#7dffc6', m_z, (x, y, c)), 'g')
dragon_head(s, 'hold', (0, .82, .0), rot(0, 180, 0), .92, jd, gold, two('#0b7a58', '#a8ffd8'))
for i, (y, z, r_) in enumerate(((7.6, .35, .34), (6.6, .85, .42), (5.4, 1.05, .3), (8.5, -.35, .24), (4.4, .95, .22))): s.add('float', lathe([(.01, -r_ * 1.7), (r_ * .55, -.1), (.01, r_ * 2.2)], '#6dffc4' if i % 2 else '#c9ffe9', 4, (0, y, z), rot(-20 - i * 8, i * 40, 0), hard=10), 'g' if i % 2 else 'c')
for k, (z, l) in enumerate(((.25, 2.6), (-.05, 2.1), (.5, 1.7))): s.add('hold', tube([(0, -1.7, .1), (.1 * (k - 1), -2.4, z + .3), (-.12 * (k - 1), -1.7 - l * .7, z + .1), (.05, -1.7 - l, z + .55)], [.05, .15, .13, .01], two('#8a0f28', '#ff4562'), 6, 12, .3))

# ================================================= SUNBIRD SPEAR
p = Asset('SunSpear').seg('hold', (0, 0, 0)).seg('spin', (0, 4.7, 0), 'hold').seg('float', (0, 4.7, 0), 'hold')
p.add('hold', tube([(0, -5.0, 0), (0, 0, 0), (0, 3.9, 0)], [.14, .15, .16], two('#4a0c18', '#a81f33'), 10, 6)); wrap(p, -.75, .75, .15, '#ffcf4a', '#7a1422')
for y in (-4.4, -3.0, -1.4, 1.1, 2.3): p.add('hold', lathe([(.15, 0), (.27, .07), (.2, .16), (.27, .25), (.15, .32)], gold, 10, (0, y, 0), hard=25))
p.add('hold', lathe([(.01, -1.1), (.2, -.45), (.3, -.1), (.16, .1)], gold, 6, (0, -5.0, 0), hard=15))
C = Vector((0, 4.7, 0))
p.add('hold', blob([ball((0, 4.7, 0), (.5, .62, .42), gold), tube([(0, 5.1, 0), (0, 5.55, -.05), (0, 5.85, -.35)], [.3, .24, .2], gold, 9, 6), ball((0, 5.9, -.42), (.25, .24, .3), gold)], .07, 420)); p.add('hold', tube([(0, 5.93, -.62), (0, 5.84, -1.02)], [.12, .01], '#ff5a1f', 6, 3))
for q in (1, -1):
    e = plate([(-.1, 0), (.08, .08), (.16, .02)], .06, '#ffffff', rot(0, 90, 0), (.24 * q, 5.98, -.5)); p.add('hold', e, 'g')
    for i in range(7):
        u = i / 6; an = math.radians(-12 + 88 * u); L = 2.75 - .9 * abs(u - .45) - .5 * u; d = Vector((math.cos(an) * q, math.sin(an), 0)); b0 = C + Vector((.3 * q, .05 + .1 * i, 0)); p.add('hold', tube([b0, b0 + d * L * .55 + Vector((0, .28, 0)), b0 + d * L + Vector((0, .62, 0))], [.22, .24, .01], (lambda u_: lambda pp, n: mix(mix(rgb('#ff6a14'), rgb('#ffd257'), u_), rgb('#fff7d0'), smooth(1.4, 2.8, (Vector(pp) - C).length)))(u), 6, 9, .28, (0, 0, 1), 30), 'm' if i % 2 else 'g')
for i in range(3): a_ = (i - 1) * .5; p.add('hold', tube([(math.sin(a_) * .2, 4.3, .1), (math.sin(a_) * .9, 3.1, .35), (math.sin(a_) * .7, 1.9 + .3 * abs(i - 1), .25), (math.sin(a_) * 1.3, 1.1 + .4 * abs(i - 1), .5)], [.14, .2, .13, .01], lambda pp, n: mix(rgb('#ff4a14'), rgb('#ffe27a'), smooth(1, 4.2, pp[1])), 6, 12, .35))
fl = [(0, 5.75), (.34, 6.1), (.62, 6.0), (.5, 6.6), (.72, 7.0), (.4, 7.35), (.44, 8.0), (.16, 8.6), (0, 9.9)]; fl = fl + [(-x, y) for x, y in reversed(fl[1:-1])]
p.add('hold', plate(fl, .34, lambda q, n: mix(rgb('#ff8a1c'), rgb('#fff8d6'), smooth(5.8, 9.2, q[1])), ridge=.78, center=(0, 7.2)), 'c'); p.add('hold', plate([(x * .45, 7.2 + (y - 7.2) * .74) for x, y in fl], .4, '#fff0a0', ridge=.7, center=(0, 7.2)), 'g')
p.add('spin', ring(1.75, .085, gold, tuple(C + Vector((0, 0, .42))), rot(90, 0, 0), 36, 5))
for i in range(16):
    a_ = i / 16 * math.tau; d = Vector((math.cos(a_), math.sin(a_), 0)); q = Vector((-d.y, d.x, 0)); c = C + Vector((0, 0, .42)); L = .95 if i % 2 == 0 else .5; pts = [c + d * 1.82 + q * .16, c + d * (1.82 + L) + q * (.18 if i % 2 == 0 else 0), c + d * 1.82 - q * .16]; p.add('spin', plate([(v.x, v.y) for v in pts], .1, gold if i % 2 else '#ffe27a', at=(0, 0, .42), ridge=.5), 'm' if i % 2 else 'g')
for i in range(6): a_ = i / 6 * math.tau + .3; r_ = .28; p.add('float', lathe([(.01, -r_), (r_ * .6, 0), (.01, r_ * 1.9)], '#ffb52e', 4, tuple(C + Vector((math.cos(a_) * 1.2, 1.0 + .5 * math.sin(i * 2.4), math.sin(a_) * 1.2))), rot(0, i * 50, 0), hard=10), 'g')

# ================================================= STORM GOD HAMMER
h = Asset('ThunderHammer').seg('hold', (0, 0, 0)).seg('spin', (0, 5.0, 0), 'hold').seg('float', (0, 5.0, 0), 'hold')
st = two('#141735', '#5a68c8'); stl = two('#2a2f66', '#98a8ff'); H = 5.0
h.add('hold', tube([(0, -2.0, 0), (0, 1, 0), (0, 4.2, 0)], [.17, .18, .24], two('#120f26', '#3a3170'), 8, 6, hard=20)); wrap(h, -1.5, .7, .18, '#ffcf4a', '#3b2f7d'); h.add('hold', lathe([(.01, -.9), (.2, -.55), (.42, -.25), (.24, 0), (.18, .1)], gold, 6, (0, -2.0, 0), hard=15))
for i in range(3): h.add('hold', tube([(math.cos(i * 2.1) * .2, .9, math.sin(i * 2.1) * .2), (math.cos(i * 2.1 + 2.2) * .3, 2.2, math.sin(i * 2.1 + 2.2) * .3), (math.cos(i * 2.1 + 4.4) * .34, 3.6, math.sin(i * 2.1 + 4.4) * .34)], [.03, .07, .1], gold, 5, 12))
h.add('hold', ball((0, H, 0), .95, '#c9f6ff', sub=3), 'g'); h.add('hold', ring(1.12, .1, gold, (0, H, 0), rot(90, 0, 0), 24, 5))
for q in (1, -1):
    M = rot(90, 0, 0) if q > 0 else rot(-90, 0, 0); M8 = M @ rot(0, 22.5, 0)
    h.add('hold', lathe([(.75, .62), (1.35, .78), (1.62, 1.1), (1.62, 1.5), (1.45, 1.62), (1.45, 1.8), (1.72, 1.92), (1.72, 2.35), (1.3, 2.72), (.85, 2.8)], st, 8, (0, H, 0), M8, hard=15)); h.add('hold', lathe([(1.52, 1.58), (1.8, 1.64), (1.8, 1.8), (1.52, 1.86)], gold, 8, (0, H, 0), M8, hard=15)); h.add('hold', lathe([(.01, 2.95), (.55, 2.93), (.8, 2.78)], '#8fe8ff', 8, (0, H, 0), M8, hard=15), 'g'); h.add('hold', ring(.98, .1, gold, tuple(Vector((0, H, 0)) + M @ Vector((0, 2.8, 0))), M, 16, 5))
    for i in range(4):
        a_ = i / 4 * math.tau + math.pi / 4; o = Vector((math.cos(a_), 0, math.sin(a_))); b0, b1 = Vector((0, H, 0)) + M @ (o * 1.5 + Vector((0, 2.0, 0))), Vector((0, H, 0)) + M @ (o * 2.35 + Vector((0, 3.3, 0))); h.add('hold', tube([b0, Vector((0, H, 0)) + M @ (o * 2.25 + Vector((0, 2.35, 0))), b1], [.34, .27, .01], stl, 6, 7, hard=25))
    for i in range(8):
        a_ = i / 8 * math.tau; o = Vector((math.cos(a_), 0, math.sin(a_))); T_ = [Vector((0, H, 0)) + M @ (o * r_ + Vector((0, y, 0)) + Vector((-math.sin(a_), 0, math.cos(a_))) * w_) for r_, y, w_ in ((1.0, .7, 0), (1.42, .95, .12), (1.6, 1.15, -.08), (1.64, 1.5, .06))]; h.add('hold', tube(T_, [.05, .07, .06, .02], '#9beeff', 4, 6), 'g')
crown = [(-.9, 0), (-1.15, .9), (-.55, .5), (-.42, 1.45), (0, .75), (.42, 1.45), (.55, .5), (1.15, .9), (.9, 0)]; h.add('hold', plate(crown, .5, gold, at=(0, H + 1.0, 0), ridge=.4, center=(0, .35)))
for i in range(6):
    a_ = i / 6 * math.tau; c = Vector((math.cos(a_) * 2.9, H + math.sin(a_) * 2.9, 0)); h.add('spin', lathe([(.42, -.24), (.55, -.16), (.55, .16), (.42, .24)], two('#5a1230', '#c02a4a'), 10, tuple(c), rot(90, 0, 0), hard=20)); h.add('spin', ring(.55, .06, gold, tuple(c), rot(90, 0, 0), 14, 4))
    for z in (-.27, .27): h.add('spin', plate([(.02, .3), (-.2, -.03), (0, -.01), (-.06, -.32), (.2, .06), (.02, .05)], .05, '#aef2ff', at=(c.x, c.y, z)), 'g')
h.add('spin', ring(2.9, .045, '#9beeff', (0, H, 0), rot(90, 0, 0), 40, 4), 'g')
for i in range(5): a_ = i / 5 * math.tau; h.add('float', rock((math.cos(a_) * 2.1, H - 1.9 + .3 * math.sin(i * 2), math.sin(a_) * 1.5), (.55, .65, .5), stl, 60 + i, 9))

# ================================================= RUYI JINGU BANG
r = Asset('JinguBang').seg('hold', (0, 0, 0)).seg('spin', (0, 0, 0), 'hold').seg('float', (0, 0, 0), 'hold')
lac = two('#2a0610', '#a8182e'); r.add('hold', tube([(0, -4.4, 0), (0, 0, 0), (0, 4.4, 0)], [.27, .27, .27], lac, 12, 6))
for q in (1, -1):
    M = rot(0, 0, 0) if q > 0 else rot(180, 0, 0); V_ = lambda x, y, z: tuple(M @ Vector((x, y, z)))
    r.add('hold', lathe([(.27, 3.3), (.44, 3.4), (.44, 3.56), (.35, 3.64), (.35, 4.6), (.5, 4.72), (.62, 5.0), (.62, 5.35), (.5, 5.55), (.42, 5.62)], gold, 12, (0, 0, 0), M, hard=22)); r.add('hold', ball(V_(0, 5.75, 0), .36, '#fff0a8'), 'g')
    for i in range(6): a_ = i / 6 * math.tau; c, z = math.cos(a_), math.sin(a_); r.add('hold', tube([V_(c * .5, 5.2, z * .5), V_(c * .95, 5.6, z * .95), V_(c * .78, 6.15, z * .78), V_(c * .98, 6.6, z * .98)], [.17, .16, .11, .01], gold, 6, 9, .6))
    for y in (3.86, 4.12, 4.38): r.add('hold', ring(.37, .05, '#ffe98a', V_(0, y, 0), None, 14, 4), 'g')
    for i in range(3): r.add('spin', ring(.72 + .16 * i, .055, gold if i % 2 else '#fff0a0', V_(0, 2.9 + .22 * i, 0), rot(16 - 14 * i, 0, 10 * (i - 1)), 24, 4), 'm' if i % 2 else 'g')
turns, dn = 3.1, 46; D = [(math.cos(t * turns * math.tau) * (.5 + .05 * math.sin(t * 25)), -2.75 + 5.1 * t, math.sin(t * turns * math.tau) * (.5 + .05 * math.sin(t * 25))) for t in [i / dn for i in range(dn + 1)]]
r.add('hold', tube(D, [.03, .16, .22, .25, .25, .24, .22], gold, 7, 84, hard=60))
for i in range(4, dn, 2): c = Vector(D[i]); o = Vector((c.x, 0, c.z)).normalized(); r.add('hold', spike(c + o * .15, c + o * .52 + Vector((0, -.2, 0)), .13, '#ff5a3c', flat=.4, seg=4, n=2), 'm')
e = Vector(D[-1]); o = Vector((e.x, 0, e.z)).normalized(); up = Vector((0, 1, 0)); M = Matrix((o.cross(up), up * .55 + o * .83, -(up * .83 - o * .55) * -1)).transposed(); M = Matrix((up.cross(o).normalized(), (o * .8 + up * .6).normalized(), up.cross(o).normalized().cross((o * .8 + up * .6).normalized()))).transposed()
dragon_head(r, 'hold', tuple(e + o * .22 + up * .15), M, .62, gold, '#fff1c4', two('#c4241c', '#ff8a3c'), '#ff3b3b')
for i in range(5): a_ = i / 5 * math.tau; r.add('float', blob([ball((math.cos(a_) * 1.25 + dx, -.2 + 1.5 * math.sin(i * 2.3) + dy, math.sin(a_) * 1.25), rr_, '#fff3d0') for dx, dy, rr_ in ((0, 0, .2), (.22, -.04, .15), (-.22, -.05, .14))], .06, 70, soft=.05), 'm')

A = [s, p, h, r]
for a in A: a.bake().export()
for i, a in enumerate(A): a.to_scene(((1.5 - i) * 6.6, 6.6, 0))
render(ROOT / 'assets/preview/weapons.png', (-13, 11, -33), (0, 8.6, 0), lens=50, size=(1900, 1300))
