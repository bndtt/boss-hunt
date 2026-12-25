"""The Frozen Peaks' two strongest and its boss.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_frozen2.py [-- look back GlacierMammoth]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'creatures_heaven2.py').read_text(); exec(compile(_src[:_src.index('# ----')], 'creatures_heaven2.py', 'exec'))
from underworld_kit import stamp, finish
from scenery_parts import roof
from frost_kit import *
out = {}
def both2(a, sg, sh, mt='m'): a.add(sg, sh, mt); a.add(sg, mirror(sh), mt)
def many(a, sg, shapes, mt='m'): [a.add(sg, sh, mt) for sh in shapes]
def flake(c, r, m=None, thick=.16, color='#86c8f2'):
    """A snowflake: six arms with two branches each."""
    c, m = Vector(c), m or Matrix.Identity(3); o = []
    for i in range(6):
        a = i / 6 * math.tau; d, t = Vector((math.sin(a), math.cos(a), 0)), Vector((math.cos(a), -math.sin(a), 0)); w = r * thick * .55
        o.append(plate([tuple((d * x + t * y)[:2]) for x, y in ((0, -w), (r * .94, -w), (r * 1.06, 0), (r * .94, w), (0, w))], r * thick, color, m, tuple(c)))
        for u, L in ((.42, .34), (.68, .24)):
            for q in (1, -1): e = d * .7 + t * q * .72; f_ = Vector((-e.y, e.x, 0)); o.append(plate([tuple((d * u * r + e * x + f_ * y)[:2]) for x, y in ((0, -w * .8), (L * r, -w * .8), (L * r, w * .8), (0, w * .8))], r * thick * .9, color, m, tuple(c)))
    return o

# ------------------------------------------------------------------ Frost Owl: sleeps through the summer, and the summer never comes
w = Asset('FrostOwl').seg('body', (0, 3.4, 0)).seg('head', (0, 10.0, -.4), 'body').seg('mask', (0, 11.4, -2.2), 'head').seg2('wing', (3.0, 9.0, .4), 'body').seg2('tip', (4.6, 5.8, .8), 'wingR').seg('tail', (0, 3.6, 2.6), 'body').seg2('leg', (1.4, 2.6, -.3))
w.segs['tipL']['parent'] = 'wingL'
dn = fur('#7f9ccc', '#fbfdff'); steel = lambda p, n: mix(rgb('#1f4f9a'), rgb('#a8e4ff'), .44 + .44 * n[1] - .16 * n[2])
w.add('body', blob([ball((0, 5.8, .2), (3.4, 3.7, 3.0), dn), ball((0, 8.6, 0), (2.9, 2.3, 2.5), dn)], .34, 760, 5))
for r_ in range(5): # the breast is laid with small feathers, each edged in blue
    for i in range(7 - r_ % 2): a = (i - (6 - r_ % 2) / 2) * .30; y = 8.6 - r_ * 1.15; k = 2.82 + .5 * math.sin((9.2 - y) * .48); p = Vector((math.sin(a) * k, y, -math.cos(a) * k * .92 + .1)); w.add('body', plate([(-.5, .4), (.5, .4), (.46, -.3), (0, -.85), (-.46, -.3)], .16, lambda p, n, y=y: mix(rgb('#5a9ade'), rgb('#ffffff'), smooth(y - .75, y - .1, p[1])), rot(-12 + r_ * 5, -math.degrees(a), 0), tuple(p)))
w.add('head', blob([ball((0, 11.4, -.2), (2.7, 2.2, 2.3), dn), ball((1.6, 12.9, -.2), (.9, .8, .8), dn), ball((-1.6, 12.9, -.2), (.9, .8, .8), dn)], .26, 520, 4)); many(w, 'head', tufts((0, 10.2, -.1), (2.7, 1.0, 2.3), 16, 1.0, .6, dn, 3, .5, -.7, .3))
for q in (1, -1):
    for sh, mt in ((lathe([(1.35, -.2), (1.45, 0), (1.2, .18), (.1, .1)], lambda p, n: mix(rgb('#5a8ade'), rgb('#ffffff'), smooth(.7, 1.3, math.hypot(p[0] - 1.12, p[1] - 11.6))), 18, (1.12, 11.6, -2.15), rot(-90, 0, 0) @ rot(0, 0, 10)), 'm'), (ball((1.12, 11.6, -2.3), (.72, .74, .3), '#0c1c44', sub=2), 'm'), (ring(.6, .13, TEAL, (1.12, 11.6, -2.52), rot(90, 0, 0), 18, 5), 'g'), (ball((1.32, 11.86, -2.62), .17, '#ffffff', sub=1), 'g'), (tube([(.3, 12.2, -2.5), (1.2, 12.75, -2.55), (2.5, 13.6, -1.8)], [.12, .42, .1], steel, 6, 8), 'm')): w.add('mask', sh if q > 0 else mirror(sh), mt)
    for i in range(3): p0 = Vector((q * (1.5 + i * .35), 13.0 - i * .2, -.4 + i * .5)); w.add('head', crystal(p0, p0 + Vector((q * (.7 + i * .5), 2.8 - i * .7, .5)), .42 - .06 * i, glass('#2f7fd0', '#e8fbff', 12.5, 16), 5), 'c')
w.add('mask', tube([(0, 11.6, -2.45), (0, 11.0, -3.0), (0, 10.4, -2.85)], [.36, .32, .02], GOLD, 7, 6, .8, (1, 0, 0))); many(w, 'mask', flake((0, 12.75, -2.55), .62, rot(-8, 0, 0)), 'g')
def feathers(seg, root0, root1, d0, d1, L0, L1, n_, wd, col, z=0):
    for i in range(n_): u = i / max(1, n_ - 1); p = Vector(root0).lerp(Vector(root1), u) + Vector((0, 0, z)); d = Vector(d0).lerp(Vector(d1), u).normalized(); L = L0 + (L1 - L0) * u; w.add2(seg, tube([p, p + d * L * .5 + Vector((.1, 0, .1)), p + d * L * .86, p + d * L], [wd * .6, wd, wd * .8, .03], col, 6, 5, .28, (1, 0, .3)))
w.add2('wing', tube([(2.6, 9.4, .2), (3.9, 8.2, .3), (4.7, 5.9, .8)], [1.2, 1.25, .9], dn, 10, 7)); feathers('wing', (3.4, 8.8, -.6), (4.6, 6.4, .2), (.25, -1, -.05), (.1, -1, .15), 3.0, 3.2, 5, .62, dn, -.2); feathers('wing', (3.6, 8.4, .6), (4.7, 6.2, 1.2), (.2, -1, .1), (.05, -1, .25), 4.4, 4.2, 5, .7, steel, .3)
for i in range(5): u = i / 4; p = Vector((4.5, 5.9, -.1 + i * .5)); d = Vector((.12 - .1 * u, -1, .10 + .22 * u)).normalized(); w.add2('tip', crystal(p, p + d * (4.9 - .35 * i), .62, glass('#e8fbff', '#2f7fd0', .8, 6.4), 5), 'c')
w.add2('tip', ball((4.65, 5.9, .8), (.85, .8, 1.3), dn, sub=2))
for i in range(5): a = (i - 2) * .26; w.add('tail', tube([(math.sin(a) * .8, 3.8, 2.4), (math.sin(a) * 2.2, 2.6, 4.0 + .3 * math.cos(a)), (math.sin(a) * 3.4, 1.6, 5.6 + .5 * math.cos(a))], [.6, .75, .2], steel if i % 2 else dn, 6, 5, .3))
w.add2('leg', tube([(1.4, 2.9, -.3), (1.45, 1.6, -.2), (1.45, .7, -.3)], [1.05, .75, .42], dn, 9, 5)); [w.add2('leg', tube([(1.45, .55, -.3), (1.45 + d * .5, .5, -1.1), (1.45 + d * .95, .12, -1.9)], [.36, .28, .05], GOLD, 6, 4)) for d in (-1, 0, 1)]; w.add2('leg', tube([(1.45, .5, -.2), (1.45, .4, .6), (1.45, .1, 1.1)], [.32, .24, .05], GOLD, 6, 4))
out['FrostOwl'] = w

# ------------------------------------------------------------------ Snow Maiden: it only snows where she is standing
s = Asset('SnowMaiden').seg('robe', (0, 5.6, 0)).seg('hem', (0, 3.4, .4), 'robe').seg('torso', (0, 8.8, 0), 'robe').seg('head', (0, 13.4, -.1), 'torso').seg('hair', (0, 14.4, 1.0), 'head').seg2('lock', (1.2, 14.8, -.5), 'head').seg2('arm', (1.7, 12.2, 0), 'torso').seg2('sleeve', (3.3, 10.2, -1.4), 'armR').seg('shade', (3.6, 10.6, -2.1), 'armR').seg('fringe', (3.4, 19.4, -1.6), 'shade').seg('flakes', (0, 7, 0)).seg('bow', (0, 9.6, 1.5), 'torso')
s.segs['sleeveL']['parent'] = 'armL'
kim = lambda p, n: mix(mix(rgb('#5f8ede'), rgb('#ffffff'), smooth(1.0, 8.5, p[1])), rgb('#ffffff'), .18 + .3 * n[1] - .1 * n[2]); skin = lambda p, n: mix(rgb('#a8c4ec'), rgb('#ffffff'), .6 + .38 * n[1] - .16 * n[2]); hairc = lambda p, n: mix(mix(rgb('#0f1c4c'), rgb('#3f6ac0'), .5 + .5 * n[1]), rgb('#bff2ff'), .85 * smooth(8, 2.5, p[1])); obi = lambda p, n: mix(rgb('#1f3f9a'), rgb('#6a9af0'), .48 + .44 * n[1] - .12 * n[2])
RB = [(2.7, 2.6), (2.45, 4.0), (1.95, 6.0), (1.55, 8.0), (1.4, 9.2)]
s.add('robe', lathe([(.4, 2.8)] + RB + [(.4, 9.4)], kim, 28, m=Matrix.Diagonal((1, 1, .88)), hard=60, wob=lambda a, h: 1 + .05 * math.sin(a * 8) * smooth(8, 3, h))); s.add('robe', strip([(.75, 8.9, -1.35), (.9, 6.0, -1.85), (1.15, 3.0, -2.45)], [.5, .7, 1.1], .16, obi))
for i in range(14): a = i / 14 * math.tau; d = Vector((math.cos(a), 0, math.sin(a) * .9)); L = (3.0, 2.1, 2.6)[i % 3]; s.add('hem', tube([d * 2.35 + Vector((0, 3.6, 0)), d * 2.75 + Vector((0, 3.2 - L * .4, .5)), d * 2.3 + Vector((0, 3.3 - L, 1.4))], [.72, .6, .02], kim, 6, 5, .4, tuple(d)))
for x, y in ((-1.1, 4.4), (.2, 5.6), (-.7, 7.1), (1.55, 5.2)): z = -table([(h, r) for r, h in RB][::1] and [(r, h) for r, h in RB], y) * .88; ang = math.degrees(math.asin(max(-.9, min(.9, x / table(RB, y))))); m_ = rot(0, -ang, 0); many(s, 'robe', flake(tuple(m_ @ Vector((0, y, z - .12))), .46, m_, .14, '#4f8af0'))
s.add('torso', blob([ball((0, 10.6, 0), (1.35, 1.6, 1.15), kim), ball((0, 12.0, 0), (1.55, .95, 1.1), kim), tube([(0, 12.4, 0), (0, 13.7, -.1)], [.55, .5], skin, 9, 3)], .15, 420, 3)); [s.add('torso', strip([(q * 1.0, 12.75, -.3), (q * .55, 11.8, -1.08), (-q * .35, 10.5, -1.2)], [.42, .46, .4], .18, obi if q > 0 else kim)) for q in (1, -1)]
s.add('torso', lathe([(1.5, 8.7), (1.6, 9.0), (1.55, 10.2), (1.45, 10.5)], obi, 20, m=Matrix.Diagonal((1, 1, .88)))); s.add('torso', ring(1.62, .13, GOLD, (0, 9.6, 0), Matrix.Diagonal((1, 1, .88)), 20, 5)); s.add('torso', ball((0, 9.6, -1.45), (.34, .34, .2), TEAL, sub=2), 'g')
for q in (1, -1): s.add('bow', strip([(q * .1, 9.8, 1.5), (q * 1.4, 10.8, 1.9), (q * 2.6, 10.2, 1.9), (q * 1.4, 9.4, 1.7), (q * .1, 9.6, 1.5)], [.6, 1.2, 1.4, 1.2, .6], .2, obi, (0, .5, .8), 12)); s.add('bow', strip([(q * .2, 9.5, 1.6), (q * .8, 7.4, 2.4), (q * 1.0, 4.8, 3.2)], [.7, 1.0, 1.3], .16, obi))
s.add('head', blob([ball((0, 14.9, -.1), (1.12, 1.3, 1.12), skin), ball((0, 14.2, -.45), (.7, .65, .65), skin)], .1, 460, 3))
for q in (1, -1):
    for sh, mt in ((tube([(.2, 14.85, -1.18), (.52, 14.98, -1.12), (.84, 14.86, -.98)], [.04, .12, .03], '#16264e', 5, 6), 'm'), (ball((.52, 14.78, -1.12), (.2, .13, .1), TEAL, sub=1), 'g'), (ball((.68, 14.35, -.98), (.2, .1, .08), '#ffb0c8', sub=1), 'm')): s.add('head', sh if q > 0 else mirror(sh), mt)
s.add('head', ball((0, 14.05, -1.1), (.17, .09, .08), '#e0406a', sub=1))
s.add('head', blob([ball((0, 15.4, .25), (1.35, 1.2, 1.25), hairc), ball((0, 16.5, .5), (.75, .6, .75), hairc), tube([(-1.15, 15.4, -.5), (0, 16.1, -1.05), (1.15, 15.4, -.5)], [.35, .42, .35], hairc, 8, 8)], .12, 460, 3)); s.add('hair', tube([(0, 15.4, .8), (0, 13.0, 1.6), (.1, 9.6, 1.8), (-.1, 6.0, 2.6), (.2, 2.8, 4.0)], [1.15, 1.35, 1.25, .95, .04], hairc, 11, 14, .55, (0, 0, 1))); [s.add('hair', tube([(q * .7, 14.6, .8), (q * 1.4, 11.4, 1.6), (q * 1.2, 7.4, 2.2), (q * 1.9, 4.2, 3.4)], [.6, .6, .5, .02], hairc, 8, 11, .6, (0, 0, 1))) for q in (1, -1)]
s.add2('lock', tube([(1.05, 15.4, -.45), (1.3, 13.6, -.75), (1.1, 11.6, -.95), (1.3, 9.9, -1.1)], [.32, .34, .26, .02], hairc, 7, 9, .7, (0, 0, 1)))
many(s, 'head', flake((-1.05, 16.0, -.75), .62, rot(-20, 40, 0)), 'g'); [s.add('head', tube([(q * .3, 16.6, .6), (q * 1.9, 17.5, .7)], [.08, .05], GOLD, 5, 1)) for q in (1, -1)]; [s.add('head', ball((q * 1.95, 17.55, .7), .2, TEAL, sub=1), 'g') for q in (1, -1)]
path = catmull([(1.5, 12.2, 0), (2.6, 11.4, -.4), (3.3, 10.6, -1.4), (3.5, 10.3, -2.1)], 8); SL = []
for i, p in enumerate(path): t = i / 8; SL.append([p + Vector((.96, 0, .28)) * math.cos(j / 14 * math.tau) * (.62 + .24 * t) + Vector((0, 1, 0)) * math.sin(j / 14 * math.tau) * ((.66) if math.sin(j / 14 * math.tau) > 0 else .7 + 3.6 * t ** 1.6) + Vector((0, 0, .8)) * max(0, -math.sin(j / 14 * math.tau)) * t for j in range(14)])
s.add2('arm', loft(SL, kim, 60)); s.add2('sleeve', strip([(3.45, 9.4, -1.9), (3.5, 7.6, -1.4), (3.7, 5.4, -.9), (4.0, 3.8, -.2)], [1.0, 1.5, 1.4, .1], .16, lambda p, n: mix(rgb('#ffffff'), rgb('#6a9af0'), smooth(9, 4, p[1])), (.6, 0, .8), 10)); s.add2('arm', ball((3.55, 10.35, -2.35), (.32, .34, .42), skin, sub=2)); s.add('armL', tube([(-3.55, 10.45, -2.5), (-3.7, 10.7, -3.1)], [.13, .05], skin, 5, 2)); many(s, 'armL', flake((-3.6, 11.6, -2.8), .75, rot(0, -14, 0)), 'g')
# the parasol: paper on ice ribs, with icicles for a fringe
SX, SZ = 3.6, -2.2; T_ = rot(6, 0, -7); top = lambda x, y, z: tuple(Vector((SX, 10.4, SZ)) + T_ @ Vector((x, y, z))); s.add('shade', tube([top(0, -2.6, 0), top(0, 4, 0), top(0, 10.6, 0)], [.12, .12, .12], '#2a4a9a', 6, 2, 1, (0, 0, 1)))
N = 14; bm = bmesh.new(); apex = bm.verts.new(B(top(0, 10.2, 0))); apex2 = bm.verts.new(B(top(0, 9.9, 0))); R1 = [bm.verts.new(B(top(math.cos(i / N * math.tau) * 2.8, 9.25 + (.12 if i % 2 else 0), math.sin(i / N * math.tau) * 2.8))) for i in range(N)]; R2 = [bm.verts.new(B(top(math.cos(i / N * math.tau) * 5.0, 7.6 + (.2 if i % 2 else 0), math.sin(i / N * math.tau) * 5.0))) for i in range(N)]; R3 = [bm.verts.new(B(top(math.cos(i / N * math.tau) * 4.9, 7.4 + (.2 if i % 2 else 0), math.sin(i / N * math.tau) * 4.9))) for i in range(N)]
for i in range(N): j_ = (i + 1) % N; bm.faces.new((apex, R1[i], R1[j_])); bm.faces.new((R1[i], R2[i], R2[j_], R1[j_])); bm.faces.new((R2[i], R3[i], R3[j_], R2[j_])); bm.faces.new((apex2, R3[j_], R3[i]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces); ax0 = Vector(top(0, 0, 0)); s.add('shade', Shape(bm, lambda p, n: (lambda r: mix(rgb('#f4fbff'), rgb('#3f7ae0'), smooth(3.6, 4.3, r) * smooth(5.2, 4.6, r) + smooth(1.6, 1.2, r)))(((Vector(p) - ax0) - (T_ @ Vector((0, 1, 0))) * (Vector(p) - ax0).dot(T_ @ Vector((0, 1, 0)))).length), 25))
[many(s, 'shade', flake(top(math.cos(a) * 3.0, 9.35, math.sin(a) * 3.0), .7, T_ @ rot(0, -math.degrees(a) + 90, 0) @ rot(-62, 0, 0), .14, '#5f9af0')) for a in (.2, 1.8, 3.3, 4.8)]; s.add('shade', ball(top(0, 10.7, 0), .3, GOLD, sub=1)); icicles(s, 'fringe', [top(math.cos(i / N * math.tau) * 4.85, 7.6, math.sin(i / N * math.tau) * 4.85) for i in range(N)], 1.7, .2)
for i in range(7): a = i / 7 * math.tau; many(s, 'flakes', flake((math.cos(a) * 5.4, 4 + 7 * ((i * .382) % 1) + 1, math.sin(a) * 5.4), .5 + .2 * (i % 3), rot(0, 90 - math.degrees(a), 20 * i), .16)[: 18], 'g')
out['SnowMaiden'] = s

# ------------------------------------------------------------------ Glacier Mammoth (boss): the palace of winter has no road to it, because it keeps walking
g = Asset('GlacierMammoth').seg('body', (0, 24, 2)).seg('head', (0, 33, -13), 'body').seg('trunkA', (0, 30, -20.5), 'head').seg('trunkB', (0, 21.5, -24), 'trunkA').seg('trunkC', (0, 13.6, -25), 'trunkB').seg2('ear', (6.4, 36, -13), 'head').seg('tail', (0, 28, 17), 'body').seg('palace', (0, 37, 3), 'body').seg('aurora', (0, 54, 4), 'palace').seg('skirt', (0, 24, 2), 'body')
for f_, x, z in (('F', 7.2, -8), ('B', 7.0, 11)): g.seg2('leg' + f_, (x, 22, z)).seg2('shin' + f_, (x + .2, 11.5, z + (.4 if f_ == 'F' else 1.4)), 'leg' + f_ + 'R')
for f_ in 'FB': g.segs['shin' + f_ + 'L']['parent'] = 'leg' + f_ + 'L'
wool = lambda p, n: mix(mix(rgb('#5476b8'), rgb('#eef7ff'), .5 + .42 * n[1] - .12 * n[2]), rgb('#8fd8ff'), .25 * smooth(14, 4, p[1])); hide = lambda p, n: mix(rgb('#2a4a8c'), rgb('#8fbcf0'), .46 + .42 * n[1] - .16 * n[2])
g.add('body', blob([ball((0, 27, -6), (10.6, 10.4, 9.6), wool), ball((0, 26, 5), (10.0, 9.6, 10.4), wool), ball((0, 25.4, 12), (8.6, 8.8, 7.6), wool), ball((0, 34, -8), (6.8, 5.4, 6.4), wool)], 1.0, 1300, 5))
many(g, 'body', tufts((0, 27, 2), (10.6, 9.6, 15.5), 44, 4.2, 2.6, wool, 2, .8, -.35, .75))
# a curtain of wool with ice frozen into its ends
for i in range(26):
    a = i / 26 * math.tau; d = Vector((math.sin(a) * 9.9, 0, 2 + math.cos(a) * 15.2)); L = 8.5 + 2.6 * (i % 3); o = Vector((math.sin(a), 0, math.cos(a) * .7)); g.add('skirt', tube([d + Vector((0, 23, 0)), d + o * 1.4 + Vector((0, 23 - L * .5, 0)), d + o * .6 + Vector((0, 23 - L, 0))], [2.3, 1.9, .05], wool, 6, 5, .5, tuple(o))); i % 2 or g.add('skirt', crystal(d + o * .7 + Vector((0, 25 - L, 0)), d + o * .7 + Vector((0, 20.4 - L, 0)), .7, glass('#dffaff', '#3f9ae0', 22 - L, 25 - L), 5), 'c')
g.add('head', blob([ball((0, 36.5, -16), (6.6, 7.0, 6.4), wool), ball((0, 31.4, -18.4), (4.8, 4.8, 4.4), hide), ball((0, 42, -14.5), (4.4, 4.0, 4.4), wool), ball((3.6, 30.4, -18.4), (2.3, 2.4, 2.6), hide), ball((-3.6, 30.4, -18.4), (2.3, 2.4, 2.6), hide)], .6, 1100, 4)); many(g, 'head', tufts((0, 41, -14.6), (5.6, 5.0, 5.2), 24, 3.6, 2.0, wool, 3, .5, -.3, .95))
for q in (1, -1):
    for sh, mt in ((eye(4.0, 36.2, -21.0, 2.9, 2.2, 12, '#0c1c44', -30), 'm'), (eye(4.02, 36.1, -21.3, 2.1, 1.4, 12, TEAL, -30), 'g'), (tube([(1.6, 38.0, -21.8), (4.0, 39.6, -21.0), (6.8, 38.6, -17.6)], [.5, 1.3, .3], wool, 7, 8), 'm')): g.add('head', sh if q > 0 else mirror(sh), mt)
    for P_, r0 in (([(3.4, 29.4, -20.4), (6.2, 22.4, -25.4), (8.6, 17.6, -33), (6.6, 21.6, -40.5), (2.6, 28.6, -42.5)], 1.9), ([(4.8, 30.4, -18.6), (9.6, 26.4, -21.4), (13.4, 24.2, -27), (12.6, 28.6, -32.4)], 1.35), ([(5.2, 32.4, -17), (10, 31.4, -17.6), (13.6, 32.6, -20.8), (13.8, 36.6, -23.4)], .95)):
        sh = tube(P_, [r0, r0 * .95, r0 * .8, r0 * .5, .04], ICE, 9, 18, 1, (0, 1, .1)); g.add('head', sh if q > 0 else mirror(sh), 'c'); PC = catmull(P_, 18)
        for k in ((2, 4) if r0 > 1.5 else (3,)): d = (PC[k + 1] - PC[k]).normalized(); o = d.cross(Vector((0, 0, 1))).normalized(); rg = ring(r0 * 1.08, r0 * .2, GOLD, tuple(PC[k]), Matrix((o, d, o.cross(d))).transposed(), 16, 5); g.add('head', rg if q > 0 else mirror(rg))
# forehead plate with the mark of winter
g.add('head', plate([(-3.4, 2.6), (0, 4.4), (3.4, 2.6), (3.0, -1.4), (0, -4.6), (-3.0, -1.4)], 1.1, STEEL, rot(-18, 0, 0), (0, 41.6, -20.4), .3)); many(g, 'head', flake((0, 41.9, -21.3), 2.3, rot(-18, 0, 0)), 'g'); g.add('head', ring(6.6, .5, RED, (0, 38.6, -15.4), rot(-32, 0, 0) @ Matrix.Diagonal((1, 1, .92)), 30, 5, squash=1.5))
for sg, P_, r_ in (('trunkA', [(0, 32, -20.4), (0, 27, -23.4), (0, 21, -24.2)], [3.0, 2.6, 2.2]), ('trunkB', [(0, 22, -24.1), (0, 17, -24.6), (0, 13, -25.2)], [2.2, 1.95, 1.7]), ('trunkC', [(0, 14, -25), (0, 9.6, -26.2), (0, 7.4, -29), (0, 8.6, -31.4)], [1.72, 1.5, 1.25, 1.0])):
    g.add(sg, tube(P_, r_, hide, 11, 8, 1, (1, 0, 0))); PC = catmull(P_, 6); [g.add(sg, tube([PC[k] + Vector((-r_[0] * .8, 0, .2)), PC[k] + Vector((0, .3, -r_[0] * 1.0)), PC[k] + Vector((r_[0] * .8, 0, .2))], [.1, .26, .1], '#2a4a8c', 4, 6)) for k in (2, 4)]
g.add2('ear', blob([ball((9.0, 34.4, -12.4), (3.6, 5.0, .9), wool, rot(0, 24, -14)), ball((8.8, 31.6, -12.6), (2.4, 3.2, .8), wool, rot(0, 24, -14))], .5, 300, 3)); g.add2('ear', ring(1.2, .26, GOLD, (10.2, 28.6, -13.4), rot(90, 30, 0), 16, 5)); g.add2('ear', spike((10.2, 27.4, -13.5), (10.2, 23.6, -13.6), .55, TEAL, (0, 0, 0), 1, 6, 4, (0, 0, 1)), 'g')
g.add('tail', tube([(0, 29, 17), (0, 27, 20.5), (0, 21, 22), (0, 15, 21.4)], [1.3, 1.0, .7, .5], wool, 8, 9, 1, (1, 0, 0))); many(g, 'tail', tufts((0, 15, 21.4), (1.0, 1.4, 1.0), 8, 2.6, 1.0, wool, 1, .9))
for f_, x, z, z2 in (('F', 7.2, -8, -7.6), ('B', 7.0, 11, 12.4)):
    g.add2('leg' + f_, ball((x - .9, 23.4, z), (4.6, 5.4, 5.2), wool, sub=3)); g.add2('leg' + f_, tube([(x - .4, 22.5, z), (x, 17, z), (x + .2, 11, z2)], [4.5, 4.3, 3.6], wool, 12, 6, 1, (0, 0, 1))); [g.add2('leg' + f_, sh) for sh in tufts((x, 15.5, z), (4.4, 4.6, 4.2), 12, 3.4, 2.0, wool, 4, .9, -.8, .4)]
    g.add2('shin' + f_, tube([(x + .2, 12.4, z2), (x + .3, 6, (z2 + z) / 2 - .4), (x + .3, 1.6, z - .4)], [3.5, 3.3, 3.8], wool, 12, 6, 1, (0, 0, 1))); [g.add2('shin' + f_, sh) for sh in tufts((x + .3, 6.4, z), (3.3, 3.2, 3.3), 11, 2.6, 1.7, wool, 7, .9, -.8, .5)]; g.add2('shin' + f_, lathe([(4.0, 0), (4.3, .6), (3.9, 2.0), (3.2, 2.4)], hide, 14, (x + .3, 0, z - .5))); [g.add2('shin' + f_, ball((x + .3 + d * 2.1, 1.0, z - 4.1 + abs(d) * .7), (1.05, 1.1, .8), ICE, sub=2), 'c') for d in (-1, 0, 1)]; g.add2('shin' + f_, ring(3.55, .5, GOLD, (x + .3, 4.6, z - .3), None, 20, 5))
# the palace of winter: a saddle of ice, two storeys and a tower, with a light in every window
sn = lambda p, n: mix(rgb('#7fa4de'), rgb('#ffffff'), .5 + .5 * n[1]); wall = lambda p, n: mix(rgb('#3f8ad8'), rgb('#e0f8ff'), .5 + .3 * n[1] - .24 * n[2]); tile = lambda p, n: mix(rgb('#1f3f8e'), rgb('#9fd0ff'), .42 + .55 * n[1])
[g.add('palace', strip([(q * 5.0, 37.6, z), (q * 9.6, 33.4, z), (q * 11.6, 26, z), (q * 11.4, 20, z)], [3.0, 3.4, 3.4, 2.6], .6, RED, (0, 0, 1), 10)) for q in (1, -1) for z in (-2.4, 7.4)]; [g.add('palace', strip([(q * 11.9, 21.6, z), (q * 11.8, 20.2, z)], [3.3, 3.0], .8, GOLD, (0, 0, 1), 2)) for q in (1, -1) for z in (-2.4, 7.4)]
g.add('palace', rock((0, 37.0, 3), (17, 5.6, 21), sn, 5, 26)); g.add('palace', box((0, 39.7, 3), (14.4, 1.6, 17), wall, None, .3))
y = 40.4
for i, (wd, dp, h) in enumerate(((10.4, 12.6, 5.2), (7.0, 8.6, 4.4), (4.0, 4.6, 4.2))):
    g.add('palace', box((0, y + h / 2, 3), (wd * .84, h, dp * .84), wall, None, .2)); g.add('palace', box((0, y + h * .46, 3), (wd * .86, h * .44, dp * .5), EMBER), 'g'); g.add('palace', box((0, y + h * .46, 3), (wd * .5, h * .5, dp * .86), EMBER), 'g'); [g.add('palace', tube([(qx * wd * .43, y, 3 + qz * dp * .43), (qx * wd * .43, y + h, 3 + qz * dp * .43)], [.36, .32], DEEP, 6, 1, 1, (0, 0, 1))) for qx in (1, -1) for qz in (1, -1)]
    g.add('palace', roof((0, y + h - .3, 3), wd * 1.42, dp * 1.36, 3.0 - i * .1, lift=2.0 - i * .3, col=tile, ridge=.45)); icicles(g, 'palace', [(qx * wd * .55, y + h - .5, 3 + qz * dp * .67) for qx in (-1, -.4, .4, 1) for qz in (1, -1)], 1.7, .24); y += h + 1.7
g.add('palace', spike((0, y - .4, 3), (0, y + 4.4, 3), .55, GOLD, (0, 0, 0), 1, 6, 4, (0, 0, 1))); [g.add('palace', crystal((qx * 6.2, 38.6, 3 + qz * 8.6), (qx * 8.4, 45.4 + qz, 3 + qz * 10.4), 1.2, glass('#2f7fd0', '#e8fbff', 38, 46), 5), 'c') for qx in (1, -1) for qz in (1, -1)]
# northern light streams off the tower
for i, (c0, c1, x, h) in enumerate(((AURORA, TEAL, 0, 0), ('#7f9aff', '#d88aff', 2.4, -2.6), (TEAL, AURORA, -2.4, -3.4))): g.add('aurora', strip([(x, 57 + h, 4), (x * 1.8, 58.6 + h, 11), (x * 2.2 + 1.4, 55 + h, 18), (x * 3 - 1.6, 57.4 + h, 25), (x * 3.4, 54 + h, 32)], [.6, 3.4, 4.4, 3.8, .1], .12, (lambda p, n, a=c0, b=c1: mix(rgb(a), rgb(b), smooth(6, 28, p[2]))), (0, 1, 0), 18), 't')
out['GlacierMammoth'] = g
finish(out, dict(FrostOwl=15, SnowMaiden=21, GlacierMammoth=62), sys.argv, (.16, .24, .38))
