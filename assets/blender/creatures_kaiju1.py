"""Kaiju Bay's first three.   sh tools/try.sh creatures_kaiju1.py Reefjaw   (draws)   sh tools/blender.sh creatures_kaiju1.py [-- look back Reefjaw]   (exports)"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from kaiju_kit import *
from kaiju_kit import _t, _shape
out = {}

# ------------------------------------------------------------------ Reefjaw: a reef that stood up one night and walked ashore. Its mouth is a giant clam, and every light on the lip is an eye
r = Asset('Reefjaw').seg('body', (0, 12, 4)).seg('head', (0, 13, -6)).seg('upper', (0, 14.2, -7.6), 'head').seg('lower', (0, 13.4, -7.6), 'head').seg('crown', (0, 18, 2), 'body').seg('tail', (0, 11, 13), 'body')
r.segs['head']['parent'] = 'body'
RF = noisy([('#34203c', '#8c5c84'), ('#442848', '#a87094'), ('#283454', '#5c84a0'), ('#3c2444', '#94648c')], .3, 3); RFD = _t('#24162c', '#5c3c5c')
ORA, PNK, YLC, LIM = _t('#c0400c', '#ff8430'), _t('#a02c64', '#f07cac'), _t('#a87010', '#ffd058'), _t('#4c8410', '#b4e444')
TQ = lambda p, n: mix(rgb('#0a8c8c'), rgb('#18b49c'), .5 + .5 * math.sin(p[0] * 2.3))
bd = blob([ball((0, 13.4, 3.6), (6.8, 6.2, 8.2), RF), ball((4.4, 13, -2.2), (4.0, 5.0, 4.6), RF), ball((-4.4, 13, -2.2), (4.0, 5.0, 4.6), RF), ball((3.8, 11.8, 9.6), (3.9, 4.8, 4.2), RF), ball((-3.8, 11.8, 9.6), (3.9, 4.8, 4.2), RF), ball((0, 17.0, 5), (4.6, 3.6, 5.4), RF), ball((2.2, 18, 0), (2.6, 2.4, 3.0), RF)], .62, 760, 2, .8, 13); r.add('body', bd)
hd = blob([ball((0, 14.0, -5.4), (5.6, 4.6, 4.4), RF), ball((5.2, 21.2, -6.8), (2.8, 3.2, 3.0), RF), ball((-5.2, 21.2, -6.8), (2.8, 3.2, 3.0), RF), ball((0, 18.6, -4.4), (5.6, 3.2, 3.0), RF)], .5, 520, 2, .8, 13); r.add('head', hd)
# the clam
SHL = lambda p, n: mix(mix(rgb('#c09c8c'), rgb('#fff0d4'), .7 + .38 * n[1] - .24 * n[2]), rgb('#b0487c'), .24 + .3 * math.sin((Vector((p[0], 0, p[2] + 7.6))).length * 2.1)); SHD = _t('#9c8478', '#fff4dc'); FLE = _t('#30104c', '#6c2c84')
UH, LH_ = Vector((0, 14.0, -7.2)), Vector((0, 13.2, -7.2)); UM, LM = rot(13, 0, 0), rot(-25, 0, 0)
for up, sg, H0, M in ((1, 'upper', UH, UM), (-1, 'lower', LH_, LM)):
    R_ = 11.2 if up > 0 else 10.6; V_, P_ = valve(R_, 3.9 if up > 0 else 3.4, 1.75, 7, SHL, FLE, up, 104, SHD, .9); r.add(sg, moved(V_[0], M, H0)); r.add(sg, moved(V_[1], M, H0)); r.add(sg, moved(V_[2], M, H0))
    # the mantle: a frill of flesh behind the edge, with lights all along it
    N = 56; rows = [[], [], []]
    for j in range(N + 1):
        a = -98 + 196 * j / N; wv = math.sin(j * 1.37) * .35
        for q, (s, off) in enumerate(((.62, .5), (.86, 1.9 + wv), (.97, .75 + wv * .4))): rows[q].append(H0 + M @ P_(a, s, off))
    r.add(sg, grid(rows[:2], _t('#142c6c', '#2c64b0'), 50, to=(0, -up, .25))); r.add(sg, grid(rows[1:], TQ, 50, to=(0, -up * .5, -1)), 'g')
    for j in range(3, N - 2, 4): p = rows[1][j].lerp(rows[2][j], .15); r.add(sg, ball(tuple(p + Vector((0, -up * .12, -.1))), .42, '#0c1c3c' if j % 8 == 3 else '#d8f0a0', None, 1), 'm' if j % 8 == 3 else 'g')
r.add('lower', moved(ball((0, 1.0, -5.0), (3.0, 1.2, 3.6), FLE, None, 2), LM, tuple(LH_))); r.add('lower', moved(ball((0, 1.9, -6.0), (1.5, 1.4, 1.5), _t('#a8a0b8', '#f8f0f8'), None, 2), LM, tuple(LH_)), 'c')
for x, z, k, c in ((-3.0, -5.6, 1.0, PNK), (-1.9, -4.4, 1.25, PNK), (3.4, -4.6, 1.1, YLC), (2.2, -3.4, .9, YLC), (-6.2, -3.4, 1.0, ORA)): # tubes that settled on its lip
    h_ = 1.6 * k; r.add('upper', moved(lathe([(.36 * k, 0), (.5 * k, h_ * .7), (.62 * k, h_), (.4 * k, h_), (.3 * k, h_ * .6)], c, 8, (x, 2.9, z), rot(-10, 0, -x * 4), 40), UM, tuple(UH)))
# eyes under brows of rock
puts(r, 'head', glare((5.0, 22.0, -9.5), rot(0, -20, 0) @ rot(0, 0, 20), 1.6, '#f0b414'), two=True)
both2(r, 'head', tube([(1.6, 21.0, -9.4), (4.0, 22.8, -11.0), (7.4, 24.6, -9.6), (10.4, 27.6, -6.0)], [.6, 1.4, 1.3, .1], RF, 7, 8, .8, (0, 1, 0), 26))
# corals: a crown of staghorn, fans, plates
def coral(sg, sh, mt='m'): [r.add(sg, s, mt) for s in sh]
for p, d, L, k, col, tip, sd in (((5.4, 17.6, -1.0), (1, .95, -.05), 4.4, 1.5, ORA, '#f08820', 3), ((-5.4, 17.6, -.8), (-1, .95, -.05), 4.6, 1.55, ORA, '#f08820', 5), ((0, 20.0, 1.4), (-.05, 1, .05), 5.4, 1.2, PNK, '#f890b8', 8), ((-2.0, 19.6, 8.0), (-.4, 1, .45), 3.7, .85, YLC, '#e8c030', 11)):
    b_, t_ = stag(p, d, L, k, col, 3, sd, .64, tip); coral('crown', b_); coral('crown', t_, 'g')
for p, m, k, c, v in (((6.4, 14.6, 4.8), rot(0, 62, 0) @ rot(0, 0, -34), 8.0, PNK, _t('#701848', '#b04480')), ((-6.4, 14.6, 5.6), rot(0, -62, 0) @ rot(0, 0, 34), 8.4, PNK, _t('#701848', '#b04480')), ((0, 18.6, 8.4), rot(-24, 12, 0), 6.6, LIM, _t('#2c5c0c', '#689c20'))): coral('body', seafan(p, m, k, c, v))
for p, k, c in (((6.2, 11.6, 1.6), 2.6, YLC), ((6.6, 9.6, 3.6), 2.0, ORA), ((-6.2, 12.2, 1.0), 2.8, LIM), ((-6.6, 9.8, 3.4), 2.1, YLC), ((3.4, 15.0, 11.4), 2.4, ORA), ((-3.0, 14.4, 12.0), 2.7, PNK)): # plates that grow outwards like steps
    r.add('body', lathe([(.02, -k * .55), (k * .3, -k * .4), (k, 0), (k * 1.02, k * .12), (k * .4, k * .05), (.02, k * .04)], c, 12, p, rot(0, 0, -14 if p[0] > 0 else 14), 30, lambda a, h: 1 + .09 * math.sin(a * 5)))
for p, k, c in (((3.8, 19.0, 3.4), 1.9, LIM), ((-1.0, 20.6, 1.6), 1.6, YLC), ((0, 19.6, 6.4), 1.8, PNK)): r.add('body', ball(p, (k, k * .8, k), noisy([('#7c5c0c', '#e8b83c'), ('#a88018', '#ffe078')] if c is YLC else [('#3c6c10', '#98d038'), ('#5c8c1c', '#c8f060')] if c is LIM else [('#8c2458', '#e070a0'), ('#b03c74', '#ffa0c4')], 1.6, 2), None, 2, 70))
coral('body', barnacles(scatter(bd, 14, 1.5, 4, lambda p, n: p.y < 14), .62, 3)); coral('head', barnacles(scatter(hd, 5, 1.4, 6, lambda p, n: n.y > -.2 and p.z > -8), .55, 4))
# a fishing boat that sailed too close
BM, BP = rot(0, 62, 0) @ rot(10, 0, -12) @ Matrix.Diagonal((1.5, 1.5, 1.5)), Vector((3.2, 21.6, 6.4)); HL = [[(0, .2, -3.4), (.12, .3, -3.3), (.05, -.2, -3.1), (0, -.3, -3.0)], [(0, .1, -2.0), (1.0, .15, -2.0), (.6, -.9, -1.8), (0, -1.1, -1.8)], [(0, 0, 0), (1.25, 0, 0), (.9, -1.1, 0), (0, -1.35, 0)], [(0, 0, 2.4), (1.1, 0, 2.4), (.8, -1.0, 2.2), (0, -1.2, 2.2)]]
r.add('crown', moved(carved(HL, [_t('#1c4c84', '#3c80c0'), WHT, WOODL], lambda i, j: 2 if j == 0 else 1 if j == 1 and False else 0, 24), BM, BP)); r.add('crown', moved(box((0, .9, .9), (1.3, 1.7, 1.5), WHT), BM, BP)); r.add('crown', moved(box((0, 1.0, .13), (1.0, .6, .06), AMB), BM, BP), 'g'); r.add('crown', moved(tube([(0, 1.4, 1.2), (0, 4.2, 1.2)], [.1, .06], STLD, 4, 1), BM, BP)); r.add('crown', moved(tube([(1.27, .06, -1.4), (1.3, .04, .4), (1.12, .04, 2.4)], [.09] * 3, RED_, 4, 4), BM, BP)); r.add('crown', moved(tube([(-1.27, .06, -1.4), (-1.3, .04, .4), (-1.12, .04, 2.4)], [.09] * 3, RED_, 4, 4), BM, BP))
# legs like piers
for f, h, kn, an in (('F', (5.2, 11.4, -1.6), (6.9, 6.6, -5.0), (6.6, 1.6, -2.2)), ('B', (4.7, 11.0, 10.0), (6.3, 6.6, 7.0), (5.9, 1.6, 10.6))):
    h, kn, an = Vector(h), Vector(kn), Vector(an); r.seg2('leg' + f, tuple(h)).seg2('shin' + f, tuple(kn), 'leg' + f)
    L1 = blob([ball(tuple(h), (2.6, 3.0, 3.0), RF), tube([h, h.lerp(kn, .5) + Vector((.3, 0, -.4)), kn], [2.9, 2.7, 2.3], RF, 10, 5), ball(tuple(kn), 2.25, RF)], .5, 200, 2, .8, 13); r.add2('leg' + f, L1); sh = blob([tube([kn, kn.lerp(an, .5) + Vector((0, 0, .3)), an], [2.2, 2.0, 2.5], RF, 10, 5), ball((an.x, 1.3, an.z - .3), (2.9, 1.3, 3.1), RF)], .5, 230, 2, .8, 13); r.add2('shin' + f, sh)
    for a in (-.95, -.32, .32, .95): d = Vector((math.sin(a), 0, -math.cos(a))); c = Vector((an.x, .1, an.z - .3)) + d * 2.5; r.add2('shin' + f, lathe([(.95, -.05), (.72, .9), (.02, 1.35)], SHD, 7, tuple(c), None, 25, lambda a_, h_: 1.12 if int(a_ / math.tau * 7 + .5) % 2 else .92))
    r.add2('leg' + f, lathe([(.02, -.9), (.6, -.7), (1.9, 0), (1.95, .25), (.7, .1), (.02, .1)], (ORA, YLC)[f == 'B'], 10, tuple(h.lerp(kn, .62) + Vector((2.2, .4, -.4))), rot(0, 0, -12), 30, lambda a, h_: 1 + .1 * math.sin(a * 4)))
    [r.add2('shin' + f, s) for s in barnacles(scatter(sh, 4, 1.3, 9, lambda p, n: p.y > 2.6 and n.x > -.3), .55, 5)]
    r.add2('shin' + f, locks([((an.x + math.cos(a) * 2.1, 4.6, an.z + math.sin(a) * 2.1), (math.cos(a) * .2, -1, math.sin(a) * .2), (math.cos(a), 0, math.sin(a)), 2.6, .8, .05, i % 2, .2) for i, a in enumerate([k / 8 * math.tau for k in range(8)])], [P3('#1c4c24', '#3c8c3c', '#8ccc58'), P3('#143c28', '#2c7044', '#5ca858')], 40, True)) # weed
r.add('tail', blob([tube([(0, 11.6, 11.6), (0, 9.6, 16.0), (0, 5.6, 19.4), (0, 3.4, 23.0)], [3.6, 2.8, 1.9, .5], RF, 9, 8)], .5, 200, 2, .8, 13)); coral('tail', seafan((0, 5.4, 19.6), rot(58, 0, 0), 5.6, ORA, _t('#6c2408', '#a84818'), 5)); coral('tail', barnacles([((0, 12.6, 14.4), (0, 1, .3)), ((1.6, 10.6, 15.4), (.8, .7, .2)), ((-1.5, 9.8, 17), (-.8, .7, .2))], .7, 7))
out['Reefjaw'] = r

# ------------------------------------------------------------------ Faultmaw: blind. It feels a city through the street, with twenty-two fingers round its nose
f = Asset('Faultmaw').seg('body', (0, 7, 4)).seg('back', (0, 9, 6), 'body').seg('head', (0, 9.6, -7.4), 'body').seg('jaw', (0, 7.4, -8.6), 'head').seg('starR', (0, 10.2, -15.2), 'head').seg('starL', (0, 10.2, -15.2), 'head').seg('tail', (0, 6, 14), 'body')
FU = [P3('#1c1020', '#4c3048', '#8c6478'), P3('#140c1a', '#38243c', '#6c4c64'), P3('#2c1828', '#64405c', '#b08494')]; FUS = _t('#1c1020', '#4c3048'); SKN, SKND = _t('#7c3448', '#e08c94'), _t('#582038', '#a85068'); CLW = _t('#6c5c50', '#f4e4c4')
bd = blob([ball((0, 8.6, -2.4), (6.4, 6.0, 5.6), FUS), ball((0, 7.8, 5.0), (6.0, 5.6, 6.6), FUS), ball((0, 6.6, 11.0), (4.4, 4.2, 4.6), FUS), ball((4.4, 7.6, -4.0), (3.0, 3.6, 3.6), FUS), ball((-4.4, 7.6, -4.0), (3.0, 3.6, 3.6), FUS), ball((0, 11.6, -3.6), (4.0, 3.4, 4.0), FUS)], .55, 520, 3); f.add('body', bd)
f.add('body', pelt(bd, 300, 1.25, lambda p: (p.x * .1, -.35, 1), lambda p: 2.7, lambda p, q: 0 if q < .5 else 1 if q < .85 else 2, FU, 3, lambda p, n: not (n.y > .62 and p.z > -2), .24, -.08, .6, .34))
HL = Limb([(0, 9.6, -5.6), (0, 10.0, -9.4), (0, 10.0, -12.8), (0, 10.2, -15.4)], [5.0, 3.9, 2.7, 1.9], (0, 1, 0), 1, 12); hd = blob([tube([(0, 9.6, -5.6), (0, 10.0, -9.4), (0, 10.0, -12.8), (0, 10.2, -15.2)], [4.8, 3.9, 2.7, 2.0], lambda p, n: mix(FUS(p, n), SKN(p, n), smooth(-11.5, -13.6, p[2] + .5 * math.sin(p[0] * 3 + p[1] * 2))), 12, 8), ball((2.0, 11.6, -9.6), (1.7, 1.3, 2.4), FUS), ball((-2.0, 11.6, -9.6), (1.7, 1.3, 2.4), FUS)], .4, 420, 2); f.add('head', hd)
f.add('head', pelt(hd, 110, 1.0, lambda p: (p.x * .25, .1, 1), lambda p: 1.5 + (p.z + 13) * .16, lambda p, q: 0 if q < .5 else 1 if q < .8 else 2, FU, 5, lambda p, n: p.z > -12.6 and p.z < -6, .26, -.06, .6, .34))
for a in range(-60, 241, 20): a = math.radians(a); f.add('head', locks([((math.cos(a) * 4.0, 9.7 + math.sin(a) * 4.0, -7.6), (math.cos(a) * .75, math.sin(a) * .75, .9), (math.cos(a), math.sin(a), -.4), 4.2, 2.2, -.08, 2 if (round(a * 9)) % 2 else 0, .34)], FU))
# the star
SM = rot(4, 0, 0); SC = Vector((0, 11.4, -15.2)); ARM = [(-40, 6.0, .95), (-24, 7.8, 1.05), (-7, 7.0, 1.0), (10, 9.4, 1.16), (27, 8.0, 1.04), (44, 10.2, 1.2), (61, 8.6, 1.06), (79, 10.6, 1.16)]
STR = lambda c, L: (lambda p, n: mix(mix(rgb('#6c1034'), rgb('#e83c64'), .55 + .3 * n[1] - .3 * n[2]), rgb('#ff9c84'), smooth(.55, 1.0, (Vector(p) - c).length / L)))
for i, (a, L, w) in enumerate(ARM):
    a = math.radians(a); d = Vector((math.cos(a), math.sin(a), 0)); c0 = SC + SM @ (d * 1.5); z = lambda q: Vector((0, 0, q)); up_ = Vector((0, 1, 0)) * (.10 * L); P = [c0 + z(.5), c0 + SM @ (d * L * .32 + z(-.7)), c0 + SM @ (d * L * .7 + z(-.6 - .5 * (i % 2))) + up_ * .5, c0 + SM @ (d * L * .97 + z(-2.0 - .5 * (i % 2))) + up_, c0 + SM @ (d * L * 1.0 + z(-4.2)) + up_ * .7]; R_ = [.72 * w, .84 * w, .62 * w, .40 * w, .06]
    s = tube(P, R_, STR(c0, L), 7, 9, 1, tuple(SM @ Vector((-d.y, d.x, 0))), 50); f.add('starR', s); f.add('starL', mirror(s)); PL = catmull(P, 12); g = []
    for k in (4, 6, 8, 9): u = k / 12; t = (PL[k + 1] - PL[k - 1]).normalized(); n_ = (SM @ Vector((0, 0, -1))); n_ = (n_ - t * n_.dot(t)).normalized(); s_ = t.cross(n_); q = PL[k] + n_ * lerp_list(R_, u) * 1.03; w_ = lerp_list(R_, u) * .42; g.append(facing([q - t * w_ * 1.3, q + s_ * w_, q + t * w_ * 1.3, q - s_ * w_], n_))
    gs = _shape(g, '#ff7c54'); f.add('starR', gs, 'g'); f.add('starL', mirror(gs), 'g')
f.add('head', moved(lathe([(.02, 0), (2.1, 0), (2.5, .5), (2.2, 1.0), (1.0, 1.25), (.02, 1.3)], _t('#4c0c28', '#b02c54'), 14, (0, 0, 0), rot(-90, 0, 0), 40, lambda a, h: 1 + .06 * math.cos(a * 11)), SM, tuple(SC + Vector((0, 0, .1))))); both2(f, 'head', plate([(.22, -.62), (.62, -.72), (1.16, .1), (1.34, .86), (.8, .5)], .3, '#1c0410', SM, tuple(SC + Vector((.02, .1, -1.24))))); both2(f, 'head', plate([(.4, -.44), (.62, -.5), (.98, .1), (1.12, .58), (.78, .3)], .3, '#ff6c2c', SM, tuple(SC + Vector((.02, .1, -1.34)))), 'g')
# the mouth under it
JW = [[(0, 5.0, -16.4), (.8, 5.1, -16.2), (.7, 4.2, -16.0), (0, 4.0, -15.9)], [(0, 4.8, -14.6), (2.3, 5.2, -14.3), (2.0, 3.6, -14.0), (0, 3.2, -13.9)], [(0, 5.2, -11.6), (3.4, 6.0, -11.4), (3.0, 3.6, -11.0), (0, 3.0, -11.0)], [(0, 6.6, -8.0), (3.9, 7.6, -7.8), (3.5, 4.2, -7.4), (0, 3.4, -7.4)]]
f.add('jaw', carved(JW, [_t('#5c2438', '#b0606c'), _t('#5c0c20', '#a42c40')], lambda i, j: 1 if j == 0 else 0, 30)); f.add('jaw', blaze((0, 5.4, -9.6), 2.6, 1.9, 7, ('#d8442c', '#f88040', '#a02034'), (0, 0, -.8), 3), 'g')
f.add('head', carved([[(0, 10.4, -15.8), (1.5, 10.0, -15.6), (1.9, 8.8, -15.4), (0, 8.9, -15.2)], [(0, 10.6, -13.6), (2.4, 10.2, -13.4), (2.9, 8.5, -13.2), (0, 8.7, -13.0)], [(0, 10.6, -10.4), (3.6, 10.0, -10.2), (3.9, 8.0, -10.0), (0, 8.2, -9.8)], [(0, 10.6, -7.6), (3.9, 9.6, -7.4), (4.1, 7.4, -7.2), (0, 7.6, -7.0)]], [_t('#5c2438', '#b0606c'), _t('#5c0c20', '#a42c40')], lambda i, j: 1 if j == 2 else 0, 30))
for x, z, L in ((.62, -16.0, 3.0), (1.6, -15.2, 1.7), (2.2, -14.0, 2.3), (2.75, -12.6, 1.5), (3.2, -11.2, 1.9)): both2(f, 'jaw', claw((x, 4.9 + (z + 16) * .16, z), (.1, 1, -.12), L, .4, CLW, 0))
for x, z, L in ((.55, -15.6, 1.5), (1.4, -15.4, 3.2), (2.2, -14.4, 1.6), (2.7, -13.2, 2.4), (3.3, -11.6, 1.6)): both2(f, 'head', claw((x, 8.9, z), (.06, -1, -.12), L, .42, CLW, 0))
both2(f, 'head', tube([(1.5, 12.9, -11.6), (2.6, 12.5, -10.7), (3.3, 12.0, -9.4)], [.05, .2, .05], _t('#a8687c', '#ffc4c0'), 4, 5)) # where eyes would be there are two old scars
# hands as wide as a street
for q in 'F': f.seg2('legF', (5.4, 8.4, -4.2))
A1 = Limb([(4.6, 8.6, -4.0), (8.6, 8.2, -5.4), (11.6, 5.6, -7.6)], [3.0, 2.6, 2.3], (0, 1, 0)); ar = blob([tube([(4.6, 8.6, -4.0), (8.6, 8.2, -5.4), (11.6, 5.6, -7.6)], [3.0, 2.6, 2.2], FUS, 10, 7)], .45, 170, 2); f.add2('legF', ar); f.add2('legF', pelt(ar, 62, 1.0, lambda p: (1, -.55, -.3), lambda p: 2.4, lambda p, q: 0 if q < .5 else 1 if q < .8 else 2, FU, 8, lambda p, n: p.x > 5.4, .24, -.06, .6, .34))
PM = rot(0, -14, 0) @ rot(16, 0, 0); PC = Vector((13.2, 4.2, -9.2)); W = lambda x, y, z=0: tuple(PC + PM @ Vector((x, y, z))); f.add2('legF', blob([ball(W(0, .4), (3.7, 3.3, 1.7), SKN, PM), ball(W(-1.6, 1.4, .4), (2.4, 2.2, 1.6), SKN, PM)] + [ball(W(x, -2.2 + .22 * x * x * .4, -.1), (.95, 1.5, 1.05), SKN, PM) for x in (-3.0, -1.5, 0, 1.5, 3.0)], .42, 420, 2)); f.add2('legF', ball(W(0, .3, -1.05), (2.5, 2.1, .9), SKND, PM, 2))
for i, (x, L) in enumerate(((-3.5, 3.6), (-1.75, 4.6), (0, 5.0), (1.75, 4.7), (3.5, 3.8))): # claws like the teeth of an excavator
    a, b, c = Vector(W(x * .9, -2.0, -.2)), Vector(W(x * 1.12, -2.9 - .1 * L, -1.7 - .22 * L)), Vector(W(x * 1.24, -3.75, -2.4 - .72 * L)); f.add2('legF', tube([a, b, Vector((c.x, max(.12, c.y), c.z))], [.86, .82, .06], CLW, 6, 6, .62, tuple(PM @ Vector((1, 0, .01))), 26))
[f.add2('legF', s) for s in barnacles([(Vector(W(x, y, 1.4)), PM @ Vector((0, .3, 1))) for x, y in ((-1.4, 1.2), (.6, 1.8), (1.9, .4))], .5, 4, ASPHL, ASPHD)]
f.seg2('legB', (3.6, 5.4, 9.6)); f.add2('legB', blob([tube([(3.0, 6.0, 9.4), (6.0, 5.4, 9.6), (7.4, 2.4, 10.4)], [2.9, 2.2, 1.4], FUS, 9, 6), ball((7.9, 1.0, 9.6), (1.7, 1.0, 2.2), SKN)], .42, 240, 2)); [f.add2('legB', claw((7.9 + x, 1.0, 7.9 + abs(x) * .3), (x * .22, 0, -1), 2.0, .38, CLW, .42)) for x in (-1.2, -.4, .4, 1.2)]
# the street came up with it, and stayed
for i, (x, y, z, rx, ry, rz, w_, l_, mk) in enumerate(((0, 14.9, -3.4, 16, 4, 3, 5.2, 5.6, 'mid'), (-3.9, 12.8, -.6, 8, -8, 30, 4.4, 5.4, 'two'), (4.0, 12.7, .2, 6, 10, -32, 4.6, 5.0, None), (.4, 14.0, 2.6, -3, -7, -4, 5.4, 5.6, 'zebra'), (-4.0, 11.6, 5.6, -8, 8, 34, 4.4, 5.6, None), (4.0, 11.4, 6.2, -10, -9, -32, 4.2, 5.2, 'two'), (0, 12.6, 8.2, -20, 6, 5, 5.0, 5.4, 'mid'), (.2, 9.6, 12.6, -40, -6, -6, 4.0, 4.6, None))): adds(f, 'back', slab((x, y, z), rot(rx, ry, rz), w_, l_, 1.0, mk, i + 2))
q = random.Random(4)
for i in range(9): a, z = q.uniform(-1, 1), q.uniform(-3, 11); f.add('back', rock((a * 5.4, 13.6 - abs(a) * 3.2 - max(0, z - 4) * .32, z), (1.7, 1.5, 1.8), (CONC, CONCD, RUSTY)[i % 3], i, 9))
puts(f, 'back', signal((-2.6, 14.2, 1.4), rot(-8, 16, 17), 4.4, 1.15, 0)); puts(f, 'back', lampost((3.0, 13.4, 3.6), rot(0, -30, -20), 6.6, .2, STLD, '#e09824', .8))
TL = Limb([(0, 6.4, 13.0), (0, 5.4, 17.0), (0, 2.4, 20.4), (0, 1.8, 24.0)], [2.0, 1.5, 1.1, .3], (1, 0, 0), 1, 9); f.add('tail', skin(TL, 0, 1, 9, lambda p, n: mix(SKND(p, n), SKN(p, n), .5 + .5 * math.sin(p[2] * 3.4)), 9)); f.add('tail', scales(TL, .02, .5, 4, 7, 1.4, lambda i, j: (i + j) % 3, FU, 0, 360, .3, 4))
out['Faultmaw'] = f

# ------------------------------------------------------------------ Venomlash: grew up in the tunnels under the city, and still wears the last train
v = Asset('Venomlash').seg('body', (0, 4.6, 5)).seg('neckA', (0, 7.4, 2.2), 'body').seg('neckB', (0, 16.2, 1.6), 'neckA').seg('head', (0, 24.6, -4.6), 'neckB').seg2('fang', (3.0, 23.4, -7.0), 'head').seg('feelR', (1.6, 27.2, -8.4), 'head').seg('feelL', (-1.6, 27.2, -8.4), 'head').seg('mid', (0, 4.4, 13), 'body').seg('mid2', (0, 6.6, 25), 'mid').seg('tail', (0, 5, 38), 'mid2')
PLT, PLTD, PLTL = _t('#5c0c14', '#d03428'), _t('#3c0810', '#84201c'), _t('#a83c14', '#f8a040'); UND, UNDL = _t('#1c1a18', '#4c463c'), _t('#4c4420', '#a89c54'); VEN, VENL = '#78c008', '#b8f028'; LEGC = lambda t0, L: (lambda p, n: mix(_t('#6c1410', '#d8502c')(p, n), _t('#a8680c', '#ffd048')(p, n), smooth(.25, .8, (Vector(p) - t0).length / L)))
SP = Limb([(0, 25.6, -5.4), (0, 25.2, -.6), (0, 18.0, 2.8), (0, 9.6, 1.4), (0, 4.9, 4.6), (.6, 4.5, 11.0), (2.4, 5.2, 17.0), (5.4, 10.6, 22.6), (3.6, 10.2, 28.6), (-1.8, 5.0, 34.0), (-3.4, 4.2, 40.0), (-1.4, 5.0, 46.0), (1.6, 7.6, 50.4)], [2.5, 3.5, 3.9, 3.8, 3.6, 3.4, 3.4, 3.4, 3.3, 3.2, 2.9, 2.3, 1.2], (1, 0, 0), .74, 12)
PT = [SP.pos(i / 200) for i in range(201)]; WAY = [0]
for a, b in zip(PT, PT[1:]): WAY.append(WAY[-1] + (b - a).length)
def u_at(x):
    for i in range(200):
        if WAY[i + 1] >= x: return (i + (x - WAY[i]) / (WAY[i + 1] - WAY[i])) / 200
    return 1
NPL = 27; ST = WAY[-1] / NPL; SEGS = lambda u: 'neckB' if u < u_at(12.4) else 'neckA' if u < u_at(23) else 'body' if u < u_at(32) else 'mid' if u < u_at(46) else 'mid2' if u < u_at(60) else 'tail'
RP = lambda u, a, k: (lambda fr, r: SP.pos(u) + fr[1] * math.cos(a) * r * k * .8 + fr[2] * math.sin(a) * r * k * 1.12)(SP.frame(u), SP.r(u))
def tergite(u0, u1, arc, k0, k1, th=.34): # one plate over its back: a keel down the middle, thorns at its lower corners
    A = [math.radians(-arc + 2 * arc * j / 8) for j in range(9)]; kk = [1.12, 1.04, 1.0, 1.04, 1.14, 1.04, 1.0, 1.04, 1.12]; F, E, I = [], [], []; t = SP.frame(u1)[0]; R0 = [RP(u0, a, k0 * q) for a, q in zip(A, kk)]; Rm = [RP((u0 + u1) / 2, a, (k0 + k1) / 2 * 1.05 * q) for a, q in zip(A, kk)]; R1 = [RP(u1, a, k1 * q) + t * (1.3 if j in (0, 8) else .3 if j == 4 else 0) for j, (a, q) in enumerate(zip(A, kk))]; c = SP.pos((u0 + u1) / 2)
    for j in range(8):
        nr = (Rm[j] + Rm[j + 1]) / 2 - c
        F += [facing([R0[j], R0[j + 1], Rm[j + 1], Rm[j]], nr), facing([Rm[j], Rm[j + 1], R1[j + 1], R1[j]], nr)]; q0, q1 = [p - (p - SP.pos(u1)).normalized() * th for p in (R1[j], R1[j + 1])]; E.append(facing([R1[j], R1[j + 1], q1, q0], t)); I.append(facing([q0, q1, R0[j + 1] - nr.normalized() * .1, R0[j] - nr.normalized() * .1], -nr))
    return F, E, I
TR = [(33.2, 0), (44.2, 1), (55.2, 2)]; hid = lambda x: any(a - 4.0 < x < a + 5.2 for a, _ in TR); BAG = {}
def bag(sg, k, fs): BAG.setdefault((sg, k), []).extend(fs)
for i in range(NPL):
    x0 = .4 + i * ST; u0, u1 = u_at(x0), u_at(x0 + ST * 1.22); sg = SEGS(u0)
    if not hid(x0 + ST * .5): F, E, I = tergite(u0, u1, 116, 1.0, 1.2); bag(sg, 'a' if i % 2 else 'b', F); bag(sg, 'e', E); bag(sg, 'i', I)
    um = u_at(x0 + ST * .55) # its belly: a plate, and venom shining through the joint
    B_ = [math.radians(112 + 136 * j / 5) for j in range(6)]
    for j in range(5):
        nr = RP(um, (B_[j] + B_[j + 1]) / 2, 1) - SP.pos(um); bag(sg, 'u', [facing([RP(u0, B_[j], 1.0), RP(u0, B_[j + 1], 1.0), RP(um, B_[j + 1], 1.03), RP(um, B_[j], 1.03)], nr)])
        if (x0 < 26 or x0 > 58) and 0 < j < 4: ue = u_at(x0 + ST * .86); bag(sg, 'g', [facing([RP(um, B_[j], .99), RP(um, B_[j + 1], .99), RP(ue, B_[j + 1], .99), RP(ue, B_[j], .99)], nr)])
for (sg, k), fs in BAG.items(): v.add(sg, _shape(fs, dict(a=PLT, b=_t('#741418', '#e04c30'), e=PLTL, i=PLTD, u=UNDL, g=VEN)[k]), 'g' if k == 'g' else 'm')
for sg, a, b in (('neckB', 0, 13.5), ('neckA', 12, 24), ('body', 22, 33.4), ('mid', 31.6, 47.4), ('mid2', 45.6, 61.4), ('tail', 59.4, WAY[-1])): ua, ub = u_at(a), u_at(b) if b < WAY[-1] else 1; n = max(4, int((b - a) / 2)); v.add(sg, loft([[RP(ua + (ub - ua) * i / n, j / 10 * math.tau, .94) for j in range(10)] for i in range(n + 1)], UND, 50))
# legs: on the ground they carry, further up they only threaten
def sickle(root, out_d, L, r, tip_):
    root, tip_ = Vector(root), Vector(tip_); kn = root.lerp(tip_, .42) + Vector(out_d) * L; W_ = (tip_ - root).length + L; return [tube([root, root.lerp(kn, .55) + Vector(out_d) * L * .18, kn, kn.lerp(tip_, .5) + Vector(out_d) * L * .22, tip_], [r, r * .92, r * .8, r * .62, .05], LEGC(root, W_), 6, 8, 1, V3, 36)]
gr = [(u_at(x), SP.pos(u_at(x))) for x in (24.8, 28.0, 38.7, 41.4, 49.7, 52.4, 61.0, 64.0)]
for nm, (u, c) in zip('ABCDEFGH', gr):
    r_ = SP.r(u)
    for q, S_ in ((1, 'R'), (-1, 'L')): p0 = RP(u, math.radians(100 * q), .9); v.seg('leg' + nm + S_, tuple(p0)); tp = Vector((c.x + q * (r_ + 7.6), 0.0, c.z + (1.0 if nm in 'ACEG' else -1.0) + (2.2 if nm == 'H' else 0))); adds(v, 'leg' + nm + S_, sickle(p0, (0, 1, 0), 3.2 + max(0, 6 - p0.y) * .3, .92, tp))
for x, L, up in ((2.6, 7.2, .15), (5.4, 8.2, .1), (8.2, 8.4, 0), (11.0, 8.2, -.1), (13.8, 8.0, -.2), (16.6, 7.6, -.3), (19.4, 7.0, -.45), (22.0, 6.4, -.6)):
    u = u_at(x); p0 = RP(u, math.radians(94), .9); d = Vector((1, up, -.55)).normalized(); [both2(v, SEGS(u), s) for s in sickle(p0, (.1, .8, .5), 2.0, .76, p0 + d * L + Vector((0, -2.0, -1.6)))]
p0 = SP.pos(.985); both2(v, 'tail', tube([p0 + Vector((.6, 0, 0)), p0 + Vector((2.2, 2.4, 3.4)), p0 + Vector((2.0, 6.6, 6.6)), p0 + Vector((3.4, 10.4, 7.6))], [.9, .75, .5, .04], LEGC(p0, 11), 6, 8, 1, (1, 0, 0), 36))
# the train
for x, k in TR:
    u = u_at(x + .6); t, bk, sd = SP.frame(u); M = Matrix((sd, bk, t)).transposed(); c = SP.pos(u) + bk * 1.2; puts(v, SEGS(u), carriage(c, M, 9.4, 8.6, 6.6, _t('#0c4c64', '#2c98b8') if k != 1 else _t('#8c5c0c', '#f0b83c'), _t('#5c6c7c', '#d0dce4'), 5, ((0, 3), (2,), (1, 4))[k]))
# its head: wide, flat, all blade
HM, HA, HS = rot(-20, 0, 0), Vector((0, 25.4, -5.6)), 1.32; at_h = lambda sh: moved(sh, HM, HA, HS); H = lambda sh, mt='m': both2(v, 'head', at_h(sh), mt); X = lambda sh, mt='m': v.add('head', at_h(sh), mt)
X(carved([[(0, .5, -5.2), (1.3, .4, -5.0), (1.7, -.2, -4.8), (0, -.6, -4.6)], [(0, 1.3, -4.0), (2.4, .9, -3.6), (3.2, -.2, -3.4), (0, -1.0, -3.4)], [(0, 1.9, -2.0), (2.7, 1.5, -1.6), (3.9, -.1, -1.4), (0, -1.4, -1.6)], [(0, 2.0, .4), (2.3, 1.6, .8), (3.3, 0, 1.2), (0, -1.4, .6)], [(0, 1.6, 2.4), (1.6, 1.2, 2.6), (2.2, 0, 2.8), (0, -1.0, 2.6)]], [PLT, PLTD, UND], lambda i, j: 2 if j == 2 else 0, 24)); H(tube([(.9, .9, -5.0), (2.6, 1.6, -3.8), (3.8, 1.8, -1.6), (4.6, 3.0, 1.8)], [.2, .56, .56, .04], PLTL, 6, 8, .7, (0, 1, 0), 26)); X(tube([(0, .9, -5.2), (0, 2.1, -3.0), (0, 2.6, -.2), (0, 2.9, 2.6)], [.12, .4, .5, .1], PLTL, 5, 7, 1, (1, 0, 0), 26))
for (x, y, z, r_) in ((1.5, .62, -4.85, .5), (2.62, .86, -3.55, .78), (3.55, .95, -2.0, .56), (2.5, -.12, -4.1, .34)): H(ball((x, y, z), (r_ * 1.22, r_ * 1.2, r_ * 1.05), INK, None, 1)); H(ball((x + .14, y + .02, z - r_ * .42), r_ * .92, VENL, None, 1), 'g')
for sg, q in (('feelR', 1), ('feelL', -1)): PF = [(q * 1.4, 26.6, -8.6), (q * 4.0, 31.6, -11.0), (q * 9.0, 35.4, -8.0), (q * 14.0, 34.0, 0), (q * 17.0, 29.4, 8.0)]; v.add(sg, tube(PF, [.52, .42, .32, .22, .05], LEGC(Vector(PF[0]), 34), 5, 18, 1, V3, 40)); FL_ = Limb(PF, [.52, .42, .32, .22, .05], V3); adds(v, sg, [ring(FL_.r(u) * 1.25, .1, PLTD, tuple(FL_.pos(u)), turn_to(FL_.frame(u)[0]), 6, 3) for u in (.08, .16, .24, .32, .4, .48, .56, .64)])
FG = [(2.6, 23.6, -5.2), (6.6, 22.8, -7.6), (8.2, 19.6, -11.6), (5.6, 16.6, -14.8), (1.5, 15.4, -16.2)]; FGR = [1.6, 1.95, 1.6, 1.0, .05]; FGC = lambda p, n: mix(_t('#4c0c10', '#c8382c')(p, n), _t('#0c0a10', '#4c4858')(p, n), smooth(20.6, 17.6, p[1])); v.add2('fang', tube(FG, FGR, FGC, 8, 14, 1, V3, 34)); G_ = Limb(FG, FGR, V3)
v.add2('fang', tube([G_.pos(u) + (Vector((0, 21, -9)) - G_.pos(u)).normalized() * G_.r(u) * .82 for u in (.5, .62, .74, .86, .98)], [.1, .36, .34, .24, .03], VEN, 5, 8), 'g'); v.add2('fang', ball(tuple(G_.pos(1) + Vector((.1, -.3, 0))), (.42, .7, .42), VENL, None, 1), 'g'); [v.add2('fang', spike(G_.pos(u) + (G_.pos(u) - Vector((0, 20, -9))).normalized() * G_.r(u) * .7, (G_.pos(u) - Vector((0, 20, -7))), 2.0, .55, PLTL)) for u in (.2, .34, .48)]
for x, z, L in ((.7, -9.8, 2.8), (1.7, -9.2, 2.2)): both2(v, 'head', claw((x, 23.2, z), (-.1, -1, -.25), L, .5, _t('#1c1618', '#6c5c5c'), 0))
v.add('head', ball((0, 23.0, -8.4), (1.5, .8, 1.4), VEN, None, 1), 'g')
out['Venomlash'] = v

SIZES = dict(Reefjaw=27, Faultmaw=23, Venomlash=36)
if 'try' in sys.argv: show(sys.argv[sys.argv.index('try') + 1:], out, SIZES); sys.exit()
finish(out, SIZES, sys.argv, BG)
