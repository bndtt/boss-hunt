"""The weapons of the Underwater Palace: the Tide Trident from the shop and the Abyss Anchor from the Sea Dragon King.
   blender -b --factory-startup --python-exit-code 1 -P assets/blender/weapons_underwater.py [-- TideTrident|AbyssAnchor]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from parts import *
only = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
fresh()
flat = Matrix(((0, 0, 1), (0, 1, 0), (1, 0, 0)))
AQUA, GLOW, FOAM = '#38f0e6', '#8dfff2', two('#8fd8e6', '#ffffff')
navy, coral = two('#0b1c44', '#3a74c8'), lambda p, n: mix(rgb('#f0486e'), rgb('#ffc0ae'), .5 + .5 * n[1] + .3 * n[0])
pearl = lambda p, n: mix(mix(rgb('#b9a4e0'), rgb('#fff6ec'), .55 + .5 * n[1]), rgb('#8ff0ea'), .55 * smooth(.2, .95, abs(n[2])))

def blade(a, seg, spine, wid, th, inner, outer, edge=None, n=36, mat='c', glow=.09):
    """A curved blade in the y/z plane. spine = [(y, z)...], wid = [(left, right)...] of the direction it grows in; `edge` lights the right side."""
    P = catmull([(0, y, z) for y, z in spine], n); bm = bmesh.new(); rows, line, fr = [], [], []
    for i, p in enumerate(P):
        t = i / n; d = (P[min(i + 1, n)] - P[max(i - 1, 0)]).normalized(); nr = Vector((0, d.z, -d.y)); l, r = lerp_list([w[0] for w in wid], t), lerp_list([w[1] for w in wid], t); k = th * (1 - .75 * t)
        pts = [p - nr * l, p - nr * l * .3 + Vector((k, 0, 0)), p + nr * r * .5 + Vector((k * .7, 0, 0)), p + nr * r, p + nr * r * .5 - Vector((k * .7, 0, 0)), p - nr * l * .3 - Vector((k, 0, 0))]
        rows.append([bm.verts.new(B(v)) for v in pts]); line.append(tuple(p + nr * r)); fr.append((p, d, nr, l, r))
    for x, y in zip(rows, rows[1:]):
        for j in range(6): bm.faces.new((x[j], x[(j + 1) % 6], y[(j + 1) % 6], y[j]))
    bm.faces.new(rows[0]); bm.faces.new(rows[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    def col(p, nm):
        q = Vector((0, p[1], p[2])); f = min(fr, key=lambda f: (f[0] - q).length); k = (q - f[0]).dot(f[2]); k = k / max(f[4], .05) if k > 0 else k / max(f[3], .05)
        c = mix(rgb(inner), rgb(outer), smooth(-.9, 1, k) + .18 * nm[1]); return mix(c, rgb('#ffffff'), .35 * smooth(.8, 1, abs(nm[0])))
    a.add(seg, Shape(bm, col, 18), mat)
    if edge: a.add(seg, tube(line[::2] + ([line[-1]] if n % 2 else []), [.03, glow, glow * 1.1, glow, .02], edge, 5, n, up=(1, 0, 0)), 'g')
    return fr

def branch(a, seg, p, d, L, r, depth, rnd):
    """Coral: every twig forks twice, tips rounded and pale."""
    p, d = Vector(p), Vector(d).normalized(); side = Vector((rnd.uniform(-.5, .5), rnd.uniform(.0, .5), rnd.uniform(-.5, .5))); e = p + d * L
    tip = depth == 0; a.add(seg, tube([p, p + d * L * .5 + side * L * .16, e], [r, r * .85, r * .72], (lambda q, n, c=coral: mix(c(q, n), rgb('#ffe9d6'), .75 * smooth(L * .45, L, (Vector(q) - p).length))) if tip else coral, 6, 5))
    if tip: a.add(seg, ball(tuple(e), r * .8, '#ffe9d6', sub=1)); return
    for q in (1, -1):
        ax = Vector((rnd.uniform(.5, 1), 0, rnd.uniform(-.4, .4))); m = Matrix.Rotation(q * math.radians(rnd.uniform(24, 42)), 3, ax); branch(a, seg, e, m @ d, L * rnd.uniform(.66, .86), r * .72, depth - 1, rnd)

def curl(a, seg, at, start, r0, turns, w, sgn, col, mat='m'):
    """A breaking crest: a spiral in the y/z plane that starts at `at` going in direction `start` degrees."""
    a0 = math.radians(start); c = Vector((0, at[0], at[1])) + Vector((0, math.cos(a0 + sgn * math.pi / 2), math.sin(a0 + sgn * math.pi / 2))) * r0; pts = []
    for i in range(15):
        t = i / 14; g = a0 - sgn * math.pi / 2 + sgn * t * turns * math.tau; r = r0 * (1 - .8 * t); pts.append(c + Vector((0, math.cos(g) * r, math.sin(g) * r)))
    a.add(seg, tube(pts, [w, w * .95, w * .7, w * .5, w * .25], col, 6, 15, .8, up=(1, 0, 0)), mat)

def link(c, d, o, L, W_, r, col):
    """One chain link along d; o = the direction its flat side faces."""
    d, o = Vector(d).normalized(), Vector(o); o = (o - d * o.dot(d)).normalized(); s = d.cross(o); m = Matrix((d * L, o, s * W_)).transposed(); return ring(1, r, col, c, m, 14, 5, 80)

def tide():
    a = Asset('TideTrident').seg('hold', (0, 0, 0)).seg('spin', (0, 4.6, 0), 'hold').seg('float', (0, 8, 0), 'hold').seg('coral', (0, 0, 0), 'hold'); rnd = random.Random(5)
    a.add('hold', tube([(0, -2.0, 0), (0, 0, 0), (0, 2.6, 0), (0, 5.8, 0)], [.17, .18, .2, .27], navy, 10, 34, twist=math.tau * 1.3, star=.14, hard=30)); wrap(a, -1.0, .95, .2, '#ffcf4a', '#ff8f8a')
    for y, r in ((-1.45, 1), (1.3, 1), (3.1, 1.05), (4.75, 1.35)): a.add('hold', lathe([(.2 * r, -.22), (.36 * r, -.1), (.27 * r, 0), (.36 * r, .1), (.2 * r, .22)], gold, 10, (0, y, 0), hard=18))
    # the end is a conch
    a.add('hold', lathe([(.02, -.95), (.12, -.62), (.3, -.36), (.42, -.12), (.3, .06), (.18, .16)], pearl, 10, (0, -1.85, 0), hard=30)); sp = [(math.cos(i * .75) * (.42 - .026 * i), -1.95 - i * .055, math.sin(i * .75) * (.42 - .026 * i)) for i in range(15)]; a.add('hold', tube(sp, [.1, .09, .05, .02], gold, 5, 34))

    # an open scallop holds the pearl; the three blades grow out of it
    for i in range(9):
        t = (i - 4) / 4; g = t * 104; m = Matrix.Rotation(math.radians(g), 3, 'X') @ flat; L = 2.05 - .5 * abs(t); a.add('hold', plate([(-.12, .1), (.12, .1), (.36, L * .82), (.2, L), (-.2, L), (-.36, L * .82)], .62 - .12 * abs(t), gold if i % 2 else (lambda p, n: mix(rgb('#ff7f8e'), rgb('#fff0e2'), .45 + .5 * abs(n[0]))), m, (0, 5.75, 0), .45))
    a.add('hold', ball((0, 6.25, 0), (.82, .82, .82), pearl, sub=3), 'c')
    for q in (1, -1): a.add('hold', ring(.74, .075, GLOW, (.4 * q, 6.25, 0), rot(0, 0, 90), 26, 5), 'g')
    a.add('hold', lathe([(.28, -.6), (.6, -.25), (.95, .1), (.7, .25), (.2, .3)], gold, 8, (0, 5.35, 0), hard=20))

    # the middle blade: water sharpened into a leaf, with light inside
    o = [(-.42, 6.6), (-.78, 7.7), (-.5, 8.7), (-1.28, 8.95), (-1.02, 10.4), (-.62, 11.7), (0, 14.1), (.62, 11.7), (1.02, 10.4), (1.28, 8.95), (.5, 8.7), (.78, 7.7), (.42, 6.6)]
    water = lambda p, n: mix(mix(rgb('#0a3f9a'), rgb('#22c6dc'), smooth(6.6, 12.5, p[1]) + .3 * abs(n[0]) - .1), rgb('#eaffff'), .75 * smooth(12.2, 14, p[1]) + .25 * smooth(.85, 1, abs(n[0])))
    a.add('hold', plate(o, .62, water, flat, (0, 0, 0), .5, center=(0, 9.8)), 'c'); a.add('hold', plate([(-.16, 7.1), (-.3, 9.0), (-.2, 10.8), (0, 12.6), (.2, 10.8), (.3, 9.0), (.16, 7.1)], .74, AQUA, flat, (0, 0, 0), .5), 'g')
    for q in (1, -1): a.add('hold', tube([(0, 8.95, 1.28 * q), (0, 10.4, 1.02 * q), (0, 11.7, .62 * q), (0, 14.1, 0)], [.03, .07, .07, .02], GLOW, 5, 14), 'g')

    a.add('hold', plate([(-.62, 6.5), (-.9, 7.6), (-.42, 7.45), (-.34, 8.5), (0, 7.9), (.34, 8.5), (.42, 7.45), (.9, 7.6), (.62, 6.5)], .92, gold, flat, (0, 0, 0), .35, center=(0, 7.1)))
    for q in (1, -1):
        for u in (1, -1): a.add('hold', tube([(q * .3, 8.7 + i * .42, u * (.42 - .035 * i + .09 * math.sin(i * 1.9))) for i in range(9)], [.02, .06, .07, .05, .01], '#e8ffff', 5, 22, up=(1, 0, 0)), 'g')
    # the outer blades are two waves about to break: curls of foam on their backs
    for q in (1, -1):
        sp = [(5.9, .8), (6.35, 2.3), (7.7, 3.45), (9.5, 3.55), (11.1, 2.8), (12.3, 2.35)]; w = [(.3, .3), (.62, .5), (.8, .62), (.66, .6), (.42, .42), (.02, .02)]
        fr = blade(a, 'hold', [(y, z * q) for y, z in sp], w if q > 0 else [(r, l) for l, r in w], .4, '#0a3f9a' if q < 0 else '#27cfe0', '#27cfe0' if q < 0 else '#0a3f9a')
        out = [f[0] - f[2] * (f[3] if q > 0 else -f[4]) for f in fr]; inn = [f[0] + f[2] * (f[4] if q > 0 else -f[3]) for f in fr]
        a.add('hold', tube([tuple(v) for v in inn[4::2]], [.03, .08, .09, .07, .02], GLOW, 5, 30, up=(1, 0, 0)), 'g')
        a.add('hold', tube([tuple(v) for v in out[3:32]], [.05, .17, .2, .15, .03], FOAM, 7, 28, up=(1, 0, 0)))
        for i, r, tn in ((8, .72, 1.1), (15, 1.0, 1.15), (22, .78, 1.1), (28, .5, 1.05)):
            f = fr[i]; d = f[1]; start = math.degrees(math.atan2(d.z, d.y)) + 34 * q; curl(a, 'hold', (out[i].y - d.y * .3, out[i].z - d.z * .3), start, r, tn, .27 * (r / .6) ** .5, q, FOAM)
            curl(a, 'hold', (out[i].y - d.y * .22, out[i].z - d.z * .22), start - 6 * q, r * .66, .75, .28 * r, q, two('#0f6fc0', '#3fe0e6'), 'c')
    for z, d in ((.3, (.25, .7, 1)), (-.3, (-.25, .7, -1)), (.12, (1, .8, .35)), (-.12, (-1, .8, -.35))): branch(a, 'coral', (0, 4.7, z), d, 1.15, .23, 2, rnd)
    for y, d in ((2.3, (.5, .9, 1)), (3.5, (-.4, .9, -1)), (1.8, (-.6, 1, -.6))): branch(a, 'coral', (0, y, 0), d, .62, .13, 1, rnd)

    # living water climbs the shaft and swings wide under the blades
    hel = lambda ph: [(math.cos(g) * r, y, math.sin(g) * r) for g, r, y in ((ph + t * math.tau * 1.7, .42 + 1.75 * smooth(.2, 1, t), 1.7 + 4.6 * t) for t in (i / 22 for i in range(23)))]
    for ph in (0, math.pi): a.add('spin', tube(hel(ph), [.02, .2, .3, .36, .34, .24, .02], two('#1580d8', '#6ff6ee'), 6, 36, .5), 't'); a.add('spin', tube([(x * 1.06, y + .16, z * 1.06) for x, y, z in hel(ph)[6:]], [.02, .07, .09, .08, .02], FOAM, 4, 27))
    for i in range(12):
        t = i * 2.4; r = 1.2 + (i % 4) * .85; a.add('float', ball((math.sin(t) * 1.1, 5.2 + i * .72, math.cos(t) * r), .1 + .05 * (i % 3), AQUA if i % 2 else '#e8ffff', sub=1), 'g')
    return a

def anchor():
    a = Asset('AbyssAnchor').seg('hold', (0, 0, 0)).seg('chain', (0, -1.9, 0), 'hold').seg('float', (0, 8, 0), 'hold').seg('squeeze', (0, 0, 0), 'hold'); rnd = random.Random(11)
    def iron(p, n):
        c = mix(rgb('#0c1626'), rgb('#4d7088'), .42 + .42 * n[1] + .25 * abs(n[0])); k = noise.noise(Vector(p) * 1.1); return mix(c, rgb('#2f9a8c'), .75 * smooth(.12, .5, k))
    a.add('hold', tube([(0, -1.3, 0), (0, 0, 0), (0, 1.3, 0)], [.2, .19, .24], '#122036', 8, 6)); wrap(a, -1.05, 1.0, .21, '#2fd6cc', '#1b2c50')
    a.add('hold', ring(.62, .2, iron, (0, -1.85, 0), rot(0, 0, 90), 16, 6, 40)); a.add('hold', lathe([(.18, -.25), (.42, -.12), (.42, .12), (.2, .28)], gold, 8, (0, -1.2, 0), hard=18))
    # the stock, near the hand
    a.add('hold', tube([(0, 1.95, -2.7), (0, 1.75, -1.3), (0, 1.7, 0), (0, 1.75, 1.3), (0, 1.95, 2.7)], [.2, .3, .42, .3, .2], iron, 6, 14, hard=25))
    for q in (1, -1): a.add('hold', ball((0, 1.98, 2.8 * q), .42, gold, sub=1, hard=12)); a.add('hold', spike((0, 2.0, 3.0 * q), (0, 2.35, 4.0 * q), .24, gold, (0, -.05, 0), .7)); a.add('hold', lathe([(.3, -.2), (.44, -.08), (.44, .08), (.3, .2)], gold, 8, (0, 1.77, 1.1 * q), rot(90, 0, 0), 18))
    # shank: a square iron beam, cracked open by the light inside it
    a.add('hold', tube([(0, 1.3, 0), (0, 3.2, 0), (0, 6.0, 0), (0, 9.4, 0)], [.5, .56, .66, .95], iron, 4, 16, hard=25)); [a.add('hold', lathe([(r, -.24), (r + .2, -.12), (r + .2, .12), (r, .24)], gold, 4, (0, y, 0), hard=18)) for y, r in ((2.45, .55), (7.75, .8))]
    for q in (1, -1):
        for pts in ([(3.0, .1), (3.9, -.16), (4.6, .14), (5.7, -.12), (6.5, .16), (7.3, 0)], [(4.6, .14), (5.0, .42)], [(5.7, -.12), (6.0, -.45)]): a.add('hold', tube([(q * (.43 + .02 * y), y, z) for y, z in pts], [.05, .1, .1, .03], AQUA, 5, 12), 'g')

    # the arms. The front one carries an axe blade, the back one is a hook
    a.add('hold', tube([(0, 9.6, .2), (0, 10.0, -1.6), (0, 9.4, -3.6), (0, 7.9, -5.0), (0, 6.6, -5.5)], [1.05, .92, .78, .6, .3], iron, 6, 20, .8, up=(1, 0, 0), hard=25)); a.add('hold', tube([(0, 9.6, -.2), (0, 9.95, 1.4), (0, 9.5, 3.0), (0, 8.3, 4.1), (0, 7.2, 4.4)], [1.05, .88, .7, .52, .26], iron, 6, 18, .8, up=(1, 0, 0), hard=25))
    deep = lambda p, n: mix(rgb('#0b1430'), rgb('#2e5aa8'), .4 + .3 * n[1] + .35 * abs(n[0]))
    for q, y, z, k, lean in ((-1, 6.9, -5.1, 1.25, 14), (1, 7.4, 4.1, .92, -14)):
        m = Matrix.Rotation(math.radians(lean), 3, 'X') @ flat; o = [(0, -2.9), (.5, -1.6), (1.55, -.35), (.95, .1), (.7, 1.1), (0, 1.5), (-.7, 1.1), (-.95, .1), (-1.55, -.35), (-.5, -1.6)]; a.add('hold', plate([(u * k, v * k) for u, v in o], .8 * k, deep, m, (0, y, z), .45), 'c'); a.add('hold', plate([(u * k, v * k) for u, v in [(0, -2.0), (.32, -.7), (.0, .8), (-.32, -.7)]], .95 * k, AQUA, m, (0, y, z), .5), 'g')
        a.add('hold', tube([Vector((0, y, z)) + m @ Vector((u * k, v * k, 0)) for u, v in [(-1.55, -.35), (-.5, -1.6), (0, -2.9), (.5, -1.6), (1.55, -.35)]], [.02, .07, .09, .07, .02], GLOW, 5, 20), 'g')
    fr = blade(a, 'hold', [(12.1, -.7), (11.5, -3.1), (10.0, -5.3), (7.8, -6.8), (5.2, -7.5)], [(.02, .02), (.7, .42), (1.4, .72), (1.8, .85), (1.5, .74), (.8, .45), (.02, .02)], .5, '#0b1430', '#2e6fc0', None, 40)
    side = 1 if (fr[20][0] + fr[20][2]).length > fr[20][0].length else -1; edge = [f[0] + f[2] * (f[4] if side > 0 else -f[3]) for f in fr]; a.add('hold', tube([tuple(v) for v in edge[::2]], [.03, .12, .14, .12, .03], AQUA, 5, 40, up=(1, 0, 0)), 'g')
    for i in range(4): t = .2 + i * .2; p = Vector((0, 9.95 - 2.3 * t ** 2.2, 1.0 + 3.6 * t)); d = Vector((0, 1 - .55 * t, .35 + t)).normalized(); a.add('hold', spike(p + d * .4, p + d * (2.0 - .22 * i) + Vector((0, 0, .5)), .36, deep, (0, .1, -.1), .5, 5, 5), 'c')

    # the eye in the crown, looking out on both sides
    a.add('hold', ball((0, 9.75, 0), (1.22, 1.5, 1.5), iron, sub=2, hard=14)); a.add('hold', plate([(-.75, 10.6), (-.5, 12.0), (0, 14.0), (.5, 12.0), (.75, 10.6)], .9, gold, flat, (0, 0, 0), .5))
    for q in (1, -1):
        a.add('hold', ball((.72 * q, 9.75, 0), (.68, .98, .98), lambda p, n: mix(rgb('#0fc4c4'), rgb('#d8fff4'), smooth(.95, .2, math.hypot(p[1] - 9.75, p[2]))), sub=3), 'g'); a.add('hold', ring(1.08, .2, gold, (.92 * q, 9.75, 0), rot(0, 0, 90), 24, 6, 30)); a.add('hold', plate([(-.2, 0), (-.13, .5), (0, .82), (.13, .5), (.2, 0), (.13, -.5), (0, -.82), (-.13, -.5)], .14, '#050a18', flat, (1.4 * q, 9.75, 0), .4))
        for i in range(8): t = i / 8 * math.tau + .39; d = Vector((0, math.cos(t), math.sin(t))); c = Vector((.95 * q, 9.75, 0)); a.add('hold', spike(c + d * 1.15, c + d * 1.75 + Vector((.12 * q, 0, 0)), .19, gold, flat=.5, n=3, seg=5))

    # a tentacle from the deep will not let go of it
    coil = []; N = 26
    for i in range(N):
        t = i / (N - 1); g = .6 + t * 2.7 * math.tau; r = .78 + .32 * t + (.75 * smooth(.85, 1, t)); coil.append((math.cos(g) * r, 2.9 + 5.9 * t, math.sin(g) * r))
    ten = two('#3d1470', '#c05ae0'); a.add('squeeze', tube(coil, [.05, .14, .2, .25, .29, .33, .36, .38, .4, .41, .34, .03], ten, 8, 74, hard=60))
    for i in range(4, 23):
        c = Vector(coil[i]); o = Vector((c.x, 0, c.z)).normalized(); r = .13 + .28 * i / N; a.add('squeeze', ball(tuple(c + o * r * .95 - Vector((0, r * .35, 0))), (r * .5, r * .5, r * .5), '#ffc2ee', sub=1))
    for x, y, z, r in ((.5, 9.9, -2.4, .3), (.55, 9.5, -2.95, .22), (-.55, 9.8, -2.6, .3), (.5, 9.75, 2.2, .28), (-.45, 9.5, 2.7, .24), (.42, 3.6, .35, .2), (-.45, 6.7, -.4, .22)): a.add('squeeze', lathe([(r, 0), (r * .8, r * .7), (r * .5, r * .95), (r * .3, r * .5), (.01, r * .3)], two('#7d8f94', '#f2f0dc'), 7, (x, y, z), rot(0, 0, -80 if x > 0 else 80), 20))
    branch(a, 'squeeze', (.1, 10.2, 1.9), (.3, 1, .3), .7, .16, 2, rnd); branch(a, 'squeeze', (-.2, 10.3, -1.9), (-.4, 1, -.2), .5, .13, 1, rnd)

    # the chain hangs free between the ring and the shank, so it can swing about the line between both ends
    P = catmull([(0, -2.3, .1), (0, -2.55, 1.6), (0, -1.2, 3.3), (0, 1.2, 4.5), (0, 3.6, 4.2), (0, 4.7, 2.4), (0, 4.9, .75)], 200); L = [0]
    for p, q in zip(P, P[1:]): L.append(L[-1] + (q - p).length)
    n = round(L[-1] / .66)
    for i in range(n):
        s = (i + .5) / n * L[-1]; k = min(range(201), key=lambda k: abs(L[k] - s)); d = P[min(k + 1, 200)] - P[max(k - 1, 0)]; a.add('chain', link(P[k], d, (1, 0, 0) if i % 2 else (0, d.z, -d.y), .5, .32, .115, AQUA if i % 2 else GLOW), 'g')
    for i in range(10): t = i * 2.2; a.add('float', ball((math.sin(t) * 1.9, 7.2 + (i * 7 % 10) * .62, math.cos(t) * (2.2 + i % 3)), .11 + .06 * (i % 3), AQUA, sub=1), 'g')
    return a

for make, mid, span, look in ((tide, 5.6, 18.5, (0, 0, -.2)), (anchor, 5.6, 19, (0, 0, -1.2))):
    if only and {'tide': 'TideTrident', 'anchor': 'AbyssAnchor'}[make.__name__] not in only: continue
    a = make(); a.bake().export(); fresh(); a.to_scene(at=(0, -mid, 0)); render(ROOT / f'assets/preview/{a.name}.png', (-24, 5, -14), look, ortho=span, size=(1000, 1100), bg=(.16, .18, .28), ground=False)
