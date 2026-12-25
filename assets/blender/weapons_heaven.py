"""The weapons of the Heavenly Palace: the Cloud Fan from the shop and the Star Bow from the Star Emperor.
   blender -b --factory-startup --python-exit-code 1 -P assets/blender/weapons_heaven.py [-- CloudFan|StarBow]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from parts import *
fresh()
ONLY = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
SKY, STAR, VIO = '#7fe4ff', '#fff3a8', '#c79bff'
flat = Matrix(((0, 0, 1), (0, 1, 0), (1, 0, 0)))
pale = lambda p, n: mix(rgb('#b8680c'), rgb('#ffe48a'), .3 + .5 * abs(n[0]) + .3 * n[1])

def sabre(a, seg, spine, back, edge, th, col, glow=None, n=20, mat='m', both=False, gr=.07):
    """A curved blade in the y/z plane along spine = [(y, z)...]; back and edge are the widths to either side."""
    P = catmull([(0, y, z) for y, z in spine], n); bm = bmesh.new(); rows, E0, B0 = [], [], []
    for i, p in enumerate(P):
        t = i / n; d = (P[min(i + 1, n)] - P[max(i - 1, 0)]).normalized(); nr = Vector((0, d.z, -d.y)); b_, e_ = lerp_list(back, t), lerp_list(edge, t); k = Vector((th * (1 - .7 * t) * min(1, (1 - t) * 6), 0, 0)); m_ = p + nr * (e_ - b_) * .25
        rows.append([bm.verts.new(B(v)) for v in (p - nr * b_, m_ + k, p + nr * e_, m_ - k)]); E0.append(tuple(p + nr * e_)); B0.append(tuple(p - nr * b_))
    for x, y in zip(rows, rows[1:]):
        for j in range(4): bm.faces.new((x[j], x[(j + 1) % 4], y[(j + 1) % 4], y[j]))
    bm.faces.new(rows[0]); bm.faces.new(rows[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); a.add(seg, Shape(bm, col, 20), mat)
    if glow:
        for L in ((E0, B0) if both else (E0,)): a.add(seg, tube(L[::2], [gr * .4, gr, gr * 1.2, gr, gr * .3], glow, 5, n), 'g')
    return P

def curl(a, seg, c, r, turns, w, col, side, start=0, sign=1, x=.5, mat='m'):
    """The spiral of a painted cloud, lying on one face (side = +1 or -1) of a flat weapon."""
    pts = []
    for i in range(15): t = i / 14; q = start + sign * t * turns * math.tau; k = r * (1 - .86 * t); pts.append((side * (x + .1 * t), c[0] + math.cos(q) * k, c[1] + math.sin(q) * k))
    a.add(seg, tube(pts, [w * .3, w, w, w * .9, w * .7], col, 6, 26, up=(1, 0, 0)), mat)

def resize(a, k):
    for g in a.segs.values():
        g['pivot'] = tuple(v * k for v in g['pivot'])
        for shapes in g['mats'].values():
            for sh in shapes:
                f = sh.color; sh.color = lambda p, n, f=f: f(tuple(v / k for v in p), n)
                for v in sh.bm.verts: v.co *= k
    return a

def flip(sh):
    """Upside down, for the lower limb."""
    bm = sh.bm.copy(); f = sh.color
    for v in bm.verts: v.co.z = -v.co.z
    bmesh.ops.reverse_faces(bm, faces=bm.faces); return Shape(bm, lambda p, n: f((p[0], -p[1], p[2]), (n[0], abs(n[1]), n[2])), sh.hard)

# ================================================= CLOUD FAN: five sabre-ribbed leaves of a thunderstorm, swept like a whirlwind.
# Every leaf w1 (back) to w5 (front) turns about the rivet, so a scene can fold the fan shut and snap it open.
def cloud_fan():
    H = Vector((0, 1.9, 0)); a = Asset('CloudFan').seg('hold', (0, 0, 0))
    for i in range(5): a.seg(f'w{i + 1}', tuple(H), 'hold')
    a.seg('eye', tuple(H), 'hold').seg('float', (0, 5, 0), 'hold')
    at = lambda deg, r: (H.y + math.cos(math.radians(deg)) * r, H.z - math.sin(math.radians(deg)) * r)
    sweep = lambda r: 30 * (max(0, r - 1.5) / 7) ** 1.7
    storm = lambda p, n: (lambda r: mix(mix(mix(rgb('#2b2a78'), rgb('#6a63d6'), smooth(1.2, 3.4, r)), rgb('#b9d4ff'), smooth(2.7, 4.0, r + .4 * n[1])), rgb('#ffffff'), smooth(3.7, 4.9, r + .7 * n[1])))(math.hypot(p[1] - H.y, p[2] - H.z))
    steel = lambda p, n: (lambda r: mix(pale(p, n), mix(rgb('#7f93e8'), rgb('#ffffff'), .25 + .6 * abs(n[0]) + .35 * n[1]), smooth(5.6, 8.6, r)))(math.hypot(p[1] - H.y, p[2] - H.z))
    # handle
    a.add('hold', tube([(0, -1.6, 0), (0, 0, 0), (0, 1.5, 0)], [.17, .19, .26], '#232a63', 8, 6)); wrap(a, -1.25, 1.0, .2, '#ffd257', '#3f56c8')
    a.add('hold', lathe([(.18, -.2), (.4, -.1), (.3, .02), (.46, .14), (.22, .28)], gold, 8, (0, 1.12, 0), hard=18)); a.add('hold', lathe([(.2, .14), (.4, 0), (.3, -.2), (.1, -.36)], gold, 8, (0, -1.55, 0), hard=18))
    a.add('hold', ring(.55, .13, gold, (0, -2.25, 0), rot(0, 0, 90), 18, 6)); a.add('hold', ball((0, -2.25, 0), .27, SKY, sub=1, hard=10), 'g')
    # ribbons tied under the rivet; at the pommel they would drag through the ground
    for q in (1, -1): a.add('hold', tube([(.15 * q, 1.0, .1), (.3 * q, .35, 1.0), (.12 * q, .75 + .3 * q, 2.0), (.35 * q, .1 + .3 * q, 3.0), (.1 * q, .5 + .5 * q, 4.1 + .4 * q)], [.12, .34, .3, .22, .02], two('#4b57d6', '#d6e6ff'), 6, 16, .3, up=(1, 0, 0)))
    # horned yoke that carries the rivet
    for q in (1, -1): a.add('hold', tube([(0, 1.2, .1 * q), (0, 1.35, .9 * q), (0, 2.0, 1.55 * q), (0, 2.9, 1.5 * q), (0, 3.4, 1.05 * q)], [.3, .34, .28, .17, .01], gold, 7, 16, up=(1, 0, 0)))
    # leaves
    base, length = (-72, -37, -2, 33, 68), (8.0, 9.0, 9.9, 10.3, 9.8)
    for i in range(5):
        w, c, L, x0 = f'w{i + 1}', base[i], length[i], (i % 2 - .5) * .16
        puffs = []; rnd = random.Random(40 + i)
        for r, n_, s in ((2.2, 2, .6), (3.2, 2, .78), (4.1, 3, .82), (4.9, 1, .95)):
            for j in range(n_): d = c + 8 + sweep(r) + (j / max(1, n_ - 1) - .5) * 21 * (n_ > 1); y, z = at(d, r + rnd.uniform(-.1, .25)); puffs.append(ball((x0, y, z), (.3 + .06 * r, s * rnd.uniform(.92, 1.12), s), storm))
        y0, z0 = at(c, 1.0); y1, z1 = at(c + sweep(3), 3.0); puffs.append(tube([(x0, y0, z0), (x0, (y0 + y1) / 2, (z0 + z1) / 2), (x0, y1, z1)], [.45, .8, 1.1], storm, 10, 6, .4, up=(1, 0, 0)))
        a.add(w, blob(puffs, .15, 620, 3, .3, 50))
        for da, l_, k in ((0, L, 1.0), (17, L * .74, .7)):
            sp = [at(c + da + sweep(r) * (1 if da == 0 else .8), r) for r in (.35, l_ * .3, l_ * .55, l_ * .8, l_)]
            sabre(a, w, sp, [.16, .2, .24 * k, .42 * k, .66 * k, .4 * k, .01], [.16, .2, .24 * k, .5 * k, .72 * k, .5 * k, .01], 1.05 if da == 0 else .8, steel, SKY, 22, gr=.085 if da == 0 else .06)
        for r_, l_ in ((.62, 1.5), (.75, 1.15)):
            y, z = at(c - 3 + sweep(L * r_), L * r_); y1, z1 = at(c - 8 + sweep(L * r_ + l_ * .6), L * r_ + l_ * .7); y2, z2 = at(c - 12.5 + sweep(L * r_ + l_), L * r_ + l_ * 1.35); sabre(a, w, [(y, z), (y1, z1), (y2, z2)], [.45, .36, .01], [.6, .34, .01], .34, steel, None, 6)
        for side in (1, -1):
            y, z = at(c + 8 + sweep(4.4), 4.45); curl(a, w, (y, z), .74, 1.35, .14, '#fff7d0' if i % 2 else '#ffffff', side, math.radians(200 + c), 1, .58)
            pts = []; zz = (0, 5, -4, 5, -2)
            for j, r in enumerate((1.3, 1.9, 2.5, 3.0, 3.6)): y, z = at(c + 8 + sweep(r) + zz[j], r); pts.append((side * (.5 + .03 * j), y, z))
            for p, q in zip(pts, pts[1:]): a.add(w, tube([p, tuple((Vector(p) + Vector(q)) / 2), q], [.09, .075, .06], '#aef2ff', 4, 2, up=(1, 0, 0)), 'g')
    # storm eye on the rivet
    for q in (1, -1):
        a.add('eye', lathe([(1.02, 0), (1.05, .16), (.82, .3), (.7, .22), (.02, .2)], gold, 12, (q * .42, H.y, H.z), rot(0, 0, -90 * q), 18)); a.add('eye', ball((q * .6, H.y, H.z), (.3, .5, .5), SKY, sub=2, hard=10), 'g')
        for j in range(3):
            t = j / 3 * math.tau; pts = [(q * .72, H.y + math.cos(t + u * 1.9) * (.55 + .5 * u), H.z + math.sin(t + u * 1.9) * (.55 + .5 * u)) for u in (0, .35, .7, 1)]; a.add('eye', tube(pts, [.16, .13, .08, .01], two('#3a3aa0', '#8f9cff'), 6, 9, up=(1, 0, 0)))
    # sparks and torn cloud wisps that hang in the air round the tips
    for i in range(6):
        d = -52 + i * 30; y, z = at(d, 6.6 + .8 * (i % 2)); o = [(-.1, -.55), (.24, .02), (.05, .04), (.16, .6), (-.24, .0), (-.04, -.04)]; a.add('float', plate(o, .12, SKY if i % 2 else VIO, rot(d - 90, 0, 0) @ flat, (.3 * (-1) ** i, y, z)), 'g')
    return a

# ================================================= STAR BOW: two wings of night sky; the string is starlight and the arrow a falling star.
# strU and strL overlap at the nock, so a scene can bend them back (turn about their tips) without a gap; `arrow` flies on its own.
NOCK, TIP = .8, (6.95, 1.9)
def star_bow():
    a = Asset('StarBow').seg('hold', (0, 0, 0)).seg('limbU', (0, 1.0, -.2), 'hold').seg('limbL', (0, -1.0, -.2), 'hold').seg('strU', (0, TIP[0], TIP[1]), 'limbU').seg('strL', (0, -TIP[0], TIP[1]), 'limbL').seg('rings', (0, NOCK, -1.35), 'hold').seg('arrow', (0, NOCK, TIP[1]), 'hold').seg('float', (0, 0, 0), 'hold')
    night = lambda p, n: mix(mix(rgb('#141650'), rgb('#4a3fb4'), .5 + .5 * abs(n[0]) - .2 * n[2]), rgb('#b48cff'), smooth(4.6, 8.4, p[1]) * .8)
    feather = lambda p, n: mix(rgb('#7fa4f0'), rgb('#ffffff'), .3 + .6 * abs(n[0]) + .3 * n[1])
    # riser
    a.add('hold', tube([(0, -1.5, -.35), (0, -.7, -.02), (0, 0, 0), (0, .5, -.02), (0, 1.5, -.35)], [.36, .22, .2, .22, .36], '#20245e', 8, 10, up=(1, 0, 0))); wrap(a, -.62, .45, .21, '#ffd257', '#5a4ad0')
    for q in (1, -1): a.add('hold', lathe([(.2, -.2), (.46, -.08), (.36, .04), (.5, .16), (.26, .3)], gold, 8, (0, .82 * q - (.0 if q > 0 else .05), -.1), hard=18))
    # crescent horns in front of the hand, the arrow passes between them
    for q in (1, -1): sabre(a, 'hold', [(1.35 * q, -.45), (1.75 * q, -1.35), (1.7 * q, -2.3), (1.25 * q, -3.2)], [.34, .4, .3, .02], [.34, .36, .26, .02], .4, pale, STAR, 12, gr=.05)
    limb = Asset('x').seg('u', (0, 0, 0)).seg('s', (0, 0, 0))
    sp = [(1.0, -.25), (2.3, -1.35), (4.0, -1.65), (5.6, -.6), (6.75, 1.1), (7.9, 1.95), (9.2, 1.5), (9.8, .2), (9.1, -.75), (8.3, -.35)]
    P = sabre(limb, 'u', sp, [.34, .5, .52, .46, .4, .38, .32, .24, .15, .01], [.34, .55, .6, .5, .42, .4, .34, .24, .15, .01], .46, night, VIO, 40, 'c', gr=.06)
    limb.add('u', tube([(0, *p) for p in ((6.1, .95), (6.55, 1.75), TIP)], [.2, .2, .1], gold, 6, 6, up=(1, 0, 0))); limb.add('u', ring(.24, .08, gold, (0, *TIP), rot(0, 0, 90), 12, 5))
    for t in (4, 14, 23): c = P[t]; d = (P[t + 1] - P[t - 1]).normalized(); ang = math.degrees(math.atan2(d.z, d.y)); limb.add('u', lathe([(.3, -.2), (.56, -.1), (.46, 0), (.56, .1), (.3, .2)], gold, 8, tuple(c), rot(ang, 0, 0) @ Matrix.Diagonal((.9, 1, 1.15)), 18))
    # wing: long white feathers under a row of short golden ones, leaning ever more towards the tip
    def quill(k, L, lean, w, col, glow, x):
        c = P[k] + Vector((x, 0, 0)); e = math.radians(lean); d = Vector((0, math.sin(e), -math.cos(e))); u = Vector((0, -d.z, d.y)); pts = [c + d * L * t + u * (.3 * L * t * t) for t in (0, .33, .66, 1)]
        n0 = len(limb.segs['u']['mats'].get('m', [])); sabre(limb, 'u', [(q.y, q.z) for q in pts], [.2, .8 * w, w, .72 * w, .01], [.2, .8 * w, w, .62 * w, .01], .24, col, glow, 12, gr=.055)
        for sh in limb.segs['u']['mats']['m'][n0:] + (limb.segs['u']['mats']['g'][-1:] if glow else []):
            for v in sh.bm.verts: v.co.x += x
    for i, (k, L, lean) in enumerate(((4, 2.6, 4), (8, 3.7, 14), (12, 4.6, 24), (16, 5.2, 34), (20, 4.9, 42), (24, 3.9, 50))): quill(k, L, lean, .52, feather, SKY, .13 * (-1) ** i)
    for i, (k, L, lean) in enumerate(((6, 1.7, 4), (10, 2.1, 14), (14, 2.4, 24), (18, 2.4, 34))):
        for x in (.3, -.3): quill(k, L, lean, .42, pale, None, x)
    # constellation on both faces
    st = [2, 6, 10, 13, 17, 21, 25, 29]; off = (.05, .3, -.25, .2, -.2, .22, -.12, .1)
    for side in (1, -1):
        Q = [P[k] + Vector((side * .46 * (1 - .75 * k / 40) + side * .02, o, o * .6)) for k, o in zip(st, off)]
        for j, q in enumerate(Q): limb.add('u', plate([(math.sin(u * math.pi / 4) * (.3 if u % 2 == 0 else .09) * (1 if j % 3 else 1.35), math.cos(u * math.pi / 4) * (.3 if u % 2 == 0 else .09) * (1 if j % 3 else 1.35)) for u in range(8)], .14, STAR, flat, tuple(q)), 'g')
        for p, q in zip(Q, Q[1:]): limb.add('u', tube([tuple(p), tuple((p + q) / 2), tuple(q)], [.028, .028, .028], '#dff6ff', 4, 2, up=(1, 0, 0)), 'g')
    # a star caught in the curl of the tip
    star = lambda R_, r_, n=4: [(math.sin(u * math.pi / n) * (R_ if u % 2 == 0 else r_), math.cos(u * math.pi / n) * (R_ if u % 2 == 0 else r_)) for u in range(2 * n)]
    limb.add('u', plate(star(.85, .24), .45, STAR, flat, (0, 8.6, .5), .6), 'g')
    limb.add('s', tube([(0, *TIP), (0, 3, TIP[1]), (0, NOCK - 1.0, TIP[1])], [.045, .06, .045], '#eafcff', 5, 8, up=(1, 0, 0)), 'g')
    for mat, shapes in limb.segs['u']['mats'].items():
        for sh in shapes: a.add('limbU', sh, mat); a.add('limbL', flip(sh), mat)
    for sh in limb.segs['s']['mats']['g']: a.add('strU', sh, 'g')
    a.add('strL', tube([(0, -TIP[0], TIP[1]), (0, -3, TIP[1]), (0, NOCK + 1.0, TIP[1])], [.045, .06, .045], '#eafcff', 5, 9, up=(1, 0, 0)), 'g')
    # astrolabe the arrow is aimed through
    c = (0, NOCK, -1.35); a.add('rings', ring(1.0, .09, gold, c, rot(90, 0, 0), 26, 5)); a.add('rings', ring(.74, .05, SKY, c, rot(90, 0, 0), 22, 4), 'g')
    for i in range(8): t = i / 8 * math.tau; d = Vector((math.cos(t), math.sin(t), 0)); a.add('rings', spike(Vector(c) + d * 1.02, Vector(c) + d * (1.6 if i % 2 == 0 else 1.28), .13, gold, seg=4, n=3, up=(0, 0, 1)))
    # falling star
    N = Vector((0, NOCK, TIP[1])); f = lambda z: tuple(N + Vector((0, 0, -z)))
    a.add('arrow', tube([f(-.15), f(3), f(7.6)], [.07, .1, .13], '#fffbe0', 6, 4, up=(1, 0, 0)), 'g'); tipz = 8.3
    for m_ in (flat, rot(0, 0, 90) @ flat): a.add('arrow', plate([(-z, y) for z, y in ((2.6, 0), (.42, .42), (0, 1.55), (-.45, .5), (-1.7, .95), (-1.0, 0), (-1.7, -.95), (-.45, -.5), (0, -1.55), (.42, -.42))], .5, STAR, m_, f(tipz), .55), 'g')
    for i in range(3):
        m_ = rot(0, 0, i * 120 + 30)
        a.add('arrow', tube([Vector(f(z)) + m_ @ Vector((0, r, 0)) for z, r in ((7.6, .5), (6.2, 1.0), (4.6, .75), (2.8, .42))], [.12, .16, .1, .01], (SKY, VIO, '#ffffff')[i], 5, 12, up=(1, 0, .01)), 'g')
        a.add('arrow', plate([(.0, .1), (.55, .75), (1.5, .85), (.95, .1)], .1, feather, m_ @ flat, f(1.15)))
    for i in range(10):
        s_ = 1 if i % 2 else -1; t = i / 9; y, z = (2 + 6.2 * t) * s_, -4.3 + 3.0 * abs(t - .45) - .6 * math.sin(i * 2.1); a.add('float', plate(star(.34 - .02 * i, .09), .16, (STAR, SKY, VIO)[i % 3], flat, (.5 * math.sin(i * 1.7), y, z)), 'g')
    return resize(a, .86)

for name, make, mid, span, look in (('CloudFan', cloud_fan, 3.2, 18.5, (0, 0, -.6)), ('StarBow', star_bow, 0, 21, (0, 0, -1.8))):
    if ONLY and name not in ONLY: continue
    a = make(); a.bake().export(); fresh(); a.to_scene(at=(0, -mid, 0)); render(ROOT / f'assets/preview/{name}.png', (-24, 5, -14), look, ortho=span, size=(1000, 1000), bg=(.16, .18, .28), ground=False)
    fresh()
