"""The souls of the Heavenly Palace. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity), plus the
astrolabe's own: r1..r6 = rings that fall into line one by one, y1..y8 = rays of the star that grows inside.
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_heaven.py"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
flat = Matrix(((0, 0, 1), (0, 1, 0), (1, 0, 0)))
cloud = lambda p, n: mix(rgb('#8fb4f2'), rgb('#ffffff'), .45 + .6 * n[1])
star = lambda R_, r_, n=4: [(math.sin(u * math.pi / n) * (R_ if u % 2 == 0 else r_), math.cos(u * math.pi / n) * (R_ if u % 2 == 0 else r_)) for u in range(2 * n)]

# ---- Cloud Ram, Jade Rabbit, Storm Crane: a porcelain gourd corked with gold, resting on a cloud
g = Asset('SoulGourd')
def body(k): return [ball((0, -.75, 0), (1.95 * k, 1.75 * k, 1.95 * k), W), tube([(0, .3, 0), (0, 1.1, 0), (0, 1.7, 0)], [1.0 * k, .68 * k, .8 * k], W, 12, 6), ball((0, 1.85, 0), (1.22 * k, 1.1 * k, 1.22 * k), W)]
def china(p, n, i): return mix(mix(rgb('#2f6fe0'), rgb('#9fd8ff'), smooth(-2.4, .4, p[1]) + .14 * (i % 3) - .1), rgb('#ffffff'), .9 * smooth(.6, 2.2, p[1] + .5 * n[1]))
shatter(g, skin(body(1), .16, 460, 3), 17, 4, china, '#1c3f9c', .85); g.seg('core', (0, 0, 0)); g.add('core', blob(body(.72), .16, 280, 3), 'g'); g.seg('d1', (0, 0, 0)); g.seg('d2', (0, 0, 0))
g.add('d1', lathe([(.5, -.3), (.62, 0), (.4, .16), (.34, .5), (.5, .62), (.36, .85), (.02, .95)], gold, 10, (0, 2.95, 0), hard=20)); red = two('#a3122c', '#ff5a48')
g.add('d1', tube([(0, 3.8, 0), (.35, 4.3, 0), (.95, 4.35, .1), (1.2, 3.9, .1), (.85, 3.65, .1)], [.13, .12, .1, .07, .02], two('#2a8a4c', '#a8f08a'), 6, 12, up=(0, 0, 1)))
g.add('d1', ring(.92, .15, red, (0, 1.02, 0), rot(6, 0, 0), 16, 6))
for q in (1, -1): g.add('d1', tube([(0, 1.0, -.95), (.6 * q, 1.45, -1.35), (1.15 * q, 1.2, -1.45), (.75 * q, .85, -1.4), (0, 1.0, -.98)], [.09, .13, .15, .13, .09], red, 6, 14, .6, up=(0, 0, 1))); g.add('d1', tube([(.05 * q, 1.0, -1.05), (.4 * q, .3, -1.75), (.35 * q, -.5, -2.2), (.6 * q, -1.2, -2.25)], [.08, .13, .2, .24], red, 6, 9, .6, up=(1, 0, 0)))
g.add('d1', ball((0, 1.0, -1.1), .27, gold, sub=1)); rnd = random.Random(8); puffs = []
for i in range(9): a = i / 9 * math.tau; r = 2.15 + .35 * (i % 2); puffs.append(ball((math.cos(a) * r, -2.55 + .25 * (i % 2), math.sin(a) * r), (rnd.uniform(.85, 1.15), rnd.uniform(.6, .8), rnd.uniform(.85, 1.15)), cloud))
g.add('d1', blob(puffs + [ball((0, -2.8, 0), (2.4, .55, 2.4), cloud)], .2, 620, 3))
for i in range(6):
    a = i / 6 * math.tau; c = Vector((math.cos(a) * 3.5, .2 + .9 * math.sin(i * 2.4), math.sin(a) * 3.5))
    if i % 2: g.add('d2', plate(star(.5, .14), .24, W, rot(0, -math.degrees(a), 0) @ flat, tuple(c), .5), 'g')
    else: g.add('d2', blob([ball(tuple(c), (.42, .34, .42), cloud), ball(tuple(c + Vector((-math.sin(a) * .5, -.1, math.cos(a) * .5))), .27, cloud), ball(tuple(c + Vector((math.sin(a) * .5, -.12, -math.cos(a) * .5))), .24, cloud)], .13, 90, 2))

# ---- Lion Dog, Heaven Guard: a pagoda of white jade with a light behind every wall
p_ = Asset('SoulPagoda'); wall = [(.02, -2.75), (1.7, -2.7), (1.6, -1.2), (1.3, -1.0), (1.25, .35), (1.0, .5), (.95, 1.75), (.02, 1.9)]
wb = lathe(wall, W, 6).bm; bmesh.ops.subdivide_edges(wb, edges=wb.edges[:], cuts=1, use_grid_fill=True)
def jade(p, n, i): return mix(mix(rgb('#8d86e0'), rgb('#ffffff'), .5 + .3 * n[1] - .35 * n[2] + .2 * n[0]), rgb('#c8d8ff'), .5 * (i % 3 == 0))
shatter(p_, wb, 13, 6, jade, '#4a3fb0', .95); k0 = len(p_.order)
tile = lambda c0, c1: lambda p, n: mix(rgb(c0), rgb(c1), .5 + .4 * n[1] - .3 * n[2] + .15 * n[0])
def roof(y, r_in, r_out, h, seg, i0):
    """Two of the six sides of a roof whose corners curl up, with a gold rim."""
    P = {}; at = lambda r, a, u: (math.cos(a) * r, y + u, math.sin(a) * r); bm = bmesh.new(); rows = []
    for j in range(9):
        a = (i0 + j / 4) * math.pi / 3; c = abs(((j / 4) % 1) - .5) * 2; flat_ = math.cos(math.pi / 6) / math.cos((((j / 4) % 1) - .5) * math.pi / 3); k = flat_ * (1 + .13 * c ** 4)
        rows.append([at(r_in * flat_, a, h), at((r_in * .45 + r_out * .55) * flat_, a, h * .32), at(r_out * k, a, .05 + .5 * c ** 3), at(r_out * k * .97, a, -.12 + .5 * c ** 3), at(r_in * flat_, a, .05)])
    V = [[bm.verts.new(B(v)) for v in r] for r in rows]
    for a, b in zip(V, V[1:]):
        for j in range(5): bm.faces.new((a[j], a[(j + 1) % 5], b[(j + 1) % 5], b[j]))
    bm.faces.new(V[0]); bm.faces.new(V[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); m = (i0 + 1) * math.pi / 3
    p_.seg(seg, (math.cos(m) * r_out * .6, y + h * .4, math.sin(m) * r_out * .6)); p_.add(seg, Shape(bm, tile('#1f4fc4', '#7fd0ff'), 25)); p_.add(seg, tube([r[2] for r in rows], [.1] * 4, gold, 5, 16))
    for q in (0, 1, 2): c = rows[q * 4][2]; d = Vector((c[0], 0, c[2])).normalized(); p_.add(seg, spike(Vector(c) - d * .1, Vector(c) + d * .42 + Vector((0, .5, 0)), .15, gold, (0, -.1, 0), .8, 5, 4))
n = 40
for y, r_in, r_out, h in ((-1.25, 1.3, 2.65, .75), (.3, 1.0, 2.15, .7), (1.7, .25, 1.75, 1.0)):
    for i0 in (0, 2, 4): roof(y, r_in, r_out, h, f's{n}', i0); n += 1
p_.seg('core', (0, 0, 0)); p_.add('core', lathe([(.02, -2.4), (1.3, -2.3), (1.2, -1.2), (.95, -1), (.9, .3), (.7, .5), (.65, 1.5), (.02, 1.6)], W, 6, hard=10), 'g'); p_.seg('d1', (0, 0, 0)); p_.seg('d2', (0, 0, 0))
p_.add('d1', lathe([(.3, 0), (.42, .15), (.2, .35), (.34, .55), (.16, .75), (.24, .92), (.09, 1.1), (.02, 1.7)], gold, 8, (0, 2.6, 0), hard=15)); p_.add('d1', lathe([(2.1, 0), (2.3, -.25), (1.9, -.45), (2.5, -.6), (2.55, -.85), (.02, -.9)], two('#8d86e0', '#f4f0ff'), 6, (0, -2.7, 0), hard=15)); p_.add('d1', ring(2.32, .09, gold, (0, -2.95, 0), None, 6, 5))
for i in range(6): a = (i + .5) * math.pi / 3; p_.add('d1', plate([(-.34, -.62), (.34, -.62), (.34, .2), (0, .62), (-.34, .2)], .1, W, rot(0, 90 - math.degrees(a), 0), (math.cos(a) * 1.5, -1.85, math.sin(a) * 1.5)), 'g')
for i in range(8): a = i / 8 * math.tau; p_.add('d2', plate(star(.42 if i % 2 else .3, .11), .2, W, rot(0, -math.degrees(a), 0) @ flat, (math.cos(a) * 3.4, .5 + 1.6 * math.sin(i * 2.1), math.sin(a) * 3.4), .5), 'g')

# ---- Star Emperor (boss only): an astrolabe. Its rings tumble at random; every new rarity one more falls into line, and when
# the last one does, the star in the middle breaks out of its shell. It faces the camera (sway), so the lined-up rings read as circles.
s = Asset('SoulAstrolabe'); night = lambda p, n, i: mix(rgb('#15164e'), rgb('#5a4fd0'), .5 + .5 * n[1] + .08 * (i % 3))
shatter(s, ball((0, 0, 0), 1.12, W, sub=3).bm, 12, 9, night, '#ffe9a0', .6); s.seg('core', (0, 0, 0)); s.add('core', ball((0, 0, 0), .8, W, sub=2, hard=10), 'g')
for i in range(8):
    a = i / 8 * math.tau; d = Vector((math.sin(a), math.cos(a), 0)); L = 1.5 if i % 2 == 0 else 1.05; w = .34 if i % 2 == 0 else .26; m_ = rot(0, 0, -math.degrees(a)); s.seg(f'y{i + 1}', tuple(d * .5)); s.add(f'y{i + 1}', plate([(-w, 0), (0, L), (w, 0), (0, -.25)], .3, W, m_, (0, 0, 0), .6), 'g')
face = rot(90, 0, 0); R6 = (3.5, 3.08, 2.68, 2.3, 1.94, 1.6); kinds = (gold, two('#4a4fc8', '#cfd8ff'), gold, two('#5a3fb0', '#d9b8ff'), gold, two('#4a4fc8', '#e8f4ff'))
for i, R_ in enumerate(R6):
    nm = f'r{i + 1}'; s.seg(nm, (0, 0, 0)); s.add(nm, ring(R_, .13 - .008 * i, kinds[i], (0, 0, 0), face, 34 - 2 * i, 6, 40, 1.5))
    for j in range((12, 6, 8, 4, 6, 3)[i]):
        a = j / (12, 6, 8, 4, 6, 3)[i] * math.tau; d = Vector((math.cos(a), math.sin(a), 0)); c = d * R_; m_ = rot(0, 0, math.degrees(a) - 90)
        if i in (0, 2, 4): s.add(nm, spike(c - d * .02, c - d * .27, .1, kinds[i], seg=4, n=2, up=(0, 0, 1)))
        elif i == 1: s.add(nm, ball(tuple(c), (.2, .2, .2), gold, sub=1, hard=15))
        else: s.add(nm, plate([(-.24, -.06), (0, .2), (.24, -.06), (0, -.16)], .34, gold, m_, tuple(c), .5))
# frame: a meridian held by two horned dragons' necks on a cloud foot
s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
arc = [(math.sin(math.radians(a)) * 4.0, -math.cos(math.radians(a)) * 4.0, 0) for a in range(-152, 153, 19)]
s.add('d1', tube(arc, [.02, .16, .24, .3, .34, .3, .24, .16, .02], pale := (lambda p, n: mix(rgb('#a8540a'), rgb('#ffe48a'), .5 + .45 * n[1] - .3 * n[2])), 7, 48, up=(0, 0, 1)))
for q in (1, -1):
    for a0, L, b in ((62, 1.25, .5), (92, 1.7, .8), (122, 1.5, .8)):
        a = math.radians(a0); c = Vector((q * math.sin(a) * 4.0, -math.cos(a) * 4.0, 0)); d = Vector((q * math.sin(a), -math.cos(a), 0)); u = Vector((0, 1, 0)); s.add('d1', tube([c, c + d * L * .55 + u * .1, c + d * L * .8 + u * b * L], [.27, .22, .01], pale, 6, 9, .7, up=(0, 0, 1)))
s.add('d1', lathe([(.3, .5), (.55, .3), (.4, .05), (.7, -.2), (1.5, -.6), (1.65, -.85), (.02, -.9)], gold, 10, (0, -4.15, 0), hard=18))
for i in range(9):
    a = math.radians(-128 + 32 * i); c = (math.sin(a) * 4.0, -math.cos(a) * 4.0, -.36); s.seg(f'f{i + 1}', c); s.add(f'f{i + 1}', plate(star(.46, .15), .22, W, None, c, .5), 'g')
for i in range(8): a = i / 8 * math.tau; s.add('d2', plate(star(.34, .1), .16, W, rot(0, 90 - math.degrees(a), 0), (math.cos(a) * 4.6, 1.8 * math.sin(i * 1.9), math.sin(a) * 4.6), .5), 'g')

A = [g, p_, s]
for a in A: a.bake().export()
def shift(a, fn):
    """Preview only: the astrolabe part-way (rings tumbled) and finished (in line, star out)."""
    keep = [m['V'].copy() for m in a.meshes]
    for m in a.meshes: M, o = fn(m['seg']); m['V'] = np.array([tuple(M @ Vector(v) + Vector(o)) for v in m['V']])
    return keep
I3 = Matrix.Identity(3); wild = lambda n: lambda sg: (Matrix.Rotation(1.1 * int(sg[1]) + .5, 3, Vector((math.sin(int(sg[1]) * 2.1), math.cos(int(sg[1]) * 1.3), .4)).normalized()), (0, 0, 0)) if sg[0] == 'r' and int(sg[1]) > n else (I3, (0, 0, 0)) if sg[0] != 'y' else (I3, tuple(Vector((math.sin((int(sg[1]) - 1) / 8 * math.tau), math.cos((int(sg[1]) - 1) / 8 * math.tau), 0)) * (-.45 + 1.1 * n / 6)))
g.to_scene((15, 4.4, 0)); p_.to_scene((6, 4.4, 0))
for x, n_ in ((-4.5, 2), (-15.5, 6)): keep = shift(s, wild(n_)); s.to_scene((x, 5.1, 0)); [m.__setitem__('V', k) for m, k in zip(s.meshes, keep)]
render(ROOT / 'assets/preview/souls_heaven.png', (0, 8, -46), (0, 4.8, 0), lens=42, size=(1900, 760), ground=False)
