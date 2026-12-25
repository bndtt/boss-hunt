"""Lava's creatures (the Bull Demon is in creatures.py).   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_lava.py [-- look FireLizard]
   With "look" as the first name, only pictures are made and no game file is touched."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'creatures.py').read_text(); exec(compile(_src[:_src.index('out = {}')], 'creatures.py', 'exec'))
out = {}
def both(a, seg, sh, mat='m'): a.add(seg, sh, mat); a.add(seg, mirror(sh), mat)
rk = lambda p, n: mix(rgb('#241a2c'), rgb('#6d5a72'), .5 + .5 * n[1] + .1 * n[0]); rk2 = two2('#17111d', '#43364c'); HOT, MID, RED = '#ffa62e', '#ff7a14', '#ff4316'
ob = lambda p, n: mix(mix(rgb('#120d1e'), rgb('#4a3a78'), .5 + .5 * n[1] + .3 * n[0]), rgb('#b99cff'), .8 * smooth(.72, .95, n[1] * .6 + n[0] * .5 + .3))
def crack(a, seg, pts, r=.13): a.add(seg, tube(pts, [.02] + [r] * (len(pts) - 2) + [.02], MID, 5, 3 * len(pts)), 'g')

# ------------------------------------------------------------------ Fire Lizard: a black frilled lizard whose collar burns
f = Asset('FireLizard').seg('body', (0, 2.4, 0)).seg('head', (0, 3.2, -2.9), 'body').seg('jaw', (0, 3.0, -3.8), 'head').seg('tailA', (0, 2.5, 2.8), 'body').seg('tailB', (0, 2.6, 5.4), 'tailA').seg2('legF', (1.4, 2.4, -1.7), 'body').seg2('legB', (1.35, 2.3, 1.9), 'body')
sk = lambda p, n: mix(mix(rgb('#1b1230'), rgb('#5b3a78'), .5 + .5 * n[1]), rgb('#ff5a2c'), .9 if math.sin(p[2] * 2.4 + abs(p[0]) * 1.6) > .8 else .75 * smooth(-.25, -.85, n[1]))
f.add('body', blob([ball((0, 2.7, -1.6), (1.55, 1.3, 1.6), sk), ball((0, 2.6, .3), (1.6, 1.3, 1.8), sk), ball((0, 2.5, 2.1), (1.2, 1.05, 1.4), sk), ball((0, 3.1, -2.7), (1.1, 1.0, .9), sk)], .18, 1000))
for i in range(6): z = -2.2 + i * .92; h = 1.7 - abs(i - 2) * .22; f.add('body', spike((0, 3.4, z), (0, 4.0 + h, z + 1.0), .52, HOT if i % 2 else MID, (0, .2, .1), .4), 'g')
for x, z in ((1.05, -.9), (1.25, .2), (1.05, 1.3)): both(f, 'body', ball((x, 3.35, z), (.32, .2, .4), HOT, sub=1), 'g')
f.add('head', blob([ball((0, 3.6, -3.8), (1.3, 1.0, 1.25), sk), tube([(0, 3.5, -4.4), (0, 3.35, -5.4), (0, 3.3, -6.0)], [1.0, .85, .55], sk, 10, 5, .6), ball((.8, 4.0, -4.1), (.5, .5, .6), sk), ball((-.8, 4.0, -4.1), (.5, .5, .6), sk)], .14, 800, soft=.2))
for k in (1, -1):
    for q, mt in ((eye(.92, 4.1, -4.72, .95, .72, 16, '#fff3a0', -30), 'g'), (spike((.55, 4.35, -4.6), (.95, 5.1, -4.1), .22, '#ff5a2c', (0, .1, 0), .7), 'm'), (tube([(.45, 3.12, -5.6), (.47, 2.75, -5.65)], [.13, .01], '#fffbe8', 5, 3), 'm'), (ball((.24, 3.55, -6.3), (.1, .08, .08), '#3a0d14', sub=1), 'm')): f.add('head', q if k > 0 else mirror(q), mt)
frill = lambda p, n: mix(rgb('#c0202c'), rgb('#ffb03c'), smooth(1.3, 3.3, math.hypot(p[0], p[1] - 3.4)))
for i in range(11):
    a = math.radians(-128 + i * 25.6); a2 = a + math.radians(25.6); L = 3.5 if i % 2 else 3.05; c = Vector((0, 3.4, -3.05)); d = lambda q, r_, z: c + Vector((math.sin(q) * r_, math.cos(q) * r_, z))
    bm = bmesh.new(); pts = [d(a, .9, -.3), d(a2, .9, -.3), d(a2, 2.7, .75), d((a + a2) / 2, L, .95), d(a, 2.7, .75)]; F_ = [bm.verts.new(B(q)) for q in pts]; K_ = [bm.verts.new(B(q + Vector((0, 0, .16)))) for q in pts]; bm.faces.new(F_); bm.faces.new(K_)
    for j in range(5): bm.faces.new((F_[j], F_[(j + 1) % 5], K_[(j + 1) % 5], K_[j]))
    bmesh.ops.triangulate(bm, faces=bm.faces); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); f.add('head', Shape(bm, frill, 20)); f.add('head', tube([d(a, 1.0, -.35), d(a, 2.0, .2), d(a, 3.1, .85)], [.14, .13, .02], HOT, 5, 5), 'g'); f.add('head', spike(tuple(d((a + a2) / 2, L - .5, .8)), tuple(d((a + a2) / 2, L + .9, 1.5)), .32, MID if i % 2 else HOT, (0, 0, .1), .5), 'g')
f.add('jaw', tube([(0, 2.95, -3.8), (0, 2.75, -4.9), (0, 2.8, -5.7)], [.85, .72, .4], sk, 9, 6, .45)); f.add('jaw', tube([(0, 3.05, -4.2), (0, 2.95, -5.3), (0, 3.1, -6.2), (0, 2.9, -6.7)], [.4, .34, .2, .02], HOT, 6, 8, .4), 'g')
f.add('tailA', tube([(0, 2.5, 2.7), (0, 2.4, 4.1), (0, 2.6, 5.5)], [1.0, .82, .66], sk, 10, 8)); f.add('tailB', tube([(0, 2.6, 5.3), (0, 3.1, 6.8), (0, 4.4, 7.7)], [.66, .5, .34], sk, 10, 8))
for i, z in enumerate((3.4, 4.5)): f.add('tailA', spike((0, 3.0, z), (0, 4.3 - i * .2, z + .9), .4, MID if i else HOT, (0, .1, 0), .4), 'g')
f.add('tailB', tube([(0, 4.3, 7.6), (0, 5.4, 7.7), (0, 6.2, 6.9), (0, 5.9, 6.2)], [.34, .28, .2, .04], sk, 9, 10)); [f.add('tailB', spike((0, 3.2 + i * .75, 6.9 + i * .35), (0, 3.7 + i * .85, 8.1 + i * .35), .3, HOT if i % 2 else MID, (0, 0, .1), .4), 'g') for i in range(3)]
for nm, z in (('legF', -1.7), ('legB', 1.9)):
    f.add2(nm, tube([(1.2, 2.5, z), (2.4, 2.4, z + .1), (2.6, 1.2, z - .1), (2.6, .4, z - .3)], [.62, .55, .42, .4], sk, 9, 10)); f.add2(nm, ball((2.65, .3, z - .6), (.6, .3, .75), sk, sub=2)); [f.add2(nm, spike((2.65 + d, .3, z - 1.1), (2.65 + d * 1.5, .12, z - 1.75), .16, '#2a1a2c')) for d in (-.35, 0, .35)]
    f.add2(nm, spike((2.4, 2.6, z + .2), (3.2, 3.4, z + 1.0), .3, MID, (0, .1, 0), .4), 'g')
out['FireLizard'] = f

# ------------------------------------------------------------------ Magma Turtle: a small volcano with legs
m = Asset('MagmaTurtle').seg('body', (0, 3.0, 0)).seg('head', (0, 3.3, -4.4), 'body').seg('tail', (0, 2.6, 4.4), 'body').seg2('legF', (3.1, 2.6, -2.7), 'body').seg2('legB', (3.0, 2.6, 2.7), 'body')
hide = lambda p, n: mix(rgb('#4a2030'), rgb('#c8584a'), .5 + .5 * n[1])
m.add('body', ball((0, 2.8, 0), (4.0, 1.5, 4.7), hide, sub=3)); m.add('body', lathe([(5.0, 2.6), (5.1, 3.2), (4.5, 4.0), (3.6, 5.6), (2.6, 7.3), (1.75, 8.6), (1.45, 8.5), (1.1, 7.6), (.02, 7.4)], rk, 11, (0, 0, 0), None, 12, wob=lambda a, h: 1 + .06 * math.sin(a * 3 + h)))
m.add('body', lathe([(1.4, 8.1), (1.15, 8.75), (.6, 9.15), (.02, 9.25)], HOT, 11), 'g'); m.add('body', ball((.9, 9.9, .2), .3, MID, sub=1), 'g'); m.add('body', ball((-.5, 10.5, -.3), .22, HOT, sub=1), 'g'); m.add('body', ball((.1, 10.9, .5), .15, MID, sub=1), 'g')
for i in range(7):
    a = i / 7 * math.tau + .3; c, s_ = math.cos(a), math.sin(a); L = (i % 3) * .8; m.add('body', tube([(c * 1.3, 8.45, s_ * 1.3), (c * 2.0, 7.9, s_ * 2.0), (c * 3.0, 6.6, s_ * 3.0), (c * (3.9 + L * .3), 5.0 - L * .4, s_ * (3.9 + L * .3)), (c * (4.6 + L * .1), 3.9 - L * .3, s_ * (4.6 + L * .1))], [.26, .3, .24, .2, .05], HOT if i % 2 else MID, 6, 14, .7), 'g')
    m.add('body', rock((math.cos(a + .45) * 4.4, 4.2, math.sin(a + .45) * 4.4), (1.9, 1.8, 1.9), rk2, 20 + i, 12))
for i in range(12): a = i / 12 * math.tau; m.add('body', spike((math.cos(a) * 4.8, 2.9, math.sin(a) * 4.8), (math.cos(a) * 6.0, 2.7, math.sin(a) * 6.0), .5, rk2, (0, .15, 0), .6))
m.add('head', blob([tube([(0, 3.0, -4.0), (0, 3.4, -5.0), (0, 3.9, -5.7)], [1.1, 1.05, 1.1], hide, 10, 5), ball((0, 4.1, -6.3), (1.35, 1.15, 1.35), hide), ball((0, 3.7, -7.2), (1.0, .75, .7), hide)], .16, 700)); m.add('head', tube([(0, 3.85, -7.5), (0, 3.6, -8.1), (0, 3.2, -8.0)], [.7, .45, .05], '#2a1a2c', 7, 5, .7))
for k in (1, -1):
    for q, mt in ((eye(.82, 4.5, -7.2, .9, .7, 10, HOT, -26), 'g'), (rock((.85, 5.1, -6.3), (1.0, .9, 1.4), rk2, 31, 12), 'm'), (spike((.6, 5.2, -6.0), (1.0, 6.4, -5.2), .35, rk, (0, .1, 0), .7), 'm')): m.add('head', q if k > 0 else mirror(q), mt)
m.add('tail', tube([(0, 2.6, 4.2), (0, 2.2, 5.6), (0, 2.6, 6.9)], [.8, .5, .3], hide, 8, 6)); m.add('tail', rock((0, 2.8, 7.2), (1.5, 1.4, 1.5), rk, 44, 14)); m.add('tail', ball((0, 2.8, 7.2), .62, HOT, sub=1), 'g')
for nm, z in (('legF', -2.9), ('legB', 2.9)):
    m.add2(nm, tube([(2.9, 2.8, z * .92), (3.7, 1.9, z), (3.9, .6, z)], [1.15, 1.1, 1.05], hide, 10, 6)); m.add2(nm, rock((3.95, .7, z - .2), (2.5, 1.5, 2.7), rk2, 50 + int(z), 16)); [m.add2(nm, spike((3.95 + d, .5, z - 1.3), (3.95 + d * 1.2, .15, z - 2.0), .26, MID), 'g') for d in (-.7, 0, .7)]; m.add2(nm, rock((3.9, 2.1, z), (1.5, 1.2, 2.0), rk, 60 + int(z), 12))
out['MagmaTurtle'] = m

# ------------------------------------------------------------------ Lava Hound: three heads would be too many; one, on fire, is enough
h = Asset('LavaHound').seg('body', (0, 5.4, .4)).seg('head', (0, 6.9, -3.0), 'body').seg('jaw', (0, 7.1, -5.0), 'head').seg('tail', (0, 6.2, 3.9), 'body').seg2('legF', (1.5, 5.6, -2.0), 'body').seg2('shinF', (1.6, 2.8, -1.8), 'legF').seg2('legB', (1.35, 5.4, 2.8), 'body').seg2('shinB', (1.45, 2.4, 3.7), 'legB')
coal = lambda p, n: mix(mix(rgb('#1c141f'), rgb('#5a4350'), .5 + .5 * n[1]), rgb('#c23a1c'), .75 * smooth(-.1, -.8, n[1]))
h.add('body', blob([ball((0, 6.0, -1.9), (2.0, 2.1, 2.2), coal), ball((0, 5.8, .7), (1.5, 1.5, 2.2), coal), ball((0, 5.7, 2.9), (1.6, 1.6, 1.6), coal), ball((0, 7.1, -2.8), (1.4, 1.4, 1.3), coal)], .23, 1000))
for i in range(4): z = -2.2 + i * 1.5; both(h, 'body', tube([(1.95 - .16 * i, 6.9, z), (2.05 - .16 * i, 6.0, z + .25), (1.7 - .12 * i, 5.0, z - .1)], [.03, .16, .03], MID, 5, 6), 'g')
rnd = random.Random(6)
for i in range(17): a = (i / 16 - .5) * 3.0; r2 = 1.5; x, y = math.sin(a) * r2, 7.0 + math.cos(a) * r2; L = rnd.uniform(1.9, 3.2) * (1 - .22 * abs(a)); h.add('body', spike((x * .8, y - .3, -3.0 + .3 * abs(a)), (x * 1.55, y + L * .75, -1.6 + L * .6), .62, [HOT, MID, RED][i % 3], (x * .12, .4, -.2), .5), 'g')
for i in range(5): h.add('body', spike((0, 7.3 - i * .12, -.4 + i * .95), (0, 9.0 - i * .22, .6 + i * 1.0), .5, HOT if i % 2 else MID, (0, .2, .1), .45), 'g')
h.add('head', blob([ball((0, 8.0, -4.4), (1.5, 1.35, 1.45), coal), tube([(0, 7.75, -5.2), (0, 7.55, -6.3), (0, 7.5, -7.0)], [1.12, .92, .72], coal, 10, 5, .85), ball((.75, 7.6, -4.9), (.75, .75, .9), coal), ball((-.75, 7.6, -4.9), (.75, .75, .9), coal)], .16, 900, soft=.2)); h.add('head', ball((0, 7.95, -7.45), (.36, .26, .26), '#0c0910', sub=2))
for k in (1, -1):
    for q, mt in ((eye(.72, 8.35, -5.62, 1.0, .72, 18, HOT, -26), 'g'), (plate([(-.5, 0), (.55, 0), (.6, .9), (.1, 2.1), (-.45, .9)], .42, coal, rot(-20, -18, -26), (.95, 8.9, -4.0), .7), 'm'), (tube([(.95, 9.0, -4.6), (1.9, 9.8, -4.9), (2.3, 10.9, -4.5)], [.42, .34, .02], lambda p, n: mix(rgb('#2a1a2c'), rgb('#ff8a1f'), smooth(9.6, 10.9, p[1])), 8, 9), 'm')) + tuple((tube([(.42 + d * .1, 7.1, -6.2 - d), (.45 + d * .1, 6.6, -6.25 - d)], [.16, .01], '#fffbe8', 5, 3), 'm') for d in (0, .55)): h.add('head', q if k > 0 else mirror(q), mt)
h.add('jaw', tube([(0, 7.05, -4.9), (0, 6.55, -6.0), (0, 6.6, -6.9)], [.85, .75, .45], coal, 9, 6, .5)); h.add('jaw', tube([(0, 7.15, -5.0), (0, 6.85, -6.0), (0, 6.95, -6.8)], [.5, .5, .2], MID, 7, 6, .4), 'g'); both(h, 'jaw', tube([(.42, 6.75, -6.5), (.45, 7.25, -6.55)], [.15, .01], '#fffbe8', 5, 3))
h.add('tail', tube([(0, 6.1, 3.8), (0, 6.8, 5.4), (0, 8.4, 6.3), (.2, 10.2, 5.9)], [.55, .55, .85, .02], MID, 9, 12), 'g'); both(h, 'tail', tube([(.1, 7.4, 5.8), (1.0, 8.6, 6.5), (.9, 9.7, 6.4)], [.35, .55, .02], RED, 7, 8), 'g')
h.add2('legF', tube([(1.3, 6.3, -2.0), (1.65, 4.5, -2.1), (1.65, 2.7, -1.8)], [1.25, .95, .62], coal, 10, 7)); h.add2('shinF', tube([(1.65, 2.9, -1.8), (1.65, 1.6, -1.95), (1.65, .7, -2.1)], [.62, .48, .55], coal, 9, 5)); h.add2('shinF', ball((1.65, .48, -2.5), (.75, .5, 1.0), coal, sub=2)); h.add2('shinF', ring(.62, .16, MID, (1.65, 1.6, -1.95), None, 12, 4), 'g')
h.add2('legB', blob([ball((1.3, 5.1, 2.9), (1.0, 1.6, 1.4), coal), tube([(1.4, 4.3, 3.0), (1.45, 3.2, 3.2), (1.45, 2.4, 3.7)], [1.0, .75, .55], coal, 9, 5)], .2, 300)); h.add2('shinB', tube([(1.45, 2.5, 3.7), (1.45, 1.5, 3.4), (1.45, .7, 3.0)], [.55, .42, .52], coal, 9, 5)); h.add2('shinB', ball((1.45, .48, 2.65), (.72, .5, 1.0), coal, sub=2)); h.add2('shinB', ring(.55, .15, MID, (1.45, 1.5, 3.4), None, 12, 4), 'g')
for nm, x, z in (('shinF', 1.65, -3.2), ('shinB', 1.45, 1.95)): [h.add2(nm, spike((x + d, .45, z), (x + d * 1.3, .12, z - .65), .2, HOT), 'g') for d in (-.4, 0, .4)]
out['LavaHound'] = h

# ------------------------------------------------------------------ Obsidian Knight: living glass armour over a furnace
n_ = Asset('ObsidianKnight').seg('hips', (0, 7.2, 0)).seg('torso', (0, 7.8, 0), 'hips').seg('head', (0, 12.4, -.2), 'torso').seg('cape', (0, 12.0, 1.1), 'torso').seg2('arm', (2.9, 11.5, 0), 'torso').seg2('fore', (3.9, 8.8, 0), 'arm').seg2('leg', (1.25, 6.9, 0), 'hips').seg2('shin', (1.45, 3.9, -.15), 'leg')
k = n_
k.add('torso', ball((0, 9.8, 0), (1.9, 2.3, 1.35), MID, sub=2), 'g'); 
for i, (y, w_, h_) in enumerate(((11.1, 4.6, 2.3), (9.2, 3.5, 1.5), (8.1, 2.8, 1.1))): k.add('torso', rock((0, y, -.1), (w_, h_, 3.0 - i * .3), ob, 3 + i, 20))
k.add('torso', plate([(0, 1.6), (.8, .6), (.35, .5), (.6, -1.4), (0, -.7), (-.6, -1.4), (-.35, .5), (-.8, .6)], .3, HOT, rot(-6, 0, 0), (0, 10.9, -1.72)), 'g')
for q in (1, -1):
    k.add('torso', rock((q * 3.0, 12.0, 0), (2.7, 2.1, 2.9), ob, 11, 18)); [k.add('torso', spike((q * (2.8 + i * .45), 12.5, .5 - i * .6), (q * (3.6 + i * .8), 14.7 - i * .7, .9 - i * .5), .55, ob, (0, .1, 0), .6)) for i in range(3)]
k.add('hips', rock((0, 7.2, 0), (3.2, 1.5, 2.6), ob, 21, 16)); 
for i in range(7): a = (i - 3) * .52; k.add('hips', plate([(-.55, 0), (.55, 0), (.6, -1.9), (0, -2.7), (-.6, -1.9)], .3, ob, rot(-12, 0, 0) if False else Matrix.Rotation(-a, 3, 'Y') @ rot(-12, 0, 0), (math.sin(a) * 1.55, 6.9, -math.cos(a) * 1.35), .5))
k.add('hips', ball((0, 7.25, -1.45), (.5, .5, .25), HOT, sub=1), 'g')
k.add('head', ball((0, 13.4, -.25), (.8, .95, .8), MID, sub=2), 'g'); k.add('head', lathe([(1.12, 0), (1.3, .7), (1.2, 1.6), (.7, 2.3), (.02, 2.6)], ob, 8, (0, 12.5, -.2), rot(0, 22, 0), 15)); k.add('head', plate([(0, -.9), (.75, .1), (.85, .8), (.2, .35), (0, 1.0), (-.2, .35), (-.85, .8), (-.75, .1)], .5, ob, rot(-8, 0, 0), (0, 13.2, -1.35), .5))
for q in (1, -1):
    e = eye(.5, 13.85, -1.5, .95, .5, 16, HOT, -18); k.add('head', e if q > 0 else mirror(e), 'g'); z_ = tube([(.9, 14.2, -.2), (2.1, 15.0, .1), (2.4, 16.6, -.3)], [.42, .36, .01], ob, 6, 8, hard=20); k.add('head', z_ if q > 0 else mirror(z_))
for i in range(5): k.add('head', spike((0, 14.7 + .2 * math.sin(i), -.3 + i * .35), (0, 17.6 - i * .55, 1.0 + i * .75), .46, [HOT, MID, RED][i % 3], (0, .3, -.1), .5), 'g')
cape = lambda p, n: mix(rgb('#5a0f1c'), rgb('#ff6a2c'), smooth(7.5, 2.4, p[1])); k.add('cape', plate([(-1.9, 0), (1.9, 0), (2.9, -8.2), (2.0, -9.6), (1.2, -8.4), (.2, -10.2), (-.9, -8.5), (-1.9, -9.8), (-2.9, -8.0)], .3, cape, rot(9, 0, 0), (0, 12.2, 1.35)))
k.add2('arm', rock((3.5, 10.4, 0), (1.5, 2.7, 1.6), ob, 31, 14)); k.add2('arm', ball((3.85, 8.9, 0), .55, MID, sub=1), 'g'); k.add2('fore', rock((4.0, 7.5, -.3), (1.8, 2.6, 1.9), ob, 32, 16)); k.add2('fore', rock((4.05, 5.8, -.6), (1.3, 1.3, 1.4), ob, 33, 14)); k.add2('fore', spike((4.7, 7.6, .2), (5.6, 9.6, 1.1), .5, ob, (0, .1, 0), .6))
W = Vector((4.05, 5.8, -.8)); sw = rot(-62, 0, 0); T_ = lambda v: tuple(W + sw @ Vector(v)); k.add('foreR', tube([T_((0, -1.6, 0)), T_((0, 0, 0)), T_((0, 1.7, 0))], [.24, .22, .24], '#5a1424', 7, 4)); k.add('foreR', plate([(-1.7, -.2), (1.7, -.2), (2.1, .5), (.6, .4), (-.6, .4), (-2.1, .5)], .6, gold, sw, T_((0, 1.8, 0)), .4))
k.add('foreR', plate([(-.75, 0), (.75, 0), (1.05, 2.4), (.7, 4.4), (1.15, 6.4), (0, 9.6), (-1.15, 6.4), (-.7, 4.4), (-1.05, 2.4)], .6, ob, sw, T_((0, 2.1, 0)), .55)); k.add('foreR', plate([(-.16, 0), (.16, 0), (.3, 3), (.16, 6.4), (0, 8.2), (-.16, 6.4), (-.3, 3)], .72, HOT, sw, T_((0, 2.4, 0))), 'g')
k.add2('leg', rock((1.35, 5.6, 0), (1.8, 3.0, 2.0), ob, 41, 16)); k.add2('leg', ball((1.45, 4.0, -.1), .6, MID, sub=1), 'g'); k.add2('shin', rock((1.5, 2.4, 0), (1.8, 3.2, 2.0), ob, 42, 16)); k.add2('shin', rock((1.55, .55, -.5), (1.9, 1.1, 3.0), ob, 43, 16)); k.add2('shin', spike((1.5, 3.6, -.9), (1.5, 5.0, -1.6), .5, ob, (0, 0, -.1), .6))
out['ObsidianKnight'] = k

# ------------------------------------------------------------------ Volcano Dragon (boss): sits on its crater, wings of cooling lava
v = Asset('VolcanoDragon').seg('body', (0, 12, 0)).seg('neckA', (0, 22, -4), 'body').seg('neckB', (0, 31, -8), 'neckA').seg('head', (0, 38, -9), 'neckB').seg('jaw', (0, 38.6, -11.5), 'head').seg('tail', (0, 8, 9), 'body').seg2('wing', (5.5, 24, 2.5), 'body').seg2('wingB', (18.5, 36, 5.5), 'wing').seg2('arm', (5.6, 17.5, -5), 'body').seg('mount', (0, 0, 0))
ds = lambda p, n: mix(mix(rgb('#2a121c'), rgb('#a8342c'), .5 + .5 * n[1] + .12 * n[0]), rgb('#ff9a3c'), .3 * smooth(.8, 1, n[1])); belly = lambda p, n: mix(rgb('#ff7a1c'), rgb('#ffe28a'), .5 + .5 * math.sin(p[1] * 1.9)); horn = lambda p, n: mix(rgb('#1c1424'), rgb('#ffcf6a'), smooth(38, 52, p[1]))
v.add('mount', lathe([(15, 0), (12.5, 2.2), (10, 5), (8.6, 7), (7.6, 6.6), (.02, 5.6)], rk, 13, wob=lambda a, h_: 1 + .08 * math.sin(a * 4 + h_), hard=12)); v.add('mount', lathe([(8.4, 6.0), (5, 6.6), (.02, 6.8)], MID, 13), 'g')
for i in range(8): a = i / 8 * math.tau + .2; c, s_ = math.cos(a), math.sin(a); v.add('mount', tube([(c * 7.8, 6.9, s_ * 7.8), (c * 9.4, 5.6, s_ * 9.4), (c * 11.6, 2.9, s_ * 11.6), (c * 14.4, .3, s_ * 14.4)], [.9, .95, .8, .5], HOT if i % 2 else MID, 6, 10, .5), 'g'); v.add('mount', rock((math.cos(a + .4) * 12.4, 2.6, math.sin(a + .4) * 12.4), (4.6, 4.6, 4.4), rk2, 70 + i, 14))
v.add('body', blob([ball((0, 12.5, .5), (6.8, 6.6, 6.4), ds), ball((0, 19, -1.8), (5.8, 5.4, 4.8), ds), ball((4.6, 11, -2.6), (3.0, 4.2, 3.8), ds), ball((-4.6, 11, -2.6), (3.0, 4.2, 3.8), ds), ball((4.4, 21.5, -.5), (2.6, 2.6, 2.6), ds), ball((-4.4, 21.5, -.5), (2.6, 2.6, 2.6), ds)], .75, 1500, soft=.8))
v.add('body', tube([(0, 8.4, -5.0), (0, 13, -6.5), (0, 18.5, -6.6), (0, 23.4, -5.2)], [2.6, 3.7, 3.5, 2.6], belly, 12, 18, .42, (0, 0, 1)), 'm'); v.add('body', ball((0, 17.6, -6.9), (1.7, 2.1, 1.1), HOT, sub=2), 'g')
for i in range(6): v.add('body', spike((0, 23.5 - i * 2.4, 2.2 + i * .95), (0, 26.6 - i * 2.4, 6.4 + i * .8), 1.5, HOT if i % 2 else MID, (0, .6, .3), .45), 'g')
for i in range(4): both(v, 'body', tube([(5.4, 20 - i * 2.6, -4 + i * .9), (6.6 - .1 * i, 18.6 - i * 2.6, -1.6 + i * .8), (5.6, 17.2 - i * 2.6, 1.6 + i * .6)], [.08, .42, .08], MID, 5, 7), 'g')
for x0 in (1, -1):
    for q in (tube([(x0 * 5.2, 9.5, -4), (x0 * 6.4, 6.8, -6.4), (x0 * 5.6, 6.2, -8.6)], [2.2, 1.7, 1.2], ds, 10, 7), ball((x0 * 5.6, 6.2, -9.2), (1.8, 1.1, 2.0), ds)): v.add('body', q)
    for d in (-1, 0, 1): v.add('body', spike((x0 * 5.6 + d * 1.0, 6.4, -10.4), (x0 * 5.6 + d * 1.3, 4.9, -12.0), .52, '#1c1424'))
v.add('neckA', tube([(0, 20.5, -3), (0, 26, -7), (0, 31.6, -8.2)], [3.6, 2.9, 2.4], ds, 13, 10)); v.add('neckA', tube([(0, 22, -6.0), (0, 26.2, -9.2), (0, 31.4, -10.1)], [2.0, 1.8, 1.5], belly, 10, 12, .45, (0, 0, 1)))
v.add('neckB', tube([(0, 30.6, -8.1), (0, 35, -7.4), (0, 38.6, -8.8)], [2.4, 2.2, 2.3], ds, 13, 8)); v.add('neckB', tube([(0, 31.2, -10.0), (0, 34.6, -9.2), (0, 37.0, -10.0)], [1.5, 1.4, 1.1], belly, 10, 8, .45, (0, 0, 1)))
for i in range(5): t = i / 4; v.add('neckA' if i < 3 else 'neckB', spike((0, 24 + t * 13, -3.4 - 2.2 * math.sin(t * 2.4)), (0, 27 + t * 13, -.4 - 2.0 * math.sin(t * 2.4)), 1.05, MID if i % 2 else HOT, (0, .5, .2), .45), 'g')
v.add('head', blob([ball((0, 40, -10.4), (3.0, 2.6, 3.2), ds), tube([(0, 39.8, -12), (0, 39.4, -15), (0, 39.2, -17.6)], [2.5, 2.0, 1.7], ds, 12, 6, .8), ball((1.7, 41.1, -11.6), (1.2, .9, 1.6), ds), ball((-1.7, 41.1, -11.6), (1.2, .9, 1.6), ds), ball((1.0, 40.2, -17.8), (.8, .7, .8), ds), ball((-1.0, 40.2, -17.8), (.8, .7, .8), ds)], .33, 1300, soft=.4))
for q in (1, -1):
    for sh, mt in ((eye(1.95, 40.9, -13.35, 2.1, 1.5, 18, '#fff27a', -34), 'g'), (tube([(1.9, 42, -9.2), (4.2, 44.6, -6.6), (5.4, 48.6, -5.6), (4.6, 53, -7.6)], [1.15, 1.0, .7, .02], horn, 10, 16), 'm'), (tube([(2.6, 40.4, -8.8), (5.0, 41.0, -6.6), (6.6, 43.4, -5.8)], [.85, .7, .02], horn, 8, 10), 'm'), (spike((2.5, 38.8, -9.6), (5.6, 37.4, -6.8), .9, MID, (.2, .3, 0), .4), 'g'), (spike((2.7, 39.8, -9.4), (6.4, 39.6, -6.4), .9, HOT, (.2, .3, 0), .4), 'g'), (ball((.85, 40.75, -18.45), (.3, .22, .2), HOT, sub=1), 'g')) + tuple((tube([(1.15 + .1 * i, 38.6, -17.2 + i * 1.5), (1.2 + .1 * i, 37.1 + .2 * i, -17.4 + i * 1.5)], [.36, .02], '#fffbe8', 6, 3), 'm') for i in range(3)): v.add('head', sh if q > 0 else mirror(sh), mt)
for i in range(3): v.add('head', spike((0, 42.3 - i * .2, -12.2 + i * 1.6), (0, 45.4 + i * .5, -10.0 + i * 1.9), .9, HOT if i % 2 else MID, (0, .4, .1), .45), 'g')
v.add('jaw', tube([(0, 38.0, -10.8), (0, 36.6, -13.6), (0, 36.6, -16.6)], [2.0, 1.75, 1.2], ds, 11, 7, .5)); v.add('jaw', tube([(0, 38.5, -11.2), (0, 37.4, -13.8), (0, 37.3, -16.2)], [1.5, 1.35, .7], HOT, 9, 7, .4), 'g'); [both(v, 'jaw', tube([(.95, 37.0, -16.2 + i * 1.6), (1.0, 38.2, -16.3 + i * 1.6)], [.3, .02], '#fffbe8', 6, 3)) for i in range(2)]
v.add('tail', tube([(0, 8.5, 5), (4, 6.4, 11), (11, 4.6, 12.4), (16.5, 4.4, 6.5), (17.8, 6.2, 0)], [3.2, 2.4, 1.7, 1.15, .5], ds, 11, 26)); v.add('tail', plate([(0, 2.8), (1.8, .4), (1.1, -1.4), (-1.1, -1.4), (-1.8, .4)], 1.0, HOT, rot(0, 90, 0) @ rot(0, 0, 0), (17.9, 7.8, -.8), .5), 'g')
for i, q in enumerate(((3.6, 8.9, 10.5), (9, 6.8, 12.9), (14.2, 6.2, 10.2), (17.2, 6.2, 4.4))): v.add('tail', spike(q, (q[0] * 1.03, q[1] + 2.6 - i * .3, q[2] + .8), 1.0 - i * .12, MID if i % 2 else HOT, (0, .2, 0), .45), 'g')
v.add2('arm', tube([(5.2, 17.8, -4.6), (8.4, 14.4, -7.6), (7.4, 11.4, -11.0)], [1.9, 1.4, 1.0], ds, 10, 9)); v.add2('arm', ball((7.3, 11.0, -11.6), (1.4, 1.1, 1.4), ds)); [v.add2('arm', spike((7.3 + d, 10.9, -12.4), (7.2 + d * 1.5, 9.4, -14.0), .5, '#1c1424')) for d in (-.9, 0, .9)]
mem = lambda p, n: mix(rgb('#7a1a22'), rgb('#ff8a2c'), smooth(34, 14, p[1]) * .9 + .1 * math.sin(p[0] * 1.2))
v.add2('wing', tube([(5.2, 23.6, 2.5), (11.5, 31.4, 4.2), (18.6, 36.2, 5.5)], [1.6, 1.25, .95], ds, 9, 10)); v.add2('wing', plate([(5.4, 23.2), (18.6, 35.8), (17.2, 25), (15.5, 19.6), (12.6, 21.4), (10.4, 16.4), (7.6, 18.6)], .5, mem, Matrix.Rotation(-.22, 3, 'Y'), (.6, 0, 3.2))); v.add2('wing', spike((18.4, 36.4, 5.6), (19.6, 40.4, 4.2), .9, '#1c1424'))
for tip, md in (((37, 40, 9), (28.5, 42.6, 7.4)), ((35, 27, 9.6), (28, 33, 7.8)), ((27.5, 17.4, 8.8), (24, 26, 7.4))): v.add2('wingB', tube([(18.4, 36, 5.5), md, tip], [.95, .62, .06], ds, 8, 10))
v.add2('wingB', plate([(18.4, 36), (28.5, 41.9), (36.8, 39.8), (33.0, 33.4), (34.8, 27.2), (29.4, 25.4), (27.4, 17.6), (22.2, 20.4), (17.6, 24.6)], .5, mem, Matrix.Rotation(-.16, 3, 'Y'), (.25, 0, 3.4)))
for pts in ([(20, 34, 7.2), (25, 35, 8.0), (31, 33.6, 8.9)], [(19.6, 31, 7.2), (23, 27, 7.9), (26, 21, 8.3)]): v.add2('wingB', tube(pts, [.05, .26, .04], HOT, 5, 6), 'g')
for sg in ('head', 'jaw'):
    at = Vector((0, 38.4, -9))
    for shapes in v.segs[sg]['mats'].values():
        for i, q in enumerate(shapes):
            for w_ in q.bm.verts: w_.co = B(at + (Vector(R(w_.co)) - at) * 1.28)
            shapes[i] = Shape(q.bm, lambda p, n, c=q.color: c(tuple(at + (Vector(p) - at) / 1.28), n), q.hard)
out['VolcanoDragon'] = v

names = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
look = 'look' in names; names = [q for q in names if q != 'look'] or list(out)
H = dict(FireLizard=8, MagmaTurtle=10.5, LavaHound=12, ObsidianKnight=17, VolcanoDragon=56)
for q in names:
    fresh(); a = out[q].bake()
    if not look: a.export()
    P = np.concatenate([m_['V'] for m_ in a.meshes]); print(q, a.tris(), 'tris', len(a.meshes), 'meshes; low', P.min(0).round(1), 'high', P.max(0).round(1)); a.to_scene(); hh = H[q]
    render(ROOT / f'assets/preview/{q}.png', (hh * .85, hh * .8, -hh * 1.8), (0, hh * .46, 0), lens=48, size=(900, 900))
