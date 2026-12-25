"""The Underwater Palace's first three creatures (the others are in creatures_underwater2.py).   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_underwater1.py [-- look PearlCrab]
   With "look" as the first name, only pictures are made and no game file is touched. Side and back views go to .tmp/."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'creatures.py').read_text(); exec(compile(_src[:_src.index('out = {}')], 'creatures.py', 'exec'))
out = {}
def both(a, seg, sh, mat='m'): a.add(seg, sh, mat); a.add(seg, mirror(sh), mat)
def eaves(at, w, h, lift, color, k=5, n=4):
    """A four-sided palace roof: hollow slopes and corners that turn up. w = middle to edge."""
    bm = bmesh.new(); at = Vector(at); rows = []; J = 4 * k
    def pt(t, j, dy=0):
        s, u = j // k % 4, j % k / k * 2 - 1; x, z = [(u, -1), (1, u), (-u, 1), (-1, -u)][s]; e = abs(u) ** 3; r = w * (.08 + .92 * t) * (1 + .1 * e * t ** 3)
        return bm.verts.new(B(at + Vector((x * r, h * (1 - t) ** 1.7 + lift * e * t ** 3 + dy, z * r))))
    for i in range(n + 1): rows.append([pt(i / n, j) for j in range(J)])
    rows.append([pt(1, j, -.16) for j in range(J)]); rows.append([pt(.1, j, -h * .75) for j in range(J)])
    for a, b in zip(rows, rows[1:]):
        for j in range(J): bm.faces.new((a[j], a[(j + 1) % J], b[(j + 1) % J], b[j]))
    bm.faces.new(rows[0]); bm.faces.new(rows[-1]); bmesh.ops.triangulate(bm, faces=bm.faces); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return Shape(bm, color, 35)
def coral(a, seg, at, k, color, lean=0, mat='m'):
    x, y, z = at
    for dx, dy, dz, r in ((0, 1.5, 0, .2), (.55, 1.15, .1, .15), (-.5, .95, -.1, .14)): a.add(seg, tube([(x, y, z), (x + (dx * .8 + lean * .4) * k, y + dy * .5 * k, z + dz * k), (x + (dx + lean) * k, y + dy * k, z + dz * 1.4 * k)], [r * k * 1.2, r * k, r * k * .75], color, 6, 4), mat)
pearl = lambda p, n: mix(mix(rgb('#cbb6de'), rgb('#fffaf0'), .55 + .45 * n[1]), rgb('#ffc4d8'), .35 * smooth(.1, .9, n[0] * .7 - n[2] * .3)); tile = two2('#0a5f78', '#38e0cf'); AQUA = '#3df0e0'; PEARL = lambda p, n: mix(rgb('#ff9ed0'), rgb('#7df5e6'), .55 + .45 * n[1] - .25 * n[0])

# ------------------------------------------------------------------ Pearl Crab: carries a palace pavilion with a glowing pearl in it
c = Asset('PearlCrab').seg('body', (0, 2.3, 0)).seg('house', (0, 3.7, .5), 'body').seg('pearl', (0, 5.35, .5), 'house').seg2('eye', (.8, 3.2, -2.1), 'body').seg2('arm', (2.5, 2.4, -1.5), 'body').seg2('claw', (3.55, 4.5, -3.8), 'arm')
for i, z in enumerate((-.5, .8, 2.0)): c.seg2('leg' + 'ABC'[i], (2.6, 2.3, z), 'body')
crab = lambda p, n: mix(mix(rgb('#b0164a'), rgb('#ff6458'), .5 + .5 * n[1] + .1 * n[0]), rgb('#ffe3c4'), .85 * smooth(-.1, -.8, n[1])); limb = lambda p, n: mix(rgb('#b81c50'), rgb('#ff7c66'), .5 + .5 * n[1] + .15 * n[0]); tip = two2('#d8a9b8', '#fff8ec')
c.add('body', blob([ball((0, 2.6, .2), (3.3, 1.45, 2.5), crab), ball((0, 2.7, -1.2), (2.5, 1.1, 1.5), crab), ball((0, 3.0, .5), (2.4, 1.3, 1.9), crab)], .2, 1000))
for i in range(5): z = -1.5 + i * .85; both(c, 'body', spike((2.65 + .5 * math.sin(i * .8), 2.75, z), (3.7 + .55 * math.sin(i * .8), 3.15, z + .1), .42, tip, (0, .1, 0), .6))
for x, y, z, r in ((1.5, 3.55, -1.35, .3), (2.35, 3.35, -.3, .36), (2.5, 3.2, .9, .28)): both(c, 'body', ball((x, y, z), (r, r * .5, r), AQUA, rot(0, 0, -28), 2), 'g')
both(c, 'body', tube([(.2, 2.15, -2.6), (.75, 2.0, -2.85), (.7, 1.5, -2.9)], [.26, .24, .05], tip, 6, 6)); c.add('body', tube([(-.75, 2.62, -2.68), (0, 2.45, -2.78), (.75, 2.62, -2.68)], [.03, .1, .03], '#5a1030', 6, 8))
c.add2('eye', tube([(.8, 3.1, -2.1), (.95, 3.8, -2.45), (1.0, 4.25, -2.6)], [.3, .23, .3], limb, 8, 6)); c.add2('eye', ball((1.02, 4.55, -2.7), (.56, .58, .52), '#fffdf2', sub=2)); c.add2('eye', ball((.97, 4.5, -3.17), (.2, .34, .1), '#1a1038', None, 2)); c.add2('eye', ball((1.04, 4.68, -3.24), .09, '#ffffff', sub=1), 'g')
c.add2('eye', plate([(-.62, -.22), (.68, .32), (.5, .72), (-.1, .72), (-.6, .3)], .5, limb, rot(12, 0, 0), (1.04, 4.72, -2.98), .55))
def claw(k):
    e = Vector((2.5, 2.4, -1.5)); s = lambda v: tuple(e + (Vector(v) - e) * k)
    return ((tube([(2.4, 2.4, -1.4), s((3.6, 2.3, -2.3)), s((4.2, 3.2, -3.2))], [.62 * k, .6 * k, .6 * k], limb, 9, 7), 'arm'), (blob([ball(s((4.15, 3.95, -3.6)), (1.15 * k, 1.15 * k, .95 * k), limb), ball(s((4.6, 4.7, -3.8)), (.75 * k, .8 * k, .7 * k), limb)], .16, 380), 'arm'),
        (tube([s((4.75, 4.7, -3.8)), s((5.35, 5.9, -4.05)), s((4.55, 7.3, -4.4))], [.72 * k, .58 * k, .03], lambda p, n: mix(limb(p, n), tip(p, n), smooth(5.2, 6.3, p[1])), 9, 10, .8), 'arm'), (ring(.72 * k, .15 * k, gold, s((3.85, 2.85, -2.85)), rot(40, 0, -30), 16, 5), 'arm'),
        (tube([s((3.6, 4.4, -3.75)), s((3.05, 5.5, -4.0)), s((3.8, 6.75, -4.35))], [.5 * k, .44 * k, .03], lambda p, n: mix(limb(p, n), tip(p, n), smooth(5.0, 6.0, p[1])), 8, 9, .8), 'claw')) + tuple((ball(s(q), .16 * k, tip, sub=1), g) for q, g in (((4.75, 5.7, -4.05), 'arm'), ((3.55, 5.45, -4.05), 'claw')))
for sh, g in claw(1.02): c.add(g + 'R', sh)
for sh, g in claw(.8): c.add(g + 'L', mirror(sh))
for g, z0, z1, L in (('legA', -.4, -1.1, 5.1), ('legB', .8, 1.0, 5.5), ('legC', 1.8, 3.0, 4.9)):
    zm = (z0 + z1) / 2; c.add2(g, tube([(2.5, 2.4, z0), (3.7, 3.0, zm), (4.5, 2.5, z1 * .9)], [.5, .48, .4], limb, 8, 7)); c.add2(g, tube([(4.4, 2.6, z1 * .88), (L, 1.4, z1), (L + .15, .02, z1 * 1.1)], [.4, .3, .03], lambda p, n: mix(limb(p, n), tip(p, n), smooth(1.3, .5, p[1])), 7, 7)); c.add2(g, ball((4.45, 2.6, z1 * .89), .58, gold, sub=1))
H_ = (0, 0, .5)
c.add('house', lathe([(2.15, 3.4), (2.2, 3.85), (1.85, 3.95), (1.85, 4.25), (1.6, 4.32), (.02, 4.34)], pearl, 16, H_)); c.add('house', ring(2.12, .13, gold, (0, 3.9, .5), None, 24, 5)); c.add('house', ring(1.72, .09, gold, (0, 4.3, .5), None, 20, 5))
for x in (1.12, -1.12):
    for z in (1.12, -1.12): c.add('house', tube([(x, 4.2, z + .5), (x, 5.4, z + .5), (x, 6.5, z + .5)], [.19, .16, .19], '#d8324a', 7, 3, up=(0, 0, 1))); c.add('house', ball((x, 6.38, z + .5), (.27, .16, .27), gold, sub=1)); c.add('house', ball((x, 4.4, z + .5), (.28, .15, .28), gold, sub=1))
c.add('house', eaves((0, 6.42, .5), 1.95, 1.15, .62, tile)); c.add('house', box((0, 7.25, .5), (1.0, .5, 1.0), '#d8324a')); c.add('house', eaves((0, 7.4, .5), 1.05, .8, .4, tile, 4))
for x in (1, -1):
    for z in (1, -1): c.add('house', tube([(x * .4, 7.3, z * .4 + .5), (x * 1.2, 6.58, z * 1.2 + .5), (x * 2.02, 6.85, z * 2.02 + .5), (x * 2.3, 7.35, z * 2.3 + .5)], [.1, .11, .12, .02], gold, 6, 9)); c.add('house', ball((x * 2.05, 6.55, z * 2.05 + .5), .19, PEARL, sub=1), 'g')
c.add('house', lathe([(.2, 8.05), (.3, 8.2), (.12, 8.35), (.02, 8.4)], gold, 8, H_)); c.add('house', ball((0, 8.6, .5), .28, PEARL, sub=2), 'g')
c.add('pearl', ball((0, 5.35, .5), .92, PEARL, sub=2), 'g'); c.add('house', lathe([(.75, 4.3), (.95, 4.55), (.6, 4.62), (.02, 4.6)], gold, 10, H_))
coral(c, 'body', (2.35, 3.0, 1.7), 1.0, '#ffb63d', .3); coral(c, 'body', (-2.3, 3.1, 1.2), .85, '#ffb63d', -.35); coral(c, 'body', (-1.5, 3.0, 2.4), .8, '#8f6bff', -.2); c.add('body', spike((.6, 3.0, 2.4), (.9, 4.0, 3.2), .45, '#8f6bff', (0, .1, 0), .8))
out['PearlCrab'] = c

def web(r0, r1, tips, color, notch=.8, bend=(0, 0, 0), th=.07, n=4, pleat=.1, hard=24):
    """A webbed fin: rays from the root line r0-r1 to the tips, with the skin between them cut back to `notch`."""
    r0, r1, bend = Vector(r0), Vector(r1), Vector(bend); T_ = [Vector(t) for t in tips]; N = len(T_); cols = []
    for i in range(2 * N - 1):
        u = i / (2 * N - 2); a = r0.lerp(r1, u); b = T_[i // 2] if i % 2 == 0 else a + ((T_[i // 2] + T_[i // 2 + 1]) / 2 - a) * notch; cols.append([a.lerp(b, s / n) + bend * (s / n) ** 2 for s in range(n + 1)])
    nor = (cols[0][n] - cols[0][0]).cross(cols[-1][n] - cols[0][0]); nor = nor.normalized() if nor.length > 1e-6 else Vector((1, 0, 0)); bm = bmesh.new(); F, K = [], []
    for i, c in enumerate(cols):
        h = lambda s: nor * ((pleat if i % 2 == 0 else 0) * min(1, 2.5 * (1 - s / n)) + th * (1 - .8 * s / n))
        F.append([bm.verts.new(B(q + h(s))) for s, q in enumerate(c)]); K.append([bm.verts.new(B(q - h(s))) for s, q in enumerate(c)])
    for i in range(len(cols) - 1):
        for s in range(n): bm.faces.new((F[i][s], F[i + 1][s], F[i + 1][s + 1], F[i][s + 1])); bm.faces.new((K[i][s], K[i][s + 1], K[i + 1][s + 1], K[i + 1][s]))
        for s in (0, n): bm.faces.new((F[i][s], K[i][s], K[i + 1][s], F[i + 1][s]))
    for i in (0, -1):
        for s in range(n): bm.faces.new((F[i][s], F[i][s + 1], K[i][s + 1], K[i][s]))
    bmesh.ops.triangulate(bm, faces=bm.faces); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return Shape(bm, color, hard)
def fade(at, d0, d1, a, b): at = Vector(at); a, b = rgb(a), rgb(b); return lambda p, n: mix(a, b, smooth(d0, d1, (Vector(p) - at).length))

# ------------------------------------------------------------------ Lantern Fish: the angler that lights the palace road
l = Asset('LanternFish').seg('body', (0, 4.9, .6)).seg('jaw', (0, 4.1, -.3), 'body').seg('tailA', (0, 5.0, 3.4), 'body').seg('tailB', (0, 5.1, 5.3), 'tailA').seg('sail', (0, 7.4, .6), 'body').seg('rod', (0, 7.6, -1.4), 'body').seg('lamp', (0, 10.7, -5.6), 'rod').seg('fry', (0, 8.9, -5.6), 'lamp').seg2('fin', (2.6, 4.3, .5), 'body').seg2('foot', (1.4, 2.6, 1.0), 'body')
sk = lambda p, n: mix(mix(mix(rgb('#5426b4'), rgb('#b562ff'), .5 + .5 * n[1] + .1 * n[0]), rgb('#ff6fae'), .8 * smooth(5.2, 3.6, p[1] - .25 * abs(p[2]))), rgb('#ffd9b0'), .8 * smooth(-.35, -.9, n[1])); FIN = '#ff5f9e'; FINL = '#ffbf8a'; dark = two2('#1c0a36', '#3a1450')
l.add('body', blob([ball((0, 5.9, -.6), (2.75, 2.2, 2.7), sk), ball((0, 5.0, 1.3), (2.6, 2.5, 2.8), sk), ball((0, 4.9, 3.0), (1.5, 1.6, 1.5), sk), ball((1.7, 5.4, -1.2), (1.3, 1.2, 1.5), sk), ball((-1.7, 5.4, -1.2), (1.3, 1.2, 1.5), sk)], .24, 1100, soft=.3))
l.add('body', ball((0, 4.1, -1.0), (2.35, 1.2, 2.1), dark, sub=2)); l.add('body', tube([(2.75, 4.0, -.2), (2.55, 4.75, -2.0), (1.5, 5.0, -3.2), (0, 5.1, -3.65), (-1.5, 5.0, -3.2), (-2.55, 4.75, -2.0), (-2.75, 4.0, -.2)], [.3, .44, .46, .44, .46, .44, .3], sk, 8, 20))
l.add('jaw', blob([ball((0, 3.05, -1.5), (2.5, .95, 2.35), sk), ball((0, 2.9, .2), (2.1, 1.0, 1.6), sk), tube([(2.75, 3.8, -.4), (2.6, 3.45, -2.3), (1.5, 3.4, -3.8), (0, 3.4, -4.35), (-1.5, 3.4, -3.8), (-2.6, 3.45, -2.3), (-2.75, 3.8, -.4)], [.4, .52, .55, .55, .55, .52, .4], sk, 8, 18)], .2, 900, soft=.3)); l.add('jaw', ball((0, 3.75, -1.8), (1.0, .35, 1.6), '#ff4f8f', rot(-6, 0, 0), 2))
ivory = two2('#d9c9b8', '#fffdf0')
for a, L in ((-72, .8), (-50, 1.25), (-27, .9), (-8, 1.35), (13, .85), (34, 1.3), (56, .9)):
    q = math.radians(a); x, z = math.sin(q) * 2.45, -math.cos(q) * 3.9 - .1; l.add('jaw', tube([(x, 3.7, z), (x * 1.02, 3.75 + L * .55, z - .22), (x * .94, 3.75 + L, z - .05)], [.26, .19, .01], ivory, 6, 4))
for a, L in ((-60, .75), (-38, 1.0), (-17, .7), (3, .9), (24, .7), (45, 1.05), (66, .75)):
    q = math.radians(a); x, z = math.sin(q) * 2.3, -math.cos(q) * 3.25 - .1; l.add('body', tube([(x, 4.85, z), (x, 4.7 - L, z + .05)], [.22, .01], ivory, 6, 3))
for x, y, z, r in ((2.62, 5.1, .4, .24), (2.62, 5.15, 1.3, .27), (2.4, 5.2, 2.2, .24), (1.95, 5.2, 3.0, .2), (2.3, 6.4, .6, .16), (2.1, 6.6, 1.5, .18)): both(l, 'body', ball((x, y, z), (r * .6, r, r), AQUA, sub=1), 'g')
for sh, mt in ((ball((1.72, 6.65, -2.35), (.85, .9, .75), '#fffdf2', sub=2), 'm'), (ball((1.84, 6.55, -2.98), (.36, .54, .22), '#ffb52e', rot(0, -22, 0), 2), 'g'), (ball((1.86, 6.55, -3.12), (.15, .36, .14), '#160a30', rot(0, -22, 0), 2), 'm'), (plate([(-1.0, -.42), (1.0, .42), (.85, 1.0), (-.1, 1.1), (-.95, .5)], .8, sk, rot(16, -20, 0), (1.76, 6.98, -2.62), .55), 'm'), (spike((2.3, 7.3, -1.8), (3.3, 8.5, -.6), .4, FIN, (0, .2, 0), .5), 'm')): both(l, 'body', sh, mt)
l.add('rod', tube([(0, 7.4, -1.2), (0, 9.6, -1.0), (0, 11.2, -2.6), (0, 11.4, -4.6), (0, 10.75, -5.6)], [.42, .32, .24, .18, .1], lambda p, n: mix(sk(p, n), rgb('#ffcf4a'), smooth(9.2, 11, p[1])), 8, 16, up=(1, 0, 0))); l.add('rod', ring(.42, .12, gold, (0, 8.4, -1.06), None, 14, 5))
lm = (0, 0, -5.6); l.add('lamp', ring(.2, .07, gold, (0, 10.6, -5.6), rot(90, 0, 0), 10, 5))
l.add('lamp', lathe([(.02, 7.85), (.62, 7.9), (1.12, 8.35), (1.32, 8.9), (1.12, 9.45), (.62, 9.95), (.02, 10.0)], lambda p, n: mix(rgb('#ff5a1c'), rgb('#ffb030'), smooth(1.2, 0, abs(p[1] - 8.9))), 12, lm), 'g')
for h, r in ((8.35, 1.14), (8.9, 1.35), (9.45, 1.14)): l.add('lamp', ring(r, .06, '#c22238', (0, h, -5.6), None, 16, 4))
l.add('lamp', lathe([(.4, 10.45), (.5, 10.3), (.95, 9.95), (.85, 9.8), (.02, 9.8)], gold, 10, lm)); l.add('lamp', lathe([(.02, 7.95), (.75, 7.95), (.8, 7.8), (.4, 7.6), (.02, 7.6)], gold, 10, lm)); l.add('lamp', ball((0, 7.4, -5.6), .22, PEARL, sub=1), 'g'); l.add('lamp', tube([(0, 7.25, -5.6), (0, 6.7, -5.6), (0, 6.1, -5.6)], [.16, .2, .3], '#e0263c', 7, 3, up=(0, 0, 1)))
for i in range(3):
    a = i / 3 * math.tau; at = Vector((math.cos(a) * 2.15, 8.9 + .45 * math.sin(a * 2 + 1), -5.6 + math.sin(a) * 2.15)); f_ = Vector((math.sin(a), 0, -math.cos(a))); l.add('fry', tube([at + f_ * .42, at + f_ * .1, at - f_ * .3, at - f_ * .42], [.04, .19, .07, .05], AQUA, 6, 6), 'g'); l.add('fry', tube([at - f_ * .38, at - f_ * .6, at - f_ * .75], [.05, .2, .02], AQUA, 5, 3, .25, (1, 0, 0)), 'g')
l.add('sail', web((0, 7.6, -.3), (0, 6.3, 3.0), [(0, 9.6, .3), (0, 10.4, 1.7), (0, 9.9, 3.1), (0, 8.9, 4.2), (0, 7.6, 4.7)], fade((0, 7, 1.2), .6, 3.4, FIN, FINL), .78)); [l.add('sail', tube([(0, y0, z0), (0, y1, z1)], [.17, .03], '#8a2fd0', 5, 3)) for y0, z0, y1, z1 in ((7.6, -.2, 9.75, .35), (7.5, .6, 10.55, 1.75), (7.1, 1.4, 10.05, 3.2), (6.6, 2.2, 9.05, 4.3))]
l.add('tailA', tube([(0, 4.95, 3.0), (0, 5.0, 4.2), (0, 5.1, 5.5)], [1.4, 1.0, .72], sk, 10, 6)); l.add('tailA', ring(.92, .17, gold, (0, 5.05, 4.75), rot(90, 0, 0), 16, 5)); l.add('tailA', ball((0, 6.08, 4.75), .24, PEARL, sub=1), 'g')
for s_, k in ((1, 1), (-1, .85)): l.add('tailB', web((0, 5.1 + s_ * .55, 5.2), (0, 5.1, 5.7), [(0, 5.1 + s_ * 3.6 * k, 6.6), (0, 5.1 + s_ * 3.9 * k, 8.3), (0, 5.1 + s_ * 2.6 * k, 9.2), (0, 5.1 + s_ * 1.2 * k, 8.6), (0, 5.1, 7.6)], fade((0, 5.1, 5.4), .5, 4, FIN, FINL), .8, (.3 * s_, 0, 0)))
l.add2('fin', web((2.35, 5.0, .3), (2.35, 3.8, 1.1), [(4.9, 6.2, .8), (5.6, 5.2, 1.7), (5.5, 4.0, 2.5), (4.7, 3.0, 2.9), (3.6, 2.6, 2.7)], fade((2.4, 4.4, .7), .5, 3.4, FIN, FINL), .8, (0, -.2, .4))); l.add2('foot', web((1.3, 2.6, .5), (1.2, 2.6, 1.6), [(2.0, 1.0, .6), (2.2, .9, 1.7), (1.9, 1.3, 2.7)], fade((1.3, 2.5, 1), .3, 1.9, FIN, FINL), .8))
out['LanternFish'] = l

# ------------------------------------------------------------------ Sea Horse: the palace's war steed, its tail wound around a great pearl
h = Asset('SeaHorse').seg('body', (0, 6.8, 0)).seg('neck', (0, 8.9, .3), 'body').seg('head', (0, 10.9, -.4), 'neck').seg('tailA', (0, 5.2, .2), 'body').seg('tailB', (0, 3.5, 1.2), 'tailA').seg('pearl', (0, 2.35, -.95), 'tailB').seg('sail', (0, 6.6, 1.4), 'body').seg2('wing', (1.35, 7.7, .1), 'body').seg2('ear', (.9, 11.2, .1), 'head')
sea = lambda p, n: mix(rgb('#0d9a92'), rgb('#9effd4'), .5 + .5 * n[1] + .1 * n[0] - .1 * n[2]); belly = lambda p, n: mix(rgb('#e8b98c'), rgb('#fff6e0'), .5 + .5 * math.sin(p[1] * 7)); X = (1, 0, 0)
def hoops(a, seg, pts, radii, ks, color, thick=.13, thorn=0.0, sx=1.0):
    P_ = catmull(pts, 60)
    for k in ks:
        i = max(1, min(59, int(k * 60))); t = (P_[i + 1] - P_[i - 1]).normalized(); m = Matrix(((1, 0, 0), (0, t.y, -t.z), (0, t.z, t.y))); m = m if t.y >= 0 else m @ rot(180, 0, 0); r = lerp_list(radii, k); q = ring(r * 1.0, thick, color, (0, 0, 0), None, 16, 5)
        for v in q.bm.verts: w_ = Vector(R(v.co)); w_.x *= sx; v.co = B(P_[i] + m @ w_)
        a.add(seg, q)
        if thorn:
            for ang in (0, 180): d = m @ Vector((math.cos(math.radians(ang)) * sx, 0, 0)); a.add(seg, spike(P_[i] + d * r * .95, P_[i] + d * (r + thorn) + Vector((0, .25 * thorn, 0)), .24 * thorn / .6, gold, (0, 0, 0), .8, 5, 3))
trunk = [(0, 9.1, .35), (0, 8.2, -.15), (0, 7.0, -.35), (0, 5.8, -.1), (0, 4.9, .35)]; tr_ = [1.25, 1.65, 1.85, 1.6, 1.25]
h.add('body', blob([tube(trunk, tr_, sea, 14, 14, .88, X), ball((0, 8.0, -.45), (1.45, 1.4, 1.45), sea)], .2, 900)); h.add('body', tube([(0, 9.0, -.75), (0, 8.1, -1.6), (0, 7.0, -1.95), (0, 5.8, -1.45), (0, 4.9, -.65)], [.5, .95, 1.1, .9, .5], belly, 12, 30, .5, (0, 0, 1)))
hoops(h, 'body', trunk, tr_, (.36, .58, .8), sea, .15, .75, .9)
for y, z, x in ((8.25, .15, 1.5), (7.2, .3, 1.62), (6.2, .35, 1.42)): both(h, 'body', ball((x, y, z), (.12, .24, .2), AQUA, sub=1), 'g')
h.add('body', plate([(0, -1.25), (.75, -.5), (1.35, .45), (.75, .35), (0, .75), (-.75, .35), (-1.35, .45), (-.75, -.5)], .34, gold, rot(-14, 0, 0), (0, 8.25, -2.3), .5)); h.add('body', ball((0, 8.2, -2.55), (.36, .44, .2), AQUA, sub=2), 'g'); h.add('body', ring(1.4, .2, gold, (0, 9.0, .2), rot(-24, 0, 0), 20, 5))
nk = [(0, 8.7, .3), (0, 9.8, .45), (0, 10.9, -.05)]; h.add('neck', tube(nk, [1.32, 1.02, .95], sea, 12, 8, .9, X)); h.add('neck', tube([(0, 8.9, -.7), (0, 9.8, -.42), (0, 10.5, -.75)], [.62, .55, .3], belly, 9, 9, .5, (0, 0, 1))); hoops(h, 'neck', nk, [1.32, 1.02, .95], (.5,), sea, .13, 0, .9)
h.add('neck', web((0, 11.6, .35), (0, 8.9, 1.2), [(0, 12.7, 2.0), (0, 11.9, 2.9), (0, 10.8, 3.1), (0, 9.7, 3.3), (0, 8.5, 3.0)], fade((0, 10.3, .8), .4, 2.6, FIN, FINL), .74))
for y0, z0, y1, z1 in ((11.2, .5, 12.1, 2.75), (10.4, .8, 10.95, 3.0), (9.6, 1.0, 9.8, 3.2)): h.add('neck', tube([(0, y0, z0), (0, y1, z1)], [.17, .03], '#d8326e', 5, 3))
h.add('head', blob([ball((0, 11.2, -.75), (1.12, 1.15, 1.35), sea), ball((0, 10.7, -1.3), (.95, .8, 1.0), sea), tube([(0, 10.8, -1.6), (0, 10.35, -2.9), (0, 10.0, -4.1)], [.78, .5, .46], sea, 10, 7, 1, X), ball((0, 9.95, -4.2), (.62, .6, .42), sea)], .13, 900, soft=.2)); h.add('head', ball((0, 9.88, -4.58), (.3, .24, .1), '#5a1030', rot(-16, 0, 0), 2))
hoops(h, 'head', [(0, 10.8, -1.6), (0, 10.35, -2.9), (0, 10.0, -4.1)], [.8, .53, .48], (.42,), gold, .1); both(h, 'head', tube([(.52, 10.45, -2.7), (.98, 10.75, -1.6), (1.02, 11.3, -.4)], [.08, .1, .08], gold, 5, 8))
for sh, mt in ((ball((.86, 11.45, -1.52), (.42, .52, .46), '#fffdf2', sub=2), 'm'), (ball((1.02, 11.42, -1.82), (.2, .34, .18), '#ff5f9e', rot(0, -30, 0), 2), 'g'), (ball((1.07, 11.42, -1.94), (.09, .23, .1), '#1a1038', rot(0, -30, 0), 1), 'm'), (plate([(-.62, -.26), (.62, .3), (.5, .66), (-.1, .68), (-.6, .28)], .5, sea, rot(14, -28, 0), (.9, 11.68, -1.68), .55), 'm'), (ball((.98, 10.75, -.9), (.18, .3, .3), AQUA, sub=1), 'g')): both(h, 'head', sh, mt)
h.add('head', ring(.82, .17, gold, (0, 12.05, -.55), rot(-10, 0, 0), 16, 5)); h.add('head', ball((0, 12.0, -1.42), .2, PEARL, sub=1), 'g')
h.add('head', plate([(-.32, 0), (.32, 0), (.52, .55), (.2, .8), (0, 1.55), (-.2, .8), (-.52, .55)], .34, gold, rot(-10, 0, 0), (0, 12.05, -1.2), .5)); both(h, 'head', tube([(.5, 11.95, -.4), (1.05, 12.6, -.1), (1.0, 13.3, .3)], [.19, .15, .03], gold, 6, 6)); both(h, 'head', tube([(.85, 12.35, -.2), (1.45, 12.75, -.1), (1.7, 13.1, .1)], [.12, .1, .03], gold, 5, 5))
h.add2('ear', web((.85, 11.7, -.1), (.95, 10.7, .1), [(2.0, 12.7, .9), (2.5, 11.8, 1.2), (2.2, 10.9, 1.1)], fade((.9, 11.2, 0), .3, 1.7, FIN, FINL), .75, n=3))
ta = [(0, 5.3, .15), (0, 4.4, .75), (0, 3.3, 1.2)]; h.add('tailA', tube(ta, [1.42, 1.1, .82], sea, 12, 8, .9, X)); h.add('tailA', tube([(0, 5.2, -.8), (0, 4.3, -.05), (0, 3.4, .55)], [.62, .5, .3], belly, 9, 9, .5, (0, 0, 1))); hoops(h, 'tailA', ta, [1.42, 1.1, .82], (.3, .72), sea, .13, .55, .9)
cx, cy = 2.35, -.95; tb = [(0, 3.5, 1.15)] + [(0, cx + math.sin(math.radians(a)) * r_, cy + math.cos(math.radians(a)) * r_) for a, r_ in ((5, 1.85), (-35, 1.7), (-75, 1.55), (-120, 1.45), (-165, 1.35), (-210, 1.25), (-250, 1.2), (-290, 1.25))]
tr2 = [.84, .7, .6, .5, .42, .36, .3, .22, .06]; h.add('tailB', tube(tb, tr2, sea, 10, 34, 1, X)); hoops(h, 'tailB', tb, tr2, (.12, .24, .36, .48, .6, .72), gold, .07)
h.add('pearl', ball((0, cx, cy), 1.0, PEARL, sub=3), 'g')
h.add('sail', web((0, 7.7, 1.2), (0, 5.4, 1.4), [(0, 8.6, 3.0), (0, 7.8, 3.9), (0, 6.6, 4.1), (0, 5.4, 3.7), (0, 4.6, 2.9)], fade((0, 6.6, 1.3), .4, 2.7, FIN, FINL), .78))
h.add2('wing', web((1.3, 8.5, .1), (1.35, 6.9, .4), [(3.6, 11.0, 1.4), (5.1, 10.3, 1.9), (5.9, 8.9, 2.3), (5.7, 7.4, 2.5), (4.7, 6.1, 2.4), (3.3, 5.5, 2.0)], fade((1.3, 7.7, .2), .6, 4.4, FIN, FINL), .8, (0, -.2, -.5), .09)); h.add2('wing', tube([(1.3, 8.5, 0), (2.7, 9.9, .6), (3.7, 11.1, 1.05)], [.3, .22, .04], gold, 6, 7)); h.add2('wing', ball((1.45, 7.8, .1), (.5, .85, .55), gold, sub=2)); h.add2('wing', ball((1.85, 7.8, -.1), (.2, .36, .26), AQUA, sub=1), 'g')
at = Vector((0, 10.9, -.4))
for g in ('head', 'earR', 'earL'):
    h.segs[g]['pivot'] = tuple(at + (Vector(h.segs[g]['pivot']) - at) * 1.17)
    for shapes in h.segs[g]['mats'].values():
        for i, q in enumerate(shapes):
            for v in q.bm.verts: v.co = B(at + (Vector(R(v.co)) - at) * 1.17)
            shapes[i] = Shape(q.bm, lambda p, n, c=q.color: c(tuple(at + (Vector(p) - at) / 1.17), n), q.hard)
out['SeaHorse'] = h

names = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
look = 'look' in names; names = [q for q in names if q != 'look'] or list(out)
H = dict(PearlCrab=8.6, LanternFish=11, SeaHorse=13)
for q in names:
    fresh(); a = out[q].bake()
    if not look: a.export()
    P = np.concatenate([m_['V'] for m_ in a.meshes]); print(q, a.tris(), 'tris', len(a.meshes), 'meshes; low', P.min(0).round(1), 'high', P.max(0).round(1)); hh = H[q]
    for path, cam in ((f'assets/preview/{q}.png', (.85, .8, -1.8)), (f'.tmp/{q}_side.png', (2.1, .6, -.25)), (f'.tmp/{q}_back.png', (-.9, .9, 1.8))):
        fresh(); a.to_scene(); render(ROOT / path, tuple(v * hh for v in cam), (0, hh * .46, 0), lens=48, size=(900, 900), bg=(.03, .12, .24))
