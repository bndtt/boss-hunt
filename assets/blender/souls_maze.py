"""The souls of the Labyrinth. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
sh tools/blender.sh souls_maze.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from maze_kit import *
from maze_kit import _t, _shape
MB_, MBL, MBD = veined('#8c7c74', '#dccebc', '#6c5c80', .5, .42, .12), _t('#a09084', '#ece0cc'), _t('#5c5068', '#a4949c')
def at_seg(a, nm, at):
    """Moves a finished segment of shatter() to its place."""
    for n in nm:
        a.segs[n]['pivot'] = tuple(Vector(a.segs[n]['pivot']) + at)
        for L in a.segs[n]['mats'].values():
            for sh in L:
                for v in sh.bm.verts: v.co += B(at)
                sh.color = (lambda p, n_, f=sh.color: f(tuple(Vector(p) - at), n_))
def light(a, nm, c, m, O, rim, h=.4): # one of the nine: a white shape in a dark socket, looking along m's -z
    c = Vector(c); a.seg(nm, tuple(c)); P = lambda x, y, z, k=1.0: c + m @ Vector((x * k, y * k, z)); f = m @ Vector((0, 0, -1)); n = len(O); a.add('d1', _shape([facing([P(*O[i], .1, 1.34), P(*O[(i + 1) % n], .1, 1.34), P(0, 0, -.12)], f) for i in range(n)], rim)); a.add(nm, _shape([facing([P(*O[i], -.1), P(*O[(i + 1) % n], -.1), P(0, 0, -h)], f) for i in range(n)], W), 'g')

# ---- the five creatures: an old jar that nobody should open. Nine eyes look out of it
s = Asset('SoulSealedJar'); TER, BLK = _t('#94300c', '#f08444'), _t('#1c1218', '#64505a'); PR = [(.02, -2.75), (1.0, -2.7), (1.5, -1.9), (2.1, -.9), (2.5, 0), (2.6, .45), (2.6, 1.15), (2.45, 1.6), (2.0, 2.15), (1.3, 2.5), (.02, 2.6)]
jar = lathe(PR, W, 24); shatter(s, jar.bm, 18, 5, lambda p, n, i: mix((TER if .2 < p[1] < 1.4 or p[1] < -2.2 or -1.35 < p[1] < -1.05 else BLK)(p, n), rgb('#c86030'), .06 * (i % 3)), '#ffd8a0', .9)
s.seg('core', (0, 0, 0)); s.add('core', ball((0, 0, 0), 1.6, W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
adds(s, 'd1', [lathe([(.02, 0), (1.25, 0), (1.25, .5), (1.0, 1.5), (1.25, 2.0), (1.7, 2.2), (1.7, 2.5), (.02, 2.5)], BLK, 16, (0, 2.75, 0), None, 30), ring(1.2, .16, BRZL, (0, 3.6, 0), None, 16, 5), ring(1.5, .2, BRZL, (0, 2.75, 0), None, 16, 5), ring(1.75, .16, TER, (0, 5.1, 0), None, 16, 5), lathe([(1.0, -.9), (1.7, -.8), (1.8, 0), (1.2, .5), (.02, .5)], BLK, 16, (0, -3.1, 0), None, 30), ring(1.85, .16, BRZL, (0, -3.2, 0), None, 16, 5)])
for q in (1, -1): adds(s, 'd1', [tube([(q * 2.55, 1.6, 0), (q * 3.6, 2.6, 0), (q * 3.4, 4.2, 0), (q * 2.2, 4.8, 0), (q * 1.2, 4.6, 0)], [.34, .36, .34, .32, .3], BLK, 7, 14, 1, V3), ball((q * 2.75, 1.6, 0), .5, BRZL, None, 1)])
adds(s, 'd1', [lathe([(4.4, 0), (4.3, .5), (.02, .5)], MBD, 20, (0, -4.6, 0), None, 30)] + [x for i, (r, a, b) in enumerate(((3.9, -70, 236), (3.0, 100, 400))) for x in arcwall((0, 0, 0), r, a, b, -4.1, .9 + .2 * i, .4, MB_, MBL, 12)]) # it stands in the middle of a very small maze
WX = [(-.5, -.28), (0, -.42), (.5, -.28), (.62, .1), (0, .3), (-.62, .1)]
adds(s, 'd1', [lathe([(.02, .5), (.62, .4), (.8, 0), (.02, -.1)], WINEL, 10, (0, 5.25, 0), None, 30), maze(lambda x, y: (x, 5.76, y), (0, 1, 0), .52, 3, .16, WINED, 4), *[tube([(q * .3, 5.3, -1.0), (q * .5, 4.4, -1.75), (q * .7, 3.5, -1.5), (q * .8, 2.9, -1.9)], [.12, .2, .16, .05], WINE, 5, 7, .4, V3) for q in (1, -1)]])
AL = [(-.62, 0), (-.34, -.26), (0, -.36), (.34, -.26), (.62, 0), (.34, .26), (0, .36), (-.34, .26)]
for i in range(9): # five on the clay-red belt, four below
    up = i < 5; a = math.radians(((-1) ** i * 27 * ((i + 1) // 2)) if up else (-1) ** i * (17 + 34 * ((i - 5) // 2))); r_, y = (2.72, .8) if up else (2.42, -.62); light(s, f'f{i + 1}', (math.sin(a) * r_ * 1.05, y, -math.cos(a) * r_ * 1.05), rot(0, -math.degrees(a), 0) @ rot(4 if up else 16, 0, (-8, 8)[i % 2]), [(x * .92, v * 1.05) for x, v in AL], INK); m_ = rot(0, -math.degrees(a), 0) @ rot(4 if up else 16, 0, 0); s.add('d1', plate([(-.1, 0), (0, -.3), (.1, 0), (0, .3)], .12, INK, m_, tuple(Vector((math.sin(a) * r_ * 1.05, y, -math.cos(a) * r_ * 1.05)) + m_ @ Vector((0, 0, -.44)))))
for i in range(5): a = i / 5 * math.tau; c = Vector((math.sin(a) * 5.6, .6 + 1.6 * math.sin(i * 2.2), math.cos(a) * 5.6)); adds(s, 'd2', [ball(tuple(c), .5, _t(GLD, GLDL), None, 1), ring(.56, .1, _t('#a0560c', '#ffd878'), tuple(c), rot(40 * i, 30, 20), 9, 4), tube([c, c + Vector((math.cos(a) * 1.6, -.5, -math.sin(a) * 1.6)), c + Vector((math.cos(a) * 3.0, .2, -math.sin(a) * 3.0 - .4 * math.cos(a)))], [.1, .1, .02], _t(GLD, GLDL), 4, 6)])
resize(s, list(s.segs), .86, (0, 0, 0), (0, -.3, 0))

# ---- the Last Titan: his own hands hold what is left of his sky
t = Asset('SoulLastSky'); C1 = Vector((0, .5, -.2))
shatter(t, ball((0, 0, 0), 2.7, W, sub=3).bm, 18, 7, lambda p, n, i: mix(NIGHT(tuple(4 * v for v in p), n), rgb('#6c4cd0'), .12 * (i % 3)), '#ffdf90', .9); at_seg(t, list(t.segs), C1)
t.seg('core', tuple(C1)); t.add('core', ball(tuple(C1), 1.6, W, sub=2, hard=10), 'g'); t.seg('d1', (0, 0, 0)); t.seg('d2', (0, 0, 0))
for q in (1, -1):
    H_ = [moved(x, frame((.42, .9, -.22), (-1, .42, -.15)), (1.9, -3.7, .5), .92) for x in hand((MBL, MBD, MB_), ((10, 30), (8, 28), (10, 28), (16, 30)), (40, 30, 24), 12, None, 7, 5, 1.25)]; adds(t, 'd1', [x if q > 0 else mirror(x) for x in H_])
    F = lambda x: x if q > 0 else mirror(x); adds(t, 'd1', [F(tube([(1.9, -3.4, .5), (1.3, -5.0, .7), (1.5, -6.2, .9)], [.66, .86, .9], MB_, 10, 5, 1, V3)), F(lathe([(1.12, -.55), (1.2, 0), (1.12, .55)], VERD, 12, (1.35, -4.8, .7), rot(0, 0, 14), 30)), F(ring(1.2, .16, BRZL, (1.22, -5.3, .7), rot(0, 0, 14), 12, 5)), F(ring(1.2, .16, BRZL, (1.5, -4.28, .7), rot(0, 0, 14), 12, 5))] + [F(x) for x in chain_([(2.6, -4.6, .2), (3.9, -5.6, 0), (5.2, -4.9, .2), (6.0, -3.2, .5)], 1.5, 1.0, .2, VERD, 9, 4)])
adds(t, 'd1', [ring(2.5, .24, BRZL, (0, 2.95, -.1), None, 22, 5)]) # the crown like a city wall
for i in range(12):
    a = i / 12 * math.tau; d = Vector((math.sin(a), 0, -math.cos(a))); rx = Vector((math.cos(a), 0, math.sin(a))); h_ = 1.7 if i % 2 == 0 else 1.15; M = Matrix((rx, UP, rx.cross(UP))).transposed(); t.add('d1', box(tuple(Vector((0, 3.05 + h_ / 2, -.1)) + d * 2.5), (1.12, h_, .4), BRZL if i % 2 == 0 else BRZ, M)); i % 2 == 0 and t.add('d1', plate([(-.2, -.4), (.2, -.4), (.2, .1), (0, .35), (-.2, .1)], .1, INK, M, tuple(Vector((0, 3.9, -.1)) + d * 2.74)))
ST9 = [(0, 1.62), (-1.35, 1.15), (1.5, .95), (-.55, .55), (.62, .22), (-1.75, -.1), (1.85, -.5), (-.75, -.85), (.55, -1.25)]; PL = []
for i, (x, y) in enumerate(ST9): z = -math.sqrt(max(.1, 2.7 ** 2 - x * x - y * y)); d = Vector((x, y, z)).normalized(); c = C1 + d * 2.98; sx = d.cross(UP).normalized(); M = Matrix((sx, sx.cross(d), -d)).transposed(); k = .52 if i in (0, 4) else .4; light(t, f'f{i + 1}', c, M, [(math.cos(j / 7 * math.tau) * k, math.sin(j / 7 * math.tau) * k) for j in range(7)], _t('#a0560c', '#ffd878'), .34); PL.append(C1 + d * 2.88)
for a, b in ((0, 1), (0, 2), (1, 3), (3, 4), (4, 2), (1, 5), (2, 6), (5, 7), (7, 8), (8, 6), (3, 7), (4, 8)): m_ = (PL[a] + PL[b]) / 2; t.add('d1', tube([PL[a], C1 + (m_ - C1).normalized() * 2.92, PL[b]], [.05] * 3, _t(GLD, GLDL), 4, 4)) # nine stars nobody has a name for any more
for i in range(6): a = i / 6 * math.tau; c = Vector((math.sin(a) * 6.0, 1.0 + 2.0 * math.sin(i * 2.4), math.cos(a) * 6.0)); t.add('d2', rock(tuple(c), (1.1, .9, 1.0), (MB_, MBL, MBD)[i % 3], i, 9, rot(20 * i, 40 * i, 0)))
resize(t, list(t.segs), .80, (0, 0, 0), (0, .15, 0))
for a in (s, t): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_maze.png', (0, 9, -46), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
fresh(); s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_maze_side.png', (-24, 14, -40), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
