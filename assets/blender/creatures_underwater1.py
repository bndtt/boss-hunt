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
        (tube([s((4.75, 4.7, -3.8)), s((5.35, 5.9, -4.05)), s((4.55, 7.3, -4.4))], [.72 * k, .58 * k, .03], lambda p, n: mix(limb(p, n), tip(p, n), smooth(5.2, 6.3, p[1])), 9, 10, .8), 'arm'), (ring(.62 * k, .15 * k, gold, s((3.85, 2.85, -2.85)), rot(40, 0, -30), 16, 5), 'arm'),
        (tube([s((3.6, 4.4, -3.75)), s((3.05, 5.5, -4.0)), s((3.8, 6.75, -4.35))], [.5 * k, .44 * k, .03], lambda p, n: mix(limb(p, n), tip(p, n), smooth(5.0, 6.0, p[1])), 8, 9, .8), 'claw')) + tuple((ball(s(q), .16 * k, tip, sub=1), g) for q, g in (((4.75, 5.7, -4.05), 'arm'), ((3.55, 5.45, -4.05), 'claw')))
for sh, g in claw(1.02): c.add(g + 'R', sh)
for sh, g in claw(.8): c.add(g + 'L', mirror(sh))
for g, z0, z1, L in (('legA', -.4, -1.1, 5.1), ('legB', .8, 1.0, 5.5), ('legC', 1.8, 3.0, 4.9)):
    zm = (z0 + z1) / 2; c.add2(g, tube([(2.5, 2.4, z0), (3.7, 3.0, zm), (4.5, 2.5, z1 * .9)], [.5, .48, .4], limb, 8, 7)); c.add2(g, tube([(4.4, 2.6, z1 * .88), (L, 1.4, z1), (L + .15, .02, z1 * 1.1)], [.4, .3, .03], lambda p, n: mix(limb(p, n), tip(p, n), smooth(1.3, .5, p[1])), 7, 7)); c.add2(g, ball((4.45, 2.6, z1 * .89), .5, gold, sub=1))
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

names = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
look = 'look' in names; names = [q for q in names if q != 'look'] or list(out)
H = dict(PearlCrab=8.6, LanternFish=11, SeaHorse=13)
for q in names:
    fresh(); a = out[q].bake()
    if not look: a.export()
    P = np.concatenate([m_['V'] for m_ in a.meshes]); print(q, a.tris(), 'tris', len(a.meshes), 'meshes; low', P.min(0).round(1), 'high', P.max(0).round(1)); hh = H[q]
    for path, cam in ((f'assets/preview/{q}.png', (.85, .8, -1.8)), (f'.tmp/{q}_side.png', (2.1, .6, -.25)), (f'.tmp/{q}_back.png', (-.9, .9, 1.8))):
        fresh(); a.to_scene(); render(ROOT / path, tuple(v * hh for v in cam), (0, hh * .46, 0), lens=48, size=(900, 900), bg=(.03, .12, .24))
