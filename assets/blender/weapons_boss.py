"""The weapons of the Desert and Lava: the Storm Ring and the dragon scythe from their bosses, the Scarab Sickle and
   Dragonmaw from the shop.
   blender -b --factory-startup --python-exit-code 1 -P assets/blender/weapons_boss.py"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from parts import *
fresh()
flat = Matrix(((0, 0, 1), (0, 1, 0), (1, 0, 0)))
HOT, MID, DEEP = '#ffb43a', '#ff6a14', '#d8260c'
turq, sand = '#5ff5e0', two('#a06a34', '#ffe3a6')
skin, horn, mane = two('#2a0c14', '#c8341f'), two('#1c1424', '#ffcf6a'), two('#a8201c', '#ffb03c')

def crescent(a, seg, spine, back, edge, th, n=40, teeth=()):
    """A hooked blade along spine = [(y, z)...]. Black glass, red-hot towards the cutting edge; teeth = (t, length) barbs on the back."""
    P = catmull([(0, y, z) for y, z in spine], n); rows, line, tops = [], [], []
    bm = bmesh.new()
    for i, p in enumerate(P):
        t = i / n; d = (P[min(i + 1, n)] - P[max(i - 1, 0)]).normalized(); nr = Vector((0, d.z, -d.y))
        b_, e_, k = lerp_list(back, t), lerp_list(edge, t), th * (1 - .8 * t)
        pts = [p - nr * b_, p + Vector((k, 0, 0)), p + nr * e_ * .62 + Vector((k * .62, 0, 0)), p + nr * e_, p + nr * e_ * .62 - Vector((k * .62, 0, 0)), p - Vector((k, 0, 0))]
        rows.append([bm.verts.new(B(v)) for v in pts]); line.append(tuple(p + nr * e_)); tops.append((p - nr * b_, d, nr))
    for x, y in zip(rows, rows[1:]):
        for j in range(6): bm.faces.new((x[j], x[(j + 1) % 6], y[(j + 1) % 6], y[j]))
    bm.faces.new(rows[0]); bm.faces.new(rows[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    def glass(p, nm):
        q = Vector((0, p[1], p[2])); i = min(range(n + 1), key=lambda i: (P[i] - q).length); k = (q - P[i]).dot(tops[i][2]) / max(lerp_list(edge, i / n), .05)
        base = mix(rgb('#0d0814'), rgb('#3a2a5c'), .4 + .35 * nm[1] + .2 * nm[2]); base = mix(base, rgb('#8f78e0'), .6 * smooth(-.25, -.6, k) * smooth(.3, .9, abs(nm[0])))
        return mix(base, rgb('#ff5a14'), smooth(.45, 1.0, k))
    a.add(seg, Shape(bm, glass, 18), 'c')
    a.add(seg, tube(line[::2] + [line[-1]] if n % 2 else line[::2], [.05, .11, .12, .11, .08, .02], HOT, 5, n), 'g')
    for t, L in teeth:
        c, d, nr = tops[int(t * n)]; w = L * .42; back_ = (-d * 1.0 - nr * .7).normalized()
        o = [c + nr * .3 - d * w * .7, c + back_ * L * .5 + nr * .02 * L, c + back_ * L * 1.15, c - d * w * .1 - nr * L * .42, c + d * w * 1.5 + nr * .2]
        a.add(seg, plate([(v.z, v.y) for v in o], th * .9, two('#0d0814', '#4a3578'), flat, ridge=.6), 'c')
    return P, tops

# ================================================= STORM RING: a ring blade that turns around a floating pyramid
a2 = Asset('StormRing').seg('hold', (0, 0, 0)).seg('spin', (0, 4.6, 0), 'hold').seg('eye', (0, 4.6, 0), 'hold')
a2.add('hold', tube([(0, -1.5, 0), (0, 0, 0), (0, 1.1, 0)], [.17, .18, .24], '#5a1424', 8, 5)); wrap(a2, -1.2, .9, .2, '#ffcf4a', '#7a1f30'); a2.add('hold', lathe([(.01, -1.0), (.24, -.45), (.4, -.1), (.2, .12)], gold, 4, (0, -1.5, 0), hard=15)); C = Vector((0, 4.6, 0))
arc = [(0, C.y + math.cos(t) * 3.0, math.sin(t) * 3.0) for t in (math.radians(180 + 38 * i / 4) for i in range(5))]; [a2.add('hold', tube([(0, 1.0, 0)] + [(x, y, z * q) for x, y, z in arc[1:]], [.3, .3, .26, .2, .05], gold, 7, 12)) for q in (1, -1)]
a2.add('spin', ring(2.75, .22, gold, tuple(C), rot(0, 0, 90), 40, 6, 30)); a2.add('spin', ring(2.4, .07, turq, tuple(C), rot(0, 0, 90), 36, 5), 'g')
for i in range(8):
    t = i / 8 * math.tau; m_ = Matrix.Rotation(t, 3, 'X'); o = [(-.75, 2.75), (.55, 2.75), (1.35, 3.35), (1.1, 4.7), (.35, 3.75), (-.35, 3.3)]; pts = [Vector((0, y, x)) for x, y in o]; bm = bmesh.new(); th = .16; mid = Vector((0, 3.25, .25)); vs = [bm.verts.new(B(C + m_ @ v)) for v in pts]; ap = [bm.verts.new(B(C + m_ @ (mid + Vector((s_ * th, 0, 0))))) for s_ in (1, -1)]
    for j in range(6): [bm.faces.new((vs[j], vs[(j + 1) % 6], q)) for q in ap]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); a2.add('spin', Shape(bm, sand if i % 2 else (lambda p, n: mix(rgb('#b06a14'), rgb('#fff0b0'), .5 + .4 * abs(n[0]))), 15)); a2.add('spin', tube([tuple(C + m_ @ pts[k]) for k in (1, 2, 3)], [.05, .07, .01], turq, 5, 8), 'g')
a2.add('eye', lathe([(1.15, 0), (.02, 1.5)], sand, 4, tuple(C + Vector((0, -.35, 0))), rot(0, 45, 0), 15)); a2.add('eye', lathe([(.02, 0), (1.15, .75)], two('#6b4426', '#c99658'), 4, tuple(C + Vector((0, -1.15, 0))), rot(0, 45, 0), 15)); a2.add('eye', ring(1.02, .09, turq, tuple(C + Vector((0, -.37, 0))), None, 4, 4), 'g')
for q in (1, -1): e = plate([(-.42, 0), (-.2, .2), (.0, .26), (.2, .2), (.42, 0), (.2, -.16), (0, -.2), (-.2, -.16)], .16, '#ffe36a', rot(0, 90, 0) @ rot(-26, 0, 0), (.58 * q, 4.55, 0)); a2.add('eye', e, 'g')
for i in range(9): t = i / 9 * math.tau * 1.6; r_ = .5 + i * .16; a2.add('eye', rock((math.cos(t) * r_, 1.6 + i * .22, math.sin(t) * r_), (.22, .24, .22), sand, 30 + i, 9))


# ================================================= DRAGON SCYTHE: he bites a crescent of black glass, his body coils down the shaft
s = Asset('DragonScythe').seg('hold', (0, 0, 0)).seg('float', (0, 8, 0), 'hold')
shaft = [(0, -5.0, .5), (0, -2.4, -.05), (0, 0, 0), (0, 3.4, .22), (0, 6.6, .3), (0, 9.0, .3)]
s.add('hold', tube(shaft, [.13, .17, .18, .2, .22, .3], two('#17101f', '#5a4a72'), 8, 20, hard=25)); wrap(s, -1.0, .9, .2, '#ffb43a', '#7a1420')
for y, z in ((-4.2, .32), (-1.5, .0), (1.25, .05)): s.add('hold', lathe([(.2, -.22), (.34, -.12), (.26, 0), (.34, .12), (.2, .22)], gold, 8, (0, y, z), hard=18))
for i in range(3): m_ = rot(0, i * 120, 0); s.add('hold', tube([Vector((0, -4.9, .5)) + m_ @ Vector(v) for v in ((.1, 0, 0), (.5, -.5, 0), (.42, -1.2, 0), (.02, -1.75, 0))], [.16, .15, .11, .01], gold, 6, 8))
s.add('hold', ball((0, -5.5, .5), .26, HOT, sub=1, hard=10), 'g')

# his body winds down the shaft and ends in a flame
H = Vector((0, 9.15, .35)); turns = 2.4; coil = []
for i in range(23):
    t = i / 22; y = 9.0 - 6.6 * t; a_ = t * turns * math.tau + math.pi / 2; r_ = .02 + .46 * smooth(0, .12, t); coil.append((math.cos(a_) * r_, y, .3 - .08 * t + math.sin(a_) * r_))
s.add('hold', tube(coil, [.5, .42, .36, .32, .28, .22, .14, .03], skin, 8, 66, hard=45))
for i in range(2, 20):
    c = Vector(coil[i]); o = Vector((c.x, 0, c.z - .28)).normalized(); s.add('hold', spike(c + o * .14, c + o * (.78 - .02 * i) + Vector((0, .3, 0)), .16, mane, (0, 0, 0), .4, 5, 3))

dragon_head(s, 'hold', tuple(H), rot(-90, 0, 0) @ rot(0, 180, 0), 1.45, skin, horn, mane, HOT)

spine = [(8.55, -.5), (9.25, -2.3), (9.75, -4.3), (9.35, -6.5), (7.8, -8.5), (5.4, -9.7), (3.1, -9.9)]
crescent(s, 'hold', spine, [.3, .7, 1.0, 1.0, .8, .45, .02], [.35, .95, 1.55, 1.75, 1.45, .8, .03], .36, 42, [(.27, 1.7), (.4, 2.3), (.54, 2.1), (.67, 1.6), (.79, 1.1)])
# molten cracks from the bite outwards
for q in (1, -1):
    for pts in ([(8.7, -1.5), (9.5, -2.9), (9.35, -3.9), (10.1, -5.0)], [(9.35, -3.9), (8.7, -4.8), (9.1, -5.9)], [(9.5, -5.3), (9.6, -6.6), (8.7, -7.3), (8.5, -8.1)], [(8.7, -7.3), (7.7, -7.6)]):
        s.add('hold', tube([(q * (.36 - .024 * abs(z)), y, z) for y, z in pts], [.09, .07, .06, .015], MID, 4, 9), 'g')
for i in range(8):
    t = i / 7; p = Vector((0, 6.9 - 3.2 * t + 1.6 * math.sin(t * 3.1), -2.2 - 6.6 * t)); s.add('float', lathe([(.01, -.26), (.15 - .04 * (i % 3), 0), (.01, .42)], HOT if i % 2 else MID, 4, (.5 * math.sin(i * 2.3), p.y, p.z), rot(20 * (i % 3), 0, 0), hard=10), 'g')


# ================================================= SCARAB SICKLE and DRAGONMAW
lap, turq, sand = two('#122a86', '#4b86ff'), '#5ff5e0', two('#a06a34', '#ffe3a6'); ob = lambda p, n: mix(mix(rgb('#140e20'), rgb('#54448a'), .5 + .45 * n[1] + .4 * n[0]), rgb('#c9b0ff'), .7 * smooth(.75, .95, abs(n[0]))); HOT, MID = '#ffa62e', '#ff6a14'
def pl(a, seg, o, th, col, at=(0, 0, 0), ridge=0, mat='m', m=None): a.add(seg, plate(o, th, col, (m or Matrix.Identity(3)) @ flat, at, ridge), mat)
def blade(a, spine, wid, th, col, edge, mat='c'):
    """A curved blade: spine = [(y, z)...], wid = [(back, edge)...] widths; the edge side gets its own glowing line."""
    P = catmull([(0, y, z) for y, z in spine], 34); bm = bmesh.new(); rr = []; line = []
    for i, p in enumerate(P):
        t = i / 34; tn = (P[min(i + 1, 34)] - P[max(i - 1, 0)]).normalized(); nr = Vector((0, tn.z, -tn.y)); nr = -nr if nr.z > 0 and spine[0][1] >= 0 and False else nr; b_, e_ = lerp_list([w[0] for w in wid], t), lerp_list([w[1] for w in wid], t); k = th * (1 - .7 * t)
        B0, E0, M0 = p - nr * b_, p + nr * e_, p + nr * (e_ * .15); rr.append([bm.verts.new(B(v)) for v in (B0, M0 + Vector((k, 0, 0)), E0, M0 - Vector((k, 0, 0)))]); line.append(tuple(E0))
    for x, y in zip(rr, rr[1:]):
        for j in range(4): bm.faces.new((x[j], x[(j + 1) % 4], y[(j + 1) % 4], y[j]))
    bm.faces.new(rr[0]); bm.faces.new(rr[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); a.add('hold', Shape(bm, col, 22), mat); a.add('hold', tube(line[::3] + [line[-1]], [.03, .08, .085, .08, .06, .02], edge, 5, 34), 'g')

# ==== 1. Sand Colossus: SCARAB SICKLE, a khopesh whose hook carries the sun
a1 = Asset('ScarabSickle').seg('hold', (0, 0, 0)).seg('float', (0, 6, 0), 'hold')
a1.add('hold', tube([(0, -1.6, 0), (0, 0, 0), (0, 1.3, 0)], [.16, .17, .2], '#16245c', 8, 5)); wrap(a1, -1.35, 1.05, .19, '#ffcf4a', '#1c3a9a'); a1.add('hold', lathe([(.01, -.7), (.3, -.35), (.42, -.05), (.2, .15)], gold, 8, (0, -1.6, 0), hard=15)); a1.add('hold', ball((0, -1.95, 0), .24, turq, hard=15), 'g')
blade(a1, [(1.6, 0), (3.4, .15), (4.6, .9), (5.9, 1.25), (7.6, .75), (8.9, -.6), (9.2, -2.2)], [(.34, .34), (.4, .42), (.5, .8), (.55, 1.25), (.5, 1.3), (.36, .95), (.02, .04)], .2, lambda p, n: mix(rgb('#b06a14'), rgb('#fff0b0'), .5 + .4 * abs(n[0]) + .1 * p[1] / 9), '#ffdf6a')
for i, (y, z) in enumerate(((4.7, .75), (5.8, .95), (6.9, .8), (7.9, .3))): pl(a1, 'hold', [(-.24, 0), (0, .3), (.24, 0), (0, -.3)], .5 - i * .06, turq, (0, y, z), .4, 'g')
for q in (1, -1):
    for i in range(5): m_ = rot(0, 0, -(52 + i * 17) * q); a1.add('hold', plate([(-.13, 0), (.13, 0), (.26, 1.5 - i * .14), (0, 2.5 - i * .22), (-.26, 1.55 - i * .14)], .12, gold if i % 2 == 0 else lap, m_, (.25 * q, 1.75 - i * .12, .02), .5))
a1.add('hold', ball((0, 1.75, -.12), (.62, .72, .5), lap)); a1.add('hold', ring(.6, .1, gold, (0, 1.75, -.12), rot(0, 0, 0), 20, 5)); a1.add('hold', ball((0, 2.35, -.2), (.36, .3, .32), two('#15132e', '#4b4590'))); a1.add('hold', ball((0, 1.75, -.55), .24, turq, sub=2), 'g')
a1.add('hold', ball((0, 9.0, .75), .62, '#ffdf6a', hard=20, sub=2), 'g'); a1.add('float', ring(.95, .08, gold, (0, 9.0, .75), rot(0, 0, 90), 26, 5))
for i in range(8): t = i / 8 * math.tau; d = Vector((0, math.cos(t), math.sin(t))); c = Vector((0, 9.0, .75)); a1.add('float', spike(c + d * 1.0, c + d * (1.55 if i % 2 else 1.3), .13, '#ffb52e', flat=.5, n=3, seg=5), 'g')
for i in range(6): t = i / 6 * math.tau; a1.add('float', rock((math.cos(t) * 1.3, 3.2 + i * .9, math.sin(t) * 1.3), (.28, .3, .28), sand, 7 + i, 9))

# ==== 3. Volcano Dragon: DRAGONMAW, a black glass greatsword held in his jaws
a3 = Asset('Dragonmaw').seg('hold', (0, 0, 0)).seg('float', (0, 6, 0), 'hold')
a3.add('hold', tube([(0, -2.2, 0), (0, 0, 0), (0, 1.2, 0)], [.18, .18, .22], '#2a1a2c', 8, 6)); wrap(a3, -1.95, .95, .2, '#c23a1c', '#2a1a2c'); a3.add('hold', lathe([(.01, -1.1), (.26, -.5), (.44, -.1), (.22, .12)], gold, 6, (0, -2.2, 0), hard=15)); a3.add('hold', ball((0, -2.45, 0), .3, HOT, sub=1, hard=15), 'g')
o = [(-.95, 2.4), (-1.35, 4.0), (-1.05, 5.4), (-1.45, 6.9), (-1.1, 8.3), (-1.3, 9.4), (.1, 12.0), (.95, 9.8), (.75, 8.2), (1.15, 6.8), (.8, 5.4), (1.15, 4.1), (.85, 2.4)]
pl(a3, 'hold', o, .62, ob, (0, 0, 0), .5, 'c'); pl(a3, 'hold', [(-.3, 2.4), (-.42, 5), (-.22, 7.6), (0, 10.4), (.26, 7.6), (.36, 5), (.3, 2.4)], .74, HOT, (0, 0, 0), .5, 'g')
for y0, z0, z1 in ((4.3, -.35, -1.15), (6.2, -.3, -1.15), (7.9, -.2, -1.05), (5.0, .35, .85), (7.0, .28, .9)): a3.add('hold', tube([(.2, y0, z0), (.12, y0 + .35, (z0 + z1) / 2), (0, y0 + .5, z1)], [.09, .07, .02], MID, 5, 5), 'g'); a3.add('hold', tube([(-.2, y0, z0), (-.12, y0 + .35, (z0 + z1) / 2), (0, y0 + .5, z1)], [.09, .07, .02], MID, 5, 5), 'g')
dragon_head(a3, 'hold', (0, 1.15, .1), rot(0, 180, 0), 1.25, two('#2a121c', '#c2402c'), two('#1c1424', '#ffcf6a'), two('#a8201c', '#ffb03c'), HOT)
for i in range(7): t = i * 2.3; a3.add('float', lathe([(.01, -.2), (.13, 0), (.01, .34)], HOT if i % 2 else MID, 4, (math.cos(t) * 1.3, 3.6 + i * 1.05, math.sin(t) * 1.6), hard=10), 'g')

for a, mid, span, look, size in ((a2, 3.4, 13.5, (0, 0, -.6), 900), (s, 2.6, 20, (0, .6, -3.4), 1000), (a1, 3.8, 14.5, (0, 0, -.6), 900), (a3, 4.8, 17, (0, 0, -.6), 900)):
    a.bake().export(); fresh(); a.to_scene(at=(0, -mid, 0)); render(ROOT / f'assets/preview/{a.name}.png', (-24, 5, -14), look, ortho=span, size=(size, 1000), bg=(.16, .18, .28), ground=False)
