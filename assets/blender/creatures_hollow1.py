"""Pumpkin Hollow's first three.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_hollow1.py [-- look back TrickBucket]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from hollow_kit import *
from hollow_kit import _t
out = {}
def adds(a, sg, shapes, mt='m'): [a.add(sg, s, mt) for s in shapes]
def eye(a, sg, c, r, look=(0, 0), white='#fffaf2', iris='#1c1228', lid=None, m=None, mt='m'):
    c = Vector(c); m = m or Matrix.Identity(3); a.add(sg, ball(tuple(c), (r, r * 1.08, r * .6), white, m, 2), mt); a.add(sg, ball(tuple(c + m @ Vector((look[0] * r * .3, look[1] * r * .3, -.46 * r))), (r * .56, r * .68, r * .26), iris, m, 1)); a.add(sg, ball(tuple(c + m @ Vector((look[0] * r * .3 + .2 * r, look[1] * r * .3 + .28 * r, -.7 * r))), r * .17, '#ffffff', sub=1), 'g')
    if lid: a.add(sg, ball(tuple(c + m @ Vector((0, .34 * r, .02 * r))), (r * 1.12, r * .84, r * .64), lid, m, 2))
def stocking(a, sg, pts, r, c1, c2, n=6, seg=8, up=(0, 0, 1)):
    P = catmull(pts, n * 2); [a.add(sg, tube([P[i * 2] - (P[i * 2 + 1] - P[i * 2]) * .1, P[i * 2 + 1], P[i * 2 + 2]], [r, r * 1.04, r], (c1, c2)[i % 2], seg, 2, 1, up)) for i in range(n)]

# ------------------------------------------------------------------ Trick Bucket: says "treat". Means the other one
b = Asset('TrickBucket').seg('base', (0, 2.4, 0)).seg('lid', (0, 5.2, 2.4), 'base').seg('handle', (0, 7.0, 0), 'lid').seg('tongue', (0, 4.6, -1.6), 'base').seg('sweets', (0, 5.0, 0), 'base').seg('spill', (0, 8, 0)).seg2('leg', (1.2, 2.3, 0))
def half(sg, top): # a pumpkin bitten through along its own grin
    sh = gourd((0, 4.9, 0), 3.1, PUMP, None, .86, 8, 3, False, 10)[0]; bm = sh.bm; zig = lambda p: 4.9 + .38 * math.sin(math.atan2(p[2], p[0]) * 9)
    geom = bm.verts[:] + bm.edges[:] + bm.faces[:]; bmesh.ops.bisect_plane(bm, geom=geom, plane_co=B((0, 4.9, 0)), plane_no=B((0, 1, 0)), clear_inner=top, clear_outer=not top); ed = [e for e in bm.edges if len(e.link_faces) < 2]; bmesh.ops.subdivide_edges(bm, edges=ed, cuts=1); ed = [e for e in bm.edges if len(e.link_faces) < 2]; vs = {v for e in ed for v in e.verts}
    for i, v in enumerate(sorted(vs, key=lambda v: math.atan2(R(v.co)[2], R(v.co)[0]))): v.co.z += .42 * (1 if i % 2 else -1)
    r_ = bmesh.ops.extrude_edge_only(bm, edges=ed); nv = [g for g in r_['geom'] if isinstance(g, bmesh.types.BMVert)]
    for v in nv: v.co.x *= .86; v.co.y *= .86
    ed = [e for e in bm.edges if len(e.link_faces) < 2]; bmesh.ops.holes_fill(bm, edges=ed, sides=0); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return Shape(bm, lambda p, n: (rgb('#5a1220') if (math.hypot(p[0], p[2]) < 2.62 and abs(p[1] - 4.9) < .6) else PUMP(p, n)), 45)
b.add('base', half('base', False)); b.add('lid', half('lid', True)); adds(b, 'lid', face((0, 4.9, 0), 3.1, None, .86, 'mean')[:3], 'g'); [b.add('lid', tube([(q * .5, 7.0, -2.62), (q * 1.1, 7.36, -2.36), (q * 1.9, 7.7, -1.5)], [.1, .26, .05], _t('#5a1c06', '#c85a1c'), 5, 4)) for q in (1, -1)]
b.add('lid', ring(1.5, .3, BLACKH, (0, 7.45, 0), None, 16, 5)); b.add('handle', tube([(-1.55, 7.3, 0), (-2.0, 9.0, 0), (0, 10.5, 0), (2.0, 9.0, 0), (1.55, 7.3, 0)], [.2, .22, .26, .22, .2], BLACKH, 7, 16, 1, V3)); [b.add('handle', ball((q * 1.6, 7.3, 0), .36, BLACKH, sub=1)) for q in (1, -1)]; b.add('handle', tube([(-.8, 10.3, 0), (0, 10.52, 0), (.8, 10.3, 0)], [.42, .44, .42], PURP, 8, 5, 1, V3))
for i in range(9): a = -math.pi / 2 + (i - 4) * .33; p = Vector((math.cos(a) * 2.75, 4.95, math.sin(a) * 2.75)); b.add('base', lathe([(.3, 0), (.02, .95)], BONEH, 5, tuple(p), rot(0, 0, 0), 60)); i % 2 and b.add('lid', lathe([(.28, 0), (.02, -.85)], BONEH, 5, tuple(p + Vector((0, .1, 0))), None, 60))
HG = Vector((0, 5.2, 2.4)) # its mouth stands open: that is the first thing anybody should know about it
for sg_ in ('lid', 'handle'):
    b.segs[sg_]['pivot'] = tuple(HG + rot(21, 0, 0) @ (Vector(b.segs[sg_]['pivot']) - HG))
    for shs in b.segs[sg_]['mats'].values():
        for sh in shs:
            for v in sh.bm.verts: v.co = B(HG + rot(21, 0, 0) @ (Vector(R(v.co)) - HG))
b.add('tongue', tube([(0, 4.6, .6), (0, 5.1, -2.0), (0, 4.3, -3.7), (0, 2.9, -4.2)], [.9, .95, .85, .3], REDH, 8, 9, .34, (0, .3, 1))); b.add('tongue', tube([(0, 5.0, -.6), (0, 5.4, -2.0), (0, 4.6, -3.84), (0, 3.4, -4.4)], [.06, .1, .09, .03], '#8a1024', 4, 7))
q_ = random.Random(5)
for i in range(11): a = i * 2.4; r = .5 + 1.5 * math.sqrt(i / 11); c = (math.cos(a) * r, 4.9 + q_.uniform(-.1, .5) - .12 * r, math.sin(a) * r * .9 + .3); m = rot(q_.uniform(-40, 40), q_.uniform(0, 180), q_.uniform(-30, 30)); adds(b, 'sweets', sweet(c, .48, CANDY[i % 6], m) if i % 3 else corn(c, .46, m))
adds(b, 'spill', sweet((3.9, 7.6, -1.4), .46, PURP, rot(20, 30, 40)) + corn((-3.8, 8.6, -.6), .5, rot(30, 0, 50)) + sweet((-2.8, 10.6, 1.0), .42, SLIMEC, rot(0, 60, -30)))
for q, sg in ((1, 'R'), (-1, 'L')): stocking(b, 'leg' + sg, [(q * 1.2, 2.9, 0), (q * 1.3, 1.7, .06), (q * 1.3, .7, 0)], .42, PURP, GHOSTP, 4, 8); b.add('leg' + sg, blob([ball((q * 1.35, .5, -.1), (.58, .5, .7), BLACKH), tube([(q * 1.35, .42, -.5), (q * 1.4, .4, -1.4), (q * 1.45, 1.1, -2.0)], [.46, .34, .08], BLACKH)], .1, 160, 1)); b.add('leg' + sg, box((q * 1.35, .1, -.35), (.94, .2, 1.9), BLACKH, None, .04)); b.add('leg' + sg, box((q * 1.36, .72, -.72), (.5, .4, .16), GOLDH, rot(-30, 0, 0), .03)); b.add('leg' + sg, ball((q * 1.45, 1.2, -2.05), .16, GOLDH, sub=1)); b.add('leg' + sg, ring(.52, .13, BLACKH, (q * 1.3, .98, .02), None, 9, 4))
out['TrickBucket'] = b

# ------------------------------------------------------------------ Broom Bandit: took the broom, took the hat. The witch has been walking since Tuesday
c = Asset('BroomBandit').seg('broom', (0, 5.0, 0)).seg('straw', (0, 5.0, 3.4), 'broom').seg('body', (0, 6.0, .4), 'broom').seg('head', (0, 9.2, -1.8), 'body').seg2('ear', (.8, 10.8, -1.6), 'head').seg('hat', (0, 11.0, -1.6), 'head').seg('scarf', (0, 8.2, -.6), 'body').seg('tailA', (0, 8.4, 2.0), 'body').seg('tailB', (0, 11.0, 3.6), 'tailA').seg('lantern', (0, 13.4, 2.2), 'tailB').seg('dust', (0, 5, 8))
FC = _t('#120c1c', '#4c4068', .42, .16); c.add('broom', tube([(0, 5.7, -8.4), (.12, 5.1, -4), (-.06, 4.9, 0), (0, 5.0, 4.4)], [.24, .3, .32, .36], WOODL, 8, 12, 1, (1, 0, 0))); c.add('broom', ball((0, 5.75, -8.5), .34, WOODL, sub=1)); c.add('broom', tube([(0, 5.3, -5.6), (.5, 5.9, -6.0), (.9, 6.0, -5.7)], [.14, .1, .05], WOODL, 5, 4))
q_ = random.Random(2)
for i in range(22): a = i * 2.4; r = 1.5 * math.sqrt((i + .5) / 22); L = 4.6 + q_.uniform(-.5, .7) - r * .5; c.add('straw', tube([(math.cos(a) * .3, 5.0 + math.sin(a) * .3, 3.6), (math.cos(a) * r * .9, 5.0 + math.sin(a) * r * .9, 5.6), (math.cos(a) * r * 1.15, 5.0 + math.sin(a) * r * 1.15, 3.8 + L)], [.24, .34, .04], (GOLDH, WOODL, GOLDH)[i % 3], 4, 4))
[c.add('straw', ring(r, .15, REDH, (0, 5, z), rot(90, 0, 0), 11, 4)) for r, z in ((.62, 4.1), (.95, 4.9))]
c.add('body', blob([ball((0, 7.6, 1.5), (1.25, 1.4, 1.35), FC), ball((0, 8.3, .3), (1.1, 1.15, 1.5), FC), ball((0, 7.8, -.9), (1.1, 1.3, 1.1), FC), *[tube([(q * .6, 7.4, z), (q * .62, 6.2, z - .1), (q * .4, 5.3, z - .5)], [.5, .34, .3], FC) for q in (1, -1) for z in (-1.0, 1.7)]], .16, 1100, 3)); [c.add('body', ball((q * .4, 5.45, z), (.36, .26, .46), GHOSTP, sub=1)) for q in (1, -1) for z in (-1.75, .95)]; c.add('body', ball((0, 7.6, -1.75), (.62, .8, .5), GHOSTP, sub=1))
c.add('head', blob([ball((0, 9.7, -2.0), (1.5, 1.28, 1.3), FC), ball((.45, 9.25, -3.0), (.48, .4, .45), FC), ball((-.45, 9.25, -3.0), (.48, .4, .45), FC)], .14, 560, 2)); c.add('head', ball((0, 9.5, -3.42), (.2, .15, .14), PINKH, sub=1))
for q in (1, -1):
    m = rot(0, -q * 22, q * 14); c.add('head', ball((q * .66, 9.96, -2.98), (.46, .5, .3), GOO, m, 2), 'g'); c.add('head', ball((q * .68, 9.96, -3.26), (.13, .38, .12), DARKH, m, 1)); c.add('head', tube([(q * .14, 10.2, -3.24), (q * .7, 10.5, -3.14), (q * 1.24, 10.8, -2.6)], [.05, .17, .04], FC, 5, 4)); [c.add('head', tube([(q * .7, 9.24 + .1 * i, -3.2), (q * 2.2, 9.1 + .34 * i, -2.9)], [.035, .01], GHOSTP, 3, 1)) for i in range(3)]; c.add('ear' + 'LR'[q > 0], lathe([(.62, 0), (.02, 1.5)], FC, 5, (q * .95, 10.5, -1.7), rot(-6, 0, -q * 22), 30)); c.add('ear' + 'LR'[q > 0], lathe([(.36, 0), (.01, 1.0)], PINKH, 4, (q * .95, 10.6, -2.06), rot(-2, 0, -q * 22), 30)); c.add('head', lathe([(.12, 0), (.01, -.38)], BONEH, 4, (q * .3, 9.02, -3.36), None, 40))
# a mask, so nobody knows
c.add('head', lathe([(1.5, -.32), (1.56, 0), (1.5, .32)], REDH, 16, (0, 9.95, -2.0), Matrix.Diagonal((1.0, 1.35, .9)), 60)); adds(c, 'hat', witchhat((0, 10.75, -1.7), 2.1, 4.2, rot(-8, 0, 6), PURP, PUMP, -.8, 14))
c.add('scarf', tube([(-1.1, 8.5, -1.5), (0, 8.1, -2.2), (1.1, 8.5, -1.5), (.8, 8.9, -.3), (-.8, 8.9, -.3), (-1.1, 8.5, -1.5)], [.36] * 6, PUMP, 7, 14)); [c.add('scarf', strip([(q * .5, 8.9, -.2), (q * .9, 9.4, 2.2), (q * .6 + .4, 8.7, 4.6)], [.7, .9, 1.0], .14, (PUMP, PUMPR)[q > 0], (.2, 1, 0), 7)) for q in (1, -1)]
c.add('tailA', tube([(0, 8.0, 2.2), (0, 9.0, 3.6), (0, 11.2, 3.7)], [.48, .42, .36], FC, 8, 7, 1, (1, 0, 0))); c.add('tailB', tube([(0, 11.0, 3.72), (0, 13.0, 3.3), (0, 14.2, 2.4), (0, 13.7, 1.7)], [.36, .32, .28, .2], FC, 8, 8, 1, (1, 0, 0))); c.add('lantern', tube([(0, 13.7, 1.8), (0, 12.9, 1.8)], [.05, .05], IRONH, 4, 1, 1, V3)); put(c, 'lantern', jack((0, 11.9, 1.8), .95, None, 'ooh'))
[adds(c, 'dust', [star4((x, y, z), r, (FLAME2, GOO, FLAME)[i % 3], rot(0, 40 * i, 20 * i), 4, .3, .4)], 'g') for i, (x, y, z, r) in enumerate(((.9, 6.0, 9.6, .5), (-1.1, 4.4, 10.6, .4), (.4, 3.6, 12.0, .34), (-.5, 5.8, 12.8, .28), (1.2, 4.6, 11.4, .26)))]
out['BroomBandit'] = c

# ------------------------------------------------------------------ Two-Ply Mummy: an ancient curse, on a budget
t = Asset('TwoPlyMummy').seg('hips', (0, 6.6, 0)).seg('torso', (0, 7.4, 0), 'hips').seg('head', (0, 12.6, -.2), 'torso').seg('eyes', (0, 14.0, -1.9), 'head').seg('roll', (.2, 16.2, 0), 'head').seg('flag', (1.2, 16.6, .9), 'roll').seg2('arm', (2.4, 11.4, -.2), 'torso').seg2('drip', (3.0, 10.6, -4.6), 'arm').seg2('leg', (1.2, 6.2, 0)).seg('trail', (.6, 5.2, 1.8), 'hips').seg('bits', (0, 10, 0))
PL = lambda p, n: mix(mix(rgb('#8f88a8'), rgb('#fdfaf4'), .54 + .4 * n[1] - .12 * n[2]), rgb('#6a6288'), .5 * smooth(.6, .95, math.sin(p[1] * 6.6 + p[0] * .9 + p[2] * .5)))
def wraps(sg, prof, at=(0, 0, 0), m=None, seg=16, k=.93, tilt=.1): # every other row a little narrower, and nothing quite level
    P = [];
    for (r0, y0), (r1, y1) in zip(prof, prof[1:]):
        n = max(1, round(abs(y1 - y0) / .62))
        for i in range(n): u, v = i / n, (i + .86) / n; P += [(r0 + (r1 - r0) * u, y0 + (y1 - y0) * u), ((r0 + (r1 - r0) * v) * (1 if v < 1 else 1), y0 + (y1 - y0) * v), ((r0 + (r1 - r0) * v) * k, y0 + (y1 - y0) * (v + .02))]
    P = [(.02, prof[0][1])] + P + [(.02, prof[-1][1])]; sh = lathe(P, PL, seg, at, m, 40); mm = m or Matrix.Identity(3); up = B(mm @ Vector((0, 1, 0))); sd = B(mm @ Vector((1, 0, .4)))
    for v in sh.bm.verts: v.co += up * (v.co - B(at)).dot(sd) * tilt
    t.add(sg, sh)
wraps('hips', [(1.6, 5.6), (2.1, 6.4), (2.0, 7.6)]); wraps('torso', [(1.9, 7.2), (2.3, 9.0), (2.6, 10.6), (2.1, 11.8), (1.1, 12.5)], tilt=-.12); wraps('head', [(1.3, 12.5), (1.95, 13.4), (1.55, 13.7)], tilt=0); wraps('head', [(1.6, 14.7), (1.9, 15.1), (1.6, 16.0), (.8, 16.5)], tilt=.06); t.add('head', ball((0, 14.2, -.05), (1.72, 1.2, 1.7), '#1c1426', sub=2)); [t.add('head', strip([(-1.5, 14.9, -1.2), (.2, 14.5, -1.86), (1.7, 13.5, -.9)], [.4, .46, .4], .1, PL, (.2, 1, 0), 6)) for _ in (0,)]
t.add('eyes', ball((-.62, 14.15, -1.62), (.62, .62, .34), GOO, None, 2), 'g'); t.add('eyes', ball((-.6, 14.1, -1.92), (.17, .22, .1), DARKH, None, 1)); t.add('eyes', ball((.78, 14.42, -1.6), (.4, .4, .26), GOO, None, 2), 'g'); t.add('eyes', ball((.76, 14.4, -1.84), (.12, .15, .08), DARKH, None, 1)); t.add('head', tube([(-.8, 13.35, -1.98), (-.3, 13.1, -2.1), (.2, 13.35, -2.08), (.8, 13.1, -1.98)], [.06, .1, .1, .05], '#1c1426', 5, 7))
# the rest of him, on his head, in case he runs out
rm = rot(8, 0, -10); t.add('roll', lathe([(.62, -.1), (1.55, -.1), (1.6, 0), (1.6, 1.9), (1.55, 2.0), (.62, 2.0), (.62, -.1)], PL, 18, (.2, 16.3, 0), rm, 40)); t.add('roll', lathe([(.6, 0), (.64, 1.96), (.5, 1.96), (.5, 0)], WOODL, 12, (.2, 16.3, 0), rm, 40)); t.add('flag', strip([(1.75, 17.0, .1), (2.3, 16.7, 1.2), (2.0, 15.0, 2.0), (2.6, 13.0, 2.2), (2.2, 11.4, 2.8)], [1.7, 1.7, 1.6, 1.6, 1.5], .08, PL, (.5, .2, 1), 12))
for q, sg in ((1, 'R'), (-1, 'L')):
    d = Vector((q * .06, -.14, -1)).normalized(); m = along(d); wraps('arm' + sg, [(.95, 0), (.9, 2.0), (.72, 4.6), (.8, 5.2)], (q * 2.4, 11.4, -.2), m, 12, .9, .08); hx = Vector((q * 2.4, 11.4, -.2)) + d * 5.5; t.add('arm' + sg, ball(tuple(hx), (.7, .5, .7), PL, sub=1)); [t.add('arm' + sg, tube([hx + Vector((dx, 0, -.4)), hx + Vector((dx * 1.3, .1, -1.1)), hx + Vector((dx * 1.3, -.5, -1.5))], [.22, .21, .15], PL, 6, 3)) for dx in (-.44, 0, .44)]; t.add('arm' + sg, tube([hx + Vector((-q * .6, 0, .1)), hx + Vector((-q * 1.0, .2, -.6))], [.2, .16], PL, 5, 1)); t.add('drip' + sg, strip([(q * 2.9, 10.7, -4.4), (q * 3.1, 9.4, -4.3), (q * 2.8, 7.6, -4.6), (q * 3.0, 6.0 + q, -4.3)], [.8, .85, .8, .7], .07, PL, (.5, 0, 1), 9)); t.add('arm' + sg, ball((q * 2.3, 11.4, -.2), (1.1, 1.0, 1.0), PL, sub=2))
    wraps('leg' + sg, [(1.0, .5), (.85, 1.8), (.95, 4.2), (1.15, 6.4)], (q * 1.2, 0, 0), None, 12, .92, .1); t.add('leg' + sg, blob([ball((q * 1.25, .6, 0), (.85, .6, .95), PL), ball((q * 1.3, .45, -1.1), (.75, .45, .95), PL)], .14, 180, 1)); [t.add('leg' + sg, ball((q * 1.3 + dx, .36, -1.95), (.23, .24, .28), PL if (q, dx) != (1, .4) else '#8ac848', sub=1)) for dx in (-.4, 0, .4)]
t.add('trail', strip([(.6, 5.6, 1.8), (.9, 3.6, 2.6), (.3, 1.6, 3.6), (-.3, .3, 5.4), (.5, .16, 7.6)], [1.0, 1.0, 1.0, 1.0, 1.0], .07, PL, (1, .1, 0), 13)); [t.add('bits', plate([(-.3, -.3), (.34, -.24), (.26, .32), (-.22, .28)], .05, PL, rot(40 * i, 30 * i, 20 * i), (math.cos(a) * 4.4, y, math.sin(a) * 4))) for i, (a, y) in enumerate(((.4, 13), (1.8, 9), (3.0, 15), (4.4, 7), (5.4, 11)))]
t.add('torso', strip([(-2.3, 11.0, -1.0), (-.4, 9.6, -2.5), (1.9, 8.4, -1.4)], [.62, .7, .62], .1, _t('#b8b0c8', '#ffffff'), (.35, 1, 0), 7)); put(t, 'torso', [(plate([(0, -.42), (.46, .06), (.24, .4), (0, .2), (-.24, .4), (-.46, .06)], .2, REDH, rot(0, 8, 0), (-.9, 10.7, -2.5)), 'm')])
out['TwoPlyMummy'] = t
finish(out, dict(TrickBucket=10.5, BroomBandit=16, TwoPlyMummy=19), sys.argv, (.46, .24, .2))
