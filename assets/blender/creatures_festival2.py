"""The Spirit Festival's two strongest and its boss.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_festival2.py [-- look back FortuneCat]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'creatures_heaven2.py').read_text(); exec(compile(_src[:_src.index('# ----')], 'creatures_heaven2.py', 'exec'))
from underworld_kit import stamp, finish, flame
from festival_kit import *
out = {}; V3 = (0, 0, 1)
def both2(a, sg, sh, mt='m'): a.add(sg, sh, mt); a.add(sg, mirror(sh), mt)
def folding_fan(a, seg, c, r, m, c0, c1, n=9, spread=150):
    """An open paper fan standing on its rivet at c, in x/y before m turns it."""
    c = Vector(c); O = []
    for i in range(n * 2 + 1): t = math.radians(-spread / 2 + spread * i / (n * 2)); z = .14 if i % 2 else -.14; O.append((Vector((math.sin(t) * r * .42, math.cos(t) * r * .42, z * .5)), Vector((math.sin(t) * r, math.cos(t) * r, z))))
    bm = bmesh.new(); A_ = [[bm.verts.new(B(c + m @ (v + Vector((0, 0, o))))) for v in q] for q in O for o in (0,)]; B_ = [[bm.verts.new(B(c + m @ (v + Vector((0, 0, .1))))) for v in q] for q in O]
    for G, f_ in ((A_, 1), (B_, -1)):
        for p, q in zip(G, G[1:]): bm.faces.new((p[0], p[1], q[1], q[0]) if f_ > 0 else (q[0], q[1], p[1], p[0]))
    for p, q, p2, q2 in zip(A_, A_[1:], B_, B_[1:]): bm.faces.new((p[1], p2[1], q2[1], q[1])); bm.faces.new((q[0], q2[0], p2[0], p[0]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); a.add(seg, Shape(bm, lambda p, nn: (lambda u: mix(mix(rgb(c0), rgb(c1), smooth(.45, .8, u)), rgb('#ffdc6a'), smooth(.92, .95, u)))((Vector(p) - c).length / r), 20))
    for i in range(0, n * 2 + 1, 2): t = math.radians(-spread / 2 + spread * i / (n * 2)); a.add(seg, tube([c, c + m @ Vector((math.sin(t) * r * .5, math.cos(t) * r * .5, -.05))], [.07, .09], INK, 4, 1))
    a.add(seg, ball(tuple(c), .2, GOLD, sub=1))

# ---- masks: outlines with a bulge, about 2 wide, looking along -z
def mask(kind, sub=3):
    face = {'fox': tone('#d8c8d8', '#ffffff'), 'oni': tone('#b0182c', '#ff6a50'), 'smile': tone('#e8c8a8', '#fff8ea'), 'nose': tone('#c0301c', '#ff8a4a'), 'blue': tone('#1f5ac0', '#8ad0ff')}[kind]; S_ = []
    b = ball((0, 0, .1), (1.0, 1.22, .62), face, sub=sub); 
    if kind == 'fox':
        for v in b.bm.verts: p = R(v.co); t = smooth(.1, -1.1, p[1]); v.co = B((p[0] * (1 - .55 * t), p[1], p[2] - .5 * smooth(.2, -.7, p[1]) * max(0, -p[2])))
    if kind == 'smile':
        for v in b.bm.verts: p = R(v.co); v.co = B((p[0] * 1.12, p[1] * .92, p[2]))
    S_.append((b, 'm')); dk = '#241022'; pr = lambda sh, mt='m': S_.extend([(sh, mt), (mirror(sh), mt)])
    if kind == 'fox':
        pr(plate([(-.32, 0), (.32, 0), (.12, 1.0)], .2, face, rot(0, 0, -14), (.62, .95, .1), .3)); pr(plate([(-.18, 0), (.18, 0), (.07, .6)], .22, LACQ, rot(0, 0, -14), (.63, 1.0, .02))); pr(tube([(.16, .1, -.56), (.45, .3, -.52), (.82, .5, -.26)], [.03, .1, .02], dk, 5, 6)); pr(tube([(.2, .55, -.55), (.45, .72, -.46), (.7, .8, -.3)], [.02, .08, .02], LACQ, 5, 5)); pr(tube([(.35, -.25, -.55), (.62, -.1, -.4), (.86, .1, -.2)], [.02, .07, .02], LACQ, 5, 5)); S_.append((ball((0, -.62, -.86), (.14, .1, .1), dk, sub=1), 'm')); S_.append((ball((0, .75, -.5), (.12, .2, .06), GOLD, sub=1), 'm'))
    elif kind in ('oni', 'blue'):
        pr(tube([(.42, .95, 0), (.66, 1.45, -.1), (.6, 1.95, -.3)], [.24, .18, .01], GOLD, 7, 6)); pr(eye(.4, .22, -.6, .62, .44, 18, dk, -18)); pr(eye(.41, .2, -.67, .4, .26, 18, SUNNY, -18), 'g'); pr(tube([(.1, .45, -.62), (.45, .62, -.58), (.85, .75, -.3)], [.05, .15, .03], dk, 6, 6)); S_.append((ball((0, -.08, -.66), (.22, .2, .2), face, sub=1), 'm')); S_.append((plate([(-.62, .16), (.62, .16), (.5, -.3), (-.5, -.3)], .2, dk, rot(8, 0, 0), (0, -.55, -.5)), 'm')); pr(spike((.42, -.72, -.62), (.46, -.18, -.74), .11, '#fffaf0', (0, 0, 0), 1, 5, 2)); [S_.append((box((x, -.46, -.62), (.17, .15, .08), '#fffaf0'), 'm')) for x in (-.2, 0, .2)]
    elif kind == 'nose':
        S_.append((tube([(0, .02, -.5), (0, .1, -1.3), (0, .22, -2.1)], [.24, .2, .15], face, 8, 5), 'm')); pr(eye(.42, .3, -.55, .6, .4, 10, dk, -18)); pr(eye(.43, .28, -.62, .36, .22, 10, SUNNY, -18), 'g'); pr(tube([(.1, .55, -.56), (.5, .85, -.45), (.95, .8, -.15)], [.08, .2, .02], '#fffaf0', 6, 6)); S_.append((tube([(-.7, -.4, -.4), (0, -.42, -.62), (.7, -.4, -.4)], [.05, .16, .05], '#fffaf0', 6, 8), 'm')); pr(tube([(0, -.5, -.6), (.35, -.72, -.55), (.5, -1.3, -.4)], [.12, .16, .02], '#fffaf0', 6, 5))
    else:
        pr(tube([(.2, .3, -.62), (.45, .48, -.56), (.72, .3, -.42)], [.03, .08, .03], dk, 5, 6)); pr(ball((.62, -.18, -.44), (.24, .17, .1), '#ff8a8a', sub=1)); S_.append((tube([(-.36, -.35, -.62), (0, -.58, -.64), (.36, -.35, -.62)], [.04, .12, .04], LACQ, 5, 8), 'm')); pr(ball((.28, .85, -.42), (.14, .1, .06), dk, sub=1)); S_.append((ball((0, 1.05, .05), (1.0, .42, .6), dk, sub=2), 'm'))
    return S_
SUNNY = '#ffd94a'

# ------------------------------------------------------------------ Mask Dancer: ask his name and you get a different one from every face
d = Asset('MaskDancer').seg('robe', (0, 4.6, 0)).seg('hem', (0, 3.0, 0), 'robe').seg('torso', (0, 7.6, 0), 'robe').seg('head', (0, 12.0, -.1), 'torso').seg('mask', (0, 13.4, -.9), 'head').seg('mane', (0, 14.2, .5), 'head').seg2('arm', (2.0, 11.0, 0), 'torso').seg2('fan', (4.9, 10.4, -2.2), 'armR').seg2('sleeve', (3.6, 10.2, -.9), 'armR').seg('masks', (0, 10.4, 0)).seg('petals', (0, 8, 0)).seg2('foot', (.9, 1.6, -.2)).seg2('sash', (1.0, 8.4, 1.4), 'torso')
d.segs['fanL']['parent'] = d.segs['sleeveL']['parent'] = 'armL'
def motley(p, n):
    a = math.atan2(p[2], p[0]); i = int(a / math.tau * 10 + 20) % 10; j = int((p[1] + (i % 2) * .9) / 1.8); c = (('#c8204a', '#ff7a7a'), ('#5a2a9a', '#b88af8'), ('#e8892a', '#ffe08a'), ('#1f8a9a', '#8af0e0'))[(i * 3 + j * 5) % 4]; return mix(rgb(c[0]), rgb(c[1]), .48 + .4 * n[1] - .14 * n[2])
RB = [(3.4, 1.9), (3.0, 3.2), (2.3, 5.2), (1.75, 7.0), (1.6, 8.0)]; d.add('robe', lathe([(.4, 2.2)] + RB + [(.4, 8.2)], motley, 30, m=Matrix.Diagonal((1, 1, .88)), hard=60, wob=lambda a, h: 1 + .07 * math.sin(a * 10) * smooth(7.5, 2, h)))
for i in range(15): a = i / 15 * math.tau; v = Vector((math.cos(a), 0, math.sin(a) * .88)); d.add('hem', plate([(-.75, .5), (.75, .5), (.6, -.6), (0, -1.5), (-.6, -.6)], .16, motley, rot(0, 90 - math.degrees(a), 0) @ rot(-14, 0, 0), tuple(v * 3.25 + Vector((0, 2.3, 0))))); i % 3 == 0 and bell(d, 'hem', tuple(v * 3.55 + Vector((0, .75, 0))), .27)
d.add('torso', blob([ball((0, 9.3, 0), (1.6, 1.8, 1.3), INK), ball((0, 10.8, 0), (1.95, 1.1, 1.3), INK), tube([(0, 11.2, 0), (0, 12.6, -.1)], [.7, .6], INK, 9, 3)], .18, 420, 3)); [d.add('torso', strip([(q * 1.5, 11.6, -.5), (q * .7, 10.2, -1.3), (-q * .4, 8.6, -1.45)], [.7, .75, .6], .22, LACQ if q > 0 else tone('#e8892a', '#ffe08a'))) for q in (1, -1)]
d.add('torso', lathe([(1.75, 7.4), (1.85, 7.8), (1.8, 8.8), (1.6, 9.1)], GOLD, 20, m=Matrix.Diagonal((1, 1, .86)))); d.add('torso', lathe([(1.5, 12.2), (2.6, 11.5), (2.9, 11.0), (2.4, 11.3), (1.4, 11.7)], lambda p, n: motley((p[0], p[1] * 2, p[2]), n), 20, m=Matrix.Diagonal((1, 1, .85)), wob=lambda a, h: 1 + .1 * math.cos(a * 10) * smooth(11.9, 11, h)))
d.add('head', ball((0, 13.4, .1), (1.25, 1.45, 1.2), '#1c0e2c', sub=2)); stamp(d, 'mask', mask('fox'), (0, 13.45, -.85), None, 1.32)
hm = lambda p, n: mix(rgb('#d8204a'), rgb('#ffb06a'), smooth(16, 6, p[1]) + .2 * n[1])
for i in range(9): x = (i - 4) * .36; L = 7.4 - .55 * abs(i - 4); d.add('mane', tube([(x * .6, 14.7, .2), (x * 1.3, 14.6, 1.4), (x * 2.0, 11.4, 2.3), (x * 2.6, 14.4 - L, 3.2 + .3 * (i % 2))], [.45, .55, .5, .02], hm, 6, 9, .8, V3))
d.add('head', ring(1.3, .16, GOLD, (0, 14.4, .05), rot(-10, 0, 0), 20, 5)); [d.add('head', tube([(q * 1.15, 14.6, .2), (q * 2.1, 15.6, .3), (q * 2.9, 15.2, .2), (q * 3.3, 16.1, .2)], [.12, .1, .08, .02], GOLD, 5, 8)) for q in (1, -1)]; [bell(d, 'head', (q * 2.75, 14.85, .2), .24) for q in (1, -1)]
d.add2('arm', tube([(1.9, 11.0, 0), (3.4, 10.4, -.4), (4.7, 10.5, -1.8)], [.8, .72, .4], INK, 9, 7)); d.add2('arm', ball((4.85, 10.55, -2.0), (.4, .38, .44), tone('#c89ab0', '#ffe8e0'), sub=2)); d.add2('sleeve', strip([(3.0, 10.4, -.4), (3.7, 8.8, -.5), (4.0, 6.6, -.1), (4.6, 5.0, .4)], [1.8, 2.3, 2.1, .2], .3, motley, (.6, 0, -.8), 11))
folding_fan(d, 'fanR', (4.9, 10.5, -2.4), 3.4, rot(-14, -14, -26), '#ffe0ec', '#ff5a8a'); folding_fan(d, 'fanL', (-4.9, 10.5, -2.4), 3.4, rot(-14, 14, 26), '#e4f4ff', '#3a7af0')
for i, kd in enumerate(('oni', 'smile', 'nose', 'blue')): a = i / 4 * math.tau + .5; c = Vector((math.cos(a) * 6.6, 10.4 + 2.2 * math.sin(i * 2.3), math.sin(a) * 6.6)); stamp(d, 'masks', mask(kd), tuple(c), rot(0, -90 - math.degrees(a), 8 * (-1) ** i), 1.15)
petals(d, 'petals', 12, 5.4, 2.5, 15, .3); d.add2('sash', strip([(.9, 8.6, 1.5), (2.4, 9.4, 2.8), (3.4, 7.2, 3.8), (3.0, 4.4, 4.4), (4.4, 2.4, 5.0)], [.6, 1.1, 1.2, 1.1, .1], .16, tone('#e8892a', '#ffe08a'), (.8, .2, -.5), 14))
d.add2('foot', tube([(.85, 2.6, 0), (.9, 1.4, -.1)], [.4, .34], INK, 7, 2)); d.add2('foot', ball((.9, 1.25, -.5), (.42, .3, .85), PAPER, sub=2)); d.add2('foot', box((.9, .9, -.4), (.95, .18, 2.0), LACQ, None, .05)); d.add2('foot', box((.9, .42, -.4), (.8, .84, .3), INK))
out['MaskDancer'] = d

# ------------------------------------------------------------------ Firework Oni: thrown out of every village for one very good evening
o = Asset('FireworkOni').seg('hips', (0, 7.2, 0)).seg('torso', (0, 8.0, 0), 'hips').seg('head', (0, 13.8, -.8), 'torso').seg('jaw', (0, 13.4, -1.8), 'head').seg('hair', (0, 16.2, 0), 'head').seg2('arm', (3.6, 12.4, 0), 'torso').seg2('fore', (5.0, 9.4, -.3), 'arm').seg('cannon', (3.9, 14.4, 0), 'torso').seg('rockets', (-.6, 12.6, 2.4), 'torso').seg('spark', (4.6, 15.2, 5.4), 'cannon').seg('coat', (0, 9.0, .4), 'torso').seg2('leg', (1.7, 7.2, .1)).seg2('shin', (1.95, 3.9, -.55), 'leg')
o.segs['foreL']['parent'], o.segs['shinL']['parent'] = 'armL', 'legL'
sk = tone('#1f7a72', '#8af0c4'); nav = lambda p, n: mix(rgb('#1a2a78'), rgb('#5a8af0'), .46 + .42 * n[1] - .14 * n[2])
o.add('torso', blob([ball((0, 9.0, 0), (2.7, 2.3, 2.1), sk), ball((0, 11.6, 0), (3.5, 2.3, 2.3), sk), ball((2.9, 12.6, 0), (1.4, 1.2, 1.4), sk), ball((-2.9, 12.6, 0), (1.4, 1.2, 1.4), sk), ball((1.2, 11.6, -1.5), (1.5, 1.1, .9), sk), ball((-1.2, 11.6, -1.5), (1.5, 1.1, .9), sk)], .32, 900, 4))
# an open festival coat with a flame on the back
CO = []
for i in range(7):
    t = i / 6; row = []
    for k_ in range(19): a = math.radians(-146 + 292 * k_ / 18); r = 3.3 + .5 * t + (.4 if k_ % 2 else 0) * t; row.append(Vector((math.sin(a) * r * 1.06, 13.4 - 7.2 * t, .1 + math.cos(a) * r * .84)))
    CO.append(row)
bm = bmesh.new(); O_ = [[bm.verts.new(B(p)) for p in r] for r in CO]; I_ = [[bm.verts.new(B(Vector((p.x * .92, p.y, (p.z - .1) * .92 + .1)))) for p in r] for r in CO]
for a in range(6):
    for b in range(18): bm.faces.new((O_[a][b], O_[a][b + 1], O_[a + 1][b + 1], O_[a + 1][b])); bm.faces.new((I_[a][b], I_[a + 1][b], I_[a + 1][b + 1], I_[a][b + 1]))
    bm.faces.new((O_[a][0], O_[a + 1][0], I_[a + 1][0], I_[a][0])); bm.faces.new((O_[a][-1], I_[a][-1], I_[a + 1][-1], O_[a + 1][-1]))
for b in range(18): bm.faces.new((O_[0][b], I_[0][b], I_[0][b + 1], O_[0][b + 1])); bm.faces.new((O_[-1][b], O_[-1][b + 1], I_[-1][b + 1], I_[-1][b]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces); o.add('coat', Shape(bm, lambda p, n: nav(p, n) if p[1] > 7.3 else (mix(rgb('#e8342c'), rgb('#ffb06a'), .5 + .4 * n[1]) if (int(math.atan2(p[0], p[2]) * 6 + 40) % 2) else mix(rgb('#d8c8b0'), rgb('#fffaf0'), .5 + .4 * n[1])), 60))
for q in (0, 18): o.add('coat', tube([tuple(r[q]) for r in CO], [.34] * 7, LACQ, 6, 12))
o.add('coat', plate([(0, -1.7), (1.1, -1.1), (1.5, .1), (.9, 1.0), (.7, .3), (.2, 2.1), (-.5, .9), (-.9, 1.4), (-1.5, .1), (-1.1, -1.1)], .24, WARM, rot(0, 180, 0), (0, 10.4, 3.3)))
o.add('hips', ball((0, 7.2, 0), (2.5, 1.4, 1.95), lambda p, n: mix(rgb('#c8a060'), rgb('#fff0b8'), .5 + .4 * n[1]), sub=2)); o.add('hips', ring(2.6, .42, PAPER, (0, 8.1, 0), Matrix.Diagonal((1, 1, .8)), 26, 6, squash=1.2)); [o.add('hips', plate([(-.35, .5), (.35, .5), (.3, -.7), (0, -1.0), (-.3, -.7)], .14, PAPER, rot(0, a, 0), tuple(rot(0, a, 0) @ Vector((0, 7.2, -2.3))))) for a in (-34, 0, 34)]
for i in range(6): a = math.radians(-70 + i * 28); o.add('hips', ball((math.sin(a) * 2.75, 6.4, -math.cos(a) * 2.2), .62, (LACQ, nav, GOLD)[i % 3], sub=2)); o.add('hips', tube([(math.sin(a) * 2.75, 6.95, -math.cos(a) * 2.2), (math.sin(a) * 2.75, 7.5, -math.cos(a) * 2.2)], [.09, .09], PAPER, 4, 1, 1, V3))
o.add('head', blob([ball((0, 15.0, -.6), (1.75, 1.7, 1.6), sk), ball((0, 14.0, -1.5), (1.4, .9, .9), sk), ball((1.6, 14.9, -.2), (.35, .6, .3), sk), ball((-1.6, 14.9, -.2), (.35, .6, .3), sk)], .18, 640, 3))
for q in (1, -1):
    for sh, mt in ((eye(.68, 15.1, -2.12, 1.0, .8, 14, '#241022', -16), 'm'), (eye(.7, 15.06, -2.22, .72, .52, 14, WARM, -16), 'g'), (tube([(.15, 15.55, -2.15), (.8, 15.95, -2.05), (1.6, 16.1, -1.4)], [.1, .34, .06], '#ff6a2a', 7, 7), 'm'), (tube([(.95, 16.2, -.9), (1.4, 17.4, -1.1), (1.25, 18.8, -1.8)], [.5, .4, .02], GOLD, 8, 8), 'm'), (spike((.75, 13.7, -2.35), (.85, 14.75, -2.55), .22, '#fffaf0', (0, 0, 0), 1, 6, 3), 'm')): o.add('head', sh if q > 0 else mirror(sh), mt)
o.add('head', ball((0, 14.65, -2.25), (.42, .34, .36), sk, sub=2)); o.add('head', ring(1.8, .3, PAPER, (0, 16.0, -.5), rot(-12, 0, 0), 24, 6, squash=1.3)); [o.add('head', strip([(1.6, 16.0, .7), (2.6, 16.3 + d_ * .5, 1.6), (3.4, 15.5 + d_, 2.4)], [.5, .6, .1], .14, PAPER, (0, 1, 0), 7)) for d_ in (0, 1)]
o.add('jaw', blob([ball((0, 13.2, -1.5), (1.35, .65, 1.05), sk)], .16, 180, 2)); o.add('jaw', plate([(-1.0, .22), (1.0, .22), (.8, -.24), (-.8, -.24)], .3, '#4a1024', rot(10, 0, 0), (0, 13.65, -2.3))); [o.add('jaw', box((x, 13.72, -2.48), (.3, .26, .12), '#fffaf0')) for x in (-.5, -.17, .17, .5)]
for i in range(14):
    a = i * 2.4; r = .28 * i ** .6; p = Vector((math.cos(a) * r * 1.1, 16.4, .1 + math.sin(a) * r)); v = Vector((math.cos(a) * r * .8, 1.6, .3 + math.sin(a) * r * .8)); o.add('hair', tube([p, p + v * 1.0, p + v * 1.7 + Vector((.3 * (-1) ** i, .2, .3))], [.6, .5, .02], lambda p_, n: mix(rgb('#ff4a2a'), rgb('#ffd05a'), smooth(16.4, 20, p_[1])), 6, 5, .9, V3))
o.add2('arm', tube([(3.4, 12.6, 0), (4.7, 11.0, .1), (5.1, 9.4, -.2)], [1.35, 1.15, .95], sk, 11, 7)); o.add2('arm', tube([(3.2, 12.9, 0), (4.4, 11.6, .05), (4.9, 10.5, -.05)], [1.55, 1.5, 1.6], nav, 11, 6)); o.add2('arm', ring(1.55, .2, LACQ, (4.9, 10.5, -.05), rot(0, 0, 20), 18, 5))
o.add('foreR', tube([(5.1, 9.6, -.2), (5.6, 10.6, -2.0), (5.2, 12.6, -2.8)], [.95, 1.1, .75], sk, 10, 7)); o.add('foreR', ball((5.1, 13.1, -2.9), (.85, .9, .8), sk, sub=2)); o.add('foreR', ring(.92, .22, GOLD, (5.35, 11.9, -2.6), rot(24, 0, 10), 16, 5))
o.add('foreL', tube([(-5.1, 9.6, -.2), (-5.5, 8.0, -1.4), (-5.4, 7.0, -2.8)], [.95, 1.1, .75], sk, 10, 7)); o.add('foreL', ball((-5.4, 6.8, -3.2), (.82, .8, .85), sk, sub=2)); o.add('foreL', ring(.92, .22, GOLD, (-5.42, 7.3, -2.4), rot(-46, 0, 0), 16, 5)); o.add('foreL', tube([(-5.4, 5.6, -3.4), (-5.4, 7, -3.4), (-5.4, 9.8, -3.6)], [.14, .14, .12], TIMBER, 6, 2, 1, V3)); o.add('foreL', star4((-5.4, 10.4, -3.65), 1.0, SUNNY, None, 6, .4, .5), 'g'); [o.add('foreL', sh, mt) for sh, mt in flame((-5.4, 9.8, -3.65), 1.5, .4, color=WARM, core='#fff2c0')]
# the cannon: a bamboo mortar bound with rope, a shell showing in its mouth
CM = rot(-78, 0, 0) @ rot(0, 0, 0); cg = lambda p, n: mix(rgb('#b82a3a'), rgb('#ff8a5a'), .46 + .42 * n[1] - .14 * n[0]) if int((p[2] + 20) / 2.3) % 2 else mix(rgb('#e8d0a8'), rgb('#fff8e4'), .46 + .42 * n[1])
at = lambda u: tuple(Vector((3.9, 15.2, 0)) + rot(12, 0, 0) @ Vector((0, 0, -u))); TM = rot(12, 0, 0) @ rot(-90, 0, 0); o.add('cannon', lathe([(1.35, -5.4), (1.6, -5.2), (1.6, 5.6), (1.95, 5.8), (1.95, 6.8), (1.45, 6.9), (1.3, 5.6)], cg, 18, at(0), TM, 30)); [o.add('cannon', ring(1.68, .24, GOLD, at(u), TM, 20, 5)) for u in (-4.6, -1.6, 1.8, 4.8)]; o.add('cannon', ball(at(5.9), 1.35, nav, sub=2)); o.add('cannon', star4(at(7.2), .8, SUNNY, rot(12, 0, 0), 5, .45, .3), 'g'); o.add('cannon', tube([at(-5.2), tuple(Vector(at(-5.6)) + Vector((.5, .5, 0))), tuple(Vector(at(-5.4)) + Vector((.7, 1.1, .3)))], [.13, .12, .1], PAPER, 5, 5))
sp = Vector(at(-5.4)) + Vector((.7, 1.2, .35)); o.add('spark', star4(tuple(sp), .9, SUNNY, None, 7, .4, .6), 'g'); [o.add('spark', ball(tuple(sp + Vector((math.cos(a) * r, math.sin(a) * r, .2 * math.cos(a * 3)))), .13, WARM, sub=1), 'g') for a, r in ((.4, 1.3), (1.6, 1.6), (2.7, 1.2), (3.9, 1.5), (5.2, 1.4))]
for i, (x, y, z, c) in enumerate(((-2.2, 0, 0, LACQ), (-1.2, .8, .3, nav), (-.1, 0, 0, tone('#e8892a', '#ffe08a')), (-1.7, .3, 1.1, tone('#5a2a9a', '#b88af8')), (-.6, .4, 1.1, tone('#1f8a4a', '#a8f08a')))):
    b0, up_ = Vector((x, 9.2 + y, 3.0 + z)), Vector((-.16 + .04 * i, 1, .12)).normalized(); mm = Matrix((up_.cross(Vector(V3)).normalized(), up_, up_.cross(Vector(V3)).normalized().cross(up_))).transposed(); o.add('rockets', lathe([(.5, 2.0), (.55, 2.1), (.55, 6.0), (.75, 6.1), (.02, 7.8)], c, 9, tuple(b0), mm, 25)); o.add('rockets', tube([b0, b0 + up_ * 3], [.1, .1], TIMBER, 4, 1)); [o.add('rockets', ring(.57, .1, GOLD, tuple(b0 + up_ * h), mm, 12, 4)) for h in (2.6, 5.4)]
o.add('rockets', ring(2.0, .22, PAPER, (-1.2, 12.4, 3.5), rot(8, 0, 6) @ Matrix.Diagonal((1, 1, .7)), 20, 5))
o.add2('leg', tube([(1.65, 7.4, 0), (1.95, 5.6, -.2), (2.0, 3.9, -.2)], [1.55, 1.35, 1.0], lambda p, n: mix(rgb('#c8a060'), rgb('#fff0b8'), .5 + .4 * n[1]) if p[1] > 5.4 else sk(p, n), 11, 7)); o.add2('leg', ring(1.42, .2, LACQ, (1.92, 5.5, -.2), None, 18, 5)); o.add2('shin', tube([(2.0, 4.2, -.2), (2.1, 2.4, .1), (2.05, 1.0, 0)], [.98, 1.15, .75], sk, 11, 6)); o.add2('shin', tube([(2.08, 3.0, .05), (2.08, 1.5, .05)], [1.22, .98], PAPER, 10, 3, 1, V3)); o.add2('shin', blob([ball((2.1, .75, -.9), (.95, .5, 1.6), sk), ball((2.05, .8, .1), (.8, .6, .8), sk)], .16, 240, 3)); o.add2('shin', box((2.1, .22, -.7), (1.9, .4, 3.4), TIMBER, None, .1)); o.add2('shin', tube([(1.4, .5, .1), (2.1, 1.35, -1.0), (2.8, .5, .1)], [.14] * 3, LACQ, 5, 7))
out['FireworkOni'] = o

# ------------------------------------------------------------------ Fortune Cat (boss): waves with one paw and keeps the other on your money
c = Asset('FortuneCat').seg('float', (0, 8, 2))
for nm, x, z in (('wheelF', 13.4, -8.5), ('wheelB', 13.4, 12.5)): c.seg2(nm, (x, 5.2, z))
c.seg('gold', (0, 12, 2), 'float').seg('body', (0, 14, 3), 'float').seg('head', (0, 36, -1), 'body').seg2('ear', (6.4, 51, -.5), 'head').seg('crown', (0, 54, 0), 'head').seg2('whisk', (7.0, 40.6, -9.4), 'head').seg('collar', (0, 34.6, -2), 'body').seg('bell', (0, 32.6, -10.2), 'collar').seg('arm', (9.4, 31, -1), 'body').seg('paw', (13.6, 41.6, -4.4), 'arm').seg('coin', (-7.4, 23.4, -11), 'body').seg2('tail', (3.0, 17, 12), 'float').seg2('tip', (9.6, 34, 21), 'tailR').seg('lamps', (0, 22, 2), 'float').seg('coins', (0, 26, 2)).seg('banners', (0, 14, 2), 'float')
c.segs['tipL']['parent'] = 'tailL'
def calico(p, n):
    v = noise.noise(Vector((p[0] * .085 + 7, p[1] * .075, p[2] * .085))) ; b = tone('#e0c8c8', '#ffffff')(p, n)
    if v > .16: return mix(b, tone('#e8782a', '#ffc070')(p, n), smooth(.16, .2, v))
    if v < -.24: return mix(b, tone('#2a1a30', '#6a5068')(p, n), smooth(-.24, -.28, v))
    return b
# the parade float
deck = lambda p, n: mix(rgb('#8a1028'), rgb('#f0503c'), .46 + .42 * n[1] - .14 * n[2]); c.add('float', box((0, 7.4, 2), (24, 4.2, 38), INK, None, .5)); c.add('float', box((0, 10.0, 2), (27, 1.6, 41), deck, None, .4)); c.add('float', box((0, 11.0, 2), (28, .8, 42), GOLD, None, .25))
for q in (1, -1):
    for i in range(6): z = -15.4 + i * 7.0; c.add('float', ring(1.9, .3, GOLD, (q * 12.15, 7.4, z), rot(0, 0, 90), 16, 5)); c.add('float', star4((q * 12.3, 7.4, z), 1.2, SUNNY, rot(0, 90, 0), 5, .5, .2), 'g')
for i in range(5): x = -9.6 + i * 4.8; c.add('float', ring(1.7, .3, GOLD, (x, 7.4, -17.1), rot(90, 0, 0), 16, 5)); c.add('float', star4((x, 7.4, -17.2), 1.1, SUNNY, None, 5, .5, .2), 'g')
wave_ = lambda p, n: mix(rgb('#1f4ac0'), rgb('#8ad0ff'), .5 + .45 * n[1])
for i in range(9): x = -12 + i * 3.0; c.add('float', tube([(x - 1.6, 11.2, -19), (x - .6, 13.0, -19.6), (x + .7, 13.4, -20.2), (x + 1.0, 12.3, -20.6), (x + .3, 12.0, -20.4)], [.8, .85, .6, .4, .1], wave_, 7, 10))
for nm, x, z in (('wheelF', 13.4, -8.5), ('wheelB', 13.4, 12.5)):
    m_ = rot(0, 0, 90); c.add2(nm, ring(4.5, .7, INK, (x + .9, 5.2, z), m_, 28, 7)); c.add2(nm, ring(3.7, .3, GOLD, (x + 1.2, 5.2, z), m_, 24, 5)); c.add2(nm, lathe([(1.5, -1.0), (1.6, .6), (1.0, 1.2), (.02, 1.4)], GOLD, 12, (x + .9, 5.2, z), rot(0, 0, -90), 25))
    for i in range(8): a = i / 8 * math.tau; v = Vector((0, math.cos(a), math.sin(a))); c.add2(nm, tube([Vector((x + .9, 5.2, z)) + v * 1.2, Vector((x + .9, 5.2, z)) + v * 4.3], [.42, .3], LACQ, 6, 1))
# gold: heaps of oval coins, a few still shining
rnd = random.Random(11); coin_ = lambda at, s_, m_, glow=False: (c.add('gold', lathe([(s_, -.16 * s_), (s_, .16 * s_), (s_ * .82, .2 * s_), (s_ * .78, .12 * s_), (.02, .12 * s_)], GOLD, 9, tuple(at), m_ @ Matrix.Diagonal((1, 1, .68)), 25)))
c.add('gold', blob([ball((0, 11.4, 2), (11.6, 3.4, 17), GOLD), ball((7.6, 12, -8), (4.4, 2.8, 5), GOLD), ball((-7.6, 12, -7), (4.6, 3.0, 5.4), GOLD)], 1.2, 420, 2, hard=30))
for i in range(46): a = i * 2.4; r = 6 + 7.0 * ((i * .618) % 1); x, z = math.cos(a) * r * .92, 1 + math.sin(a) * r * 1.35; y = 11.6 + 3.2 * math.sqrt(max(.02, 1 - (x / 12.6) ** 2 - ((z - 2) / 18.4) ** 2)); coin_(Vector((x, y, z)), rnd.uniform(1.0, 1.7), rot(rnd.uniform(-46, 46), rnd.uniform(0, 180), rnd.uniform(-40, 40)))
for x, z, col in ((9.6, -12.4, '#ff5a8a'), (-9.4, -12.8, '#5ad8ff'), (-10.6, 6, '#b8f25a'), (10.4, 8, '#c88aff')): c.add('gold', ball((x, 14.0, z), 1.25, col, sub=1, hard=20), 'g')
# the cat
c.add('body', blob([ball((0, 21.5, 3.5), (10.6, 10.4, 9.4), calico), ball((0, 30, 1.5), (8.6, 6.0, 7.4), calico), ball((7.4, 15.6, -4.6), (4.4, 3.8, 5.6), calico), ball((-7.4, 15.6, -4.6), (4.4, 3.8, 5.6), calico)], .8, 1500, 5, .3)); [c.add('body', ball((q * 7.6 + d_, 14.6, -9.6), (1.35, 1.5, 1.2), tone('#e0c8c8', '#ffffff'), sub=2)) for q in (1, -1) for d_ in (-2.3, 0, 2.3)]
c.add('body', blob([tube([(-8.6, 30.5, -1), (-11.4, 25.6, -5.4), (-8.6, 21.8, -9.6)], [3.6, 3.3, 3.0], calico, 12, 8), ball((-7.8, 21.6, -10.4), (3.2, 2.9, 2.9), calico)], .6, 420, 4))
c.add('body', plate([(-5.4, 4.6), (5.4, 4.6), (6.2, 0), (4.4, -4.8), (0, -7.2), (-4.4, -4.8), (-6.2, 0)], 1.0, lambda p, n: GOLD(p, n) if abs(p[0]) > 4.9 or p[1] < 19.4 + abs(p[0]) * .55 else LACQ(p, n), rot(-7, 0, 0), (0, 26.2, -6.9), .2)); c.add('body', star4((0, 25.4, -7.7), 2.3, GOLD, rot(-7, 0, 0), 5, .5, .3))
c.add('head', blob([ball((0, 43.0, -.6), (11.4, 9.0, 8.8), calico), ball((3.0, 39.4, -7.4), (3.6, 2.8, 2.8), tone('#e8d4d4', '#ffffff')), ball((-3.0, 39.4, -7.4), (3.6, 2.8, 2.8), tone('#e8d4d4', '#ffffff')), ball((7.6, 40.4, -3.2), (4.2, 4.0, 4.2), calico), ball((-7.6, 40.4, -3.2), (4.2, 4.0, 4.2), calico)], .8, 1600, 5, .3))
for q in (1, -1):
    for sh, mt in ((eye(4.6, 44.0, -8.9, 5.0, 4.4, 11, '#2a1020', -24), 'm'), (eye(4.65, 43.9, -9.35, 4.0, 3.2, 11, SUNNY, -24), 'g'), (ball((4.5, 43.7, -9.8), (.55, 1.7, .4), '#2a1020', rot(0, -24, 0), 2), 'm'), (ball((5.3, 44.8, -10.0), .5, '#ffffff', sub=1), 'g'), (tube([(1.6, 47.6, -8.8), (4.8, 49.2, -8.0), (8.0, 48.6, -5.6)], [.3, .9, .2], '#2a1020', 7, 8), 'm'), (ball((8.2, 40.6, -7.4), (1.7, 1.2, .7), '#ff9aa8', rot(0, -40, 0), 2), 'm')): c.add('head', sh if q > 0 else mirror(sh), mt)
    c.add('head', tube([(0, 39.9, -10.3), (q * .5, 38.6, -10.7), (q * 2.6, 37.9, -10.5), (q * 4.6, 38.9, -9.4)], [.28, .36, .4, .12], '#5a1c30', 6, 10))
c.add('head', blob([ball((.55, 40.8, -10.2), (.9, .7, .6), '#ff7a92'), ball((-.55, 40.8, -10.2), (.9, .7, .6), '#ff7a92'), ball((0, 40.2, -10.3), (.55, .6, .5), '#ff7a92')], .16, 180, 2)); c.add('head', spike((2.6, 38.2, -10.7), (2.7, 36.4, -10.6), .5, '#fffaf0', (0, 0, 0), 1, 6, 3, V3)); c.add('head', spike((-2.6, 38.2, -10.7), (-2.7, 36.4, -10.6), .5, '#fffaf0', (0, 0, 0), 1, 6, 3, V3))
for y, dy in ((41.4, 1.6), (40.4, .1), (39.4, -1.5)): c.add2('whisk', tube([(5.6, y, -9.6), (10.4, y + dy * .6, -10.4), (15.0, y + dy * 1.8, -9.4)], [.24, .18, .03], '#fffaf0', 5, 6))
c.add2('ear', plate([(-3.6, -1.6), (3.4, -1.6), (2.6, 2.4), (.9, 7.4), (-1.6, 3.6)], 2.6, calico, rot(-6, -8, -14), (7.2, 50.6, -.8), .45)); c.add2('ear', plate([(-2.0, -1.0), (2.0, -1.0), (1.6, 1.8), (.6, 4.8), (-.9, 2.4)], 1.4, '#ff9aa8', rot(-6, -8, -14), (7.2, 50.8, -1.9), .4))
c.add('collar', ring(8.0, 1.25, LACQ, (0, 34.4, -.4), rot(-9, 0, 0) @ Matrix.Diagonal((1, 1, .92)), 40, 8)); [c.add('collar', ball(tuple(Vector((0, 34.4, -.4)) + rot(-9, 0, 0) @ Vector((math.sin(a) * 9.1, 0, -math.cos(a) * 8.4))), .75, GOLD, sub=1, hard=80)) for a in [math.radians(-130 + 26 * i) for i in range(11)] if abs(a) > .2]
c.add('bell', ball((0, 31.6, -10.4), 3.0, GOLD, sub=3)); c.add('bell', ring(3.05, .36, GOLD, (0, 31.8, -10.4), None, 28, 5)); c.add('bell', box((0, 30.0, -12.6), (3.2, .5, 1.2), '#3a1c18', rot(-30, 0, 0))); c.add('bell', ball((0, 30.0, -12.7), .8, '#3a1c18', sub=1))
# the paw that waves, the paw that holds
c.add('arm', blob([tube([(8.4, 31, -.4), (12.6, 34.6, -2.4), (13.8, 40.4, -4.0)], [3.9, 3.5, 3.0], calico, 12, 9), ball((13.7, 41, -4.2), (2.9, 2.6, 2.8), calico)], .6, 420, 4)); c.add('paw', blob([tube([(13.6, 40.6, -4.2), (13.7, 44.4, -5.2)], [2.9, 3.0], calico, 12, 3, 1, V3), ball((13.6, 46.2, -6.4), (3.7, 3.4, 3.5), calico), *[ball((13.6 + d_, 47.8 - .3 * abs(d_), -8.6), (1.35, 1.5, 1.4), tone('#e0c8c8', '#ffffff')) for d_ in (-2.2, 0, 2.2)]], .6, 480, 4))
c.add('paw', ball((13.6, 45.2, -9.6), (1.5, 1.2, .5), '#ff9aa8', sub=2)); [c.add('paw', ball((13.6 + d_, 47.4 - .3 * abs(d_), -9.9), (.6, .7, .35), '#ff9aa8', sub=1)) for d_ in (-2.2, 0, 2.2)]; c.add('paw', ring(3.15, .5, GOLD, (13.7, 43.2, -5.0), rot(-14, 0, 0), 22, 5))
KM = rot(90, 0, 0) @ Matrix.Diagonal((.72, 1, 1)); c.add('coin', lathe([(8.2, -.7), (8.2, .7), (7.3, .9), (7.0, .55), (.02, .55)], GOLD, 36, (-7.0, 25.4, -13.2), rot(0, 10, 0) @ rot(-90, 0, 0) @ Matrix.Diagonal((.72, 1, 1)), 25)); cm = lambda x, y, z=-1.1: tuple(Vector((-7.0, 25.4, -13.2)) + rot(0, 10, 0) @ Vector((x, y, z))); [c.add('coin', box(cm(0, y), (w, .8, .4), '#a8541a', rot(0, 10, 0), .08)) for y, w in ((4.6, 5.0), (-4.6, 5.0))]; c.add('coin', star4(cm(0, 0), 2.7, SUNNY, rot(0, 10, 0), 5, .5, .22), 'g'); [c.add('coin', ball(tuple(Vector((-7.6 + d_, 20.6, -14.2))), (1.2, 1.5, 1.0), tone('#e0c8c8', '#ffffff'), sub=2)) for d_ in (-2.2, 0, 2.2)]
# a festival crown: a little gold tower with a parasol over it
c.add('crown', lathe([(4.6, 51.4), (5.0, 52.2), (4.8, 53.8), (3.6, 54.4), (3.2, 56), (1.2, 57)], GOLD, 20, (0, 0, -.4), None, 28)); [c.add('crown', plate([(-.9, 0), (.9, 0), (1.2, 1.6), (0, 3.4), (-1.2, 1.6)], .5, GOLD, rot(0, math.degrees(a), 0) @ rot(12, 0, 0), (math.sin(a) * -4.7, 53.4, -.4 - math.cos(a) * 4.7), .4)) for a in [i / 8 * math.tau for i in range(8)]]; [c.add('crown', ball((math.sin(a) * 5.1, 52.9, -.4 - math.cos(a) * 5.1), .6, (ROSE, SKY, LIME)[i % 3], sub=1), 'g') for i, a in enumerate([k_ / 9 * math.tau for k_ in range(9)])]
c.add('crown', tube([(0, 56, -.4), (0, 63, -.4)], [.28, .24], INK, 6, 1, 1, V3)); c.add('crown', lathe([(.2, 63.4), (2.2, 62.4), (5.4, 60.2), (6.6, 58.8), (6.4, 58.6), (2.0, 61.4), (.1, 62)], lambda p, n: mix(rgb('#d8204a'), rgb('#ff8a7a'), .5 + .4 * n[1]) if int(math.atan2(p[2] + .4, p[0]) / math.tau * 12 + 24) % 2 else mix(rgb('#e8d0c0'), rgb('#fffaf0'), .5 + .4 * n[1]), 24, (0, 0, -.4), None, 25)); [c.add('crown', tube([(math.cos(a) * 6.5, 58.7, -.4 + math.sin(a) * 6.5), (math.cos(a) * 6.5, 57.2, -.4 + math.sin(a) * 6.5)], [.16, .28], GOLD, 5, 1, 1, V3)) for a in [i / 12 * math.tau for i in range(12)]]
# two tails, a ghost fire on each
c.add2('tail', tube([(2.4, 17, 11), (7.4, 17.6, 18), (10.8, 24, 21.6), (9.6, 33, 21.4)], [2.3, 2.2, 2.0, 1.8], calico, 11, 14, 1, (1, 0, -.6))); c.add2('tip', tube([(9.7, 32.6, 21.4), (7.4, 39.6, 21.0), (9.6, 45.6, 20.4)], [1.85, 1.7, 1.2], calico, 11, 9, 1, V3)); [c.add2('tip', sh, mt) for sh, mt in flame((9.7, 45.0, 20.4), 8.4, 2.3, (1.0, 0, 0), color='#5ad8ff', core='#e8fbff')]; c.add2('tip', ring(1.95, .4, GOLD, (8.0, 37.6, 21.1), rot(0, 0, 14), 18, 5))
# lanterns on poles at the corners, strung together
for x, z in ((12.4, -17), (-12.4, -17), (12.4, 21), (-12.4, 21)):
    c.add('lamps', tube([(x, 11, z), (x, 27, z)], [.42, .34], LACQ, 7, 1, 1, V3)); c.add('lamps', tube([(x, 26.4, z), (x * 1.12, 27.6, z), (x * 1.22, 26.8, z)], [.26, .22, .12], GOLD, 5, 4)); paper_lantern(c, 'lamps', (x * 1.22, 23.6, z), 1.9, 4.2)
for (x0, z0), (x1, z1) in (((12.4, -17), (12.4, 21)), ((-12.4, -17), (-12.4, 21))):
    P_ = catmull([(x0, 25.6, z0), ((x0 + x1) / 2 * 1.06, 21.8, (z0 + z1) / 2), (x1, 25.6, z1)], 6); c.add('lamps', tube([(x0, 25.6, z0), ((x0 + x1) / 2 * 1.06, 21.8, (z0 + z1) / 2), (x1, 25.6, z1)], [.1] * 3, INK, 3, 8)); [paper_lantern(c, 'lamps', tuple(P_[i] - Vector((0, 1.7, 0))), 1.05, 2.3, *(('#ff4a3c', '#ffc86a') if i % 2 else ('#ff5a9a', '#ffe0ec')), tassel=False, sides=8) for i in range(1, 6)]
for q in (1, -1): c.add('banners', strip([(q * 9, 11, 22), (q * 10.6, 13.4, 26), (q * 9.4, 11.4, 30), (q * 11, 13, 35)], [3.4, 3.8, 3.2, .3], .2, LACQ if q > 0 else tone('#5a2a9a', '#b88af8'), (0, 1, 0), 14))
for i in range(8): a = i / 8 * math.tau; r = 21; y = 16 + 26 * ((i * .618) % 1); m_ = rot(0, 90 - math.degrees(a), 0); c.add('coins', lathe([(1.5, -.2), (1.5, .2), (1.2, .26), (1.15, .16), (.02, .16)], GOLD, 12, (math.cos(a) * r, y, math.sin(a) * r), m_ @ rot(90, 0, 0) @ Matrix.Diagonal((.72, 1, 1)), 25)); c.add('coins', star4((math.cos(a) * (r + .3), y, math.sin(a) * (r + .3)), .6, SUNNY, m_, 4, .4, .3), 'g')
out['FortuneCat'] = c
finish(out, dict(MaskDancer=17, FireworkOni=21, FortuneCat=62), sys.argv, (.20, .12, .24))
