"""The Desert's creatures. Same rules as creatures.py.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_desert.py [-- Scarab Cobra]
   With "look" as the first name, only pictures are made and no game file is touched."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'creatures.py').read_text(); exec(compile(_src[:_src.index('out = {}')], 'creatures.py', 'exec'))
out = {}
def half(sh):
    """Keeps the x > 0 side and closes the cut."""
    bm = sh.bm.copy(); g = list(bm.verts) + list(bm.edges) + list(bm.faces)
    r = bmesh.ops.bisect_plane(bm, geom=g, plane_co=(.03, 0, 0), plane_no=(1, 0, 0), clear_inner=True)
    bmesh.ops.holes_fill(bm, edges=[e for e in r['geom_cut'] if isinstance(e, bmesh.types.BMEdge)], sides=0); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return Shape(bm, sh.color, sh.hard)
def both(a, seg, sh, mat='m'): a.add(seg, sh, mat); a.add(seg, mirror(sh), mat)
lapis, lapis2, turq, sandc = two2('#122a86', '#3f7bff'), two2('#0d1c5c', '#2b57d0'), two2('#0b8f94', '#5ff5e0'), two2('#b9823f', '#ffe3a1')
night = two2('#15132e', '#3f3a78')

# ------------------------------------------------------------------ Scarab: carries its own little sun
s = Asset('Scarab').seg('body', (0, 2.2, 0)).seg('head', (0, 2.6, -2.2), 'body').seg('sun', (0, 5.9, -1.7), 'body').seg2('shell', (.2, 3.9, -.9), 'body').seg2('legA', (1.6, 1.9, -1.4), 'body').seg2('legB', (1.9, 1.9, .3), 'body').seg2('legC', (1.7, 1.9, 1.8), 'body')
s.add('body', ball((0, 2.3, .3), (2.0, 1.25, 2.7), night)); s.add('body', ball((0, 2.95, -1.75), (1.95, 1.4, 1.15), lapis2)); s.add('body', ring(1.86, .16, gold, (0, 2.95, -1.05), rot(84, 0, 0), 26, 6))
s.add('body', ball((0, 2.9, .9), (1.0, 1.0, 1.7), '#8dfff0', sub=2), 'g')
sh = half(ball((0, 2.75, .75), (2.35, 1.85, 2.75), lapis, sub=3)); s.add2('shell', sh)
def on(u, v, k=1.02): return (math.sin(u) * 2.35 * k * math.cos(v), 2.75 + math.cos(u) * 1.85 * k * math.cos(v), .75 + math.sin(v) * 2.75 * k)
for u in (.03, .55, 1.05): s.add2('shell', tube([on(u, v) for v in (-.62, -.2, .3, .8, 1.25)], [.09, .11, .11, .09, .03], gold, 5, 14))
s.add2('shell', tube([on(1.62, v) for v in (-.75, -.3, .3, .8, 1.35)], [.14, .17, .17, .14, .05], gold, 6, 14))
for v in (-.15, .45): s.add2('shell', ball(on(.8, v, 1.0), (.2, .14, .2), '#5ff5e0', sub=2), 'g')
s.add('head', ball((0, 2.45, -2.95), (1.15, .85, .85), night)); 
for i in range(5): a = (i - 2) * .42; s.add('head', spike((math.sin(a) * .8, 2.35, -3.1 - math.cos(a) * .4), (math.sin(a) * 1.6, 2.2 + .1 * (i == 2), -3.4 - math.cos(a) * 1.0), .3, gold, (0, .1, 0), .5))
for k in (1, -1):
    e = eye(.55, 2.92, -3.62, .85, .66, 14, '#8dfff0', -22); s.add('head', e if k > 0 else mirror(e), 'g')
both(s, 'body', tube([(.75, 3.9, -2.0), (1.65, 4.75, -2.3), (1.75, 5.9, -2.1), (1.15, 6.9, -1.7)], [.34, .3, .22, .02], gold, 8, 12))
s.add('sun', ball((0, 5.9, -1.8), .98, '#ffdf6a', hard=20, sub=2), 'g'); s.add('sun', ring(1.28, .1, gold, (0, 5.9, -1.8), rot(78, 0, 0), 26, 5))
for i in range(8): a = i / 8 * math.tau; s.add('sun', spike((math.cos(a) * 1.3, 5.9 + math.sin(a) * 1.3, -1.8), (math.cos(a) * 1.85, 5.9 + math.sin(a) * 1.85, -1.8), .16, '#ffb52e', (0, 0, 0), .5, 5, 3, (0, 0, 1)), 'g')
for n, z0, z1, z2 in (('A', -1.4, -2.3, -3.1), ('B', .3, .3, .4), ('C', 1.8, 2.8, 3.7)):
    s.add2('leg' + n, tube([(1.5, 1.9, z0), (2.9, 2.6, z1), (3.25, 1.3, (z1 + z2) / 2), (3.7, .08, z2)], [.32, .3, .2, .05], night, 7, 12)); s.add2('leg' + n, ball((2.9, 2.6, z1), (.38, .38, .38), gold, sub=2)); s.add2('leg' + n, spike((3.1, 1.9, (z0 + z1) / 2 + (z1 - z0) * .5), (3.75, 2.2, z1), .12, gold))
out['Scarab'] = s

# ------------------------------------------------------------------ Scorpion
c = Asset('Scorpion').seg('body', (0, 1.9, 0)).seg('tailA', (0, 2.4, 2.6), 'body').seg('tailB', (0, 6.0, 5.0), 'tailA').seg('sting', (0, 8.7, 2.2), 'tailB').seg2('arm', (1.3, 1.9, -2.1), 'body').seg2('claw', (3.4, 2.3, -4.1), 'arm').seg2('legA', (1.4, 1.7, -.6), 'body').seg2('legB', (1.4, 1.7, .6), 'body')
ter = lambda p, n: mix(mix(rgb('#5a1420'), rgb('#e0603c'), .5 + .5 * n[1]), rgb('#ffc46a'), .7 * smooth(.75, 1, n[1])); ter2 = two2('#3a0f1f', '#a83a34'); am = '#ffc23c'
for i, (z, w_, y) in enumerate(((-2.3, 1.45, 1.95), (-1.2, 1.85, 2.05), (0, 2.0, 2.1), (1.15, 1.8, 2.15), (2.15, 1.4, 2.2))):
    c.add('body', ball((0, y, z), (w_, 1.0, .95), ter)); c.add('body', spike((0, y + .8, z - .2), (0, y + 1.45, z + .85), .34, gold, (0, .15, 0), .6))
c.add('body', ball((0, 1.45, 0), (1.5, .8, 2.7), ter2)); c.add('body', ball((0, 2.0, -3.05), (1.05, .72, .6), ter2))
for k in (1, -1): e = eye(.5, 2.45, -3.35, .8, .6, 16, '#ffe07a', -20); c.add('body', e if k > 0 else mirror(e), 'g')
both(c, 'body', spike((.35, 1.7, -3.4), (.5, 1.3, -4.1), .2, gold, (.12, 0, 0)))
P = [(0, 2.5, 2.9), (0, 3.6, 4.2), (0, 5.0, 4.95), (0, 6.5, 4.95), (0, 7.8, 4.2), (0, 8.6, 3.0)]
for i, q in enumerate(P):
    sg = 'tailA' if i < 3 else 'tailB'; r = .92 - i * .06; c.add(sg, ball(q, (r, r * .92, r), ter)); a = i / 5 * 2.6; c.add(sg, spike((0, q[1] + math.sin(a) * .3 + .3, q[2] + .5), (0, q[1] + 1.05 * math.cos(a * .55), q[2] + 1.35 * math.cos(a) + .25), .26, gold, (0, 0, .1), .6))
    if i: b0 = P[i - 1]; c.add(sg, ring(.62, .12, am, tuple((x + y) / 2 for x, y in zip(q, b0)), rot(-60 - i * 28, 0, 0), 14, 5), 'g')
c.add('sting', ball((0, 8.75, 1.7), (.85, .8, 1.05), ter)); c.add('sting', tube([(0, 8.9, 1.0), (0, 9.0, .1), (0, 8.4, -.8), (0, 7.4, -1.1)], [.5, .4, .24, .01], am, 8, 10), 'g'); c.add('sting', ring(.62, .13, gold, (0, 8.85, .95), rot(80, 0, 0), 16, 5))
c.add2('arm', tube([(1.2, 1.9, -2.0), (2.6, 2.5, -2.5), (3.4, 2.3, -4.1)], [.5, .48, .4], ter2, 8, 8)); c.add2('arm', ball((2.6, 2.5, -2.55), (.62, .58, .62), gold, sub=2))
c.add2('claw', blob([ball((3.5, 2.35, -4.8), (1.05, .8, 1.15), ter), ball((3.9, 2.35, -5.5), (.7, .6, .8), ter)], .14, 320)); c.add2('claw', tube([(4.15, 2.4, -5.5), (4.5, 2.5, -6.6), (3.9, 2.4, -7.6), (3.15, 2.35, -7.9)], [.58, .52, .32, .01], ter, 8, 10, .75)); c.add2('claw', tube([(2.95, 2.3, -5.3), (2.5, 2.3, -6.3), (2.65, 2.3, -7.1), (3.05, 2.3, -7.4)], [.42, .36, .22, .01], gold, 7, 9, .75))
for g_, zs in (('legA', (-1.3, .9)), ('legB', (-.2, 1.9))):
    for z in zs: f = z * 1.35; c.add2(g_, tube([(1.4, 1.75, z), (2.9, 3.0, f), (3.7, 1.6, f * 1.1), (4.3, .06, f * 1.25)], [.28, .27, .19, .04], ter2, 6, 10)); c.add2(g_, ball((2.9, 3.0, f), (.32, .32, .32), gold, sub=1))
out['Scorpion'] = c

# ------------------------------------------------------------------ Cobra
o = Asset('Cobra').seg('coil', (0, .9, 0)).seg('neck', (0, 2.4, 1.1), 'coil').seg('head', (0, 8.0, .1), 'neck').seg('jaw', (0, 9.35, -.9), 'head')
sc = lambda p, n: mix(rgb('#0c5a63'), rgb('#36d3bd'), .5 + .5 * n[1] + .12 * math.sin(p[1] * 7 + p[0] * 3)); bel = lambda p, n: mix(rgb('#d99b45'), rgb('#ffedb8'), .5 + .3 * math.sin(p[1] * 9))
sp = [(math.cos(t) * r, y, math.sin(t) * r) for t, r, y in ((math.radians(-60 + i * 45), 3.5 - i * .125, .85 + (0 if i < 8 else (i - 8) * .26)) for i in range(16))]
o.add('coil', tube(sp + [(0, 2.5, 1.4)], [.12, .55, .8, .9, .95, .98, 1, 1, 1, 1, 1, 1, 1, 1, .98, .95, .95], sc, 11, 84)); 
for i in range(3, 15, 2): o.add('coil', ball((sp[i][0] * 1.12, sp[i][1] + .42, sp[i][2] * 1.12), (.42, .42, .42), gold, sub=1, hard=15))
o.add('neck', tube([(0, 1.5, 1.9), (0, 2.6, 2.3), (0, 4.0, 1.9), (0, 5.6, 1.2), (0, 7.4, .6)], [1.0, 1.12, 1.18, 1.1, .8], sc, 13, 16))
o.add('neck', tube([(0, 2.0, 1.0), (0, 2.9, 1.25), (0, 4.0, .92), (0, 5.4, .3)], [.5, .8, .85, .8], bel, 9, 14, .5, (0, 0, 1)))
def wide(y): return 2.75 * math.sin(max(0, min(1, (y - 3.9) / 6.3)) ** .72 * math.pi) ** .62 if 3.9 < y < 10.2 else 0
hood = lambda p, n: mix(sc(p, n), mix(rgb('#c07f30'), rgb('#ffefbf'), .5 + .5 * math.sin(p[1] * 6.2)), smooth(-.05, -.4, n[2]) * smooth(0, .35, wide(p[1]) - .42 - abs(p[0])))
o.add('head', blob([ball((0, 8.1, .35), (2.75, 1.75, .5), hood), ball((0, 6.8, .5), (2.35, 1.9, .55), hood), ball((0, 5.4, .8), (1.55, 1.6, .7), hood), ball((0, 9.2, .1), (1.5, 1.0, .75), hood)], .15, 1100, soft=.2))
both(o, 'head', tube([(.7, 9.95, .3), (2.1, 9.35, .42), (2.86, 8.1, .42), (2.5, 6.6, .55), (1.6, 5.1, .8), (.95, 4.0, 1.0)], [.05, .15, .19, .17, .13, .04], gold, 6, 22))
for k in (1, -1):
    for r, col, mt in ((.78, '#1a2f8f', 'm'), (.52, '#ffcf4a', 'm'), (.28, '#8dfff0', 'g')): q = ball((1.32, 7.75, -.2 - (1 - r) * .16), (r * 1.12, r * 1.4, .16), col, rot(0, -8, -14), 3); o.add('head', q if k > 0 else mirror(q), mt)
o.add('head', blob([ball((0, 9.7, -.75), (1.15, .82, 1.25), sc), tube([(0, 9.65, -1.4), (0, 9.5, -2.3), (0, 9.42, -2.75)], [.92, .68, .42], sc, 10, 5, .7), ball((.72, 9.95, -1.2), (.42, .34, .6), sc), ball((-.72, 9.95, -1.2), (.42, .34, .6), sc)], .13, 700, soft=.2))
for k in (1, -1):
    e = eye(.7, 9.92, -1.92, .85, .6, 16, '#ffe36a', -38); o.add('head', e if k > 0 else mirror(e), 'g')
    q = tube([(.4, 9.2, -2.35), (.42, 8.75, -2.5), (.38, 8.25, -2.35)], [.13, .1, .01], '#fffbe8', 6, 5); o.add('head', q if k > 0 else mirror(q))
o.add('head', ring(.62, .13, gold, (0, 10.55, -.75), rot(12, 0, 0), 18, 5)); o.add('head', tube([(0, 10.4, -1.2), (0, 11.0, -1.5), (0, 11.5, -1.25)], [.2, .2, .1], gold, 7, 6)); o.add('head', ball((0, 11.75, -1.2), (.42, .42, .14), '#ff5a3c', sub=2), 'g')
o.add('jaw', tube([(0, 9.15, -.8), (0, 8.75, -1.6), (0, 8.65, -2.3)], [.62, .52, .26], bel, 9, 6, .5)); o.add('jaw', tube([(0, 9.0, -1.4), (0, 8.95, -2.6), (.0, 8.6, -3.3)], [.14, .1, .05], '#ff3b5c', 5, 7, .4))
for k in (.28, -.28): o.add('jaw', tube([(0, 8.62, -3.25), (k, 8.45, -3.75), (k * 1.3, 8.55, -4.0)], [.06, .05, .01], '#ff3b5c', 4, 4))
out['Cobra'] = o

# ------------------------------------------------------------------ Jackal Guard
j = Asset('JackalGuard').seg('hips', (0, 6.0, 0)).seg('torso', (0, 6.5, 0), 'hips').seg('head', (0, 10.0, -.2), 'torso').seg2('arm', (2.15, 9.3, 0), 'torso').seg2('fore', (3.0, 7.1, 0), 'arm').seg2('leg', (.95, 5.7, 0), 'hips').seg2('shin', (1.15, 3.2, -.15), 'leg')
fur = lambda p, n: mix(rgb('#1a1838'), rgb('#4b4590'), .5 + .5 * n[1] + .2 * n[0]); lin = lambda p, n: mix(rgb('#d9b27a'), rgb('#fff6dd'), .5 + .3 * math.sin(math.atan2(p[0], -p[2]) * 16) + .2 * n[1])
j.add('torso', blob([ball((.85, 8.75, -.45), (1.05, .85, .75), fur), ball((-.85, 8.75, -.45), (1.05, .85, .75), fur), ball((0, 8.9, .2), (1.95, 1.15, 1.0), fur), ball((0, 7.2, 0), (1.2, 1.35, .85), fur), ball((1.8, 9.4, .05), (.75, .7, .75), fur), ball((-1.8, 9.4, .05), (.75, .7, .75), fur), tube([(0, 9.4, .1), (0, 10.4, -.2)], [.8, .65], fur, 9, 4)], .17, 1000))
for i, (r, col) in enumerate(((1.0, gold), (1.45, lapis), (1.88, gold))): j.add('torso', ring(r, .22, col, (0, 9.85 - i * .22, -.08), rot(-8, 0, 0), 26, 6, squash=.8))
for i in range(9): a = (i - 4) * .3; j.add('torso', ball((math.sin(a) * 2.0, 9.15 - .28 * math.cos(a), -math.cos(a) * 1.75 - .1), (.2, .3, .14), '#5ff5e0', sub=1), 'g')
j.add('hips', ring(1.22, .3, gold, (0, 6.15, 0), None, 24, 6)); j.add('hips', lathe([(1.2, .1), (1.5, -.7), (1.85, -1.7), (2.05, -2.3), (1.7, -2.3), (1.1, -.6)], lin, 24, (0, 6.1, 0))); j.add('hips', plate([(-.5, 0), (.5, 0), (.62, -2.6), (0, -3.1), (-.62, -2.6)], .16, lapis, rot(-13, 0, 0), (0, 6.0, -1.35), .5)); j.add('hips', ball((0, 6.12, -1.42), (.42, .42, .2), '#5ff5e0', sub=2), 'g')
j.add('head', blob([ball((0, 11.0, -.55), (.98, .95, 1.05), fur), tube([(0, 10.85, -1.2), (0, 10.6, -2.3), (0, 10.5, -3.1)], [.72, .46, .3], fur, 10, 6, .9), ball((0, 10.2, -.2), (.75, .7, .8), fur)], .12, 800)); j.add('head', ball((0, 10.62, -3.25), (.2, .16, .16), '#0c0a1c', sub=2))
for k in (1, -1):
    for q, mt in ((plate([(-.42, 0), (.46, 0), (.4, 1.2), (.12, 2.7), (-.3, 1.3)], .34, fur, rot(-6, -14, -9), (.55, 11.6, -.35), .7), 'm'), (plate([(-.2, .2), (.24, .2), (.08, 2.0)], .1, '#e2a45a', rot(-6, -14, -9), (.55, 11.62, -.56)), 'm'), (eye(.5, 11.12, -1.5, .78, .55, 15, '#5ff5e0', -28), 'g'), (tube([(.62, 10.95, -1.45), (.85, 10.6, -1.2), (.8, 10.1, -.95)], [.07, .06, .01], gold, 5, 5), 'm')): j.add('head', q if k > 0 else mirror(q), mt)
    q = plate([(-.5, 0), (.55, 0), (.75, -2.4), (.1, -2.9), (-.45, -2.3)], .4, lambda p, n: mix(rgb('#1a2f8f'), rgb('#ffcf4a'), 1 if math.sin(p[1] * 8) > .2 else 0), rot(4, -30, 8), (1.0, 11.2, .1)); j.add('head', q if k > 0 else mirror(q))
j.add('head', ring(1.02, .15, gold, (0, 11.55, -.45), rot(-14, 0, 0), 24, 6))
j.add2('arm', tube([(2.1, 9.35, 0), (2.7, 8.3, .05), (3.0, 7.1, 0)], [.72, .62, .5], fur, 9, 7)); j.add2('arm', ring(.68, .16, gold, (2.65, 8.4, .05), rot(0, 0, 18), 18, 5)); j.add2('arm', plate([(-.8, -.35), (.8, -.35), (.95, .25), (0, .75), (-.95, .25)], .3, gold, rot(-90, 0, -24), (2.45, 9.85, 0), .5))
j.add2('fore', tube([(3.0, 7.2, 0), (3.2, 6.1, -.35), (3.3, 5.1, -.75)], [.5, .48, .38], fur, 9, 6)); j.add2('fore', lathe([(.56, -.55), (.64, 0), (.56, .55)], gold, 14, (3.24, 5.75, -.5), rot(20, 0, 8), 30)); j.add2('fore', ball((3.32, 4.7, -.88), (.48, .55, .5), fur, sub=2))
W = (3.32, 4.7, -.95); j.add('foreR', tube([(W[0], .3, W[2]), (W[0], 6, W[2]), (W[0], 12.2, W[2])], [.17, .17, .17], two2('#5a1424', '#c4384a'), 8, 6)); 
for y in (1, 3.4, 7.5, 9.6): j.add('foreR', ring(.24, .1, gold, (W[0], y, W[2]), None, 12, 5))
bl = [];
for i in range(13): a = math.radians(-78 + 156 * i / 12); bl.append((math.sin(a) * 2.5, -math.cos(a) * 2.5 + 1.2))
for i in range(13): a = math.radians(78 - 156 * i / 12); bl.append((math.sin(a) * 2.45, -math.cos(a) * 1.35 + .42))
j.add('foreR', plate(bl, .34, two2('#e39a24', '#fff0b0'), rot(180, 0, 0), (W[0], 13.0, W[2]), .35, center=(0, -.95))); j.add('foreR', ball((W[0], 12.55, W[2]), (.62, .62, .5), '#5ff5e0', hard=20, sub=2), 'g'); j.add('foreR', spike((W[0], 12.9, W[2]), (W[0], 14.6, W[2]), .34, gold, (0, 0, 0), .5))
j.add2('leg', tube([(.95, 5.9, 0), (1.1, 4.5, -.15), (1.15, 3.2, -.15)], [.85, .7, .48], fur, 9, 6)); j.add2('shin', tube([(1.15, 3.3, -.15), (1.15, 2.0, .1), (1.15, .7, 0)], [.48, .42, .34], fur, 9, 6)); j.add2('shin', lathe([(.5, -.8), (.62, .1), (.56, .9)], gold, 12, (1.15, 2.0, .02), None, 30)); j.add2('shin', ball((1.18, .36, -.45), (.52, .38, .95), fur, sub=2)); j.add2('shin', plate([(-.55, 0), (.55, 0), (.55, .2), (-.55, .2)], 2.1, gold, None, (1.18, 0, -.45)))
out['JackalGuard'] = j

# ------------------------------------------------------------------ Stone Sphinx
x = Asset('StoneSphinx').seg('body', (0, 6.0, 0)).seg('head', (0, 9.4, -3.6), 'body').seg('tail', (0, 6.8, 4.6), 'body').seg2('wing', (1.9, 9.0, -.6), 'body').seg2('legF', (2.2, 5.8, -3.0), 'body').seg2('legB', (2.2, 5.6, 3.3), 'body')
ss = lambda p, n: mix(rgb('#a06a34'), rgb('#ffdf9c'), .5 + .45 * n[1] + .2 * n[0]) if math.sin(p[1] * 3.1 + p[0] * .4) > -.75 else mix(rgb('#8a5528'), rgb('#e8b870'), .5 + .5 * n[1]); ss2 = two2('#7f5128', '#d9a35c')
x.add('body', rock((0, 7.1, -2.2), (5.4, 4.8, 4.6), ss, 3, 26)); x.add('body', rock((0, 6.7, 1.0), (4.4, 3.8, 4.8), ss, 4, 24)); x.add('body', rock((0, 6.6, 3.6), (4.8, 4.2, 3.4), ss, 5, 22)); x.add('body', rock((0, 5.0, .2), (3.0, 1.6, 6.0), ss2, 6, 16))
for i in range(5): t = i / 4; both(x, 'body', tube([(2.35 - .1 * i, 8.0 - .5 * (i % 2), -2.8 + i * 1.4), (2.62 - .1 * i, 7.2, -2.4 + i * 1.4), (2.4 - .05 * i, 6.3, -2.7 + i * 1.4)], [.03, .13, .02], '#5ff5e0', 5, 5), 'g')
x.add('body', ring(2.55, .36, gold, (0, 8.3, -3.4), rot(58, 0, 0), 22, 5, 25)); x.add('body', ball((0, 6.6, -4.75), (.7, .7, .4), '#5ff5e0', hard=15, sub=2), 'g'); x.add('body', ring(.95, .2, gold, (0, 6.6, -4.65), rot(84, 0, 0), 14, 4, 20))
stripe = lambda p, n: mix(rgb('#1a2f8f'), rgb('#4b7dff'), .5 + .5 * n[1]) if math.sin(p[1] * 5.2) > 0 else mix(rgb('#c97a18'), rgb('#ffe28a'), .5 + .5 * n[1])
x.add('head', box((0, 11.0, -4.6), (2.5, 2.9, 2.4), ss, rot(4, 0, 0), .5, 1.08)); x.add('head', box((0, 9.9, -5.35), (1.6, .8, 1.0), ss, None, .25)); x.add('head', box((0, 10.9, -5.95), (.55, 1.0, .5), ss, rot(-10, 0, 0), .15, .7)); x.add('head', box((0, 10.2, -5.95), (1.15, .2, .3), ss2, None, .08))
x.add('head', tube([(0, 9.55, -5.75), (0, 8.7, -6.0), (0, 8.0, -6.25)], [.3, .27, .38], lapis, 6, 5, hard=20)); 
x.add('head', box((0, 12.75, -4.35), (3.3, 1.2, 3.1), stripe, rot(4, 0, 0), .4, .82)); x.add('head', box((0, 12.2, -5.72), (2.95, .5, .5), gold, rot(4, 0, 0), .12))
for k in (1, -1):
    q = box((1.95, 10.6, -4.1), (1.15, 4.2, 2.3), stripe, rot(0, 0, 12), .3, .7); x.add('head', q if k > 0 else mirror(q)); e = eye(.66, 11.42, -5.86, 1.0, .66, 10, '#8dfff0', -4); x.add('head', e if k > 0 else mirror(e), 'g')
x.add('head', tube([(0, 12.7, -5.8), (0, 13.6, -6.2), (0, 14.3, -5.8)], [.28, .26, .1], gold, 6, 6, hard=25)); x.add('head', ball((0, 14.0, -6.1), (.34, .34, .3), '#ff5a3c', sub=1, hard=15), 'g')
for i in range(6):
    L = 6.2 - i * .7; m = rot(-24 - i * 9, 0, -38 - i * 7); x.add2('wing', plate([(-.55, 0), (.55, 0), (.62, L * .75), (0, L), (-.6, L * .7)], .42, [lapis, sandc, turq, sandc, lapis, sandc][i], m, (1.9 + i * .1, 8.9 - i * .22, -.9 + i * .52), .55))
x.add2('wing', rock((2.2, 9.0, -.3), (1.7, 1.6, 2.8), ss, 31, 14)); x.add2('wing', ring(.95, .18, gold, (2.7, 9.5, -.5), rot(0, 0, -50), 14, 4, 20))
x.add('tail', tube([(0, 6.9, 4.8), (0, 7.0, 6.6), (.6, 8.6, 7.4), (.2, 10.2, 6.8)], [.42, .36, .32, .3], ss, 7, 12, hard=25)); x.add('tail', lathe([(.3, -.6), (.75, .1), (.55, .9), (.02, 1.7)], gold, 6, (.2, 10.3, 6.8), rot(-14, 0, 6), 15))
x.add2('legF', rock((2.3, 5.2, -3.1), (2.1, 3.2, 2.4), ss, 41)); x.add2('legF', rock((2.4, 2.6, -3.3), (1.7, 3.6, 1.8), ss2, 42)); x.add2('legF', lathe([(1.05, -.4), (1.2, 0), (1.05, .4)], gold, 8, (2.4, 2.2, -3.3), None, 20)); x.add2('legF', rock((2.45, .75, -3.9), (2.3, 1.5, 3.1), ss, 43))
x.add2('legB', rock((2.25, 4.9, 3.4), (2.2, 4.0, 3.4), ss, 44)); x.add2('legB', rock((2.4, 2.3, 4.0), (1.6, 3.0, 1.7), ss2, 45)); x.add2('legB', rock((2.45, .7, 3.4), (2.2, 1.4, 3.0), ss, 46))
for q, z in (('F', -5.4), ('B', 1.95)):
    for d in (-.65, 0, .65): x.add2('leg' + q, spike((2.45 + d, .5, z + .35), (2.45 + d, .15, z - .35), .2, gold))
out['StoneSphinx'] = x

# ------------------------------------------------------------------ Sand Colossus (boss): a storm wearing a temple
k = Asset('SandColossus').seg('storm', (0, 0, 0)).seg('storm2', (0, 8, 0), 'storm').seg('torso', (0, 16, 0)).seg('head', (0, 34, -1.5), 'torso').seg('halo', (0, 36.5, 2.2), 'torso').seg2('arm', (9.2, 28.0, 0), 'torso').seg2('hand', (12.6, 16.5, -2.0), 'arm').seg('ruins', (0, 20, 0))
dune = lambda p, n: mix(rgb('#c4803a'), rgb('#ffe2a0'), .5 + .3 * n[1] + .22 * math.sin(p[1] * 1.5 + math.atan2(p[2], p[0]) * 3)); tem = lambda p, n: mix(rgb('#8f5f33'), rgb('#ffdb9a'), .5 + .45 * n[1] + .2 * n[0]); tem2 = two2('#6b4426', '#c99658')
def swirl(seg, y0, y1, r0, r1, n, w_, phase, col):
    for i in range(n):
        a0 = i / n * math.tau + phase; pts = []
        for q in range(7): t = q / 6; r = r0 + (r1 - r0) * t ** 1.2; a = a0 + t * 2.5; pts.append((math.cos(a) * r, y0 + (y1 - y0) * t, math.sin(a) * r))
        k.add(seg, tube(pts, [.3, w_, w_ * 1.2, w_ * 1.15, w_, w_ * .7, .1], col, 7, 18, .5))
k.add('storm', lathe([(8.6, 0), (7.2, 1.2), (5.4, 3.6), (4.2, 7), (3.8, 11), (4.4, 15), (3, 17)], dune, 28, wob=lambda a, h: 1 + .07 * math.sin(a * 5 + h * .8))); swirl('storm', .4, 9.5, 9.4, 4.6, 6, 1.15, 0, dune); swirl('storm2', 6, 17.5, 6.2, 6.0, 5, 1.0, .6, dune)
k.add('torso', rock((0, 25.8, 0), (15, 9.5, 9.5), tem, 3, 30)); k.add('torso', rock((0, 19.2, .2), (8.6, 7.0, 6.4), tem2, 4, 22)); k.add('torso', box((0, 30.6, 0), (13.6, 1.5, 8.2), tem, None, .3)); k.add('torso', box((0, 31.9, 0), (10.8, 1.3, 6.8), tem, None, .3)); k.add('torso', ring(3.5, .55, gold, (0, 25.6, -4.55), rot(86, 0, 0), 20, 5, 20)); k.add('torso', ball((0, 25.6, -4.5), (2.5, 2.5, 1.1), '#5ff5e0', hard=12, sub=2), 'g')
for i in range(8): a = i / 8 * math.tau; k.add('torso', spike((math.cos(a) * 3.9, 25.6 + math.sin(a) * 3.9, -4.75), (math.cos(a) * 5.6, 25.6 + math.sin(a) * 5.4, -4.5), .5, gold, (0, 0, 0), .5, 5, 3, (0, 0, 1)))
for q in (1, -1):
    for i in range(3): r_ = tube([(q * (3.6 + i * 1.1), 21.5 + i * .4, -3.6 + i * .3), (q * (2.2 + i * .9), 19.2, -3.7), (q * (2.8 + i * .5), 17.0, -3.2)], [.05, .28, .04], '#5ff5e0', 5, 6); k.add('torso', r_, 'g')
    sh_ = [box((q * 8.6, 31.0, 0), (6.0, 3.6, 6.4), tem, rot(0, 0, -q * 12), .4, .86), box((q * 9.2, 33.2, 0), (6.6, 1.1, 7.0), gold, rot(0, 0, -q * 12), .25), lathe([(1.35, 0), (1.05, 6.4), (.02, 8.0)], lambda p, n: mix(tem(p, n), rgb('#1a2f8f'), .8 if math.sin(p[1] * 2.6) > .55 else 0), 4, (q * 9.8, 33.6, 1.0), rot(0, 45, -q * 16), 15)]
    for z_ in sh_: k.add('torso', z_)
pyr = lambda y, r, h, c_, seg='head': k.add(seg, lathe([(r, 0), (r * .02, h)], c_, 4, (0, y, -1.5), rot(0, 45, 0), 15))
k.add('head', lathe([(4.9, 0), (3.0, 3.2)], tem, 4, (0, 34.6, -1.5), rot(0, 45, 0), 15)); k.add('head', lathe([(2.55, 0), (.02, 3.0)], gold, 4, (0, 39.6, -1.5), rot(0, 45, 0), 15)); k.add('head', lathe([(.02, 0), (4.6, 1.9)], tem2, 4, (0, 32.4, -1.5), rot(0, 45, 0), 15)); k.add('head', lathe([(2.75, 0), (2.62, .55)], '#5ff5e0', 4, (0, 38.4, -1.5), rot(0, 45, 0), 15), 'g')
ey = [(-2.0, 0), (-1.2, .75), (0, 1.12), (1.2, .75), (2.0, 0), (1.2, -.62), (0, -.85), (-1.2, -.62)]; m_ = rot(28, 0, 0); k.add('head', plate(ey, .5, '#2a1530', m_, (0, 36.1, -4.45), .3)); k.add('head', plate([(a * .84, b * .8) for a, b in ey], .5, '#ffe36a', m_, (0, 36.1, -4.62)), 'g'); k.add('head', ball((0, 36.1, -4.8), (.42, .8, .3), '#2a1530', rot(-28, 0, 0), 2)); k.add('head', tube([(-2.6, 37.2, -4.2), (0, 37.9, -4.15), (2.6, 37.2, -4.2)], [.1, .42, .1], gold, 6, 8)); both(k, 'head', tube([(.9, 35.3, -4.95), (1.3, 34.2, -5.35), (2.3, 33.8, -5.0)], [.24, .22, .04], gold, 5, 7))
k.add('halo', ring(6.6, .42, gold, (0, 36.5, 2.2), rot(90, 0, 0), 40, 5, 30)); k.add('halo', ring(5.5, .16, '#ffd95a', (0, 36.5, 2.2), rot(90, 0, 0), 36, 5), 'g')
for i in range(12): a = i / 12 * math.tau; L = 2.6 if i % 2 else 1.5; k.add('halo', spike((math.cos(a) * 6.7, 36.5 + math.sin(a) * 6.7, 2.2), (math.cos(a) * (6.9 + L), 36.5 + math.sin(a) * (6.9 + L), 2.2), .6, gold if i % 2 else '#5ff5e0', (0, 0, 0), .5, 5, 3, (0, 0, 1)), 'm' if i % 2 else 'g')
col = lambda p, n: mix(tem(p, n), rgb('#8a5528'), .35 * (.5 + .5 * math.sin(math.atan2(p[2] - 0, p[0]) * 14)))
A0, A1 = Vector((9.6, 28.4, 0)), Vector((12.4, 19.0, -1.6)); d_ = (A1 - A0).normalized(); up_ = Vector((0, 1, 0)); qx = up_.rotation_difference(-d_).to_matrix()
for i in range(4): c0 = A0 + (A1 - A0) * ((i + .5) / 4); rr = 2.0 - .12 * i; k.add2('arm', lathe([(rr * .86, -1.02), (rr, -.8), (rr, .8), (rr * .86, 1.02)], col, 14, tuple(c0), qx @ rot(0, i * 20, (i % 2) * 6 - 3), 25))
k.add2('arm', ring(2.15, .3, gold, tuple(A0 + (A1 - A0) * .5), qx, 18, 5)); 
k.add2('hand', rock((12.8, 15.4, -2.2), (4.6, 4.2, 4.2), tem, 51, 20)); k.add2('hand', ring(1.6, .24, '#5ff5e0', (12.7, 17.8, -1.9), qx, 16, 5), 'g')
for f in range(4): zf = -3.8 + f * 1.1; k.add2('hand', rock((13.2 - .15 * f, 12.7, zf), (1.25, 2.6, 1.05), tem2, 60 + f, 12)); k.add2('hand', rock((12.6 - .15 * f, 10.6, zf - .2), (1.05, 2.2, .95), tem, 70 + f, 12))
k.add2('hand', rock((10.6, 13.6, -3.4), (1.2, 2.9, 1.3), tem2, 81, 12, rot(0, 0, 24)))
for i in range(9): a = i / 9 * math.tau; r_, y_ = 9.5 + 2.2 * (i % 3), 7 + (i * 5 % 13); k.add('ruins', (rock if i % 3 else lambda c, s_, col_, sd, n_: lathe([(1.0, -1.3), (1.15, -1), (1.15, 1), (1.0, 1.3)], col, 12, c, rot(40 + i * 20, i * 50, 20), 25))((math.cos(a) * r_, y_, math.sin(a) * r_), (1.6 + i % 2, 1.4, 1.7), tem, 90 + i, 12))
def grow(seg, f, at):
    at = Vector(at)
    for shapes in k.segs[seg]['mats'].values():
        for i, q in enumerate(shapes):
            for v in q.bm.verts: v.co = B(at + (Vector(R(v.co)) - at) * f)
            shapes[i] = Shape(q.bm, lambda p, n, c=q.color: c(tuple(at + (Vector(p) - at) / f), n), q.hard)
grow('head', 1.5, (0, 32.6, -1.5)); grow('halo', 1.36, (0, 33.2, 2.2)); grow('handR', 1.28, (12.6, 16.5, -2)); grow('handL', 1.28, (-12.6, 16.5, -2))
k.add('torso', box((0, 22.6, -.1), (9.6, .8, 7.2), lapis, None, .2)); k.add('torso', box((0, 30.6, -.1), (13.9, .5, 8.5), lapis, None, .15))
out['SandColossus'] = k

names = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
look = 'look' in names; names = [n for n in names if n != 'look'] or list(out)
H = dict(Scarab=7.4, Scorpion=9.6, Cobra=12, JackalGuard=15, StoneSphinx=14.5, SandColossus=46)
for n in names:
    fresh(); a = out[n].bake()
    if not look: a.export()
    P = np.concatenate([m['V'] for m in a.meshes]); print(n, a.tris(), 'tris', len(a.meshes), 'meshes; low', P.min(0).round(1), 'high', P.max(0).round(1)); a.to_scene(); h = H[n]
    render(ROOT / f'assets/preview/{n}.png', (h * .85, h * .8, -h * 1.8), (0, h * .46, 0), lens=48, size=(900, 900))
