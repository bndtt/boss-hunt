"""Underwater Palace scenery and its boss gate. Same slots and sizes as the Forest's pieces.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/scenery_underwater.py"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'scenery.py').read_text(); exec(compile(_src[:_src.index("S = Asset('Scenery')")], 'scenery.py', 'exec'))
exec(compile(_src[_src.index('def roof('):_src.index("S.seg('lantern'")], 'roof', 'exec'))
from parts import spike, dragon_head
S = Asset('UnderwaterScenery'); rnd = random.Random(21); TAU = math.tau
pearl = lambda p, n: mix(mix(rgb('#8f9cc8'), rgb('#fff6f0'), .5 + .5 * n[1]), rgb('#ffc4dc'), .3 + .3 * n[0])
reef = lambda p, n: mix(mix(rgb('#1d3f66'), rgb('#6fa6b8'), .5 + .5 * n[1] + .12 * n[0]), rgb('#e88aa0'), .5 * smooth(.6, .95, n[1]))
jade = two('#15566a', '#62e0cc'); lacq = two('#a03a56', '#ff9a94'); stone = lambda p, n: mix(mix(rgb('#4a6c92'), rgb('#cfe6ea'), .5 + .45 * n[1] + .15 * n[0]), rgb('#4fb39a'), smooth(.55, .9, n[1]) * .6)
CYAN, TEAL, LAMP = '#2fd0e8', '#12a8b8', '#ffd2a0'
def seg(n): S.seg(n, (0, 0, 0)); return n
def polar(a, r, y=0): return (math.cos(a) * r, y, math.sin(a) * r)

def coral(nm, base, H, r0, col, tip, depth=3, seed=1, spread=.62, kids=3, flat=1.0):
    """A branching coral; flat < 1 squeezes it into a fan."""
    r = random.Random(seed)
    def grow(p, d, L, rad, k, tw):
        q = p + d * L; mid = (p + q) / 2 + Vector((r.uniform(-.1, .1), 0, r.uniform(-.1, .1))) * L
        S.add(nm, tube([p - d * rad * .6, mid, q], [rad, rad * .85, rad * .74], col, 6, 3, up=(.3, 0, 1)))
        if k == 0: S.add(nm, ball(q, rad * 1.15, tip, sub=1, hard=80)); return
        for i in range(kids):
            a = tw + i / kids * TAU + r.uniform(-.3, .3); s = Vector((math.cos(a), 0, math.sin(a) * flat)) * spread * r.uniform(.8, 1.2)
            grow(q, (d + s).normalized(), L * r.uniform(.68, .82), rad * .68, k - 1, a + 1)
    grow(Vector(base), Vector((0, 1, 0)), H, r0, depth, r.uniform(0, 6))
def scallop(nm, at, R_, m, col, ribs=9, mat='m', cup=.32, seg_=S, fine=4, rows_=7):
    """One half of a scallop shell: hinge at `at`, opening along the local +y, hollow towards -z."""
    bm = bmesh.new(); at = Vector(at); N = ribs * fine; rows = []; Q = rows_ - 1
    for th in (0, 1):
        lay = []
        for i in range(rows_):
            t = i / Q; row = []
            for j in range(N + 1):
                u = j / N; a = math.radians(-78 + 156 * u); w = abs(math.sin(u * ribs * math.pi)) ** .7; k = R_ * t * (.93 + .09 * w * t ** 3) * (.8 + .2 * math.cos(a)); d = cup * R_ * math.sin(min(1, t * 1.02) * math.pi * .62) + .06 * R_ * t * w - th * .07 * R_ * (1.1 - t * .6)
                row.append(bm.verts.new(B(at + m @ Vector((math.sin(a) * k, math.cos(a) * k * 1.05, d)))))
            lay.append(row)
        rows.append(lay)
    for L in rows:
        for a, b in zip(L, L[1:]):
            for j in range(N): bm.faces.new((a[j], a[j + 1], b[j + 1], b[j]))
    for j in range(N): bm.faces.new((rows[0][Q][j], rows[0][Q][j + 1], rows[1][Q][j + 1], rows[1][Q][j]))
    for j in (0, N):
        for i in range(Q): bm.faces.new((rows[0][i][j], rows[0][i + 1][j], rows[1][i + 1][j], rows[1][i][j]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-3); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); seg_.add(nm, Shape(bm, col, 70), mat)
    for q in (-1, 1): seg_.add(nm, box(at + m @ Vector((q * R_ * .2, R_ * .02, R_ * .02)), (R_ * .36, R_ * .16, R_ * .16), col, m, R_ * .03), mat)
def shellcol(lo, hi, at, R_): at = Vector(at); lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, smooth(.1, 1, (Vector(p) - at).length / R_) + .15 * n[1])
def star5(nm, at, r, col, m=None, sg=S):
    pts = [(math.sin(i * math.pi / 5) * r * (1 if i % 2 == 0 else .45), math.cos(i * math.pi / 5) * r * (1 if i % 2 == 0 else .45)) for i in range(10)]; sg.add(nm, plate(pts, r * .42, col, m or rot(-90, 0, 0), at, ridge=.55, hard=35))

# ---- step 1: the coral garden
seg('coralA'); coral('coralA', (0, -.4, 0), 4.6, 1.15, two('#c23a68', '#ff9aa8'), '#ffe0d8', 3, 4)
seg('coralB'); coral('coralB', (0, -.4, 0), 3.6, .85, two('#7a3ab8', '#e29aff'), '#ffe2ff', 4, 9, .6, 2, .22); coral('coralB', (2.4, -.4, .8), 2.2, .55, two('#7a3ab8', '#e29aff'), '#ffe2ff', 2, 3, .6, 2, .3)
seg('sponge')
for x, z, h, r_ in ((0, 0, 9.5, 1.5), (2.5, .6, 6.6, 1.2), (-2.3, .9, 7.6, 1.3), (.7, -2.2, 4.8, 1.1), (-1.6, -1.9, 3.6, 1)): S.add('sponge', lathe([(r_ * .6, -.5), (r_ * .75, h * .4), (r_, h * .85), (r_ * 1.15, h), (r_ * .8, h), (r_ * .55, h * .84), (.02, h * .8)], grad('#c2571c', '#ffd45a', 0, 8), 9, (x, 0, z), rot(z * 4, 0, -x * 4), hard=50))
seg('brain'); S.add('brain', lathe([(3.5, -.5), (4.1, 1.2), (3.6, 2.9), (2.2, 4.1), (.02, 4.5)], lambda p, n: mix(rgb('#c84a74'), rgb('#ffc2a8'), .5 + .5 * math.sin(math.atan2(p[2], p[0]) * 9 + math.sin(p[1] * 2.4) * 2.2)), 36, hard=70, wob=lambda a, h: 1 + .045 * math.sin(a * 9 + math.sin(h * 2.4) * 2.2))); coral('brain', (4.2, -.2, 1), 1.3, .4, two('#d8742a', '#ffd070'), '#fff2c8', 2, 5)
seg('anemone'); S.add('anemone', lathe([(.8, -.2), (.6, .5), (.85, 1), (.02, 1.05)], two('#a03a78', '#ff8ac0'), 8))
for i in range(11): a = i * 2.4; k = .25 + .055 * i; L = 1.9 - .04 * i; S.add('anemone', tube([polar(a, k, .9), polar(a, k * 1.7, .9 + L * .55), polar(a, k * 2.7, .75 + L)], [.17, .15, .12], lambda p, n: mix(rgb('#ff7ab4'), rgb('#fff0b8'), smooth(1.7, 2.7, p[1])), 5, 4))
seg('starfish'); star5('starfish', (0, .25, 0), 1.25, two('#e0582a', '#ffc05a')); star5('starfish', (1.9, .2, .9), .75, two('#c8386a', '#ff9ac0'), rot(-90, 30, 0))
seg('seagrass')
for i in range(9): a = i / 9 * TAU; L = rnd.uniform(1.8, 3.4); S.add('seagrass', tube([polar(a, .3), polar(a + .4, .6, L * .4), polar(a + .1, .7, L * .75), polar(a + .5, 1.2, L)], [.2, .22, .16, .01], lambda p, n: mix(rgb('#16705e'), rgb('#9af08a'), smooth(.3, 3, p[1])), 4, 6, .4))
# ---- step 2: the kelp forest
for nm, H, n, sd in (('kelp1', 27, 3, 1), ('kelp2', 18, 3, 6)):
    seg(nm); r = random.Random(sd); kc = lambda p, n: mix(rgb('#1f5a34'), rgb('#c2d850'), .15 + .55 * smooth(0, 26, p[1]) + .3 * n[1])
    for s in range(n):
        x, z, h = math.cos(s * 2.1) * 1.6, math.sin(s * 2.1) * 1.6, H * (1 - .2 * s); ph = r.uniform(0, 6); at = lambda t: Vector((x + math.sin(t * 6 + ph) * 1.1 * t ** .5, h * t - .4, z + math.cos(t * 5 + ph) * .8 * t))
        S.add(nm, tube([at(i / 7) for i in range(8)], [.5, .36, .12], kc, 5, 11)); k = int(h / 1.7)
        for i in range(1, k + 1):
            p = at(i / k * .98); a = i * 2.3 + ph; d = Vector((math.cos(a), 0, math.sin(a))); L = 4.6 * (1 - .35 * i / k); S.add(nm, tube([p, p + d * L * .45 + Vector((0, L * .3, 0)), p + d * L * .7 + Vector((0, L * .8, 0)), p + d * L * .62 + Vector((0, L * 1.25, 0))], [.2, .95, .8, .02], kc, 4, 5, .16))
    S.add(nm, rock((0, .4, 0), (6, 2.4, 6), reef, sd))
seg('rockU'); [S.add('rockU', rock(c, s, reef, i + 3)) for i, (c, s) in enumerate((((0, 2.2, 0), (8, 6, 7)), ((4, 1.2, 1.6), (4.6, 3.6, 4.6)), ((-3.6, 1, -1.8), (4, 3, 4))))]; coral('rockU', (.4, 4.8, .2), 1.6, .42, two('#c23a68', '#ff9aa8'), '#ffe0d8', 2, 2); star5('rockU', (-1.2, 3.0, -3.4), 1.1, two('#e0582a', '#ffc05a'), rot(-30, 0, 0))
seg('seafern')
for i in range(6):
    a = i / 6 * TAU + .3; d = Vector(polar(a, 1)); sd_ = Vector((-d.z, 0, d.x)); P = [Vector((0, 0, 0)), d * .9 + Vector((0, 1.7, 0)), d * 2.3 + Vector((0, 2.3, 0))]; fc = lambda p, n: mix(rgb('#1c5a48'), rgb('#7ae0a8'), smooth(.2, 2.4, p[1])); S.add('seafern', tube(P, [.14, .1, .02], fc, 3, 4))
    for j in range(1, 4): c = catmull(P, 4)[j]; [S.add('seafern', spike(c, c + sd_ * q * (.95 - j * .13) + d * .4 + Vector((0, .1, 0)), .2, fc, (0, .1, 0), .3, 3, 2)) for q in (1, -1)]
# ---- step 3: the pearl shoals
seg('clam'); scallop('clam', (0, 1.2, 3.2), 7.4, rot(-84, 0, 0), shellcol('#7a5aa8', '#ffd0e4', (0, 1.2, 3.2), 8), 8, rows_=5); scallop('clam', (0, 1.6, 3.4), 7.4, rot(8, 0, 0), shellcol('#7a5aa8', '#ffd0e4', (0, 1.6, 3.4), 8), 8, rows_=5); S.add('clam', ball((0, 2.7, -.6), (3.6, 1.0, 2.8), two('#d86a90', '#ffb8c8'), sub=2)); S.add('clam', ball((0, 4.2, -.8), 1.75, '#ffe9dc'), 'g')
seg('conch'); prof = [(.1, 0), (2.5, .4)]
for i in range(8): k = (1 - i / 8.4) ** 1.05; prof += [(3.1 * k, 1.1 + i * 1.75), (2.35 * k, 2.3 + i * 1.75)]
S.add('conch', lathe(prof + [(.02, 16)], lambda p, n: mix(mix(rgb('#a87ac8'), rgb('#fff4e6'), .5 + .5 * n[1]), rgb('#ff9ab4'), .35 + .35 * math.sin(p[1] * 3.59)), 14, (0, -.6, 0), rot(5, 0, 7), hard=60)); S.add('conch', rock((.4, .1, 0), (6.5, 1.8, 6), reef, 4))
seg('fanshell'); scallop('fanshell', (0, -.6, 0), 10.5, rot(-7, 0, 0), shellcol('#e0688c', '#fff0e0', (0, -.6, 0), 11), 11, cup=.18); S.add('fanshell', rock((0, .2, .6), (7, 2.2, 4.6), reef, 9))
seg('pearls')
for x, z, k in ((0, 0, .75), (1.1, .5, .5), (-.8, .8, .42), (.4, -1, .36)): S.add('pearls', ball((x, k * .85, z), k, pearl, sub=2))
seg('shellS'); scallop('shellS', (0, .1, .9), 1.7, rot(-60, 20, 0), shellcol('#d06a9a', '#fff0e8', (0, .1, .9), 1.8), 6, fine=2, rows_=4)
# ---- step 4: the drowned court
def column(nm, h, whole):
    S.add(nm, box((0, .7, 0), (5.4, 1.8, 5.4), stone, None, .3)); S.add(nm, lathe([(2.1, 1.5), (1.85, 2.2), (1.7, h)], stone, 16, hard=25, wob=lambda a, y: 1 + .05 * math.cos(a * 8)))
    S.add(nm, ring(1.95, .32, gold, (0, 2.3, 0), None, 16, 5))
    # a carved sea dragon's body winds round it
    S.add(nm, tube([(math.cos(i * .8) * 1.95, 2.6 + i * (h - 4) / 16, math.sin(i * .8) * 1.95) for i in range(17)], [.05, .5, .55, .5, .3], jade, 5, 32, 1))
    if whole: S.add(nm, lathe([(1.8, h - .4), (2.9, h + .9), (2.9, h + 1.5)], gold, 14, hard=25)); S.add(nm, box((0, h + 2, 0), (6, 1.3, 6), stone, None, .3))
    else: S.add(nm, rock((.3, h, 0), (3.6, 2.4, 3.6), stone, 5))
seg('columnU'); column('columnU', 16, True)
seg('columnB'); column('columnB', 8, False); S.add('columnB', lathe([(1.7, 0), (1.7, 6)], stone, 16, (3.4, 1.3, -1.5), rot(0, 24, -88), hard=25, wob=lambda a, y: 1 + .05 * math.cos(a * 8)))
seg('anchor'); an = two('#2c4258', '#8fb0b8'); am = rot(0, 0, 16); av = lambda x, y: tuple(am @ Vector((x, y, 0))); S.add('anchor', tube([av(0, .5), av(0, 7), av(0, 13)], [.75, .6, .55], an, 8, 6, up=(0, 0, 1))); S.add('anchor', ring(1.3, .35, gold, av(0, 14.2), am @ rot(90, 0, 0), 14, 6)); S.add('anchor', tube([av(-3, 11.4), av(3, 11.4)], [.4, .4], an, 6, 2, up=(0, 0, 1)))
S.add('anchor', tube([av(-5, 4.4), av(-3.6, 1.4), av(0, .3), av(3.6, 1.4), av(5, 4.4)], [.35, .8, 1, .8, .35], an, 8, 12, up=(0, 0, 1)))
for q in (-1, 1): S.add('anchor', spike(av(q * 4.2, 3.2), av(q * 5.6, 6.2), 1.1, an, (0, 0, 0), .4))
S.add('anchor', rock((0, .2, 0), (8, 2.2, 5), reef, 6))
seg('ruinU')
for q, h in ((-1, 9), (1, 9)): S.add('ruinU', lathe([(1.5, -.4), (1.3, .5), (1.25, h)], lacq, 12, (q * 5, 0, 0), hard=30)); S.add('ruinU', ring(1.4, .25, gold, (q * 5, h - .8, 0), None, 14, 5))
S.add('ruinU', box((0, 9.6, 0), (14, 1.3, 2.6), stone, rot(0, 0, 3), .2)); S.add('ruinU', roof((0, 10.4, 0), 17, 8, 4, lift=1.8, col=jade, m=rot(0, 0, 3))); coral('ruinU', (-6.4, -.2, 1), 1.5, .42, two('#c23a68', '#ff9aa8'), '#ffe0d8', 2, 8)
seg('vase'); S.add('vase', lathe([(.7, -.1), (1.3, 1.2), (1.2, 2.2), (.55, 2.9), (.6, 3.4), (.9, 3.7), (.6, 3.6), (.02, 3.0)], lambda p, n: mix(rgb('#2a5ab0'), rgb('#f2f8ff'), .5 + .5 * math.sin(p[1] * 5.5)), 12, (0, 0, 0), rot(14, 0, 18), hard=40))
# ---- step 5: the glowing deep
seg('glowbulb')
for x, z, h, sd in ((0, 0, 13, 0), (1.6, .6, 9, 2), (-1.5, .8, 6.6, 4)):
    e_ = (x * 2.4 + math.cos(sd) * 2.4, h, z * 2 + math.sin(sd) * 2.4); S.add('glowbulb', tube([(x, -.4, z), (x * 1.3, h * .5, z), (x * 1.8, h * 1.02, z * 1.5), e_], [.6, .42, .3, .2], two('#1c2a66', '#5a7ad8'), 7, 10)); S.add('glowbulb', lathe([(.3, .7), (1.5, .1), (1.75, -.5)], two('#3a3a9a', '#a08aff'), 9, e_, hard=40)); S.add('glowbulb', ball((e_[0], e_[1] - .7, e_[2]), (1.25, 1.35, 1.25), CYAN, sub=2), 'g')
seg('crystalU')
for x, z, h, t, a in ((0, 0, 9, 0, 0), (1.8, .4, 6.2, -22, 30), (-1.7, .6, 6.8, 20, 80), (.6, -1.7, 4.6, 14, 140), (-.8, 1.9, 4, -18, 200)): S.add('crystalU', lathe([(.7, -.6), (1.1, h * .62), (.02, h)], lambda p, n: mix(rgb('#123a8a'), rgb('#7af0ff'), .35 + .4 * n[1] + .35 * n[0]), 6, (x, 0, z), rot(t * .5, a, t), hard=12), 'c')
seg('chimney'); dk = two('#141c40', '#4a5c98')
for x, z, h, k in ((0, 0, 10, 1), (3, .8, 6.4, .8), (-2.6, 1.2, 5, .75)): S.add('chimney', lathe([(2.6 * k, -.5), (1.9 * k, h * .3), (1.45 * k, h * .7), (1.3 * k, h), (.8 * k, h * .98), (.02, h * .9)], dk, 9, (x, 0, z), hard=14, wob=lambda a, y: 1 + .12 * math.sin(a * 3 + y * 1.3))); S.add('chimney', ring(1.15 * k, .2 * k, CYAN, (x, h + .05, z), None, 12, 4), 'g')
seg('polyp')
for x, z, h in ((0, 0, 1.7), (.9, .5, 1.2), (-.8, .6, 1), (.2, -.9, .8)): S.add('polyp', tube([(x, -.1, z), (x * 1.1, h * .6, z), (x * 1.2, h, z)], [.2, .14, .16], two('#2a2a78', '#7a6ae0'), 5, 3)); S.add('polyp', ball((x * 1.2, h + .2, z), .34, '#c84aff' if x > .5 else CYAN, sub=1), 'g')
# ---- everywhere
seg('pearllamp'); S.add('pearllamp', lathe([(1.6, 0), (1.7, .5), (.7, 1.1), (.55, 3.4), (.9, 4)], stone, 10, hard=25))
for i in range(5): a = i / 5 * TAU; S.add('pearllamp', tube([polar(a, .5, 3.6), polar(a, 1.7, 4.4), polar(a, 1.9, 5.9), polar(a, 1.35, 6.9)], [.32, .34, .24, .03], lacq, 6, 7))
S.add('pearllamp', ring(1.0, .2, gold, (0, 3.9, 0), None, 14, 5)); S.add('pearllamp', ball((0, 5.5, 0), 1.3, LAMP, sub=2), 'g')
for nm, sd in (('cliffU1', 1), ('cliffU2', 2)):
    seg(nm); r = random.Random(40 + sd)
    for i in range(9): x = -20 + i * 5 + r.uniform(-1, 1); h = r.uniform(30, 52); S.add(nm, lathe([(4.6, -1), (4.2, h * .3), (4.9, h * .45), (3.7, h * .62), (4.4, h * .82), (2.4, h), (.02, h + 1)], reef, 8, (x, 0, r.uniform(0, 3.4)), rot(0, i * 31, 0), hard=14, wob=lambda a, y, k=i: 1 + .13 * math.sin(a * 3 + y * .3 + k)))
    for i in range(6): x = -18 + i * 7.2 + r.uniform(-1, 1); S.add(nm, rock((x, 3, -4), (8, r.uniform(8, 15), 6), reef, sd * 10 + i))
    for i in range(3): y = 14 + i * 9; x = (-13, 3, 14)[i] * (1 if sd == 1 else -1); S.add(nm, lathe([(.5, -1.8), (4.6, -.3), (5, .3), (2, .7), (.02, .8)], (two('#a83a7a', '#ff9ac8'), two('#c8602a', '#ffd070'), two('#5a4ac0', '#b8a4ff'))[i], 12, (x, y, -3.6), rot(-8, 0, 0), hard=40, wob=lambda a, h: 1 + .07 * math.sin(a * 5)))
    coral(nm, (-8 if sd == 1 else 9, 9, -5), 4, .9, two('#c23a68', '#ff9aa8'), '#ffe0d8', 2, sd)
seg('ledgeU'); r = random.Random(5)
for i in range(10): S.add('ledgeU', rock((-13.5 + i * 3, 2.9, r.uniform(-.2, .3)), (4.4, 6.9, 4), reef, 60 + i, 18))
S.add('ledgeU', box((0, 5.85, 0), (30, .6, 3.4), stone, None, .15))
for i in range(5): scallop('ledgeU', (-12 + i * 6, 1.9, -2.5), 2.1, rot(-6, 0, 0), shellcol('#d06a9a', '#fff0e8', (-12 + i * 6, 2.0, -2), 2.2), 5, cup=.12, fine=2, rows_=3)
seg('school'); r = random.Random(3)
for i in range(9):
    c = Vector((r.uniform(-5, 5), r.uniform(-2.5, 2.5), r.uniform(-7, 7))); col = two('#e07a1c', '#ffe27a') if i % 3 else two('#2a6ad0', '#a8f0ff'); S.add('school', ball(c, (.42, .8, 1.35), col, sub=1, hard=80)); S.add('school', plate([(1.1, 0), (2.4, .95), (2.0, 0), (2.4, -.95)], .16, col, rot(0, -90, 0), tuple(c)))
# ---- landmarks: the Sea Dragon King's hall, and a reef as big as a hill
seg('palaceU'); win = '#ffb84a'
def hall(x, z, y, w, h, d, tiers):
    for k in range(tiers):
        f = 1 - .24 * k; S.add('palaceU', box((x, y + h / 2, z), (w * f, h, d * f), two('#8fb0cc', '#f4f8ff'), None, .6)); S.add('palaceU', box((x, y + h * .5, z), (w * f * .84, h * .5, d * f + .5), win), 'g')
        n = 5 if w > 60 else 3
        for i in range(n + 1): S.add('palaceU', lathe([(1.5, 0), (1.3, h)], lacq, 8, (x + (i / n - .5) * w * f * .96, y, z - d * f / 2 - .8), hard=30))
        S.add('palaceU', roof((x, y + h - .5, z), w * f * 1.3, d * f * 1.5, h * .62, lift=h * .34, col=jade, ridge=.5)); y += h + h * .42
    S.add('palaceU', box((x, y - h * .02, z), (w * f * .6, 1.6, 1.6), gold, None, .3)); return y
S.add('palaceU', lathe([(74, -2), (66, 12), (58, 26), (.1, 27)], reef, 14, hard=12, wob=lambda a, h: 1 + .06 * math.sin(a * 5 + h * .2)))
top = hall(0, 0, 26, 66, 21, 34, 3); S.add('palaceU', ball((0, top + 5.5, 0), 6.5, '#fff0dc'), 'g')
for q in (-1, 1): S.add('palaceU', tube([(q * 3, top - 2, 0), (q * 9, top + 3, 0), (q * 9.5, top + 11, 0), (q * 5, top + 17, 0)], [2, 2, 1.4, .1], gold, 7, 10, up=(0, 0, 1))); hall(q * 48, 4, 20, 22, 14, 18, 3)
seg('reefhill'); S.add('reefhill', lathe([(130, 0), (104, 34), (76, 60), (58, 98), (30, 122), (.1, 128)], reef, 13, hard=12, wob=lambda a, h: 1 + .1 * math.sin(a * 4 + h * .06)))
for i in range(5): a = i * 1.3; S.add('reefhill', lathe([(3, -9), (26, -2), (28, 2), (10, 5), (.1, 5.5)], (two('#a83a7a', '#ff9ac8'), two('#5a4ac0', '#b8a4ff'))[i % 2], 12, polar(a, 88 - i * 9, 42 + i * 15), hard=40))

# ---- the Sea Dragon King's gate: a great shell with his pearl over a drowned palace door
g = Asset('UnderwaterGate').seg('frame', (0, 0, 0)).seg('doorR', (13, 0, 0)).seg('doorL', (-13, 0, 0)).seg('heads', (0, 0, 0)); deep = two('#123a5c', '#3f9ab0')
for q in (-1, 1):
    g.add('frame', box((18.4 * q, 1.6, 0), (9.4, 3.2, 9.4), stone, None, .5)); g.add('frame', lathe([(3.7, 3), (3.4, 4.5), (3.2, 38)], lacq, 16, (18.4 * q, 0, 0), hard=30)); [g.add('frame', ring(3.55, .5, gold, (18.4 * q, y, 0), None, 18, 5)) for y in (4.6, 36.5)]
    P = [(18.4 * q + math.cos(i * .491) * 3.8 * q, 5 + i * 1.75, -math.sin(i * .491) * 3.8) for i in range(17)]; g.add('frame', tube(P, [.1, 1.0, 1.2, 1.2, .9], jade, 8, 60)); hd = Vector(P[-1]); dragon_head(g, 'heads', tuple(hd + Vector((0, .6, -.6))), rot(-84, 0, 0) @ rot(0, 180, 0), 2.4, jade, gold, two('#c23a68', '#ff9aa8'))
    g.add('frame', roof((25.5 * q, 27, 0), 12, 14, 5, lift=2.4, col=jade)); g.add('frame', box((25.5 * q, 13.5, 0), (7, 27, 6), stone, None, .5)); r = random.Random(4)
    for i in range(3): g.add('frame', rock(((25 + i * 3) * q, 1.5, -3 + i), (8, 7 - i, 7), reef, i + 7))
    tips = two('#c23a68', '#ff9aa8')
    for i in range(5): b0 = Vector(((28 - i * .9) * q, 3, -3.6)); e_ = b0 + Vector((q * (3.4 - i * 1.5), 8 + (i % 2) * 3.4, -1 - (i % 3) * .7)); g.add('frame', tube([b0, (b0 + e_) / 2 + Vector((q * .8, .4, 0)), e_], [1, .75, .5], tips, 7, 7)); g.add('frame', ball(e_, .62, '#ffe0d8', sub=1, hard=80))
g.add('frame', box((0, 34.6, 0), (32, 8.4, 6), deep, None, .6)); g.add('frame', box((0, 39.2, 0), (46, 1.7, 8.4), gold, None, .4)); g.add('frame', roof((0, 39.8, 0), 56, 19, 9, lift=5.4, col=jade)); g.add('frame', box((0, 31, -3.1), (31, .7, .7), gold, None, .15))
scallop('frame', (0, 43.5, 0), 21, rot(4, 0, 0), shellcol('#c8508a', '#fff2e4', (0, 43.5, 0), 21), 11, cup=.2, seg_=g); g.add('frame', ring(6.2, .7, gold, (0, 51.5, -.8), rot(90, 0, 0), 26, 6)); g.add('frame', ball((0, 51.5, -2.0), 5.2, '#ffecd4'), 'g')
for q in (1, -1):
    sg = 'doorR' if q > 0 else 'doorL'; g.add(sg, box((6.6 * q, 15, 0), (12.8, 30, 2.2), deep, None, .4)); [g.add(sg, box((6.6 * q, y, -.5), (12.9, 1.5, 2.5), gold, None, .3)) for y in (1.4, 28.6)]
    for a_ in (.6,): g.add(sg, box((a_ * q, 15, -.6), (1.0, 27, 2.4), gold, None, .2))
    # half of a round pearl shield on each door, and waves under it
    N = 14; half = lambda r_: [(q * (1.1 + r_ * math.sin(i / N * math.pi)), r_ * math.cos(i / N * math.pi)) for i in range(N + 1)]
    g.add(sg, plate(half(7.4), 1.2, gold, None, (0, 17.5, -1.4))); g.add(sg, plate(half(6.3), 1.2, pearl, None, (0, 17.5, -1.8))); g.add(sg, plate(half(3.0), 1.0, TEAL, None, (0, 17.5, -2.3)), 'g')
    for k in range(3): g.add(sg, tube([((.9 + i * 1.65) * q, 3.4 + k * 2.1 + (.9 if i % 2 else 0), -1.5) for i in range(8)], [.42, .5, .42], CYAN if k == 1 else TEAL, 6, 28, .6, (0, 0, 1)), 'g')
g.seg('socket', (0, 0, 0)); g.add('socket', lathe([(2.7, -.7), (2.9, 0), (2.5, .7), (2.1, .45), (.02, .4)], deep, 12, m=rot(-90, 0, 0), hard=22)); g.seg('socketGlow', (0, 0, 0)); g.add('socketGlow', ring(2.45, .3, '#ffffff', (0, 0, -.75), rot(90, 0, 0), 24, 5), 'g')

look = 'look' in sys.argv
for a in (S, g): a.bake(); (print(a.name, a.tris()) if look else a.export())
for n in S.order: print(n, sum(len(m['F']) for m in S.meshes if m['seg'] == n), [round(float(x), 1) for x in np.max([m['size'] for m in S.meshes if m['seg'] == n], 0)])
BG = (.16, .42, .58)
def sheet(a, names, path, gap, cam, look_, size=(1900, 760), lens=40):
    fresh(); x = 0
    for n in names:
        ms = [m for m in a.meshes if m['seg'] == n]; lo = min(m['c'][0] - m['size'][0] / 2 for m in ms); hi = max(m['c'][0] + m['size'][0] / 2 for m in ms); one = Asset(n); one.meshes = ms; one.to_scene((x - lo, 0, 0)); x += hi - lo + gap
    render(ROOT / f'assets/preview/{path}.png', (x / 2 + cam[0], cam[1], cam[2] * x), (x / 2, look_, 0), lens=lens, size=size, bg=BG)
sheet(S, ['coralA', 'coralB', 'sponge', 'brain', 'kelp1', 'kelp2', 'rockU'], 'underwater1', 2, (0, 20, -1.15), 10)
sheet(S, ['clam', 'conch', 'fanshell', 'columnU', 'columnB', 'anchor', 'ruinU'], 'underwater2', 2, (0, 20, -1.15), 7)
sheet(S, ['glowbulb', 'crystalU', 'chimney', 'pearllamp', 'school'], 'underwater3', 2, (0, 16, -1.15), 5)
sheet(S, ['anemone', 'starfish', 'seagrass', 'seafern', 'pearls', 'shellS', 'vase', 'polyp', 'ledgeU'], 'underwater4', 1.2, (0, 12, -1.1), 2)
sheet(S, ['cliffU1', 'cliffU2'], 'underwater5', 4, (0, 40, -1.15), 18); sheet(S, ['palaceU', 'reefhill'], 'underwater6', 20, (0, 110, -1.1), 55)
fresh(); f = Asset('x'); f.meshes = [m for m in g.meshes if not m['seg'].startswith('socket')]; f.to_scene(); render(ROOT / 'assets/preview/gate_underwater.png', (22, 22, -112), (0, 32, 0), lens=42, size=(1300, 1100), bg=BG)
