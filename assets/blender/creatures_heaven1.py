"""The Heavenly Palace's first three creatures.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_heaven1.py [-- look CloudRam]
   With "look" as the first name, only pictures are made (several sides on a pale sky, in .tmp/look) and no game file is touched.
   "pose=<file.json>" after it bends the model the way MOVES does, see tools/pose_dump.luau."""
import sys, json, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'creatures.py').read_text(); exec(compile(_src[:_src.index('out = {}')], 'creatures.py', 'exec'))
out = {}
def both(a, seg, sh, mat='m'): a.add(seg, sh, mat); a.add(seg, mirror(sh), mat)
def ramp(*cs): cs = [rgb(c) for c in cs]; return lambda t: (lambda x, i: mix(cs[i], cs[i + 1], x - i))(max(0, min(.9999, t)) * (len(cs) - 1), int(max(0, min(.9999, t)) * (len(cs) - 1)))
def bolt(L, w, color, m=None, at=(0, 0, 0), thick=.22):
    """A lightning flash hanging down from `at`."""
    # three slanted pieces, because plate() fills the notches of a zigzag
    bm = bmesh.new()
    for o in ([(-.45, 0), (.45, 0), (.08, -.42), (-.62, -.42)], [(-.02, -.30), (.62, -.30), (.16, -.72), (-.40, -.72)], [(.02, -.60), (.52, -.60), (-.35, -1)]):
        q = plate([(x * w, y * L) for x, y in o], thick, color, m, at); me = bpy.data.meshes.new('x'); q.bm.to_mesh(me); bm.from_mesh(me); bpy.data.meshes.remove(me)
    return Shape(bm, color, 20)
FLASH, SKY, GOLD = '#ffe23c', '#36c8ff', '#ffc02e'
gold2 = lambda p, n: mix(rgb('#8f4a08'), rgb('#ffd24a'), .45 + .5 * n[1] + .25 * n[0] - .1 * n[2])

# ------------------------------------------------------------------ Cloud Ram: its wool is a thundercloud, and it strikes out of the belly
c = Asset('CloudRam').seg('body', (0, 4.6, .2)).seg('head', (0, 5.9, -2.6), 'body').seg('jaw', (0, 5.0, -4.3), 'head').seg('tail', (0, 5.4, 3.3), 'body').seg('boltA', (.3, 3.6, -.4), 'body').seg('boltB', (-.4, 3.6, 1.3), 'body')
c.seg2('legF', (1.25, 3.7, -1.5), 'body').seg2('shinF', (1.3, 1.9, -1.45), 'legF').seg2('legB', (1.2, 3.7, 1.9), 'body').seg2('shinB', (1.25, 1.9, 2.15), 'legB')
storm = ramp('#2b2466', '#4a45a0', '#8a8fe0', '#dbe2ff', '#f7f8ff')
wool = lambda p, n: storm(.40 + .36 * n[1] + .055 * (p[1] - 5.2) + .05 * n[0])
face = lambda p, n: mix(rgb('#191a44'), rgb('#4b55a6'), .45 + .5 * n[1] + .15 * n[0]); leg_ = lambda p, n: mix(rgb('#16163c'), rgb('#434a98'), .4 + .3 * n[0] - .3 * n[2] + .12 * p[1])
rnd = random.Random(12); puffs = [ball((0, 5.3, .3), (2.1, 1.7, 2.9), wool)]
for i in range(9):
    a = i / 9 * math.tau; puffs.append(ball((math.sin(a) * 1.75, 5.05 + .15 * (i % 2), .4 + math.cos(a) * 2.45), rnd.uniform(1.1, 1.35), wool))
for x, y, z, r_ in ((0, 6.75, -1.5, 1.35), (.95, 6.5, -.3, 1.2), (-.95, 6.55, .1, 1.25), (.2, 7.0, .8, 1.3), (.9, 6.3, 1.7, 1.15), (-.85, 6.35, 1.9, 1.1), (1.7, 5.9, .9, .95), (-1.75, 5.9, -.5, .95), (1.75, 5.9, -.9, .9), (-1.7, 5.85, 1.2, .9), (0, 6.2, 2.7, 1.05), (0, 5.6, -2.5, 1.35), (.9, 4.3, -1.0, .9), (-.9, 4.2, .3, .95), (.9, 4.2, 1.6, .9), (0, 4.15, -.1, .95), (0, 4.75, -2.35, 1.35), (2.0, 5.45, .35, 1.05), (-2.0, 5.45, .35, 1.05)): puffs.append(ball((x, y, z), r_, wool))
c.add('body', blob(puffs, .17, 2300, relax=1, soft=.12, hard=80))
curl = [(3.02 - .02 * i, 5.5 + math.cos(q) * r_, .35 + math.sin(q) * r_) for i, (q, r_) in enumerate((math.radians(-60 + i * 50), .95 * (1 - i / 14)) for i in range(12))]
both(c, 'body', tube([(2.7, 5.25, -1.55), (2.9, 5.75, -1.05)] + curl, [.03, .15, .16, .15, .13, .1], SKY, 6, 40, 1, (1, 0, 0)), 'g')
for nm, x, z, s_, ry in (('boltA', .3, -.6, 3.3, 40), ('boltB', -.4, 1.25, 2.9, -52)): c.add(nm, bolt(s_, 1.35, FLASH, rot(0, ry, 0), (x, 4.0, z), .3), 'g')
c.add('head', blob([ball((0, 6.35, -3.5), (1.15, 1.1, 1.2), face), tube([(0, 6.1, -4.0), (0, 5.55, -4.9), (0, 5.2, -5.5)], [1.0, .82, .62], face, 11, 6, .92), ball((.62, 6.15, -4.1), (.45, .42, .6), face), ball((-.62, 6.15, -4.1), (.45, .42, .6), face)], .12, 900, soft=.2))
c.add('head', blob([ball((0, 7.35, -3.5), (.95, .7, .9), wool), ball((.6, 7.15, -3.0), .7, wool), ball((-.6, 7.15, -3.0), .7, wool), ball((0, 7.05, -4.2), .6, wool), ball((0, 7.9, -3.2), .55, wool), ball((.35, 6.85, -4.5), .33, wool), ball((-.3, 6.8, -4.55), .3, wool)], .11, 700, relax=1, soft=.1))
RIB = 15; TH = [math.radians(8 + i * 27) for i in range(RIB)]
hp = [(.45, 7.0, -3.75)] + [(1.0 + 1.75 * (i / (RIB - 1)) ** 1.25, 6.75 + math.cos(t) * (1.75 - .95 * i / (RIB - 1)), -2.75 + math.sin(t) * (1.75 - .95 * i / (RIB - 1))) for i, t in enumerate(TH)]
hr = [(.66 * (1 - .8 * (i / 44) ** 1.7)) * (1.0 if i % 3 else .84) for i in range(45)]
horn_c = lambda p, n: mix(rgb('#9c560c'), rgb('#ffd95c'), .45 + .45 * n[1] + .3 * abs(n[0]))
for k in (1, -1):
    f_ = (lambda s: s) if k > 0 else mirror
    c.add('head', f_(tube(hp[:-2], hr[:39], horn_c, 8, 40, 1, (1, 0, 0), 32))); c.add('head', f_(tube(hp[-4:], [.36, .3, .2, .02], FLASH, 8, 9, 1, (1, 0, 0))), 'g')
    c.add('head', f_(eye(.72, 6.32, -4.72, 1.0, .74, 16, SKY, -34)), 'g'); c.add('head', f_(ball((.27, 5.4, -5.52), (.12, .09, .1), '#0b0c26', sub=1)))
    c.add('head', f_(spike((1.0, 5.75, -3.5), (2.6, 4.75, -3.5), .42, face, (0, .3, 0), .5))); c.add('head', f_(plate([(-.55, 0), (.5, .16), (.42, .34), (-.4, .2)], .3, '#0f1034', rot(0, -34, 14), (.72, 6.72, -4.72))))
c.add('head', bolt(1.1, .62, FLASH, rot(-34, 0, 0), (0, 6.62, -4.88), .14), 'g')
c.add('jaw', tube([(0, 5.1, -4.3), (0, 4.85, -5.0), (0, 4.85, -5.5)], [.6, .52, .34], face, 9, 5, .5)); c.add('jaw', blob([ball((0, 4.45, -5.0), .42, wool), ball((0, 4.0, -4.95), .32, wool), ball((.12, 3.65, -4.85), .2, wool)], .09, 200, relax=1, soft=.1))
c.add('body', ring(1.78, .17, gold2, (0, 5.4, -2.65), rot(-50, 0, 0), 22, 6)); c.add('body', ball((0, 3.7, -3.85), (.46, .5, .46), gold2)); c.add('body', ball((0, 3.3, -3.95), .17, SKY, sub=1), 'g')
c.add('tail', blob([ball((0, 5.5, 3.6), .72, wool), ball((0, 5.95, 4.15), .62, wool), ball((0, 5.4, 4.3), .5, wool)], .11, 260, relax=1, soft=.1))
for a, s, z, kz in (('legF', 'shinF', -1.5, 0), ('legB', 'shinB', 1.9, .3)):
    c.add2(a, tube([(1.2, 4.3, z), (1.3, 3.0, z), (1.3, 1.8, z + kz * .8)], [.8, .6, .46], leg_, 9, 6, 1, (0, 0, 1))); c.add2(a, blob([ball((1.4, 3.85, z), .92, wool), ball((1.75, 3.5, z - .35), .6, wool), ball((1.7, 3.5, z + .45), .6, wool)], .13, 260, relax=1, soft=.1))
    c.add2(s, tube([(1.3, 2.0, z + kz * .8), (1.3, 1.1, z + kz * .5), (1.3, .6, z)], [.48, .37, .42], leg_, 9, 5, 1, (0, 0, 1))); c.add2(s, lathe([(.44, 1.0), (.5, .85), (.6, .1), (.58, 0), (.02, 0)], gold2, 9, (1.3, 0, z - .08)))
    c.add2(s, blob([ball((1.3 + math.sin(q) * .5, 1.05 + .08 * (j % 2), z + math.cos(q) * .5), .36, wool) for j, q in enumerate([i / 6 * math.tau for i in range(6)])], .1, 180, relax=1, soft=.1))
out['CloudRam'] = c

# ------------------------------------------------------------------ Jade Rabbit: hugs a glowing mortar and pounds it with a pestle as big as itself
j = Asset('JadeRabbit').seg('body', (0, 2.6, .5)).seg('head', (0, 5.8, -.4), 'body').seg('scarf', (0, 5.7, .9), 'body').seg('tail', (0, 1.8, 2.2), 'body').seg('mortar', (0, 3.4, -2.75), 'body').seg('pestle', (.3, 3.6, -2.75), 'body').seg('armR', (1.35, 5.0, -.4), 'body').seg('armL', (-1.35, 5.0, -.4), 'body')
j.seg2('ear', (.6, 7.9, -.5), 'head').seg2('leg', (1.6, 2.3, .7), 'body').seg2('foot', (1.85, .55, 1.3), 'leg')
jade, cream = ramp('#0b5a4c', '#17936f', '#3fd39a', '#a4f7cd'), ramp('#c9b98a', '#fff3cf', '#fffdf2'); PINK, MOON = '#ff4fc0', '#ffd83a'
fur = lambda p, n: jade(.48 + .42 * n[1] + .1 * n[0] - .06 * n[2]); fluff = lambda p, n: cream(.5 + .5 * n[1] - .12 * n[2])
coat = lambda p, n: mix(fur(p, n), fluff(p, n), smooth(.35, .6, -n[2] - .30 * abs(p[0])) * smooth(5.9, 5.2, p[1]))
j.add('body', blob([ball((0, 2.6, .5), (2.0, 2.0, 1.95), coat), ball((0, 4.5, 0), (1.5, 1.5, 1.35), coat), ball((0, 5.4, -.3), (1.05, .8, 1.0), coat)], .17, 900))
j.add('head', blob([ball((0, 7.0, -.8), (1.6, 1.35, 1.45), fur), ball((.62, 6.45, -1.75), (.72, .56, .62), fluff), ball((-.62, 6.45, -1.75), (.72, .56, .62), fluff), ball((0, 6.0, -1.5), (.6, .45, .6), fluff), ball((1.25, 6.6, -.7), (.6, .7, .8), fur), ball((-1.25, 6.6, -.7), (.6, .7, .8), fur)], .13, 1100, soft=.12))
j.add('head', ball((0, 6.86, -2.36), (.26, .19, .16), PINK, sub=2)); j.add('head', plate([(-.27, 0), (.27, 0), (.24, -.55), (.03, -.6), (0, -.1), (-.03, -.6), (-.24, -.55)], .16, '#fffef6', rot(-6, 0, 0), (0, 6.12, -2.22)))
# two arcs bent towards the middle: plate() fills the hollow of a moon
def moon(r, color, m, at): return tube([Vector(at) + m @ Vector((math.cos(q) * r, math.sin(q) * r, 0)) for q in [math.radians(55 + i * 31) for i in range(9)]], [.01, r * .2, r * .32, r * .36, r * .32, r * .2, .01], color, 6, 16, .6, tuple(m @ Vector((0, 0, 1))))
j.add('head', moon(.5, MOON, rot(24, 0, -20), (0, 7.9, -1.95)), 'g')
for k in (1, -1):
    f_ = (lambda s: s) if k > 0 else mirror
    j.add('head', f_(eye(.78, 7.18, -2.12, 1.0, .82, 16, PINK, -26)), 'g'); j.add('head', f_(plate([(-.55, 0), (.55, .16), (.45, .38), (-.4, .22)], .26, '#0b4a40', rot(0, -26, 16), (.8, 7.6, -2.12))))
    for i, y in enumerate((6.55, 6.35)): j.add('head', f_(tube([(1.05, y, -2.0), (1.9, y + .1 - i * .15, -2.15), (2.6, y + .3 - i * .5, -1.9)], [.05, .04, .01], '#0b4a40', 4, 5)))
j.add2('ear', tube([(.6, 7.7, -.5), (.95, 8.9, -.45), (1.35, 10.1, -.1), (1.55, 11.1, .55)], [.42, .74, .62, .05], fur, 9, 11, .42, (0, 0, 1))); j.add2('ear', tube([(.68, 8.15, -.78), (.97, 9.0, -.76), (1.3, 9.95, -.42), (1.47, 10.6, .02)], [.1, .44, .36, .04], PINK, 7, 8, .3, (0, 0, 1)), 'g')
clay = lambda p, n: mix(rgb('#35206e'), rgb('#8d6be0'), .4 + .5 * n[1] + .2 * n[0]); bo = (0, 0, -2.85)
j.add('mortar', lathe([(.95, 2.15), (1.0, 2.4), (.8, 2.65), (1.25, 2.95), (1.6, 3.6), (1.68, 4.35), (1.5, 4.4), (1.4, 4.05), (.02, 4.0)], clay, 16, bo)); j.add('mortar', ring(1.66, .19, gold2, (0, 4.4, bo[2]), None, 20, 6)); j.add('mortar', ring(.98, .16, gold2, (0, 2.22, bo[2]), None, 16, 5)); j.add('mortar', lathe([(1.48, 4.1), (1.1, 4.42), (.02, 4.5)], PINK, 14, bo), 'g')
for i in range(5):
    a = math.radians(-60 + i * 30); tm = Matrix.Rotation(-a, 3, 'Y') @ rot(-14, 0, 0); at = (math.sin(a) * 1.66, 3.62, bo[2] - math.cos(a) * 1.66)
    j.add('mortar', moon(.42, MOON, tm, at) if i == 2 else plate([(0, .3), (.22, 0), (0, -.3), (-.22, 0)], .16, MOON, tm, at), 'g')
for x, y, z, r_ in ((-.7, 4.95, -3.2, .24), (-.2, 5.5, -3.5, .16), (-.95, 5.7, -2.7, .13)): j.add('mortar', ball((x, y, z), r_, PINK, sub=1), 'g')
AX = Vector((.72, 1, -.03)).normalized(); PM = Vector((0, 1, 0)).rotation_difference(AX).to_matrix(); P0 = (.25, 3.75, -2.85); wood = lambda p, n: mix(rgb('#35206e'), rgb('#8d6be0'), .4 + .5 * n[1] + .2 * n[0])
j.add('pestle', lathe([(.02, -.2), (.6, 0), (.8, .5), (.72, 1.2), (.36, 1.75), (.3, 3.4), (.36, 4.6), (.78, 5.1), (1.02, 5.8), (.98, 6.6), (.62, 7.15), (.02, 7.3)], wood, 12, P0, PM))
for h_, r_ in ((1.75, .42), (4.62, .46), (5.35, .96), (6.7, .98)): j.add('pestle', ring(r_, .15, gold2, tuple(Vector(P0) + AX * h_), PM, 14, 5))
j.add('pestle', ring(1.03, .17, PINK, tuple(Vector(P0) + AX * 6.02), PM, 16, 5), 'g'); j.add('pestle', ball(tuple(Vector(P0) + AX * 7.35), .34, PINK, sub=2), 'g')
G = Vector(P0) + AX * 2.55
j.add('armR', tube([(1.25, 5.05, -.4), (2.35, 4.75, -1.2), tuple(G + Vector((.25, -.1, .35)))], [.72, .62, .5], fur, 9, 8)); j.add('armR', ball(tuple(G + Vector((0, 0, .02))), (.62, .56, .6), fluff, sub=2))
j.add('armL', tube([(-1.25, 5.05, -.4), (-2.35, 4.1, -1.1), (-1.95, 3.5, -2.6)], [.72, .62, .5], fur, 9, 8)); j.add('armL', ball((-1.55, 3.5, -3.1), (.55, .55, .65), fluff, sub=2))
silk = lambda p, n: mix(rgb('#8a5a08'), rgb('#ffcf3e'), .5 + .4 * n[1] + .2 * n[0]); j.add('body', ring(1.12, .34, silk, (0, 5.72, -.3), rot(-8, 0, 0), 18, 7, squash=.8))
for q in (1, -1): j.add('scarf', tube([(q * .15, 5.7, .75), (q * .6, 5.6, 1.7), (q * .95, 4.9, 2.6), (q * (1.5 if q > 0 else 1.1), 4.9, 3.6)], [.3, .5, .62, .4], silk, 7, 10, .22))
j.add('scarf', ball((0, 5.7, .85), (.42, .36, .3), silk, sub=2))
j.add('tail', blob([ball((0, 1.8, 2.5), .72, fluff), ball((.3, 2.2, 2.8), .45, fluff), ball((-.3, 2.05, 2.9), .45, fluff), ball((0, 1.6, 3.0), .42, fluff)], .12, 260, relax=1))
j.add2('leg', blob([ball((1.7, 1.95, .6), (1.0, 1.55, 1.6), fur), ball((1.8, .95, 1.1), (.75, .75, .95), fur)], .17, 420)); j.add2('foot', blob([tube([(1.85, .55, 1.6), (1.95, .55, -.4), (2.1, .5, -1.9)], [.58, .56, .66], fur, 10, 7, .8), ball((2.1, .5, -2.1), (.78, .5, .7), fluff)], .13, 380, soft=.12))
for d in (-.38, 0, .38): j.add2('foot', ball((2.1 + d, .42, -2.62), (.25, .3, .32), fluff, sub=2))
j.add2('foot', ring(.64, .12, gold2, (1.95, .72, -.5), rot(90, 0, 0), 14, 5, squash=1))
out['JadeRabbit'] = j

# ------------------------------------------------------------------ Storm Crane: every other wing feather is a flash of lightning
s = Asset('StormCrane').seg('body', (0, 7.2, .3)).seg('neckA', (0, 8.3, -1.6), 'body').seg('neckB', (0, 10.9, -2.3), 'neckA').seg('head', (0, 12.8, -2.4), 'neckB').seg('jaw', (0, 12.75, -3.4), 'head').seg('tail', (0, 7.0, 2.5), 'body')
s.seg2('wing', (1.2, 8.4, -.3), 'body').seg2('wingB', (4.5, 10.2, .5), 'wing').seg2('leg', (.95, 6.3, .5), 'body').seg2('shin', (1.0, 3.5, 1.0), 'leg')
plume, night = ramp('#24407e', '#4a7cc4', '#9fd2f7', '#f2fbff'), ramp('#0c1030', '#1e2a66', '#3f55a8'); CROWN, LEGS = '#ff2f45', lambda p, n: mix(rgb('#9c3a10'), rgb('#ff9a3a'), .5 + .4 * n[1] - .25 * n[2])
down = lambda p, n: plume(.40 + .34 * n[1] - .14 * n[2]); dark = lambda p, n: night(.45 + .4 * n[1] - .1 * n[2])
def feather(a, seg, p0, d, up, L, w, c0, c1, mat='m'):
    """A flat pointed feather, dark at the root and light at the tip, or the other way round."""
    p0, d = Vector(p0), Vector(d).normalized(); up = Vector(up); f0, f1 = rgb(c0), rgb(c1); bow = up.normalized() * -.07 * L
    a.add2(seg, tube([p0, p0 + d * L * .5 + bow, p0 + d * L], [w * .5, w, w * .96, w * .72, .02], lambda p, n: mix(f0, f1, smooth(.35, .95, (Vector(p) - p0).dot(d) / L)), 6, 6, .2, tuple(up)), mat)
s.add('body', blob([ball((0, 7.7, -.9), (1.6, 1.65, 1.6), down), ball((0, 7.2, .7), (1.65, 1.5, 1.9), down), ball((0, 6.9, 2.0), (1.1, .95, 1.2), down), ball((.95, 6.6, .5), (.8, .95, 1.0), down), ball((-.95, 6.6, .5), (.8, .95, 1.0), down)], .17, 900))
for i, (x, y, L_) in enumerate(((0, 7.6, 1.5), (.5, 7.9, 1.3), (-.5, 7.9, 1.3), (.95, 8.1, 1.05), (-.95, 8.1, 1.05), (.28, 8.3, 1.3), (-.28, 8.3, 1.3))): s.add('body', spike((x, y + .1, -2.15 + abs(x) * .35), (x * 1.15, y - L_, -2.75 + abs(x) * .5), .42, '#f2fbff' if i > 2 else '#cfe8ff', (0, 0, -.3), .5))
s.add('neckA', tube([(0, 8.0, -1.4), (0, 9.4, -2.75), (0, 11.0, -2.35)], [1.0, .72, .56], lambda p, n: mix(down(p, n), dark(p, n), smooth(8.4, 9.4, p[1])), 10, 9, 1, (1, 0, 0)))
s.add('neckB', tube([(0, 10.8, -2.4), (0, 11.9, -2.0), (0, 12.8, -2.5)], [.57, .5, .5], dark, 10, 7, 1, (1, 0, 0)))
s.add('neckA', ring(.84, .15, gold2, (0, 9.05, -2.4), rot(-42, 0, 0), 16, 6)); s.add('neckA', ball((0, 8.75, -3.2), (.34, .42, .26), gold2, sub=2)); s.add('neckA', ball((0, 8.75, -3.42), .2, SKY, sub=1), 'g')
s.add('head', blob([ball((0, 12.95, -2.8), (.72, .66, .85), dark), ball((0, 12.85, -3.4), (.46, .42, .5), dark), ball((.42, 12.7, -2.7), (.42, .4, .7), '#f2fbff'), ball((-.42, 12.7, -2.7), (.42, .4, .7), '#f2fbff')], .09, 520, soft=.08))
beak = lambda p, n: mix(rgb('#b8640c'), rgb('#ffe27a'), smooth(-3.6, -6.4, p[2]) * .5 + .3 + .25 * n[1]); s.add('head', tube([(0, 12.95, -3.5), (0, 12.86, -5.0), (0, 12.5, -6.7)], [.42, .27, .02], beak, 7, 7, .75)); s.add('jaw', tube([(0, 12.68, -3.3), (0, 12.6, -4.8), (0, 12.42, -6.1)], [.32, .2, .02], beak, 6, 6, .6))
s.add('head', ball((0, 13.42, -2.85), (.5, .3, .68), CROWN, sub=2), 'g')
for x, y, z, L_ in ((0, 13.5, -2.7, 1.9), (.24, 13.4, -2.4, 1.6), (-.24, 13.4, -2.4, 1.6), (0, 13.2, -2.1, 1.5)): s.add('head', spike((x, y, z), (x * 2.6, y + L_ * .42, z + L_), .24, CROWN, (0, .22, 0), .5), 'g')
for k in (1, -1): f_ = (lambda q: q) if k > 0 else mirror; s.add('head', f_(eye(.5, 13.02, -3.4, .56, .46, 16, FLASH, -58)), 'g')
UP = (-.25, .15, -1)
s.add2('wing', tube([(1.0, 8.4, -.3), (2.6, 9.9, -.1), (4.6, 10.25, .5)], [.85, .62, .5], down, 9, 8, .75, (0, 0, 1))); s.add2('wingB', ball((4.55, 10.2, .5), (.62, .56, .52), down, sub=2)); s.add2('wingB', ring(.62, .13, gold2, (4.2, 10.2, .4), rot(0, 0, 82), 14, 5))
for i in range(6):
    t = i / 5; p0 = Vector((1.5, 8.7, .1)).lerp(Vector((4.3, 10.1, .65)), t) + Vector((0, .25 * math.sin(t * 3.1), 0)); a_ = math.radians(168 - t * 24); feather(s, 'wing', p0, (math.sin(a_), math.cos(a_), .32), UP, 3.0 + 1.0 * t, .46, '#4a7cc4', '#10163f')
    if i < 5: feather(s, 'wing', p0 + Vector((.2, .1, -.28)), (math.sin(a_), math.cos(a_), .26), UP, 1.7 + .5 * t, .44, '#8fc6f2', '#f2fbff')
for i in range(8):
    t = i / 7; a_ = math.radians(38 + t * 104); d_ = Vector((math.sin(a_), math.cos(a_), .12 + .22 * t)); p0 = Vector((4.7, 10.2, .6)) + d_ * .3; L_ = 4.5 - abs(t - .35) * 1.3
    if i % 2 == 0: feather(s, 'wingB', p0, d_, UP, L_, .5, '#3f66b8', '#0c1030')
    else:
        q = bolt(L_ * .8, 1.0, FLASH, Vector((0, -1, 0)).rotation_difference(d_).to_matrix(), tuple(p0 + d_ * .95 + Vector((0, 0, .1))), .24); s.add2('wingB', q, 'g')
    if i % 2 == 0: feather(s, 'wingB', p0 + Vector((-.1, 0, -.3)), d_, UP, 1.9, .42, '#8fc6f2', '#f2fbff')
s.add('tail', blob([ball((0, 6.9, 2.6), (.95, .7, 1.0), down), ball((0, 6.8, 3.2), (.7, .5, .8), down)], .15, 200))
for i in range(3): x = .25 + i * .42; both(s, 'tail', tube([(x * .8, 6.95 - i * .08, 2.9), (x * 1.5, 7.2 - i * .2, 4.4), (x * 2.2, 6.5 - i * .3, 5.9 - i * .4)], [.24, .46, .42, .3, .02], lambda p, n: mix(rgb('#4a7cc4'), rgb('#0c1030'), smooth(3.4, 5.4, p[2])), 6, 7, .2))
both(s, 'tail', bolt(3.7, .95, FLASH, Vector((0, -1, 0)).rotation_difference(Vector((.3, .3, 1)).normalized()).to_matrix(), (.35, 7.1, 3.0), .22), 'g')
s.add2('leg', tube([(.95, 6.6, .4), (.98, 5.0, .7), (1.0, 3.5, 1.0)], [.72, .36, .26], lambda p, n: mix(LEGS(p, n), down(p, n), smooth(4.8, 5.5, p[1])), 9, 8, 1, (1, 0, 0))); s.add2('leg', ball((1.0, 3.5, 1.0), .36, LEGS, sub=2)); s.add2('shin', tube([(1.0, 3.5, 1.0), (1.0, 1.9, .55), (1.0, .3, .15)], [.27, .22, .27], LEGS, 8, 6, 1, (1, 0, 0))); s.add2('shin', ring(.31, .1, gold2, (1.0, 2.4, .7), rot(-16, 0, 0), 12, 5))
for dx, dz, L_ in ((0, -1, 1.7), (-.62, -.85, 1.35), (.62, -.85, 1.35), (0, 1, .8)):
    d_ = Vector((dx, 0, dz)).normalized(); s.add2('shin', tube([(1.0, .34, .15), tuple(Vector((1.0, .26, .15)) + d_ * L_ * .6), tuple(Vector((1.0, .16, .15)) + d_ * L_)], [.24, .2, .15], LEGS, 6, 4)); s.add2('shin', spike(tuple(Vector((1.0, .2, .15)) + d_ * L_ * .95), tuple(Vector((1.0, .03, .15)) + d_ * (L_ + .5)), .15, '#1e2a66'))
for sg in ('head', 'jaw'):
    at = Vector((0, 12.75, -2.4))
    for shapes in s.segs[sg]['mats'].values():
        for i, q in enumerate(shapes):
            for v_ in q.bm.verts: v_.co = B(at + (Vector(R(v_.co)) - at) * 1.28)
            shapes[i] = Shape(q.bm, lambda p, n, c=q.color: c(tuple(at + (Vector(p) - at) / 1.28), n), q.hard)
out['StormCrane'] = s

# ------------------------------------------------------------------ pictures and export
def posed(a, pose):
    """The same chain Mesh.puppet uses: each segment turns about its pivot, inside its parent."""
    M = {}
    for sn in a.order:
        g = a.segs[sn]; pv = Matrix.Translation(Vector(g['pivot'])); own = pv @ Matrix(pose.get(sn, Matrix.Identity(4))) @ pv.inverted(); M[sn] = (M[g['parent']] if g['parent'] else Matrix.Identity(4)) @ own
    for m_ in a.meshes: k = np.array(M[m_['seg']]); m_['V'] = m_['V'] @ k[:3, :3].T + k[:3, 3] + np.array([0, pose.get('bob', 0), 0])
def clear_stage():
    for o in list(bpy.context.scene.collection.objects):
        if o.type in ('LIGHT', 'CAMERA') or o.name.startswith('g'): bpy.data.objects.remove(o)
names = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
look = 'look' in names; pose = next((json.loads(pathlib.Path(q[5:]).read_text()) for q in names if q.startswith('pose=')), None); names = [q for q in names if q != 'look' and not q.startswith('pose=')] or list(out)
H = dict(CloudRam=10, JadeRabbit=12.5, StormCrane=16); L = ROOT / '.tmp/look'; L.mkdir(parents=True, exist_ok=True)
for q in names:
    fresh(); a = out[q].bake(); hh = H[q]
    if not look: a.export()
    P = np.concatenate([m_['V'] for m_ in a.meshes]); print(q, a.tris(), 'tris', len(a.meshes), 'meshes; low', P.min(0).round(1), 'high', P.max(0).round(1))
    if pose:
        rest = [m_['V'] for m_ in a.meshes]
        for i, ps in enumerate(pose[q]):
            fresh()
            for m_, v_ in zip(a.meshes, rest): m_['V'] = v_
            posed(a, ps); a.to_scene(); render(L / f'{q}_pose{i}.png', (hh * 1.5, hh * .7, -hh * 1.3), (0, hh * .46, 0), lens=48, size=(420, 420), bg=(.62, .76, .95))
        continue
    a.to_scene()
    if look:
        for i, (x, y, z) in enumerate(((.85, .8, -1.8), (0, .55, -2), (2, .5, 0), (-1.1, 1.0, 1.6))): clear_stage(); render(L / f'{q}_{i}.png', (hh * x, hh * y, hh * z), (0, hh * .46, 0), lens=48, size=(640, 640), bg=(.62, .76, .95))
    else: render(ROOT / f'assets/preview/{q}.png', (hh * .85, hh * .8, -hh * 1.8), (0, hh * .46, 0), lens=48, size=(900, 900))
