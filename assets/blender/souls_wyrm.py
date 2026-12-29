"""The souls of Wyrmspine. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
sh tools/blender.sh souls_wyrm.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from wyrm_kit import *
from wyrm_kit import _t, _shape
from chart_kit import resize
from xeno_kit import hoop
put = lambda a, sg, *T: [a.add(sg, s, q) for s, q in flat(T)]
TT = lambda f: (lambda p, n, u: f(p, n)); HRB, HRT = _t('#5c4c3c', '#c0a880'), _t('#a08c6c', '#ecdcb8'); PIT = _t('#1c1428', '#3c3048'); BRZ, BRZL = _t('#1c1424', '#6c4c44'), _t('#5c3818', '#d8983c')
WNF, WNB = [(lambda p, n, k, a=rgb(a), b=rgb(b), c=rgb(c), d=rgb(d): tuple(min(1, x * (.94 + .12 * n[1])) for x in (mix(a, b, k / .38) if k < .38 else mix(b, c, (k - .38) / .37) if k < .75 else mix(c, d, (k - .75) / .25)))) for a, b, c, d in (('#5c0c14', '#d03c0c', '#f08c18', '#fcd058'), ('#380c14', '#8c280c', '#b45814', '#d89030'))]
def light(a, nm, c, m, O, rim, h=.4): # one of the nine: a white shape in a dark socket, looking along m's -z
    c = Vector(c); a.seg(nm, tuple(c)); P = lambda x, y, z, k=1.0: c + m @ Vector((x * k, y * k, z)); f = m @ Vector((0, 0, -1)); n = len(O); a.add('d1', _shape([facing([P(*O[i], .1, 1.36), P(*O[(i + 1) % n], .1, 1.36), P(0, 0, -.12)], f) for i in range(n)], rim)); a.add(nm, _shape([facing([P(*O[i], -.1), P(*O[(i + 1) % n], -.1), P(0, 0, -h)], f) for i in range(n)], W), 'g')
SCALE = [(0, -.62), (.34, -.22), (.38, .18), (.2, .5), (-.2, .5), (-.38, .18), (-.34, -.22)]

# ---- the five creatures: an egg in the claw that has kept it warm. It is nearly time
s = Asset('SoulLastClutch'); PR = [(.02, -3.0), (1.35, -2.75), (2.25, -1.7), (2.5, -.4), (2.2, 1.1), (1.45, 2.45), (.02, 3.4)]
shatter(s, lathe(PR, W, 22).bm, 18, 5, lambda p, n, i: mix(mix(rgb('#0c4c58'), rgb('#38a898'), .5 + .42 * n[1] - .2 * n[2]), rgb(('#d8a040', '#5c9cc8', '#38a898')[i % 3]), .16), '#d8fcf0', .9)
s.seg('core', (0, 0, 0)); s.add('core', ball((0, 0, 0), 1.6, W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
rad = lambda y: lerp_list([r for r, _ in PR[1:-1]], max(0, min(1, (y + 2.75) / 5.2)))
for i, a in enumerate((76, -76, 146, -146)): # four toes hold it, none of them in front of it
    a = math.radians(a); D = Vector((math.sin(a), 0, -math.cos(a))); up_ = 2.4 if i < 2 else 2.9; P = [(0, -4.3, 0), D * 2.1 + UP * -3.9, D * 3.15 + UP * -2.0, D * 3.2 + UP * (up_ - 2.6), D * 2.72 + UP * (up_ - .9)]; L = Limb(P, [1.0, .92, .76, .62, .5], tuple(D.cross(UP) + Vector((0, 0, .01))), 1, 9); put(s, 'd1', skin_(L, 0, 1, 10, BRZ, 9), [scales(L, .22, .92, 6, 5, 1.0, lambda i, j: (i + j) % 2, [TT(BRZL), TT(BRZ)], 0, 360, .2, i, 1, .26)], tube([L.pos(.97), L.pos(1) + UP * .9 + D * .25, L.pos(1) + UP * 1.7 - D * .55], [.52, .36, .03], HRT, 6, 5, 1, tuple(D.cross(UP) + Vector((0, 0, .01))), 30))
put(s, 'd1', lathe([(.02, -6.6), (.9, -6.2), (1.15, -5.2), (1.0, -4.2), (.02, -3.9)], BRZ, 9), ring(1.12, .2, GLDL, (0, -5.1, 0), None, 12, 5), scales(Limb([(0, -4.2, 0), (0, -5.4, 0), (0, -6.6, 0)], [1.1, 1.15, .8], (1, 0, 0)), .1, .8, 3, 8, 1.1, lambda i, j: (i + j) % 2, [TT(BRZL), TT(BRZ)], 0, 360, .2, 5, 1, .26))
for q in (1, -1): # and somebody inside has already grown wings
    W0 = Vector((q * 2.0, 1.4, .5)); W1 = Vector((q * 4.1, 4.3, .2)); TP = [Vector((q * x, y, z)) for x, y, z in ((6.9, 4.5, 0), (7.4, 2.0, .2), (6.0, -.4, .4), (3.7, -1.2, .6))]; FL = [Limb([W1, W1.lerp(t, .5) + Vector((q * .25, .5, 0)), t], [.26, .2, .04], V3, 1, 6) for t in TP]; put(s, 'd1', tube([W0, W0.lerp(W1, .5) + UP * .3, W1], [.5, .4, .3], BRZL, 7, 5, 1, V3), [skin_(L, 0, 1, 6, BRZL, 6) for L in FL], [sail(lambda u, a=a: a.pos(u), lambda u, b=b: b.pos(u), (WNF, WNB), 4, 4, .22, (0, 0, .4), None, (0, 0, -1), .06) for a, b in zip(FL, FL[1:])], claw(W1, (q * .1, .8, -.5), 1.5, .26, HRT, .1))
for i in range(9):
    a, y, k = ((0, -.35, 1.5), (0, 1.5, 1.05), (0, -1.95, 1.05), (.46, .72, 1.05), (-.46, .72, 1.05), (.50, -1.0, 1.05), (-.50, -1.0, 1.05), (.98, -.15, .95), (-.98, -.15, .95))[i]; r_ = rad(y) + .24; light(s, f'f{i + 1}', (math.sin(a) * r_, y, -math.cos(a) * r_), rot(0, -math.degrees(a), 0) @ rot(12 * (y + .4), 0, 0), [(x * k, v * k) for x, v in SCALE], PIT)
EG = [(_t(*a), _t(*b)) for a, b in ((('#0c4c50', '#24a090'), ('#28907c', '#a0ecd0')), (('#541838', '#b83460'), ('#a83058', '#f8a4b0')), (('#4c4c84', '#9c9ccc'), ('#8484b8', '#e0e0f4')), (('#1c2850', '#48609c'), ('#8c7450', '#ecd8a8')), (('#44200c', '#a8521c'), ('#a85c1c', '#f0b468')))]
for i in range(5): a = i / 5 * math.tau; c = Vector((math.sin(a) * 7.6, .4 + 1.6 * math.sin(i * 2.2), math.cos(a) * 7.6)); put(s, 'd2', [(lathe([(.02, -.9), (.62, 0), (.02, 1.2)], EG[i][1], 6, tuple(c), rot(12, 0, 10 * i), 10), 'c'), (hoop(.95, [(.12, .1), (.12, -.1), (-.08, 0)], [GLD] * 3, rot(20 + 20 * i, 0, 24), tuple(c), 14), 'm')])
resize(s, list(s.segs), .72, (0, 0, 0), (0, .5, 0))

# ---- Aurumbra: her heart, with her wings around it, and her crown
t = Asset('SoulMotherflame'); PH = [(.02, -4.0), (1.3, -2.3), (2.35, -.4), (2.5, .9), (1.9, 2.2), (.02, 2.9)]
shatter(t, lathe(PH, W, 20).bm, 18, 7, lambda p, n, i: mix(mix(rgb('#a03810'), rgb('#f4b040'), .5 + .4 * n[1] - .2 * n[2]), rgb(('#c02c40', '#f8c860', '#d85c18')[i % 3]), .3), '#fff4d8', .9)
t.seg('core', (0, 0, 0)); t.add('core', ball((0, 0, 0), 1.5, W, sub=2, hard=10), 'g'); t.seg('d1', (0, 0, 0)); t.seg('d2', (0, 0, 0)); rd = lambda y: lerp_list([r for r, _ in PH[1:-1]], max(0, min(1, (y + 2.3) / 4.5)))
for q in (1, -1):
    W0 = Vector((q * 1.6, -3.4, 1.6)); W1 = Vector((q * 4.6, 5.0, .7)); EL = Vector((q * 5.0, .2, 1.7)); TP = [Vector((q * x, y, z)) for x, y, z in ((8.2, 4.4, -.4), (8.4, .4, -.6), (6.6, -3.2, -.6), (3.2, -5.4, -.4))]; FL = [Limb([W1, W1.lerp(v, .5) + Vector((q * .55, .7, -.1)), v], [.42, .32, .05], V3, 1, 7) for v in TP]
    put(t, 'd1', tube([W0, EL, W1], [.9, .72, .5], BRZ, 8, 9, 1, V3), scales(Limb([W0, EL, W1], [.95, .78, .52], V3), .05, .92, 8, 6, 1.3, lambda i, j: (i + j) % 2, [TT(BRZL), TT(BRZ)], 0, 360, .2, 3, 1, .26), [skin_(L, 0, 1, 7, BRZL, 7) for L in FL], [lathe([(L.r(u) * .9, -.18), (L.r(u) * 1.5, 0), (L.r(u) * .9, .18)], GLDL, 7, tuple(L.pos(u)), turn_to(L.frame(u)[0]), 30) for L in FL for u in (.04, .5)], [sail(lambda u, a=a: a.pos(u), lambda u, b=b: b.pos(u), (WNF, WNB), 5, 5, .2, (0, 0, .7), None, (0, 0, -1), .07) for a, b in zip(FL, FL[1:])], tube([W1, W1 + Vector((-q * .2, 1.6, -.5)), W1 + Vector((-q * .9, 2.8, -1.2))], [.46, .32, .03], HRT, 6, 5, 1, V3, 30))
    for P, r0 in (([(q * .5, 2.7, 0), (q * 1.1, 4.6, .4), (q * 2.2, 6.2, .3), (q * 2.3, 8.0, -.4)], .5), ([(q * 1.1, 2.3, 0), (q * 2.4, 3.3, .4), (q * 3.7, 3.7, .3), (q * 4.0, 5.0, -.5)], .42)): put(t, 'd1', horn(P, r0, HRB, HRT, 9, 7, 5, .5, GLD)[0])
put(t, 'd1', [spike((x, 2.8, -.2), (x * .25, 1, -.1), L, .3, GLDL, 5) for x, L in ((0, 2.6), (.55, 1.8), (-.55, 1.8))], lathe([(1.55, 2.2), (1.95, 2.35), (1.75, 2.75), (.9, 3.0), (.02, 3.05)], GLD, 12), [tube([(math.sin(a) * .8, -3.7, -math.cos(a) * .8), (math.sin(a) * 1.7, -4.6, -math.cos(a) * 1.7), (math.sin(a) * 1.5, -6.0, -math.cos(a) * 1.5)], [.4, .3, .03], HRT, 6, 5) for a in [k / 6 * math.tau for k in range(6)]])
FLM = [(0, -.72), (.30, -.34), (.38, .06), (.22, .40), (.10, .30), (0, .92), (-.14, .36), (-.30, .34), (-.38, 0), (-.28, -.38)]
for i in range(9):
    a, y, k = ((0, .1, 1.5), (0, -1.75, .95), (.52, 1.25, .9), (-.52, 1.25, .9), (.60, -.35, .9), (-.60, -.35, .9), (.40, -1.45, .8), (-.40, -1.45, .8), (0, 1.75, .85))[i]; r_ = rd(y) + .25; light(t, f'f{i + 1}', (math.sin(a) * r_, y, -math.cos(a) * r_), rot(0, -math.degrees(a), 0) @ rot(9 * (y - .4), 0, 0), [(x * k, v * k) for x, v in FLM], PIT, .4)
for i in range(5): a = i / 5 * math.tau; c = Vector((math.sin(a) * 8.6, .6 + 1.8 * math.sin(i * 2.4), math.cos(a) * 8.6)); put(t, 'd2', [(x, m_) for x, m_ in egg(tuple(c - UP * 1.1), 2.3, *EG[i], None, 7, None, i)])
resize(t, list(t.segs), .70, (0, 0, 0), (0, .0, 0))
for a in (s, t): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_wyrm.png', (0, 9, -46), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
fresh(); s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_wyrm_side.png', (-24, 14, -40), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
