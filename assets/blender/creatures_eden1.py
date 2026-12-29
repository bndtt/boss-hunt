"""Iron Eden's first three.   sh tools/blender.sh creatures_eden1.py [-- try Briarclaw | -- look back Briarclaw]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from eden_kit import *
from eden_kit import _t, _shape
out = {}
BG = (.42, .60, .54)

# ------------------------------------------------------------------ Briarclaw: a hunter on two legs. The war is over; it has never stopped hunting. Wild roses climb up the blades
b = Asset('Briarclaw').seg('body', (0, 6.2, 1.2)).seg('neck', (0, 7.2, -2.4), 'body').seg('head', (0, 9.6, -4.4), 'neck').seg('jaw', (0, 9.1, -5.0), 'head').seg('tail', (0, 6.5, 3.2), 'body').seg('tailB', (0, 6.9, 7.2), 'tail').seg2('arm', (1.7, 6.6, -2.4), 'body').seg2('fore', (2.8, 5.4, -2.1), 'arm')
EMB, EMBL = '#f05408', '#ffa838'
S = lambda sg, sh, mt='m': both2(b, sg, sh, mt)
def P2(sg, things): [both2(b, sg, sh, mt) for sh, mt in things]
b.add('body', ribbed([(0, 7.0, -2.6), (0, 6.6, -1.0), (0, 6.3, .8), (0, 6.4, 3.4)], [1.25, 1.35, .95, 1.0], DARK, 9))
b.add('body', loft([[(0, 8.0, -2.9), (.9, 7.7, -3.0), (1.3, 6.7, -3.3), (.9, 5.6, -3.3), (0, 5.2, -3.2)], [(0, 8.5, -1.7), (1.3, 8.0, -1.8), (1.9, 6.7, -2.0), (1.35, 5.2, -2.1), (0, 4.7, -2.2)], [(0, 8.3, -.2), (1.1, 7.8, -.2), (1.6, 6.7, -.4), (1.1, 5.4, -.7), (0, 5.1, -.9)]], [FIRE[0], IVOD, DARK], lambda i, j: 1 if j >= 2 else 0, 2, 28, (2, 2), (1.0,)))
for i, (z, y, r) in enumerate(((.7, 5.9, 1.75), (2.0, 5.9, 1.65), (3.2, 6.0, 1.35))): b.add('body', greave((0, y, z - .9), (0, y + .06, z + .75), [r * .95, r, r * .88], UP, 100, (.18, .3), .1, .16, (FIRE[0], FIRE[1], FIRE[0])[i], BRA, 3, 6, .12))
for i in range(5): z = -2.3 + i * 1.25; y = 8.75 - .32 * i + .05 * i * i; adds(b, 'body', [sh for sh, m in blade([(0, y - .5, z), (0, y + .6, z + .5), (0, y + 1.05 + .3 * (i == 1), z + 1.6)], [.9, .8, .03], .13, (1, 0, 0), IVOL, BRAL, None, 5)])
put(b, 'body', core((0, 6.35, -3.42), (0, -.1, -1), .74, EMB, EMBL, 12, 5))
# neck and head
b.add('neck', ribbed([(0, 7.1, -2.4), (0, 8.3, -3.3), (0, 9.5, -4.2)], [1.35, 1.2, 1.15], DARK, 6))
for i, u in enumerate((0, .36, .7)): p = Vector((0, 7.3, -2.2)).lerp(Vector((0, 9.6, -4.0)), u); q = Vector((0, 7.3, -2.2)).lerp(Vector((0, 9.6, -4.0)), u + .4); b.add('neck', greave(p, q, [1.62 - .1 * i, 1.6 - .1 * i, 1.35 - .08 * i], (0, .6, 1), 105, (.2, .35), .12, .14, (FIRE[1], FIRE[0], IVO)[i], BRA, 3, 6, .11))
HD = [[(0, 9.75, -9.4), (.42, 9.65, -9.4), (.6, 9.2, -9.3), (.5, 8.7, -9.2), (0, 8.7, -9.2)], [(0, 10.3, -8.2), (.72, 10.1, -8.2), (1.02, 9.3, -8.1), (.86, 8.62, -8.0), (0, 8.7, -8.0)], [(0, 10.75, -6.7), (.9, 10.5, -6.6), (1.34, 9.5, -6.5), (1.16, 8.6, -6.5), (0, 8.75, -6.5)], [(0, 11.2, -5.3), (1.1, 10.9, -5.1), (1.75, 9.7, -5.0), (1.5, 8.6, -4.9), (0, 8.75, -4.9)], [(0, 11.3, -3.8), (1.05, 10.9, -3.7), (1.6, 9.9, -3.6), (1.2, 8.8, -3.6), (0, 8.8, -3.6)]]
b.add('head', loft(HD, [IVO, DARK, IVOD], lambda i, j: 1 if j == 3 else 2 if j == 2 else 0, 2, 24, (0, 1), (.75,)))
S('head', armor([[(.12, 10.3, -9.0), (.75, 10.05, -8.9), (1.05, 9.6, -8.6)], [(.14, 10.95, -6.9), (1.1, 10.7, -6.7), (1.6, 10.05, -6.4)], [(.18, 11.5, -5.0), (1.3, 11.2, -4.7), (2.05, 10.4, -4.4)], [(.3, 12.0, -2.8), (1.3, 11.9, -2.5), (2.15, 11.1, -2.3)]], (0, 9.4, -5.5), FIRE[0], BRA, .16, 6, 3, .11))
P2('head', slit((1.5, 9.72, -6.0), rot(0, -58, 0) @ rot(0, 0, 13), 1.6, .52, EMBL, .3, .22))
for i, (y, z, a, L) in enumerate(((10.9, -4.4, 48, 4.2), (10.3, -4.1, 26, 3.7), (9.7, -4.0, 6, 3.0))): # the crest: blades that lay back like ears
    r = math.radians(a); o = Vector((1.3 - .1 * i, y, z)); P2('head', blade([o, o + Vector((.8 + .3 * i, math.sin(r) * L * .5 + .2, math.cos(r) * L * .42)), o + Vector((1.35 + .75 * i, math.sin(r) * L, math.cos(r) * L * .72))], [.66, .9, .03], .12, (1, .25, -.8), IVOL, BRAL, EMB if i == 0 else None, 7))
for i, (x, z, L) in enumerate(((.3, -9.15, 1.25), (.72, -8.4, .8), (.86, -7.6, 1.0), (1.0, -6.8, .7), (1.15, -6.0, .6))): S('head', lathe([(.22, .12), (.17, -.3 * L), (.01, -L)], IVOL, 4, (x, 8.8, z), rot(16, 0, 0), 20))
b.add('jaw', loft([[(0, 8.42, -9.0), (.42, 8.5, -8.9), (.52, 7.95, -8.8), (0, 7.75, -8.7)], [(0, 8.42, -7.4), (.95, 8.55, -7.3), (1.08, 7.6, -7.1), (0, 7.25, -7.0)], [(0, 8.55, -4.7), (1.42, 8.8, -4.6), (1.42, 7.65, -4.4), (0, 7.3, -4.4)]], [IVO, DARK], lambda i, j: 1 if j == 0 else 0, 2, 24)); [S('jaw', lathe([(.18, -.1), (.13, .3 * L), (.01, L)], IVOL, 4, (x, 8.45, z), None, 20)) for x, z, L in ((.34, -8.7, .95), (.75, -7.7, .7), (.95, -6.7, .7))]; b.add('jaw', ball((0, 8.62, -6.3), (.8, .2, 1.9), EMB, None, 1), 'g')
# tail: a stiff rudder that ends in a blade
TL = Limb([(0, 6.4, 3.0), (0, 6.5, 5.2), (0, 7.0, 7.4), (0, 7.7, 10.0)], [.9, .66, .5, .3], (1, 0, 0)); b.add('tail', ribbed([tuple(TL.pos(u)) for u in (0, .3, .6)], [.75, .55, .42], DARK, 6, 8, (1, 0, 0))); b.add('tailB', ribbed([tuple(TL.pos(u)) for u in (.55, .8, 1)], [.42, .34, .24], DARK, 5, 8, (1, 0, 0)))
for sg, u, k in (('tail', .02, 1.2), ('tail', .2, 1.02), ('tail', .38, .88), ('tailB', .56, .76), ('tailB', .72, .62)): b.add(sg, greave(TL.pos(u), TL.pos(u + .2), [k, k * .92, k * .74], UP, 115, (.2, .4), .1, .13, IVO if u in (.2, .56) else FIRE[0], BRA, 3, 6, .1))
[b.add('tailB', sh, m) for sh, m in blade([(0, 7.3, 9.4), (0, 8.2, 11.4), (0, 9.8, 13.0), (0, 11.6, 13.4)], [.5, 1.0, .9, .03], .15, (1, 0, 0), IVOL, BRAL, EMB, 9)]
# arms: folded scythes
S_ = [(1.7, 6.6, -2.4), (2.8, 5.4, -2.0), (3.5, 5.9, -3.9)]
b.add2('arm', tube([S_[0], S_[1]], [.36, .28], DARK, 7, 2)); [b.add2('arm', sh, m) for sh, m in joint(S_[0], (1, 0, 0), .62, .7)]; b.add2('arm', greave(S_[0], S_[1], [.62, .55, .42], (1, .3, .2), 85, (.3, .2), .12, .12, IVO, BRA, 3, 4, .09))
[b.add2('fore', sh, m) for sh, m in joint(S_[1], (1, 0, 0), .36, .5)]; b.add2('fore', tube([S_[1], S_[2]], [.3, .22], DARK, 7, 2)); [b.add2('fore', sh, m) for sh, m in blade([(2.9, 5.6, -2.3), (3.9, 6.4, -4.0), (5.1, 5.6, -5.6), (5.3, 2.7, -6.2)], [.5, 1.15, .95, .03], .17, (-.75, .1, -.65), IVOL, BRAL, EMB, 11)]
# legs
H_, K_, A_, F_ = Vector((1.45, 6.0, 1.7)), Vector((2.0, 4.1, -.6)), Vector((1.95, 2.0, 1.9)), Vector((1.95, .55, .2))
b.seg2('leg', tuple(H_)).seg2('shin', tuple(K_), 'leg')
b.add2('leg', tube([H_, (H_ + K_) / 2 + Vector((.1, 0, .2)), K_], [.95, .85, .5], DARK, 9, 4)); [b.add2('leg', sh, m) for sh, m in joint(H_ + Vector((.35, 0, 0)), (1, 0, 0), .8, 1.0)]
b.add2('leg', armor([[(1.8, 7.2, 1.0), (2.45, 7.3, 1.9), (2.2, 7.0, 3.0)], [(2.3, 6.0, -.4), (3.05, 6.0, 1.1), (2.5, 5.6, 2.9)], [(2.5, 4.9, -1.3), (3.0, 4.6, -.2), (2.55, 4.4, 1.3)], [(2.45, 3.9, -1.5), (2.7, 3.7, -1.1), (2.5, 3.8, -.4)]], (1.2, 5.5, .8), FIRE[1], BRA, .18, 6, 4, .12, seams=(('u', .62),), tone=lambda u, v: u > .62, col2=IVO))
[b.add2('shin', sh, m) for sh, m in joint(K_, (1, 0, 0), .55, .95)]; b.add2('shin', tube([K_, A_], [.42, .3], DARK, 7, 2)); b.add2('shin', greave(K_, A_, [.68, .66, .42], (.25, -1, 1), 95, (.05, .12), .14, .14, IVO, BRA, 4, 6, .1)); P_ = [K_ + Vector((0, -.35, -.25)), A_ + Vector((0, .5, -.5))]; b.add2('shin', tube(P_, [.13, .13], BRAL, 6, 1), 'c')
[b.add2('shin', sh, m) for sh, m in joint(A_, (1, 0, 0), .42, .8)]; b.add2('shin', tube([A_, F_], [.34, .3], DARK, 7, 2)); b.add2('shin', greave(A_, F_, [.52, .5, .5], (0, .6, -1), 80, (.1, .1), .12, .13, IVOL, BRA, 3, 4, .09))
for dx, dz, L in ((-.55, -1.5, 1.5), (.45, -1.7, 1.75)): q_ = F_ + Vector((dx * .4, -.12, -.1)); b.add2('shin', tube([q_, q_ + Vector((dx * .7, .1, dz * .55)), q_ + Vector((dx, -.12, dz))], [.32, .3, .22], DARK, 6, 4)); b.add2('shin', tube([q_ + Vector((dx * .9, 0, dz * .9)), q_ + Vector((dx * 1.2, .1, dz * 1.3)), q_ + Vector((dx * 1.4, -.36, dz * 1.75))], [.28, .24, .02], BRAL, 6, 4, 1, (1, 0, .1)), 'c')
[b.add2('shin', sh, m) for sh, m in blade([(1.4, .75, .1), (1.3, 1.45, -.6), (1.2, 1.75, -1.7), (1.15, .75, -2.5)], [.4, .6, .5, .02], .13, (-1, 0, 0), IVOL, BRAL, None, 8)]; b.add2('shin', tube([(1.75, .6, .1), (1.3, 1.2, -.7)], [.28, .24], DARK, 6, 1))
# the roses
adds(b, 'tail', vine([tuple(TL.pos(u) + Vector((math.sin(u * 16) * 1.15, math.cos(u * 16) * 1.15, 0))) for u in (.02, .1, .18, .26, .34, .42, .5)], .13, 15, 1.0, seed=3, off=(0, 6.6, 5)))
[b.add2('leg', x) for x in vine([(2.5, 7.2, 2.6), (3.15, 6.6, 1.4), (3.25, 5.6, .6), (3.0, 4.6, .6), (2.8, 4.2, -.6)], .11, 8, .85, seed=6, off=(1.4, 5.6, 1))]
adds(b, 'body', moss((.75, 8.0, -.8), (.5, 1, .1), 1.35, .32, 2, n=14, leaf=.5)); adds(b, 'body', moss((-1.0, 7.5, 1.7), (-.6, 1, 0), 1.2, .32, 5, n=12, leaf=.5)); adds(b, 'body', fern((-.7, 8.2, -.9), (-.5, 1, .1), 2.4, 6, 2)); adds(b, 'body', fern((.9, 7.7, 1.9), (.6, 1, .2), 1.9, 5, 4))
for sg, p, n, k in (('tail', (.9, 7.5, 4.2), (.7, 1, 0), 1.0), ('tail', (-.75, 7.75, 5.8), (-.6, 1, .2), .8), ('body', (1.1, 8.7, -.9), (.7, 1, -.5), 1.05), ('body', (1.5, 7.9, .6), (1, .8, 0), .8), ('body', (-1.5, 8.1, 1.4), (-1, .9, -.2), .95), ('body', (-.6, 8.9, -.2), (-.3, 1, -.4), .7)): adds(b, sg, flower(p, n, k, ROSEL if k > .85 else ROSE, seed=int(k * 30)))
for q in (1, -1): adds(b, 'legR' if q > 0 else 'legL', flower((q * 3.3, 6.3, 1.1), (q, .5, -.3), .85, (ROSE, ROSEL)[q > 0], seed=q + 3))
out['Briarclaw'] = b

# ------------------------------------------------------------------ Veilwing: glides over the canopy without a sound. A veil of wisteria hangs from its wings, and by the time you smell it, it is above you
v = Asset('Veilwing').seg('body', (0, 10, 0)).seg('tail', (0, 10, 4.6), 'body').seg('tailB', (0, 10.3, 9.6), 'tail').seg2('wing', (2.0, 10.2, 0), 'body').seg2('wingB', (7.4, 12.6, 1.0), 'wing').seg2('veil', (4.4, 10.6, 4.0), 'wing').seg2('veilB', (9.4, 12.2, 4.0), 'wingB').seg2('horn', (1.5, 9.9, -5.2), 'body')
BLU, BLUL = '#1478f0', '#60d0ff'; WIS = Green('#7040b8', '#cca4f8', (('#8050c8', '#d8b8fc'), ('#a078e0', '#ecd8ff'), ('#5c30a8', '#b088ec')), 1.2)
HULL = [[(0, 9.75, -6.3), (.9, 9.7, -6.2), (1.5, 9.4, -5.9), (1.1, 9.15, -5.9), (0, 9.1, -6.0)], [(0, 10.6, -4.6), (1.2, 10.45, -4.5), (2.1, 9.7, -4.3), (1.4, 8.8, -4.3), (0, 8.6, -4.4)], [(0, 11.6, -1.4), (1.2, 11.2, -1.4), (2.3, 10.1, -1.4), (1.5, 8.6, -1.4), (0, 8.2, -1.4)], [(0, 11.4, 2.0), (1.0, 11.0, 2.0), (1.9, 10.1, 2.0), (1.2, 9.0, 2.0), (0, 8.7, 2.0)], [(0, 10.5, 5.2), (.45, 10.3, 5.2), (.7, 10.0, 5.2), (.45, 9.6, 5.2), (0, 9.5, 5.2)]]
v.add('body', loft(HULL, [SEA[0], IVOD, DARK], lambda i, j: (2 if i == 0 and j < 3 else 1) if j >= 2 else 0, 3, 24, (2, 2), (1.35, 2.5)))
v.add('body', box((0, 9.46, -6.12), (2.1, .16, .5), BLUL), 'g') # the slot it breathes through
put(v, 'body', core((0, 8.75, -3.3), (0, -.62, -1), 1.05, BLU, BLUL, 16, 6, deep=.9))
v.add('body', armor([[(-.5, 10.35, -5.9), (0, 10.5, -6.1), (.5, 10.35, -5.9)], [(-1.35, 11.0, -3.6), (0, 11.7, -3.9), (1.35, 11.0, -3.6)], [(-1.2, 11.7, -.6), (0, 12.6, -.8), (1.2, 11.7, -.6)], [(-.35, 11.9, 2.6), (0, 12.3, 3.6), (.35, 11.9, 2.6)]], (0, 9.5, -1), IVOL, BRA, .2, 8, 4, .13, lin=True, seams=(('u', .4),), tone=lambda u, v: u > .4, col2=SEA[0]))
put(v, 'body', blade([(0, 11.6, .8), (0, 13.0, 2.6), (0, 14.2, 5.2)], [2.2, 1.6, .03], .2, (1, 0, 0), IVOL, BRAL, BLUL, 8))
for sh, mt in slit((1.18, 10.12, -5.62), rot(0, -30, 0) @ rot(22, 0, 0) @ rot(0, 0, 15), 1.25, .46, BLUL, .35, .3): both2(v, 'body', sh, mt)
for sh, mt in joint((1.6, 9.7, -5.0), (1, 0, 0), .55, .8): v.add2('horn', sh, mt)
for sh, mt in blade([(1.7, 9.7, -5.0), (2.5, 9.5, -6.8), (2.3, 8.6, -8.8), (1.2, 7.4, -9.8)], [1.1, 1.3, .9, .03], .2, (.4, 1, 0), IVOL, BRAL, BLU, 10): v.add2('horn', sh, mt)
LE = lambda u: catmull([(1.6, 10.3, -4.0), (4.6, 12.0, -3.2), (8.4, 13.4, -.8), (11.8, 13.2, 2.2), (14.2, 11.8, 5.6)], 40)[int(round(max(0, min(1, u)) * 40))]
TE = lambda u: catmull([(1.4, 9.6, 3.6), (4.2, 10.4, 5.0), (7.6, 11.5, 5.6), (11.0, 12.0, 6.0), (14.0, 11.5, 6.6)], 40)[int(round(max(0, min(1, u)) * 40))]
CUT = .525; SL = [0, .15, .3, .41, .525, .65, .775, .9]
for i, (a_, c_) in enumerate(zip(SL, SL[1:])):
    sg = 'wing' if c_ <= CUT + .01 else 'wingB'; g_a, g_c = a_ + .004, c_ + .012; m_ = (g_a + g_c) / 2; lift = Vector((0, .1 * (i % 2), 0)); rows = []
    for w in (0, .35, .7, 1.0):
        row = []
        for q, u in ((-1, g_a), (0, m_), (1, g_c)): p = LE(u).lerp(TE(u), w * (1.0 if q else 1.24 + .06 * (i % 2))) + lift + Vector((0, .55 * math.sin(math.pi * min(w, 1)) - (.35 if w == 1 and q == 0 else 0), 0)); row.append(p)
        rows.append(row)
    v.add2(sg, armor(rows, tuple((LE(m_) + TE(m_)) / 2 - Vector((0, 6, 0))), (SEA[0], SEA[1], IVO)[i % 3], BRA, .15, 5, 4, .11, _t('#0c2448', '#28588c')))
    if i: # light between the plates
        P_ = [LE(a_).lerp(TE(a_), w) + Vector((0, .4 * math.sin(math.pi * w) - .1, 0)) for w in (.06, .35, .65, .95)]; v.add2(sg, tube(P_, [.13, .16, .13, .05], BLUL if i % 2 else BLU, 4, 5, .8, V3), 'g')
for sg, a_, c_, r0, r1 in (('wing', 0, CUT, .62, .46), ('wingB', CUT, 1.0, .46, .08)): v.add2(sg, tube([LE(a_ + (c_ - a_) * k / 4) for k in range(5)], [r0, (r0 + r1) / 2, r1], DARK, 7, 7, 1, V3))
for a_, c_, sg in ((.0, .2, 'wing'), (.19, .37, 'wing'), (.36, .53, 'wing'), (.55, .74, 'wingB'), (.73, .9, 'wingB')): k = .85 - .55 * a_; v.add2(sg, greave(LE(a_), LE(c_), [k, k, k * .85], (-.35, .2, -1), 95, (.05, .16), .25, .15, IVO if a_ in (.19, .55) else SEA[1], BRA, 4, 4, .1))
for sh, mt in joint(LE(CUT), (.4, 0, -1), .72, .95): v.add2('wingB', sh, mt)
for sh, mt in blade([LE(.86), LE(.96) + Vector((.5, .2, .8)), LE(1) + Vector((2.0, -.6, 3.4))], [1.0, .9, .03], .14, (0, 1, 0), IVOL, BRAL, None, 6): v.add2('wingB', sh, mt)
def wist(p, L, r, seed): # a cluster of wisteria
    p = Vector(p); co = lathe([(.02, .05), (r * .8, -.05 * L), (r, -.25 * L), (r * .7, -.6 * L), (.03, -L)], WIS.base, 6, tuple(p), None, 70); return [co, leaves(co, 20 + int(L * 6), .5, WIS, seed, 0, (15, 50), .5)]
for i, (u, L) in enumerate(((.07, 3.4), (.17, 4.6), (.27, 5.4), (.37, 5.0), (.46, 4.2), (.6, 3.6), (.7, 3.0), (.8, 2.3))):
    sg = 'veil' if u < CUT else 'veilB'; p = LE(u).lerp(TE(u), .98); [v.add2(sg, x) for x in wist(p + Vector((0, .1, 0)), L * .82, .62 - .02 * i, 5 + i)]
for u in (.12, .33, .55, .75): sg = 'wing' if u < CUT else 'wingB'; nn = (TE(u) - LE(u)).cross(LE(u + .05) - LE(u - .05)).normalized(); nn = nn if nn.y > 0 else -nn; p = LE(u).lerp(TE(u), .45) + Vector((0, .82, 0)); [v.add2(sg, x) for x in moss(p, nn, 1.15 - .5 * u, .3, int(u * 50), n=9, leaf=.5)]; [v.add2(sg, x) for x in fern(p + Vector((.3, .2, .6)), (0, 1, .4), 1.9 - u, 4, int(u * 30), leaf=5)]
TV = Limb([(0, 10.1, 4.6), (0, 10.0, 7.4), (0, 10.4, 10.4), (0, 11.6, 14.0)], [.6, .42, .32, .2], (1, 0, 0)); v.add('tail', ribbed([tuple(TV.pos(u)) for u in (0, .25, .52)], [.52, .4, .3], DARK, 7, 7, (1, 0, 0))); v.add('tailB', ribbed([tuple(TV.pos(u)) for u in (.5, .75, 1)], [.3, .26, .18], DARK, 6, 7, (1, 0, 0)))
for sg, u, k in (('tail', .02, .86), ('tail', .2, .68), ('tail', .37, .58), ('tailB', .54, .5), ('tailB', .72, .42)): v.add(sg, greave(TV.pos(u), TV.pos(u + .17), [k, k * .9, k * .7], UP, 120, (.1, .5), .12, .12, SEA[0] if u in (.02, .37, .72) else IVO, BRA, 2, 6, .09))
put(v, 'tailB', blade([(0, 11.2, 13.2), (0, 12.2, 15.6), (0, 14.4, 18.2)], [.5, 1.5, .03], .2, (1, 0, 0), IVOL, BRAL, BLUL, 8, .5))
out['Veilwing'] = v

# ------------------------------------------------------------------ Ivory Fang: does not run after you. It waits where you are going to be. Irises have rooted in the joints of its neck
c = Asset('IvoryFang').seg('body', (0, 8.4, 1)).seg('head', (0, 9.4, -5.6), 'body').seg('jaw', (0, 8.5, -6.4), 'head').seg('tail', (0, 8.6, 6.6), 'body').seg('tailB', (0, 7.0, 10.4), 'tail').seg2('blade', (1.9, 9.8, -2.6), 'body')
VIO, VIOL = '#a020e8', '#cc60ff'; IRI, IRIL = pet('#6c30c0', '#b890ff'), pet('#9058d8', '#e0c8ff')
c.add('body', loft([[(0, 9.6, -5.0), (1.1, 9.3, -5.0), (1.7, 8.0, -5.1), (1.2, 6.4, -5.0), (0, 5.8, -4.8)], [(0, 11.0, -3.0), (1.6, 10.4, -3.0), (2.5, 8.4, -3.2), (1.6, 5.8, -3.2), (0, 5.1, -3.2)], [(0, 10.6, -.6), (1.5, 10.0, -.6), (2.2, 8.4, -.8), (1.4, 6.2, -.9), (0, 5.7, -1.0)], [(0, 9.9, 1.6), (1.1, 9.4, 1.6), (1.5, 8.3, 1.5), (1.0, 7.0, 1.3), (0, 6.7, 1.2)]], [VIOLET[0], IVOD, DARK], lambda i, j: 2 if j == 3 and i > 1 else 1 if j >= 2 else 0, 2, 26, (2, 2), (.62, 1.75)))
c.add('body', loft([[(0, 9.8, .6), (1.2, 9.4, .6), (1.75, 8.3, .6), (1.15, 6.9, .6), (0, 6.6, .6)], [(0, 9.5, 2.4), (1.0, 9.2, 2.4), (1.45, 8.3, 2.4), (1.0, 7.2, 2.4), (0, 7.0, 2.4)], [(0, 9.8, 4.2), (1.2, 9.4, 4.2), (1.7, 8.4, 4.2), (1.1, 7.1, 4.2), (0, 6.9, 4.2)]], [DARKL, DARK], lambda i, j: 1 if j > 1 else 0, 3, 24, (0, 0), (.33, .67, 1.0, 1.33, 1.67)))
c.add('body', loft([[(0, 10.0, 3.4), (1.3, 9.6, 3.3), (1.8, 8.3, 3.3), (1.2, 6.9, 3.4), (0, 6.7, 3.6)], [(0, 10.9, 5.2), (1.6, 10.3, 5.2), (2.2, 8.8, 5.2), (1.3, 7.0, 5.2), (0, 6.8, 5.2)], [(0, 9.6, 7.4), (.7, 9.3, 7.4), (1.0, 8.6, 7.4), (.7, 7.9, 7.2), (0, 7.8, 7.2)]], [IVO, DARK, VIOLET[0]], lambda i, j: 1 if j == 3 else 2 if j == 0 else 0, 2, 26, (1, 1)))
for q in (1, -1): [c.add('body', tube([(q * x, y, .2), (q * (x + .12), y - .5, 2.2), (q * x, y - .1, 4.4)], [.24, .2, .24], (DARKL, BRAL)[j], 6, 4), 'c') for j, (x, y) in enumerate(((1.62, 7.9), (1.75, 8.8)))]
for i in range(7): z = -.4 + i * .82; put(c, 'body', blade([(0, 9.6, z), (0, 10.7, z + .35), (0, 11.2 - .05 * i, z + 1.1)], [.8, .7, .03], .16, (1, 0, 0), IVOL, BRAL, None, 3))
for i, z in enumerate((.3, 1.75, 3.2)): c.add('body', greave((0, 8.5, z - .7), (0, 8.4, z + .8), [2.05 - .12 * i, 1.95 - .1 * i, 1.8 - .06 * i], UP, 104, (.1, .35), .14, .16, (VIOLET[1], VIOLET[0], IVO)[i], BRA, 3, 6, .12))
put(c, 'body', core((0, 7.3, -5.05), (0, -.12, -1), 1.05, VIO, VIOL, 16, 6))
# the shoulders: two blades that stand up like a second pair of ears
BR = [[(1.7, 6.9, -4.6), (2.9, 6.6, -3.9), (3.3, 6.7, -2.2), (2.9, 7.2, -.8)], [(1.7, 8.8, -5.0), (3.2, 8.7, -3.8), (3.65, 9.0, -1.8), (3.0, 9.4, -.1)], [(1.5, 10.6, -4.4), (2.8, 10.7, -3.0), (3.3, 10.9, -.8), (2.7, 11.0, 1.0)], [(1.7, 11.7, -2.0), (2.4, 11.9, -.8), (2.8, 12.0, .8), (2.5, 11.9, 2.0)], [(2.4, 12.6, 2.6), (2.5, 12.7, 3.0), (2.6, 12.7, 3.4), (2.55, 12.6, 3.8)]]
c.add2('blade', armor(BR, (.6, 8, -1.5), VIOLET[1], BRA, .24, 8, 5, .16, seams=(('u', .42),), tone=lambda u, v: u < .42, col2=IVOL)); c.add2('blade', trace(BR, (.6, 8, -1.5), [(.46, .5), (.56, .45), (.7, .45), (.88, .5)], .34, VIO, .3), 'g')
for y, z, L in ((10.6, .6, 2.6), (9.4, .2, 2.2)): [c.add2('blade', sh, mt) for sh, mt in blade([(2.9, y, z - .6), (3.3, y + .35, z + L * .5), (3.1, y + 1.0, z + L)], [1.0, .9, .03], .15, (1, .2, 0), IVOL, BRAL, None, 5)]
# head
H0 = Vector((0, 9.5, -6.6)); HR = [(-4.1, [(0, .2), (.42, .12), (.62, -.2), (.45, -.62), (0, -.7)]), (-3.3, [(0, .55), (.62, .48), (1.12, -.05), (1.2, -.8), (0, -.85)]), (-2.0, [(0, .95), (.7, .85), (1.35, .1), (1.5, -.9), (0, -.9)]), (-.8, [(0, 1.75), (1.15, 1.6), (1.95, .5), (2.1, -.8), (0, -.9)]), (.6, [(0, 2.25), (1.5, 1.95), (2.45, .7), (2.2, -.9), (0, -.9)]), (2.0, [(0, 1.8), (1.2, 1.5), (1.9, .5), (1.5, -.9), (0, -.9)])]
c.add('head', loft([[tuple(H0 + Vector((x, y, z))) for x, y in r] for z, r in HR], [IVO, IVOD, DARK], lambda i, j: 2 if j == 3 else 1 if j == 2 and i > 1 else 0, 2, 24, (2, 2), (.55,))); S = lambda sh, mt='m': both2(c, 'head', sh, mt); SS = lambda L: [both2(c, 'head', sh, mt) for sh, mt in L]; W = lambda x, y, z: tuple(H0 + Vector((x, y, z)))
c.add('head', armor([[W(-.35, .5, -4.0), W(0, .62, -4.15), W(.35, .5, -4.0)], [W(-.75, 1.05, -2.2), W(0, 1.4, -2.3), W(.75, 1.05, -2.2)], [W(-1.25, 1.9, -.6), W(0, 2.5, -.8), W(1.25, 1.9, -.6)], [W(-.8, 2.5, 1.6), W(0, 3.2, 2.6), W(.8, 2.5, 1.6)]], W(0, -1, -1), IVOL, BRA, .16, 7, 4, .11, lin=True)) # the mask
S(armor([[W(.6, .75, -2.4), W(1.3, .42, -2.1)], [W(1.2, 1.75, -.9), W(2.35, 1.35, -.5)], [W(1.7, 2.5, 1.2), W(2.9, 1.7, 1.5)]], W(0, -.5, 0), VIOLET[0], BRA, .18, 5, 2, .11))
SS(slit(W(1.42, .56, -1.75), rot(0, -36, 0) @ rot(0, 0, 17), 1.35, .5, VIOL, .35, .3)); S(ball(W(.3, .08, -4.16), (.17, .13, .1), INK, None, 1)); c.add('head', plate([(-.36, .2), (.36, .2), (.12, -.14), (-.12, -.14)], .2, DARKD, None, W(0, .06, -4.12)))
for i, (y, z, a, L) in enumerate(((.35, .7, 14, 3.2), (-.25, .3, -8, 2.9), (-.75, -.2, -30, 2.3))): r = math.radians(a); SS(blade([W(1.9, y, z), W(2.9, y + math.sin(r) * L * .5, z + L * .42), W(3.0 + .2 * i, y + math.sin(r) * L, z + L * .95)], [.95, .95, .03], .14, (1, .1, -.6), (IVOL, VIOLET[1], IVOL)[i], BRAL, None, 6))
SS(blade([W(1.5, 1.8, .4), W(2.3, 2.6, 1.6), W(2.7, 2.9, 3.6)], [1.2, 1.1, .03], .16, (.5, .7, -.5), VIOLET[1], BRAL, VIO, 7, .5)) # ears, laid back
SS(blade([W(1.0, -.4, -3.1), W(1.22, -1.9, -3.55), W(1.3, -3.7, -3.3), W(1.22, -5.6, -2.3)], [.72, .78, .55, .02], .22, (1, 0, 0), IVOL, BRAL, VIO, 11, .6)); SS([(ring(.5, .16, BRAL, W(1.02, -.72, -3.18), rot(12, 0, 4), 10, 4), 'c')]) # and what it is named after
for x, z in ((.34, -3.9), (1.25, -2.3), (1.3, -1.6)): S(lathe([(.13, .1), (.1, -.25), (.01, -.62)], IVOL, 4, W(x, -.82, z), None, 20))
JR = [(-3.5, [(0, -1.35), (.45, -1.25), (.55, -1.6), (0, -1.8)]), (-2.2, [(0, -1.25), (.72, -1.1), (.85, -1.7), (0, -2.0)]), (.3, [(0, -.9), (1.7, -.7), (1.6, -1.7), (0, -2.0)])]; c.add('jaw', loft([[W(x, y, z) for x, y in r] for z, r in JR], [IVOD, DARK], lambda i, j: 1 if j == 0 else 0, 2, 24)); [both2(c, 'jaw', lathe([(.14, -.1), (.1, .4), (.01, .95 * k)], IVOL, 4, W(x, -1.3, z), None, 20)) for x, z, k in ((.4, -3.2, 1), (.6, -2.4, .6))]; c.add('jaw', ball(W(0, -1.1, -1.5), (.6, .18, 1.3), VIO, None, 1), 'g')
c.add('body', ribbed([(0, 9.0, -3.8), (0, 9.3, -5.0), (0, 9.4, -5.9)], [1.6, 1.45, 1.3], DARK, 4))
# tail
_out = lambda v: v if v.y > 0 else -v
TC = Limb([(0, 8.7, 6.6), (0, 7.4, 8.8), (0, 6.6, 11.2), (0, 7.4, 13.6), (0, 9.2, 15.0)], [.6, .5, .42, .34, .2], (1, 0, 0)); c.add('tail', ribbed([tuple(TC.pos(u)) for u in (0, .22, .46)], [.5, .42, .36], DARK, 7, 7, (1, 0, 0))); c.add('tailB', ribbed([tuple(TC.pos(u)) for u in (.44, .7, .95)], [.36, .3, .2], DARK, 7, 7, (1, 0, 0)))
for sg, u, k in (('tail', .02, .82), ('tail', .16, .72), ('tail', .3, .64), ('tailB', .46, .58), ('tailB', .6, .5), ('tailB', .74, .42)): c.add(sg, greave(TC.pos(u), TC.pos(u + .13), [k, k * .95, k * .75], _out(TC.frame(u)[1]), 125, (.1, .4), .12, .12, VIOLET[0] if u in (.02, .3, .6) else IVO, BRA, 2, 6, .09))
put(c, 'tailB', blade([TC.pos(.9), TC.pos(1) + Vector((0, .8, .3)), (0, 12.6, 14.2)], [.5, 1.25, .03], .18, (1, 0, 0), IVOL, BRAL, VIO, 8))
# legs
for f, h, k, a_, t_, s_ in (('F', (2.55, 8.0, -2.7), (2.95, 4.9, -1.0), (2.75, 1.5, -3.0), -3.6, 1.0), ('B', (1.75, 8.4, 5.0), (2.5, 5.1, 2.6), (2.3, 2.7, 6.4), 4.9, .95)):
    h, k, a_ = Vector(h), Vector(k), Vector(a_); c.seg2('leg' + f, tuple(h)).seg2('shin' + f, tuple(k), 'leg' + f); A2 = lambda sg, L, f=f: [c.add2(sg + f, sh, mt) for sh, mt in L]
    c.add2('leg' + f, tube([h, h.lerp(k, .5) + Vector((.1, 0, .1)), k], [1.2, 1.0, .6], DARK, 9, 4)); A2('leg', joint(k, (1, 0, 0), .66 * s_, 1.15)); A2('shin', [(tube([k, a_], [.55, .42], DARK, 8, 2), 'm')])
    if f == 'F': c.add2('legF', greave(h + Vector((.1, -.6, 0)), k + Vector((0, .3, 0)), [1.35, 1.25, .85], (.8, 0, -.6), 95, (.0, .16), .12, .16, VIOLET[0], BRA, 4, 6, .12)); c.add2('shinF', greave(k, a_ + Vector((0, .2, 0)), [.85, .9, .7], (.1, 0, -1), 105, (.22, .08), .2, .16, IVOL, BRA, 5, 6, .12)); A2('shin', blade([k + Vector((.1, -.5, .5)), k + Vector((.2, .2, 1.6)), k + Vector((.3, 1.4, 2.6))], [.8, .8, .03], .13, (1, 0, 0), IVOL, BRAL, None, 6))
    else:
        c.add2('legB', armor([[(1.4, 10.8, 3.6), (2.5, 10.7, 5.2), (1.7, 10.1, 7.2)], [(2.2, 8.4, 2.2), (3.6, 8.2, 4.4), (2.6, 7.4, 7.0)], [(2.6, 6.2, 2.0), (3.35, 5.8, 3.3), (2.8, 5.5, 4.7)], [(2.7, 4.8, 2.0), (3.1, 4.6, 2.6), (2.85, 4.7, 3.4)]], (1, 7, 4.4), VIOLET[1], BRA, .22, 7, 4, .14, seams=(('u', .56),), tone=lambda u, v: u > .56, col2=IVO)); c.add2('shinB', greave(k, a_, [.78, .74, .5], (.2, -1, .9), 100, (.05, .1), .14, .14, IVO, BRA, 4, 6, .1)); A2('shin', joint(a_, (1, 0, 0), .52, 1.0)); FT = Vector((2.35, .8, t_)); c.add2('shinB', tube([a_, FT], [.46, .5], DARK, 7, 2)); c.add2('shinB', greave(a_, FT, [.62, .64, .66], (.1, .5, -1), 90, (.1, 0), .14, .14, IVOL, BRA, 3, 4, .1))
    x = a_.x; c.add2('shin' + f, blob([ball((x, .6, t_ - .1), (1.05, .58, 1.2), DARK)], .25, 120, 1)); c.add2('shin' + f, armor([[(x - .95, .8, t_ + .95), (x, 1.5, t_ + 1.1), (x + .95, .8, t_ + .95)], [(x - 1.2, .75, t_ - .7), (x, 1.5, t_ - .8), (x + 1.2, .75, t_ - .7)], [(x - 1.0, .55, t_ - 1.4), (x, .85, t_ - 1.75), (x + 1.0, .55, t_ - 1.4)]], (x, 0, t_), IVO, BRA, .14, 4, 4, .1))
    for dx in (-.8, 0, .8): c.add2('shin' + f, tube([(x + dx, .5, t_ - 1.1), (x + dx * 1.15, .62, t_ - 1.9), (x + dx * 1.2, .08, t_ - 2.6 + .2 * abs(dx))], [.3, .28, .02], BRAL, 5, 4, 1, (1, 0, .1)), 'c')
# what grew there while it waited
q = random.Random(4)
for i in range(9):
    a = math.radians(-78 + 156 * i / 8); z = -3.9 - .5 * math.cos(a); p = Vector((math.sin(a) * 1.75, 9.0 + math.cos(a) * 1.75, z)); d = Vector((math.sin(a), math.cos(a), .35)); L = q.uniform(1.5, 2.3); adds(c, 'body', [frond(p, d, L * 1.5, .16, .15, 2, FERN), tube([p, p + d.normalized() * L], [.07, .06], FERNB, 4, 1)]); adds(c, 'body', flower(p + d.normalized() * L, (d.x, d.y, d.z - 1.1), q.uniform(.62, .85), (IRI, IRIL)[i % 2], YOLK, 5, .5, i, True))
adds(c, 'body', moss((.6, 10.75, -1.8), (.3, 1, .15), 1.9, .3, 2, n=14, leaf=.5)); adds(c, 'body', moss((-.7, 10.5, 4.6), (-.3, 1, 0), 1.7, .3, 3, n=12, leaf=.5)); adds(c, 'body', fern((-.6, 10.8, -1.3), (-.2, 1, .3), 3.0, 6, 2)); adds(c, 'body', fern((.7, 10.7, 5.0), (.3, 1, .4), 2.6, 5, 3)); [adds(c, 'body', flower(p, n, k, col)) for p, n, k, col in (((-.8, 11.3, 4.1), (-.4, 1, -.5), .75, IRIL), ((.5, 11.4, 5.0), (.4, 1, .2), .6, IRI))]
for x in vine([(3.3, 7.2, -1.2), (3.9, 8.6, -2.2), (3.7, 9.8, -2.6), (3.4, 10.8, -1.4), (3.2, 11.6, 0)], .1, 8, .8, seed=8, off=(1, 9, -1.5)): c.add('bladeR', x)
adds(c, 'bladeL', moss((-2.6, 11.6, -.6), (-.6, 1, 0), .9, .3, 6, n=9, leaf=.45))
out['IvoryFang'] = c

if 'try' in sys.argv:
    for nm in [n for n in sys.argv[sys.argv.index('try') + 1:] if n in out]: view(nm, out[nm], dict(Briarclaw=12, Veilwing=16, IvoryFang=14)[nm])
    sys.exit()
finish(out, dict(Briarclaw=13, Veilwing=18, IvoryFang=17), sys.argv, BG)
