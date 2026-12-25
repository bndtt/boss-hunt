"""The Desert's soul shells. Segment names as in souls.py.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_desert.py"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
lap = lambda p, n: mix(rgb('#122a86'), rgb('#4b86ff'), .5 + .5 * n[1]); sand = two('#a06a34', '#ffe3a6')

# ---- Scarab, Cobra: a lapis sun carried on golden wings
u = Asset('SoulSun'); orb = ball((0, 0, 0), 1.9, W, sub=3)
def sunskin(p, n, i): return mix(gold(p, n) if i % 3 == 0 or abs(p[1]) < .16 else lap(p, n), (1, 1, 1), .12 * (i % 2))
shatter(u, orb.bm, 15, 4, sunskin, '#0d1c5c', .85); u.seg('core', (0, 0, 0)); u.add('core', ball((0, 0, 0), 1.38, W, sub=2, hard=10), 'g'); u.seg('d1', (0, 0, 0)); u.seg('d2', (0, 0, 0))
for i in range(6):
    a = 38 - i * 21; L = 4.3 - .42 * i; q = plate([(-.2, 0), (.2, 0), (.42, L * .62), (0, L), (-.42, L * .66)], .2, (lambda k_: lambda p, n: mix(gold(p, n), lap(p, n), .85 * (k_ % 2)))(i), rot(0, 0, a - 90), (1.55 - .06 * i, .75 - i * .3, .15), .5); u.add('d1', q); u.add('d1', mirror(q))
for q in (1, -1): u.add('d1', ball((q * 1.75, .3, .1), (.55, .95, .5), gold, sub=2))
for i in range(8): t = i / 8 * math.tau; u.add('d2', ball((math.cos(t) * 3.4, 0, math.sin(t) * 3.4), .2, W, sub=1), 'g')

# ---- Scorpion, Jackal Guard, Stone Sphinx: a sealed jar with a jackal's head for a lid
j = Asset('SoulJar'); prof = [(.02, -2.35), (1.0, -2.3), (1.25, -1.9), (1.62, -.6), (1.72, .3), (1.5, 1.05), (1.12, 1.4), (.02, 1.42)]
def jarskin(p, n, i): return mix(mix(rgb('#c98f4a'), rgb('#fff0c8'), .5 + .45 * n[1] + .1 * (i % 3)), lap(p, n) if abs(p[1] + .1) < .45 else gold(p, n), 1 if abs(p[1] + .1) < .62 or abs(p[1] + 1.65) < .14 else 0)
shatter(j, lathe(prof, W, 14).bm, 15, 9, jarskin, '#7f5128', .8); j.seg('core', (0, 0, 0)); j.add('core', lathe([(.02, -1.9), (.8, -1.8), (1.25, -.4), (1.3, .3), (.85, 1.05), (.02, 1.1)], W, 9, hard=10), 'g'); j.seg('d1', (0, 0, 0)); j.seg('d2', (0, 0, 0))
ink = two('#15132e', '#4b4590'); j.add('d1', lathe([(1.25, 0), (1.3, .2), (.95, .45)], gold, 16, (0, 1.45, 0))); j.add('d1', blob([ball((0, 2.35, 0), (.82, .75, .82), ink), tube([(0, 2.3, -.5), (0, 2.12, -1.25), (0, 2.08, -1.75)], [.55, .34, .22], ink, 9, 5, .85)], .11, 420))
for q in (1, -1):
    for sh, mt in ((plate([(-.3, 0), (.32, 0), (.26, .85), (.06, 1.75), (-.2, .9)], .26, ink, rot(-4, -12, -10), (.42, 2.75, .1), .6), 'm'), (plate([(-.26, -.08), (.0, .1), (.3, .2), (.1, -.12)], .1, W, rot(0, -24, 10), (.42, 2.5, -.78)), 'g'), (tube([(1.1, 1.1, -.2), (2.2, 1.0, -.1), (2.15, -.1, 0), (1.55, -.5, .05)], [.17, .19, .17, .1], gold, 7, 12), 'm')): j.add('d1', sh if q > 0 else mirror(sh), mt)
for i in range(5): t = i / 5 * math.tau; j.add('d2', rock((math.cos(t) * 3.3, .5 * math.sin(i * 2.4), math.sin(t) * 3.3), (.55, .5, .5), sand, 40 + i, 10))

# ---- Sand Colossus (boss only): an eye pyramid whose sides fold down, one nested pyramid at a time
y = Asset('SoulPyramid')
for li, (r0, H, c0, c1) in enumerate(((1.35, 2.7, '#0b8f94', '#a6fff0'), (1.95, 3.7, '#122a86', '#5c93ff'), (2.6, 4.7, '#b07a3c', '#ffe9b4'))):
    for i in range(4):
        t = i / 4 * math.tau; o = Vector((math.cos(t), 0, math.sin(t))); sd = Vector((-math.sin(t), 0, math.cos(t))); y0 = -2.0; nm = f'p{2 - li}_{i}'; y.seg(nm, tuple(o * r0 + Vector((0, y0, 0))))
        bm = bmesh.new(); th = .22; tip = Vector((0, y0 + H, 0)) + o * .02; A_ = [o * r0 + sd * r0 + Vector((0, y0, 0)), o * r0 - sd * r0 + Vector((0, y0, 0)), tip]; inn = [v - o * th for v in A_]
        V1 = [bm.verts.new(B(v)) for v in A_]; V2 = [bm.verts.new(B(v)) for v in inn]; bm.faces.new(V1); bm.faces.new(V2)
        for a in range(3): b_ = (a + 1) % 3; bm.faces.new((V1[a], V1[b_], V2[b_], V2[a]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bmesh.ops.triangulate(bm, faces=bm.faces); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=4, use_grid_fill=True); bmesh.ops.triangulate(bm, faces=bm.faces)
        y.add(nm, Shape(bm, (lambda a_, b_, hh: lambda p, n: mix(mix(rgb(a_), rgb(b_), smooth(-2, hh - 2, p[1]) * .7 + .3 * (.5 + .5 * n[1])), rgb('#ffd257'), 1 if abs(p[1] + 1.55) < .2 else 0))(c0, c1, H), 20))
        if li == 2:
            fm = Matrix((sd, (Vector((0, H, 0)) - o * r0).normalized(), o)).transposed(); ctr = o * (r0 * .66) + Vector((0, y0 + H * .36, 0)) + o * .1
            e = [(-.8, 0), (-.45, .3), (0, .42), (.45, .3), (.8, 0), (.45, -.26), (0, -.34), (-.45, -.26)]; y.add(nm, plate(e, .16, '#2a1530', fm, tuple(ctr))); y.add(nm, plate([(a * .74, b * .66) for a, b in e], .22, W, fm, tuple(ctr)), 'g')
y.seg('core', (0, 0, 0)); y.add('core', lathe([(.02, -1.8), (.95, -1.0), (.02, .7)], W, 4, hard=10), 'g'); y.seg('d1', (0, 0, 0)); y.seg('d2', (0, 0, 0))
y.add('d1', lathe([(2.9, 0), (3.1, -.35), (2.5, -.75), (.02, -.8)], sand, 4, (0, -2.05, 0), rot(0, 45, 0), 20)); y.add('d1', ring(3.35, .13, gold, (0, .2, 1.6), rot(90, 0, 0), 32, 5))
for i in range(12): t = i / 12 * math.tau; L = 1.0 if i % 2 else .55; y.add('d1', spike((math.cos(t) * 3.4, .2 + math.sin(t) * 3.4, 1.6), (math.cos(t) * (3.5 + L), .2 + math.sin(t) * (3.5 + L), 1.6), .22, gold, (0, 0, 0), .5, 5, 3, (0, 0, 1)))
for i in range(6): t = i / 6 * math.tau; y.add('d2', lathe([(.02, -.35), (.3, 0), (.02, .5)], sand, 4, (math.cos(t) * 3.9, .5 * math.sin(i * 2.1), math.sin(t) * 3.9), hard=10))

A = [u, j, y]
for a in A: a.bake().export()
for i, a in enumerate(A): a.to_scene(((1 - i) * 10, 4.4, 0))
render(ROOT / 'assets/preview/souls_desert.png', (6, 9, -46), (0, 4.6, 0), lens=48, size=(1700, 800), ground=False)
