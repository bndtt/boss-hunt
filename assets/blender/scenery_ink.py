"""Ink Scroll scenery and its boss gate: bamboo margin, plum garden, empty lake, library, the unfinished page; a painted screen as wide as a valley at the end.
blender -b --factory-startup --python-exit-code 1 -P assets/blender/scenery_ink.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from region_kit import *
from ink_kit import *
from festival_kit import lite_roof
from cosmos_kit import star4
from underworld_kit import stamp
import region_kit
fresh()
S = Asset('InkScenery')
def seg(n): S.seg(n, (0, 0, 0)); return n
def adds(nm, shapes, mt='m'): [S.add(nm, s, mt) for s in shapes]
def pole(x, z, h, r, col=INK, y0=-.4, sides=7): return tube([(x, y0, z), (x, h, z)], [r * 1.1, r], col, sides, 1, 1, V3)
def cliff(prof, col, seg_=9, at=(0, 0, 0), sq=(1, 1), sd=0, rough=.14): return lathe(prof, col, seg_, at, Matrix.Diagonal((sq[0], 1, sq[1])), 14, wob=lambda a, h: 1 + rough * math.sin(a * 3 + sd) + rough * .8 * math.sin(a * 5 + sd * 2 + h * .25) + rough * .4 * math.sin(h * 1.3 + a * 2))
def leafs(nm, at, n, L, sd, col=INK, spread=1.4): # three-stroke bamboo leaves
    q = random.Random(sd); at = Vector(at)
    for i in range(n): a = q.uniform(0, math.tau); d = Vector((math.cos(a), -q.uniform(.25, .75), math.sin(a))); p = at + Vector((math.cos(a) * spread * .3, q.uniform(-.3, .3), math.sin(a) * spread * .3)); S.add(nm, tube([p, p + d * L * .45 + Vector((0, .16, 0)), p + d * L], [.05, .3, .01], col, 4, 2, .3))

# ---- bamboo margin
for nm, H, n, sd, dark in (('bambooI1', 25, 5, 3, 1), ('bambooI2', 18, 4, 9, 0)):
    seg(nm); r = random.Random(sd); k1 = INK if dark else GREY
    for i in range(n):
        a = i / n * math.tau + sd; x, z = math.cos(a) * r.uniform(.8, 2.4), math.sin(a) * r.uniform(.8, 2.4); h = H * r.uniform(.72, 1); ln = Vector((r.uniform(-1.6, 1.6), 0, r.uniform(-1, 1))); k = 5
        for j in range(k): p, q = [Vector((x, 0, z)) + ln * (u / k) ** 2 + Vector((0, h * u / k, 0)) for u in (j + .03, j + .97)]; S.add(nm, tube([p, (p + q) / 2, q], [.42 - .04 * j, .34 - .04 * j, .42 - .04 * j], fade(-2, H * .7, k1, WASH), 6, 2, 1, V3))
        top = Vector((x, h, z)) + ln; leafs(nm, tuple(top - Vector((0, .4, 0))), 5, 3.0, sd * 7 + i, k1, 1.2); leafs(nm, tuple(Vector((x, h * .7, z)) + ln * .5), 4, 2.6, sd * 9 + i, k1 if i % 2 else GREY, 1.4)
nm = seg('grassI')
for i in range(6): a = i * 2.4; d = Vector((math.cos(a), 0, math.sin(a))); L = 1.5 + .5 * (i % 3); S.add(nm, tube([d * .1, d * L * .4 + Vector((0, L * .85, 0)), d * L + Vector((0, L * .5, 0))], [.13, .12, .01], INK if i % 2 else GREY, 4, 4, .4))
nm = seg('blotI'); S.add(nm, lathe([(1.7, .02), (1.6, .1), (.02, .12)], INK, 13, hard=60, wob=lambda a, h: 1 + .16 * math.sin(a * 3 + 1) + .12 * math.sin(a * 5))); adds(nm, drops((0, .05, 0), .28, 6, 2.6, INK, 5, .3))
nm = seg('pebbleI'); [S.add(nm, rock((x, r * .3, z), (r * 2, r * 1.1, r * 1.6), fade(-.2, r * .9, GREY, PAPER), 20 + i, 9)) for i, (x, z, r) in enumerate(((0, 0, .9), (1.3, .6, .55), (-.9, .9, .45)))]
nm = seg('rockI'); S.add(nm, cliff([(4.6, -.4), (4.0, 2), (3.0, 5), (2.2, 8.4), (1.0, 10.4), (.02, 11)], fade(0, 8, INK, PAPER, 2.4), 12, (0, 0, 0), (1, .8), 2)); S.add(nm, cliff([(2.6, -.4), (2.1, 1.6), (1.4, 4), (.02, 6)], fade(0, 5, INK, PAPER, 2), 9, (3.8, 0, -1.4), (1, 1), 5)); adds(nm, pine((-1.4, 9.0, 0), 6.5, (-2.6, 0), 1, GREY, 1.1, 4)); adds(nm, chop((1.2, 3.6, -3.3), 1.3, rot(-14, 0, 4), 0))
nm = seg('moongateI') # a round door in a wall that starts and stops wherever it likes
bmw = bmesh.new(); N_ = 40; W_, H_ = 8.2, 12.4; O = []
for i in range(N_): a = (i + .5) / N_ * math.tau; c_, s_ = math.cos(a), math.sin(a); k_ = min(W_ / max(1e-6, abs(c_)), (H_ - 6.2 if s_ > 0 else 6.6) / max(1e-6, abs(s_))); O.append(((c_ * k_, 6.2 + s_ * k_), (c_ * 4.6, 6.0 + s_ * 4.6)))
G_ = [[[bmw.verts.new(B((x, y, z))) for x, y in o] for o in O] for z in (-.7, .7)]
for i in range(N_):
    j = (i + 1) % N_; a, b = G_; bmw.faces.new((a[i][0], a[j][0], a[j][1], a[i][1])); bmw.faces.new((b[i][0], b[i][1], b[j][1], b[j][0])); [bmw.faces.new((a[i][e], b[i][e], b[j][e], a[j][e])) for e in (0, 1)]
bmesh.ops.recalc_face_normals(bmw, faces=bmw.faces); S.add(nm, Shape(bmw, PAPER, 30)); S.add(nm, ring(4.7, .3, INK, (0, 6.0, 0), rot(90, 0, 0) @ Matrix.Diagonal((1, 3.2, 1)), 30, 5)); S.add(nm, lite_roof((0, 12.4, 0), 19, 4.2, 2.0, INK, .9, .8)); [adds(nm, stroke([(q * 7.6, .4, -.85), (q * 7.2, 5, -.85), (q * 7.4, 10.4, -.85)], .22, GREY, 5, 4, .4, V3, 1)) for q in (1, -1)]; leafs(nm, (7.0, 9.6, -.95), 5, 2.0, 4, INK, .4); adds(nm, chop((-6.6, 3, -.78), 1.5, None, 1))

# ---- plum garden
def blossom(nm, at, s, i):
    f_ = rot(-20 + 23 * (i % 4), 40 * i, 0); [S.add(nm, plate([(0, .05), (.5 * s, .5 * s), (.36 * s, 1.1 * s), (-.36 * s, 1.1 * s), (-.5 * s, .5 * s)], .14, RED, f_ @ rot(0, 0, 72 * j) @ rot(-22, 0, 0), at)) for j in range(5)]
for nm, H, sd in (('plum1', 20, 2), ('plum2', 14, 7)):
    seg(nm); r = random.Random(sd); q0 = 1 if sd % 2 else -1; tr = [(0, -.6, 0), (q0 * H * .1, H * .22, .3), (-q0 * H * .09, H * .44, -.2), (q0 * H * .08, H * .66, .2), (q0 * H * .26, H * .84, 0)]; S.add(nm, tube(tr, [H * .062, H * .05, H * .04, H * .026, H * .008], fade(-1, H * .3, INK, GREY), 8, 12, 1, V3)); ends = [Vector(tr[-1])]
    for i, (u, a) in enumerate(((.34, .3), (.46, 3.4), (.6, 1.8), (.7, 4.6), (.52, 5.6))): p = catmull(tr, 20)[int(u * 20)]; e = p + Vector((math.cos(a) * H * .34, H * r.uniform(.16, .26), math.sin(a) * H * .28)); S.add(nm, tube([p, p.lerp(e, .5) + Vector((0, -H * .03, 0)), e], [H * .024, H * .016, H * .005], INK, 5, 5)); ends += [e, p.lerp(e, .62)]
    for i, e in enumerate(ends):
        for j in range(2 if i % 2 else 3): o = Vector((r.uniform(-1, 1), r.uniform(-.7, .9), r.uniform(-1, 1))) * H * .075; S.add(nm, ball(tuple(e + o), H * r.uniform(.028, .042), RED, sub=1, hard=20))
        blossom(nm, tuple(e + Vector((0, 0, -H * .05))), H * .055, i)
nm = seg('petalI'); r = random.Random(8); [S.add(nm, plate([(0, -.3), (.24, 0), (.18, .3), (-.18, .3), (-.24, 0)], .05, RED, rot(90 + r.uniform(-20, 20), r.uniform(0, 360), 0), (r.uniform(-2, 2), .1, r.uniform(-2, 2)))) for _ in range(11)]
nm = seg('inkpot'); S.add(nm, lathe([(.9, -.1), (1.15, .5), (1.1, 1.2), (.7, 1.5), (.75, 1.75), (.5, 1.75), (.45, 1.4)], INK, 11, hard=35)); S.add(nm, ring(1.14, .07, RED, (0, .85, 0), None, 12, 3)); S.add(nm, tube([(.1, 1.2, 0), (.9, 3.0, .2)], [.1, .12], BAMBOO, 5, 1, 1, V3)); adds(nm, drops((0, .05, 0), .2, 3, 1.7, INK, 2, .3))
nm = seg('orchidI')
for i in range(7): a = i * 2.4; d = Vector((math.cos(a), 0, math.sin(a))); L = 2.2 + .4 * (i % 3); S.add(nm, tube([d * .1, d * L * .45 + Vector((0, L * .75, 0)), d * L + Vector((0, L * .25, 0))], [.1, .14, .01], INK, 4, 4, .35))
[S.add(nm, ball((x, y, z), .22, RED, sub=1, hard=20)) for x, y, z in ((.3, 2.5, -.2), (-.4, 2.1, .3), (.1, 1.8, -.5))]; S.add(nm, tube([(0, 0, 0), (.1, 1.4, -.1), (.3, 2.5, -.2)], [.05, .05, .03], INK, 3, 2, 1, V3))
nm = seg('inkstone'); S.add(nm, box((0, 1.0, 0), (11, 2, 7.4), GREY, rot(0, 0, 0), .4)); S.add(nm, box((0, 2.2, 0), (10.4, .7, 6.8), INK, None, .3)); S.add(nm, lathe([(2.9, 2.5), (2.7, 2.62), (.02, 2.62)], '#0c0b12', 18, (-1.4, 0, 0), Matrix.Diagonal((1.1, 1, .9))), 'c'); S.add(nm, ring(2.9, .22, GREY, (-1.4, 2.6, 0), Matrix.Diagonal((1.1, 1, .9)), 20, 4)); st_m = rot(8, 0, -24); S.add(nm, box((.6, 5.4, 0), (1.7, 6.4, 1.1), INK, st_m, .15)); S.add(nm, box((.6, 5.4, 0), (1.8, 1.5, 1.2), RED, st_m, .1)); S.add(nm, cliff([(1.5, 2.4), (1.1, 3.6), (.6, 5), (.02, 6)], fade(2.4, 5, INK, WASH), 8, (3.9, 0, 1.6), (1, .7), 2)); adds(nm, drops((0, .06, -4.6), .4, 5, 2, INK, 9, .3))
def brush(nm, tip, d, L, k, cord=True, up=1):
    """A brush from its tip along d."""
    tip, d = Vector(tip), Vector(d).normalized(); s = d.cross(Vector((.1, .2, 1))).normalized(); m = Matrix((s, d, s.cross(d))).transposed(); S.add(nm, lathe([(.02, 0), (.42 * k, .9 * k), (.95 * k, 2.4 * k), (1.1 * k, 3.6 * k), (.85 * k, 5 * k)], lambda p, n: mix(INK(p, n), PAPER(p, n), smooth(2.4 * k, 4.6 * k, (Vector(p) - tip).dot(d))), 9, tuple(tip), m, 50)); S.add(nm, lathe([(.9 * k, 4.9 * k), (1.0 * k, 5.2 * k), (.8 * k, 6.4 * k)], RED, 9, tuple(tip), m, 25)); S.add(nm, lathe([(.7 * k, 6.3 * k), (.62 * k, L), (.02, L + .3 * k)], BAMBOO, 8, tuple(tip), m, 30))
nm = seg('brushrack'); [S.add(nm, pole(x, 0, 13, .4, INK)) for x in (-5.6, 5.6)]; [S.add(nm, box((x, .3, 0), (1.4, .7, 4), INK, None, .12)) for x in (-5.6, 5.6)]; S.add(nm, tube([(-7.2, 13.6, 0), (-5, 13.1, 0), (0, 13.4, 0), (5, 13.1, 0), (7.2, 13.6, 0)], [.2, .42, .4, .42, .2], INK, 6, 8))
for i, (x, k, L) in enumerate(((-3.6, 1.0, 9.6), (-1.1, .7, 8.4), (1.3, 1.15, 10), (3.8, .8, 8.8))): S.add(nm, tube([(x, 13.2, 0), (x, 12.6, 0)], [.06, .06], RED, 3, 1, 1, V3)); brush(nm, (x, 12.6 - L, 0), (0, 1, 0), L - .2, k)

# ---- empty lake
nm = seg('willowI'); S.add(nm, tube([(0, -.6, 0), (1.8, 5, .3), (-.8, 11, 0), (1.0, 15.6, .2)], [1.4, 1.05, .75, .3], fade(-1, 6, INK, GREY), 7, 9, 1, V3))
for i in range(6):
    a = i / 6 * math.tau + .3; L = 6.6 + (i % 3); h = 12.6 + (i % 2) * 1.6; S.add(nm, tube([(0, h, 0), (math.cos(a) * L * .5, h + 3, math.sin(a) * L * .5), (math.cos(a) * L, h + 2.4, math.sin(a) * L)], [.4, .26, .08], INK, 5, 4))
    for k in range(5): u = .42 + k * .15; x, z = math.cos(a + .12 * (k - 2)) * L * u, math.sin(a + .12 * (k - 2)) * L * u; D = 6 + 1.8 * ((i + k * 2) % 3); y = h + 2.6; S.add(nm, tube([(x, y, z), (x * 1.05, y - D * .5, z * 1.05), (x * 1.0, y - D, z)], [.08, .16, .01], GREY if k % 2 else INK, 3, 3, .6, V3))
nm = seg('lotusI')
for x, z, r_, h in ((0, 0, 1.6, .2), (2.0, .8, 1.15, 1.5), (-1.2, 1.4, .9, .9)): S.add(nm, lathe([(.02, h - .16), (r_ * .6, h), (r_, h + .22), (r_ * .55, h + .1), (.02, h - .06)], fade(h - .3, h + .4, WASH, INK), 10, (x, 0, z), hard=60, wob=lambda a, hh: 1 + .06 * math.sin(a * 6))); h > .5 and S.add(nm, tube([(x, -.2, z), (x, h, z)], [.06, .06], GREY, 3, 1, 1, V3))
S.add(nm, lathe([(.05, 1.7), (.42, 2.1), (.36, 2.7), (.02, 3.2)], RED, 6, (.6, 0, -.9), hard=25)); S.add(nm, tube([(.6, -.2, -.9), (.6, 1.8, -.9)], [.06, .05], GREY, 3, 1, 1, V3))
nm = seg('reedI')
for i in range(7): a = i * 2.4; d = .2 + .16 * i; h = 2.6 + .7 * (i % 3); x, z = math.cos(a) * d, math.sin(a) * d; S.add(nm, tube([(x, -.2, z), (x * 1.2, h * .6, z * 1.2), (x * 1.6 + .5, h, z * 1.6)], [.08, .07, .01], INK if i % 2 else GREY, 3, 3, .6, V3))
nm = seg('koiI')
for x, z, a, k, c in ((0, 0, 20, 1.0, RED), (1.6, 1.4, 200, .8, INK)): stamp(S, nm, [(tube([(-1.5, 0, 0), (-.4, .12, .16), (.8, .12, 0), (1.5, .02, -.1)], [.12, .42, .5, .12], c, 7, 5, .5), 'm'), (plate([(-1.4, 0), (-2.5, .8), (-2.1, 0), (-2.4, -.7)], .08, c, rot(90, 0, 0)), 'm'), (tube([(.3, .14, .3), (.0, .1, 1.0), (-.4, .05, 1.2)], [.14, .16, .01], c, 4, 2, .3), 'm'), (tube([(.3, .14, -.3), (.0, .1, -1.0), (-.4, .05, -1.2)], [.14, .16, .01], c, 4, 2, .3), 'm')], (x, .14, z), rot(0, a, 0), k)
S.add(nm, ring(2.6, .04, WASH, (.5, .06, .6), None, 18, 3))
nm = seg('boatI'); S.add(nm, tube([(-6.4, 1.5, 0), (-4, .5, 0), (0, .25, 0), (4, .5, 0), (6.4, 1.7, 0)], [.12, 1.1, 1.5, 1.1, .12], INK, 8, 10, .5)); S.add(nm, tube([(-5, 1.0, 0), (0, .72, 0), (5, 1.1, 0)], [.2, 1.12, .2], GREY, 6, 6, .16)); S.add(nm, tube([(1.4, .8, -1.2), (1.4, 3.4, 0), (1.4, .8, 1.2)], [.3, .3, .3], INK, 5, 8)); S.add(nm, tube([(3.6, .8, -1.1), (3.6, 3.2, 0), (3.6, .8, 1.1)], [.3, .3, .3], INK, 5, 8)); S.add(nm, sheet([(2.5, 1.0, -1.3), (2.5, 2.8, -.8), (2.5, 3.4, 0), (2.5, 2.8, .8), (2.5, 1.0, 1.3)], 2.9, lambda u, v, n: mix(rgb('#5a5762'), rgb('#cfcac8'), .4 + .5 * n[1]), 1, 8, .12))
S.add(nm, lathe([(.95, .7), (1.05, 1.4), (.7, 2.6), (.4, 3.4)], fade(.6, 2.6, INK, WASH), 9, (-1.8, 0, 0), hard=50)); S.add(nm, lathe([(1.7, 3.5), (1.75, 3.6), (.5, 4.5), (.02, 4.7)], GREY, 11, (-1.8, 0, 0), hard=30)); S.add(nm, ball((-1.8, 3.5, 0), .5, PAPER, sub=1)); S.add(nm, tube([(-2.2, 2.4, -.4), (-5.4, 4.6, -1.4), (-9, 5.4, -2.4)], [.1, .08, .03], INK, 4, 5)); S.add(nm, tube([(-9, 5.4, -2.4), (-9.1, .2, -2.5)], [.03, .03], GREY, 3, 1, 1, V3)); S.add(nm, ball((-9.1, .3, -2.5), .26, RED, sub=1)); S.add(nm, ring(1.4, .04, WASH, (-9.1, .06, -2.5), None, 16, 3))
nm = seg('pavilionI'); S.add(nm, lathe([(5.6, -.3), (5.6, .8), (.2, .9)], WASH, 6, hard=20)); [S.add(nm, pole(math.cos(a) * 4.2, math.sin(a) * 4.2, 8.2, .32, INK, .7)) for a in [i / 6 * math.tau for i in range(6)]]; [S.add(nm, tube([(math.cos(a) * 4.2, 2.6, math.sin(a) * 4.2), (math.cos(b) * 4.2, 2.6, math.sin(b) * 4.2)], [.14, .14], RED, 4, 1)) for a, b in [(i / 6 * math.tau, (i + 1) / 6 * math.tau) for i in range(5)]]
S.add(nm, lathe([(7.0, 8.9), (6.6, 8.4), (4.0, 9.6), (1.8, 11.6), (.4, 14.4), (.02, 15.4)], INK, 6, hard=20)); [S.add(nm, tube([(math.cos(a) * 1.4, 12.2, math.sin(a) * 1.4), (math.cos(a) * 4.2, 9.8, math.sin(a) * 4.2), (math.cos(a) * 7.6, 9.6, math.sin(a) * 7.6)], [.16, .22, .04], GREY, 4, 4)) for a in [i / 6 * math.tau for i in range(6)]]; S.add(nm, ball((0, 15.6, 0), .5, RED, sub=1))

# ---- library
def mounts(u, v, n, sd=0):
    """A little landscape for scrolls and pages: two ranges of ink, mist, paper."""
    base = mix(rgb('#cbbfa8'), rgb('#fffaf0'), .62 + .3 * max(abs(n[2]), abs(n[1]))); c = base
    for H, d in ((.62 + .16 * math.sin(u * 5 + sd * 2.1) + .08 * math.sin(u * 11 + sd), .45), (.36 + .2 * math.sin(u * 4 + sd + 2) + .06 * math.sin(u * 13), .95)): m = smooth(H - .4, H - .03, v) * smooth(H + .04, H - .01, v); c = mix(c, rgb('#12111a'), d * m) if v < H + .04 else c
    return c
nm = seg('scrollhang'); [S.add(nm, pole(x, 0, 17.4, .3, INK)) for x in (-3.8, 3.8)]; [S.add(nm, box((x, .3, 0), (1.2, .6, 3.2), INK, None, .1)) for x in (-3.8, 3.8)]; S.add(nm, tube([(-5, 17.6, 0), (0, 17.2, 0), (5, 17.6, 0)], [.2, .36, .2], INK, 6, 5)); adds(nm, [s for s in roller((0, 16.4, -.1), 6.2, .3)][1:]); adds(nm, roller((0, 2.4, -.1), 6.2, .4)); S.add(nm, sheet([(0, 16.3, -.1), (0, 13, -.2), (0, 8, .15), (0, 2.6, -.1)], 5.4, lambda u, v, n: rgb('#c8281a') if v < .06 or v > .95 else mounts(u, 1 - v, n, 1), 9, 14, .1)); S.add(nm, lathe([(.02, 0), (1.0, 0), (1.0, .1)], RED, 12, (1.2, 13.4, -.36), rot(90, 0, 0))); adds(nm, chop((-1.7, 4.6, -.2), .9, None, 2))
nm = seg('bookstack'); y = 0; r = random.Random(6)
for i in range(7): w, h, d = r.uniform(4.6, 6.2), r.uniform(1.2, 2.0), r.uniform(3.6, 4.6); m = rot(0, r.uniform(-24, 24), 0); c = (INK, RED, GREY, INK, WASH, INK, RED)[i]; S.add(nm, box((0, y + h / 2, 0), (w * .96, h * .78, d * .96), PAPER, m)); [S.add(nm, box((0, y + h * k, 0), (w, h * .13, d), c, m, .04)) for k in (.06, .94)]; S.add(nm, box(tuple(m @ Vector((-w / 2, 0, 0)) + Vector((0, y + h / 2, 0))), (h * .13, h, d), c, m)); y += h
nm = seg('craneP') # folded, not painted
fold = lambda p, n: mix(rgb('#b4a892'), rgb('#fffaf0'), .5 + .4 * n[1] + .12 * n[0]); tri = lambda *v: (lambda bm: (bm.faces.new([bm.verts.new(B(q)) for q in v]), Shape(bm, fold, 1))[1])(bmesh.new())
for q in (1, -1): [S.add(nm, plate_) for plate_ in (tube([(0, .7, .2), (q * 1.1, 1.8, .1), (q * 2.4, 2.2, -.1)], [.7, .5, .01], fold, 4, 2, .12), tube([(q * .1, .9, -.2), (q * .1, 1.4, -1.4)], [.3, .16], fold, 4, 1, .5))]
S.add(nm, tube([(0, .7, .3), (0, 1.0, -.9), (0, 2.5, -1.7)], [.42, .3, .1], fold, 4, 2, .5, (1, 0, 0))); S.add(nm, tube([(0, 2.4, -1.66), (0, 2.1, -2.4)], [.13, .01], RED, 4, 1, .6, (1, 0, 0))); S.add(nm, tube([(0, .7, .2), (0, 1.0, 1.2), (0, 2.1, 2.0)], [.42, .26, .01], fold, 4, 2, .5, (1, 0, 0))); S.add(nm, lathe([(.7, .3), (.02, 1.3)], fold, 4, (0, 0, 0), rot(0, 45, 0), 1))
nm = seg('scrollpile'); [adds(nm, roller((x, y_, z), 3.0, .5, rot(0, a, 0), INK, RED if i % 2 else INK)[:3]) for i, (x, y_, z, a) in enumerate(((0, .5, 0, 8), (.2, .5, 1.1, -6), (.1, 1.4, .5, 14)))]; S.add(nm, sheet([(-2.6, .06, -1.4), (-.6, .1, -1.6), (.8, .1, -1.5)], 1.6, lambda u, v, n: mounts(v, u, n, 3), 4, 6, .04, (0, 0, 1)))
nm = seg('openbook'); # the mountains in it stand up when it is opened
for q in (1, -1):
    S.add(nm, box((q * 4.4, .5, 0), (8.8, .9, 10.4), INK, rot(0, 0, q * 5), .15)); S.add(nm, sheet([(0, 1.0, 0), (q * 2.4, 2.1, 0), (q * 5.6, 1.7, 0), (q * 8.4, 1.5, 0)], 9.6, lambda u, v, n: mix(rgb('#cbbfa8'), rgb('#fffaf0'), .6 + .36 * n[1]) if (u * 11) % 1 > .3 or not .12 < v < .9 or .2 < u < .75 else rgb('#4a4752'), 14, 8, .5, (0, 0, 1)))
for x, z, h, w, sd in ((-3.4, 1.4, 9, 2.6, 1), (0, 2.4, 12, 3.0, 4), (3.6, 1.2, 8, 2.5, 7), (-1.4, -1.0, 5, 1.6, 2), (2.0, -1.2, 4.4, 1.5, 3)): S.add(nm, cliff([(w, 1.6), (w * .8, 1.6 + h * .3), (w * .5, 1.6 + h * .65), (w * .2, 1.6 + h * .9), (.02, 1.6 + h)], fade(1.6, 1.6 + h * .75, INK, PAPER, 1.6), 8, (x, 0, z), (1, .6), sd))
S.add(nm, lathe([(.02, -.1), (1.7, -.1), (1.7, .1), (.02, .1)], RED, 16, (4.6, 12, 3.2), rot(90, 0, 0), 25)); S.add(nm, tube([(4.6, 2, 3.4), (4.6, 10.4, 3.3)], [.06, .06], GREY, 3, 1, 1, V3)); adds(nm, pine((-3.6, 8.6, 1.2), 3.4, (-1, 0), 0, GREY, 1.1))
nm = seg('shelfI'); [S.add(nm, box((x, 6, 0), (.5, 12.4, 3), INK)) for x in (-5.2, 0, 5.2)]; [S.add(nm, box((0, y_, 0), (10.8, .4, 3.1), INK)) for y_ in (.3, 4.1, 8, 12.2)]; S.add(nm, box((0, 6.2, 1.3), (10.6, 12, .3), GREY)); S.add(nm, lite_roof((0, 12.6, 0), 13.6, 5, 2, INK, 1, .7))
for c_, (x0, y0) in enumerate(((-2.6, .5), (2.6, .5), (-2.6, 4.3), (2.6, 4.3), (-2.6, 8.2), (2.6, 8.2))):
    if c_ % 2: [S.add(nm, lathe([(.55, -1.3), (.55, 1.3)], PAPER, 7, (x0 - 1.6 + 1.15 * i + (.55 if j else 0), y0 + .56 + j * .98, 0), rot(90, 0, 0), 25)) for j in range(2) for i in range(4 - j)]; [S.add(nm, ball((x0 - 1.6 + 1.15 * i, y0 + .56, -1.3), .26, RED, sub=1)) for i in range(4)]
    else: [S.add(nm, box((x0 - 1.8 + i * .82, y0 + 1.3 + .1 * (i % 3), 0), (.66, 2.6 + .3 * (i % 3), 2.2), (INK, RED, PAPER, GREY, WASH)[(i + c_) % 5], rot(0, 0, -14 if i == 4 else 0))) for i in range(5)]

# ---- the unfinished page: outlines, and the tools left lying about
nm = seg('sketchtree')
for q in (1, -1): S.add(nm, tube([(q * 1.6, -.2, 0), (q * .8, 3, 0), (q * .7, 8, 0), (q * 2.4, 11, 0)], [.2, .24, .22, .06], INK, 4, 7, 1, V3))
for i, (x, y, w, h, z) in enumerate(((0, 16, 5.6, 4.4, 0), (-4, 13, 3.4, 2.8, .8), (4.2, 12.6, 3.6, 2.8, -.7))):
    for t_ in (0, 1): m = rot(0, 90 * t_ + 20 * i, 0); S.add(nm, tube([Vector((x, y, z)) + m @ Vector((math.cos(a) * w * (1 + .1 * math.sin(a * 6)), math.sin(a) * h * (1 + .1 * math.sin(a * 6)), 0)) for a in [math.radians(-80 + 335 * k / 14) for k in range(15)]], [.1, .3, .24, .3, .2, .05], INK if t_ == 0 else GREY, 4, 26, 1, tuple(m @ Vector((0, 0, 1)))))
S.add(nm, tube([(-.5, 5, -.5), (.2, 5.6, -.7), (.5, 5, -.5), (0, 4.5, -.6), (-.2, 5, -.6)], [.08] * 5, GREY, 3, 8))
nm = seg('brushpillar'); brush(nm, (1.6, 25, .4), (-.09, -1, -.02), 24, 1.5); S.add(nm, lathe([(2.6, -.2), (2.3, .7), (1.4, 1.2)], GREY, 9, hard=25)); S.add(nm, tube([(-.4, 3.6, 0), (-1.6, 2.4, -.8), (-1.8, .3, -1.6)], [.09, .09, .09], RED, 4, 4)); [S.add(nm, ball((1.3 + .3 * i, 16.6 - 2.1 * i, -1.1 - .1 * i), (.26 + .06 * i, .4 + .08 * i, .26), INK, sub=1)) for i in range(3)]
nm = seg('crumple'); [S.add(nm, rock((x, r_ * .8, z), (r_ * 2, r_ * 1.8, r_ * 2), PAPER, sd, 22, None, 1)) for x, z, r_, sd in ((0, 0, .8, 3), (1.4, .7, .55, 8), (-.9, 1.0, .42, 12))]
nm = seg('strokes'); adds(nm, stroke([(-1.8, .1, 0), (0, .14, .5), (1.6, .1, -.3)], .5, INK, 6, 5, .2, (0, 1, 0), 3)); adds(nm, stroke([(-.6, .1, -1.6), (.2, .12, -1.2), (1.2, .1, -1.7)], .28, RED, 5, 4, .2, (0, 1, 0), 2))
nm = seg('stampstone'); m_ = rot(0, 0, -16); S.add(nm, box((0, .12, 0), (8, .2, 8), RED, rot(0, 12, 0), .06)); [S.add(nm, box(tuple(rot(0, 12, 0) @ Vector((x * 3, .26, -y_ * 3))), (w_ * 3, .1, h_ * 3), PAPER, rot(0, 12, 0))) for x, y_, w_, h_ in MARKS[1]]; P_ = Vector((6.4, 5.2, .6)); S.add(nm, box(tuple(P_), (6.4, 8.4, 6.4), lambda p, n: mix(RED(p, n), PAPER(p, n), smooth(1.6, 5.6, p[1] + .3 * p[0] - 1.6)), m_, .5)); adds(nm, chop(tuple(P_ + m_ @ Vector((0, -.4, -3.24))), 3.6, m_, 0, .05)); S.add(nm, ball(tuple(P_ + m_ @ Vector((0, 5.4, 0))), (2.5, 1.9, 2.3), INK, m_, 2)); S.add(nm, tube([P_ + m_ @ Vector((0, 6.4, 1.6)), P_ + m_ @ Vector((0, 8.4, 2.2)), P_ + m_ @ Vector((0, 7.6, 3.4))], [.7, .5, .05], INK, 6, 5)); S.add(nm, ball(tuple(P_ + m_ @ Vector((0, 6.4, -1.9))), 1.3, INK, m_, 2)); [S.add(nm, ball(tuple(P_ + m_ @ Vector((q * .5, 6.6, -3.0))), .26, PAPER, sub=1)) for q in (1, -1)]
nm = seg('sketchhouse')
def wire(*pts, r_=.17, c=INK): S.add(nm, tube([tuple(Vector(p)) for p in pts], [r_ * .6, r_, r_ * .7], c, 4, max(2, len(pts)), 1, (.1, .3, 1)))
X_, Z_, Y_ = 5, 3.6, 7
for x in (-X_, X_): [wire((x, -.2, z), (x + .12, Y_ / 2, z), (x, Y_, z)) for z in (-Z_, Z_)]; wire((x, Y_, -Z_), (x, Y_ + .1, 0), (x, Y_, Z_)); wire((x * 1.25, Y_ + .7, -Z_ - 1.2), (x * .75, Y_ + 2.2, -1.6), (x * .5, Y_ + 4.6, 0)); wire((x * 1.25, Y_ + .7, Z_ + 1.2), (x * .75, Y_ + 2.2, 1.6), (x * .5, Y_ + 4.6, 0))
for z in (-Z_, Z_): wire((-X_, Y_, z), (0, Y_ - .12, z), (X_, Y_, z)); wire((-X_ * 1.25, Y_ + .7, z * 1.33), (0, Y_ + .1, z * 1.3), (X_ * 1.25, Y_ + .7, z * 1.33)); wire((-X_, .1, z), (0, .16, z), (X_, .1, z), c=GREY)
wire((-X_ * .5, Y_ + 4.6, 0), (0, Y_ + 4.4, 0), (X_ * .5, Y_ + 4.6, 0), r_=.24); wire((-1.2, 0, -Z_), (-1.2, 2.4, -Z_), (-1.2, 4.8, -Z_)); wire((1.2, 0, -Z_), (1.2, 2.4, -Z_), (1.2, 4.8, -Z_)); wire((-1.2, 4.8, -Z_), (0, 4.9, -Z_), (1.2, 4.8, -Z_)); [wire((x, 3, -Z_), (x, 4, -Z_), (x, 5, -Z_), c=GREY, r_=.1) for x in (-3.6, -2.9, 2.9, 3.6)]; S.add(nm, box((0, 2.3, -Z_ + .1), (2.1, 4.5, .2), RED))

# ---- edges: painted peaks, ink on top and nothing underneath
for nm, sd in (('cliffI1', 5), ('cliffI2', 11)):
    seg(nm); r = random.Random(sd)
    for i, x in enumerate((-21, -15.4, -9.4, -3, 3.6, 9.6, 15.8, 21.4)):
        h = r.uniform(24, 38) if i % 2 else r.uniform(13, 21); w = r.uniform(4.2, 5.6) if i % 2 else r.uniform(4.4, 6.0); z = r.uniform(0, 4) if i % 2 else r.uniform(-4, 0); S.add(nm, cliff([(w * 1.15, -1), (w, h * .2), (w * .82, h * .46), (w * .6, h * .72), (w * .32, h * .92), (.02, h)], fade(h * .05, h * .72, INK if i % 2 == 0 else GREY, PAPER, h * .16), 9, (x, 0, z), (1, .86), sd + i, .13))
        if i % 3 == 0: adds(nm, pine((x + w * .3, h * .82, z - w * .2), 5.4, (2.2 * (-1) ** i, -.4), i, INK, 1.2))
    for i, x in enumerate((-16, -5, 7, 18)): S.add(nm, ball((x, 1.6 + (i % 2), -5.4), (7.0, 1.8, 2.2), PAPER, sub=1, hard=80))
nm = seg('ledgeI'); S.add(nm, box((0, 2.9, 0), (26.6, 6.6, 1.8), PAPER)); S.add(nm, box((0, 6.3, -.1), (26.6, .5, 2.6), INK)); [S.add(nm, tube([(x - 3.1, 1.0, -.95), (x - 1.4, 2.6, -1.0), (x + .4, 3.0, -1.0), (x + 1.0, 1.9, -1.0), (x + .2, 1.6, -1.0)], [.1, .42, .36, .26, .05], GREY if i % 2 else INK, 5, 8, .35, V3)) for i, x in enumerate((-10.4, -5.2, 0, 5.2, 10.4))]; S.add(nm, box((0, .3, -.4), (26.6, 1.0, 1.9), WASH))
[S.add(nm, box((-13 + i * 6.5, 7.6, 0), (.6, 2.8, .6), RED if i % 2 == 0 else INK)) for i in range(5)]; [S.add(nm, box((0, y_, 0), (26.6, .3, .36), INK)) for y_ in (7.4, 8.6)]
nm = seg('lampI'); S.add(nm, lathe([(1.5, -.2), (1.3, .5), (.6, .9)], GREY, 7, hard=22)); S.add(nm, pole(0, 0, 4.2, .3)); S.add(nm, box((0, 5.6, 0), (1.9, 2.6, 1.9), '#e8c88c', None, .06), 'g'); [S.add(nm, box((x, 5.6, z), (.22, 2.9, .22), INK)) for x in (-1, 1) for z in (-1, 1)]; S.add(nm, box((0, 4.2, 0), (2.4, .3, 2.4), INK)); S.add(nm, lathe([(2.0, 7.0), (2.0, 7.15), (.3, 8.2), (.02, 8.6)], INK, 4, (0, 0, 0), rot(0, 45, 0), 20))
def rail(x, tilt):
    for q in (1, -1):
        S.add('stairs', box((x * q, 3.0, -8), (1.3, 1.9, 17.2), WASH, rot(tilt, 0, 0), .1)); [S.add('stairs', box((x * q, y_, -8), (.4, .36, 17.0), INK, rot(tilt, 0, 0), .05)) for y_ in (5.6,)]
        for i in range(5): z = -.2 - i * 3.9; y = -z * 6 / 16; S.add('stairs', box((x * q, y + 1.6, z), (.8, 3.4, .8), RED if i % 2 == 0 else INK, None, .08)); S.add('stairs', box((x * q, y + 3.5, z), (1.0, .4, 1.0), INK, None, .06))
region_kit.stairs(S, ('#b0180f', '#f0442c'), ('#0c0b12', '#3a3844'), ('#6a6670', '#c4beb8'), rail)

# ---- far off: more mountains, each range paler than the one before it
nm = seg('farrange'); [S.add(nm, cliff([(w * 1.1, -8), (w, h * .2), (w * .74, h * .5), (w * .42, h * .8), (.02, h)], fade(h * .1, h * .8, tone_, PAPER, h * .14), 9, (x, 0, z), (1, .7), sd, .12)) for x, z, h, w, sd, tone_ in ((-16, 4, 66, 13, 1, GREY), (4, -2, 88, 15, 4, WASH), (22, 5, 58, 12, 7, GREY), (-2, -10, 40, 11, 3, WASH))]; [S.add(nm, ball((x, y_, -14), (17, 3, 4), PAPER, sub=1, hard=80)) for x, y_ in ((-14, 5), (12, 8), (0, 1))]
nm = seg('farspire'); [S.add(nm, cliff([(w, -8), (w * .82, h * .3), (w * .74, h * .6), (w * .5, h * .86), (.02, h)], fade(h * .1, h * .7, GREY, PAPER, h * .14), 9, (x, 0, z), (1, .8), sd, .13)) for x, z, h, w, sd in ((-7, 0, 74, 7.6, 2), (8, 3, 54, 6.4, 5), (1, -6, 34, 6, 8))]; adds(nm, pine((-7, 70, 0), 13, (6, 0), 0, INK, 1.2, 4)); S.add(nm, ball((0, 4, -9), (15, 3, 4), PAPER, sub=1, hard=80))

# ---- behind the arena: a folding screen as wide as a valley, painted with everything that lies beyond it
nm = seg('screen'); PW, PH, N6 = 30, 104, 6; sun = (26, 84, 11.5)
RANGES = ((lambda x: 62 + 15 * math.sin(x * .055 + 1) + 7 * math.sin(x * .17), 40, .36), (lambda x: 46 + 17 * math.sin(x * .05 + 3.6) + 6 * math.sin(x * .21 + 1), 36, .64), (lambda x: 28 + 13 * math.sin(x * .07 + 5) + 5 * math.sin(x * .27), 26, .97))
page = lambda y: mix(rgb('#d8ccb4'), rgb('#fff8ea'), .5 + .5 * smooth(0, 60, y))
def zp(x): i = min(N6 - 1, int((x + PW * N6 / 2) // PW)); u = (x + PW * N6 / 2) / PW - i; return 16 + 10 * u if i % 2 == 0 else 26 - 10 * u
def flat(rows, color): # rows of points seen from -z
    bm = bmesh.new(); V_ = [[bm.verts.new(B(q)) for q in r] for r in rows]
    for a, b in zip(V_, V_[1:]):
        for j in range(len(a) - 1): bm.faces.new((a[j], b[j], b[j + 1], a[j + 1]))
    bm.normal_update()
    if sum(Vector(R(f.normal)).z for f in bm.faces) > 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    S.add(nm, Shape(bm, color, 60))
S.add(nm, lathe([(sun[2], -.2), (sun[2], .2), (.02, .2)], RED, 30, (sun[0], sun[1] + 4, zp(sun[0]) - 2.6), rot(-90, 0, 0), 25))
for k, (H, fall, dark) in enumerate(RANGES):
    xs = [-PW * N6 / 2 + 3 * i for i in range(PW * N6 // 3 + 1)]; flat([[(x, 4 + max(0, H(x) - fall * (1 - t)), zp(x) - .5 - .5 * k - (2.4 if abs(x - sun[0]) < 15 else 0)) for x in xs] for t in (0, .3, .55, .8, 1)], lambda p, n, H=H, fall=fall, dark=dark: mix(page(p[1] - 4), rgb('#100f18'), dark * smooth(0, 1, 1 - (H(p[0]) + 4 - p[1]) / fall)))
for i in range(N6):
    x0 = (i - N6 / 2) * PW; z0, z1 = (16, 26) if i % 2 == 0 else (26, 16); flat([[(x0, 4 + y_, z0), (x0 + PW, 4 + y_, z1)] for y_ in (0, 30, 60, PH)], lambda p, n: page(p[1] - 4)); ang = math.degrees(math.atan2(z1 - z0, PW)); cx, cz = x0 + PW / 2, (z0 + z1) / 2; Lp = math.hypot(PW, z1 - z0); m = rot(0, -ang, 0); S.add(nm, box((cx, 4 + PH / 2, cz + 1.4), (Lp, PH + 2, 1.6), GREY, m)); [S.add(nm, box((cx, y_, cz + .4), (Lp + 1.6, 3.2, 3.6), INK, m, .3)) for y_ in (3.6, 4 + PH)]; [S.add(nm, box((x_, 4 + PH / 2, z_ + .3), (2.2, PH + 3, 3.2), INK if i else RED, m, .3)) for x_, z_ in ((x0, z0),)]; [S.add(nm, box((x_, y_, z_ - 1.4), (3.4, 6, .8), RED, m, .2)) for x_, z_ in ((x0, z0),) for y_ in (6, 4 + PH - 2)]
S.add(nm, box((N6 / 2 * PW, 4 + PH / 2, 16.3), (2.2, PH + 3, 3.2), INK, None, .3))
S.add(nm, box((0, 1.4, -2), (150, 5, 46), WASH, None, .6)); [S.add(nm, box((0, .4 + i * .7, -34 + i * 2.2), (24, 1.0, 5), WASH if i % 2 else PAPER)) for i in range(5)]
# an ink palace before it, standing in mist
for k, (w, h, y) in enumerate(((58, 13, 3.6), (40, 12, 21), (24, 11, 37))): S.add(nm, box((0, y + h / 2, 0), (w * .8, h, w * .36), PAPER, None, .2)); [S.add(nm, tube([((i / 6 - .5) * w * .8, y, -w * .18 - .8), ((i / 6 - .5) * w * .8, y + h, -w * .18 - .8)], [.8 - .1 * k] * 2, RED if k == 0 else INK, 6, 1, 1, V3)) for i in range(7)]; S.add(nm, roof((0, y + h - .4, 0), w * 1.18, w * .62, 7.4 - k * .6, lift=5.4 - k * .8, col=INK, ridge=.5)); [S.add(nm, box(((i + .5 - 3) / 6 * w * .8, y + h * .5, -w * .18 - .2), (w * .07, h * .56, .5), GREY)) for i in range(6)]
S.add(nm, lathe([(1.6, 52), (1.2, 55), (.02, 62)], RED, 7, (0, 0, 0), hard=25)); [S.add(nm, ball((x, y_, z_), (r_, r_ * .26, r_ * .4), PAPER, sub=2)) for x, y_, z_, r_ in ((-34, 8, -16, 16), (36, 7, -15, 17), (-54, 20, 2, 18), (56, 22, 2, 18), (-26, 30, -8, 9), (27, 33, -7, 9))]
for q in (1, -1): S.add(nm, cliff([(12, 0), (10.4, 12), (8, 30), (5, 46), (2, 56), (.02, 60)], fade(4, 46, INK, PAPER, 9), 12, (q * 70, 0, -4), (1, .9), 3 + q, .14)); S.add(nm, cliff([(9, 0), (7.6, 10), (5, 24), (.02, 38)], fade(3, 28, GREY, PAPER, 7), 10, (q * 52, 0, -12), (1, .9), 6 + q, .14)); adds(nm, pine((q * 66, 50, -6), 14, (-q * 7, 0), 1 if q > 0 else 0, INK, 1.2, 4))

# ---- the gate: two brushes for posts, a rolled scroll for a lintel, one circle in ink across both doors
g = Asset('InkGate').seg('frame', (0, 0, 0)).seg('doorR', (13, 0, 0)).seg('doorL', (-13, 0, 0)); keep = S; S = g
def gadd(sg, shapes, mt='m'): [g.add(sg, s, mt) for s in shapes]
g.add('frame', box((0, 34.0, .2), (40, 6.2, 5), INK, None, .5)); g.add('frame', box((0, 30.9, .2), (32, 1.3, 6), RED, None, .2)); gadd('frame', [lathe([(2.6, -24), (2.6, 24)], PAPER, 16, (0, 39.4, 0), rot(0, 0, 90), 30)]); [g.add('frame', lathe([(3.0, q * 23.8), (3.1, q * 24.6), (1.5, q * 25.2), (1.9, q * 26.4), (2.0, q * 27.6), (.02, q * 28)], lambda p, n: (RED if abs(p[0]) > 25 else INK)(p, n), 14, (0, 39.4, 0), rot(0, 0, 90), 28)) for q in (1, -1)]; g.add('frame', roof((0, 41.4, 0), 54, 17, 8.4, lift=5.4, col=INK, ridge=.5)); gadd('frame', chop((0, 45.6, -7.6), 8.4, rot(-8, 0, 0), 0, .14)); [g.add('frame', box((x, 34.0, -2.5), (5.2, 3.8, .4), PAPER)) for x in (-15.5, 15.5)]
for q in (1, -1): gadd('frame', stroke([(q * 13.4, 33.2, -2.8), (q * 15.4, 34.8, -2.8), (q * 17.4, 33.6, -2.8)], .5, INK, 6, 5, .4, V3, 2))
for q in (1, -1):
    for x, L, k in ((16.8, 46, 1.9), (33.4, 34, 1.6)): brush('frame', (x * q, L, .2), (0, -1, 0), L, k * 1.12); g.add('frame', lathe([(3.4, -.4), (3.4, 1.0), (2.4, 1.8), (1.8, 2.6)], GREY, 11, (x * q, 0, .2), hard=28)); [g.add('frame', ring(k * .86, .24, RED, (x * q, y_, .2), None, 14, 4)) for y_ in (6, 12)]
    g.add('frame', box((25 * q, 14.6, 1.2), (15.4, 25, 1.4), PAPER, None, .3)); g.add('frame', box((25 * q, 28, .2), (18, 1.6, 4), INK, None, .3)); g.add('frame', roof((25.2 * q, 28.6, .2), 24, 10, 4.6, lift=2.6, col=INK, ridge=.55)); g.add('frame', box((25 * q, 1.6, 1.0), (16, 3.6, 3), GREY, None, .3))
    for i, x in enumerate((20.6, 24.4, 28.6)): gadd('frame', [tube([(q * x, 3.4, .2), (q * (x + .8), 13, .2), (q * (x + .2 + .6 * i), 25.4, .2)], [.5, .42, .3], INK if i != 1 else GREY, 5, 5, .4, V3)]); leafs('frame', (q * (x + .4), 24 - 2.4 * i, -.2), 6, 4.4, 30 + i + q, INK, .8)
    gadd('frame', chop((q * 29.6, 5.8, .4), 2.4, None, 1 if q > 0 else 2))
    sg = 'doorR' if q > 0 else 'doorL'; g.add(sg, box((6.6 * q, 15, 0), (12.8, 30, 2.0), PAPER, None, .3)); [g.add(sg, box((6.6 * q, y_, -.5), (12.9, 1.3, 2.4), INK, None, .25)) for y_ in (.9, 29)]; [g.add(sg, box((x * q, 15, -.5), (.9, 27, 2.2), INK, None, .2)) for x in (12.4, .6)]
    a0, a1 = (4, 176) if q > 0 else (184, 348); pts = [Vector((math.sin(a) * 9.2, 16 + math.cos(a) * 9.2, -1.35)) for a in [math.radians(a0 + (a1 - a0) * i / 12) for i in range(13)]]; g.add(sg, tube(pts, [1.5, 1.9, 1.7, 1.5, 1.4] if q > 0 else [1.4, 1.2, 1.0, .7, .3], INK, 7, 26, .3, V3)); q < 0 and [g.add(sg, tube([pts[-1] - (pts[-1] - pts[-2]) * .3 + (pts[-1] - Vector((0, 16, -1.35))) * u, pts[-1] + (pts[-1] - pts[-2]) * 1.1 + (pts[-1] - Vector((0, 16, -1.35))) * u * 1.2], [.28, .02], INK, 4, 1, .5, V3)) for u in (-.08, 0, .08)]
    g.add(sg, box((1.55 * q, 16, -1.5), (2.9, 5.8, .7), RED, None, .12)); [g.add(sg, box((x * q, y_, -1.95), (w_, h_, .3), PAPER)) for x, y_, w_, h_ in ((1.4, 14.2, 2.0, .5), (2.2, 15.6, .5, 2.6), (.45, 16.2, .3, 4.0))]
    [g.add(sg, cliff([(w_, 1.6), (w_ * .7, 1.6 + h * .4), (w_ * .3, 1.6 + h * .8), (.02, 1.6 + h)], fade(1.6, 1.6 + h * .8, INK if i else GREY, PAPER, 1.4), 9, (x * q, 0, -1.1), (1, .22), i + q, .1)) for i, (x, h, w_) in enumerate(((4.4, 6.6, 2.8), (8.6, 8.4, 3.2), (10.6, 4.4, 1.8)))]
S = keep
region_kit.sockets(g, GREY)
region_kit.finish(S, g, [(['bambooI1', 'bambooI2', 'rockI', 'moongateI', 'plum1', 'plum2', 'inkstone', 'brushrack', 'willowI', 'boatI', 'pavilionI'], 2, (0, 24, -.95), 8), (['scrollhang', 'bookstack', 'openbook', 'shelfI', 'sketchtree', 'brushpillar', 'stampstone', 'sketchhouse', 'lampI'], 2, (0, 24, -.95), 8), (['grassI', 'blotI', 'pebbleI', 'petalI', 'inkpot', 'orchidI', 'lotusI', 'reedI', 'koiI', 'craneP', 'scrollpile', 'crumple', 'strokes', 'stairs', 'ledgeI'], 1.5, (0, 20, -1.0), 3), (['cliffI1', 'cliffI2', 'farspire', 'farrange'], 4, (0, 40, -1.0), 34), (['screen'], 0, (0, 60, -1.2), 56)], 'ink', (.80, .76, .68), sys.argv)
