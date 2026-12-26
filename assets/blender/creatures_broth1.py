"""Simmerwater's first three.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_broth1.py [-- look back Potsnapper]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from broth_kit import *
from broth_kit import _t
out = {}

# ------------------------------------------------------------------ Potsnapper: a dumpling that opens and shuts like a clam. Something is in there, and it is hot
b = Asset('Potsnapper').seg('body', (0, .4, 1.6)).seg('low', (0, 2.6, 2.9), 'body').seg('top', (0, 3.0, 2.9), 'body').seg('fill', (0, 2.6, .6), 'low').seg('tongue', (0, 3.2, -.4), 'fill').seg('steam', (0, 5.6, -1.2))
PL = 11
OPEN = rot(27, 0, 0); HINGE = Vector((0, 3.0, 2.9))
def half(sgn, H, y0):
    """One half of the skin: inside and outside, from the hinge at the back to a pleated lip that stands out flat."""
    def pt(th, s, inner):
        x0, z0, x1, z1 = 4.3 * math.cos(th), 2.9, 6.3 * math.cos(th), 2.1 - 6.6 * math.sin(th) ** .8; k = smooth(.5, 1, s); w = math.cos(th * PL * 2)
        if s <= .84: u = s / .84; y = H * math.sin(u * math.pi) ** .62 * math.sin(th) ** .62 * (1 - .13 * w * k)
        else: y = 0
        y += (.34 if s > .84 else 0) * w * smooth(.8, 1, s) + (s > .84) * .16; g = 1 - (.32 if inner and s < .8 else 0); f = 1 + .05 * w * k
        v = Vector(((x0 + (x1 - x0) * s) * f, y0 + sgn * (y * g - (.0 if inner else -.14)), z0 + (z1 - z0) * s)); return HINGE + OPEN @ (v - HINGE) if sgn > 0 else v
    ths = [math.radians(3 + 174 * i / 44) for i in range(45)]; S_ = (0, .1, .26, .44, .62, .76, .85, .93, 1)
    def c(p, n):
        if sgn > 0: p = HINGE + OPEN.transposed() @ (Vector(p) - HINGE)
        th = math.atan2(max(.001, 2.5 - p[2]) / 6.6, p[0] / 6.3); w = math.cos(th * PL * 2); r = math.hypot(p[0] / 6.3, (2.5 - p[2]) / 6.6); k = smooth(.5, .92, r); q = mix(DOUGH(p, n), rgb('#c8875c'), .8 * k * (.5 - .5 * w)); q = mix(q, rgb('#ffe9b8'), .5 * smooth(.95, 1.05, r))
        return mix(q, SEAR(p, n), smooth(2.3, 1.1, p[1] + .22 * math.sin(p[0] * 2.1 + p[2] * 1.4)) * (sgn < 0))
    rows = [[pt(t, s, False) for t in ths] for s in S_] + [[pt(t, s, True) for t in ths] for s in reversed(S_)]
    M_ = (0, 3 + sgn, -1); return [grid(rows[:len(S_)], c, 60, around=M_), grid(rows[len(S_):], INSIDE, 60, around=M_, inside=True), grid([rows[len(S_) - 1], rows[len(S_)]], DOUGH, 60, around=M_)]
adds(b, 'low', half(-1, 2.5, 3.0)); adds(b, 'top', half(1, 3.9, 3.0)); b.add('body', tube([(-3.4, 3.0, 2.7), (0, 3.0, 2.8), (3.4, 3.0, 2.7)], [.1, .42, .1], DOUGH2, 7, 8))
MEAT = lambda p, n: mix(_t('#a8502c', '#f0a468')(p, n), rgb('#6cc044'), .85 * smooth(.72, .84, math.sin(p[0] * 3.7 + 1.3 * math.sin(p[2] * 3.1)) * math.cos(p[2] * 3.3)))
b.add('fill', blob([ball((0, 2.7, .2), (3.3, 1.2, 2.3), MEAT), ball((-1.7, 3.0, -.4), (1.4, .9, 1.3), MEAT), ball((1.8, 3.0, -.2), (1.4, .9, 1.4), MEAT)], .2, 420, 2)); [adds(b, 'fill', onion((x, y, z), .5, rot(rx, 0, rz), 8)) for x, y, z, rx, rz in ((-2.3, 3.9, -1.0, -24, 12), (2.4, 3.85, -.9, -20, -16))]
# the tongue is a prawn
b.add('fill', ball((0, 3.6, 1.7), (3.4, 1.5, .5), '#e0660c', None, 2), 'g'); TP = [(0, 3.3, .2), (0, 4.4, -1.8), (0, 4.1, -4.2), (0, 2.6, -5.8)]; b.add('tongue', tube(TP, [.9, 1.0, .85, .3], lambda p, n: mix(PRAWN(p, n), rgb('#ffeedd'), .7 * smooth(.1, .75, math.sin(p[2] * 4.6 + p[1] * 1.6))), 9, 13, .78, (1, 0, 0))); [b.add('tongue', plate([(0, 0), (q * 1.1, -.9), (q * .8, -2.0), (0, -1.3)][::q], .2, CHILLI, rot(34, 0, 0), (0, 3.0, -5.6), .3)) for q in (1, -1)]
for x, z, h, l in ((-2.3, -3.6, 4.0, -.5), (2.2, -3.8, 4.6, .5)): b.add('steam', wisp((x, 6.4, z), h, .5, l, .32, 9, .3 * x))
out['Potsnapper'] = b

# ------------------------------------------------------------------ Chopstick Insect: legs from three different restaurants, and somebody's order on its back
b = Asset('ChopstickInsect').seg('body', (0, 7.6, 0)).seg('head', (0, 8.7, -5.0), 'body').seg2('feel', (.4, 9.6, -6.5), 'head').seg2('jaw', (.7, 8.1, -6.4), 'head').seg('order', (0, 8.4, 2.0), 'body').seg('tail', (0, 7.7, 5.4), 'body')
for F_, z, kx, kz, fx, fz, col in (('A', -3.4, 4.2, -6.6, 7.0, -8.6, LACR), ('B', -.4, 5.0, -.6, 8.4, -.6, TEALW), ('C', 3.0, 4.2, 6.2, 7.2, 8.8, LACR)):
    b.seg2('leg' + F_, (.7, 7.7, z)); hip, knee, foot = Vector((.6, 7.6, z)), Vector((kx, 11.6 - (F_ == 'B') * .5, kz)), Vector((fx, 0, fz))
    for s in [pole(tuple(knee), tuple(hip), .4, BAMB, 5, .8)] + chopstick(tuple(knee + (knee - foot) * .1), tuple(foot), .46, col, GOLDM, 6) + [ring(.6, .2, CLOTHW, tuple(knee), turn_to(knee - foot) @ rot(18, 0, 0), 8, 4), ball(tuple(knee), .62, WOODD, sub=1)]: b.add2('leg' + F_, s)
b.add('body', tube([(0, 8.5, -5.2), (0, 7.8, -2), (0, 7.4, 1.4), (0, 7.8, 5.6)], [.72, .95, 1.05, .8], lambda p, n: GOLDM(p, n) if math.sin(p[2] * 2.2) > .86 else LACB(p, n), 8, 13, .9, UP))
b.add('tail', tube([(0, 7.7, 5.2), (0, 8.3, 8.2), (0, 9.9, 11.0)], [.82, .6, .1], lambda p, n: GOLDM(p, n) if math.sin(p[2] * 2.2) > .86 else LACB(p, n), 7, 7, .9, UP))
b.add('head', blob([ball((0, 8.9, -5.7), (.95, .86, 1.15), LACB), ball((0, 8.5, -6.5), (.66, .56, .6), LACB)], .12, 260, 2)); [b.add('head', ball((q * .92, 9.4, -6.0), (.72, .78, .8), lambda p, n: mix(_t('#4c9a1c', '#c8f060')(p, n), rgb('#3c8018'), .5 * smooth(.3, .9, math.sin(p[1] * 7) * math.sin(p[2] * 7))), None, 2)) for q in (1, -1)]; [b.add('head', ball((q * 1.24, 9.74, -6.5), .17, '#ffffff', sub=1), 'g') for q in (1, -1)]
b.add2('feel', tube([(.4, 9.5, -6.5), (1.3, 12.2, -8.6), (3.0, 13.0, -11.0), (4.6, 11.6, -12.6)], [.12, .09, .07, .1], SCAL, 4, 10)); b.add2('feel', ball((4.6, 11.6, -12.6), .26, SCALW, sub=1))
for s in chopstick((1.5, 8.3, -5.8), (.22, 6.9, -11.4), .3, LACR, GOLDM, 5): b.add2('jaw', s)
adds(b, 'order', nigiri((0, 8.3, 1.7), 4.5)); b.add('order', lathe([(.02, 0), (.62, .02), (.5, .5), (.02, .72)], _t('#5a9a2c', '#c4ea74'), 8, (.1, 12.7, -1.7), None, 40))
[b.add('order', ball((x, y, z), (.17, .17, .17), CHILLY, sub=1)) for x, y, z in ((.8, 12.6, 3.6), (-.5, 12.64, 4.0), (.2, 12.7, 3.1), (-.9, 12.58, 2.9))]
out['ChopstickInsect'] = b

# ------------------------------------------------------------------ Sunny Side Up: a fried egg that went for a swim and never came back. There is a jellyfish that looks like this
b = Asset('SunnySideUp').seg('bell', (0, 14.2, 0)).seg('yolk', (0, 14.6, 0), 'bell').seg('chive', (0, 15, 0), 'bell').seg('sparks', (0, 11, 0))
LB = 7
def white(p, n): r = math.hypot(p[0], p[2]); c = mix(EGGW(p, n), rgb('#ffdf9c'), .5 * smooth(3.6, 6.6, r)); return mix(c, _t('#a8501c', '#f0a84c')(p, n), smooth(7.5, 8.4, r + .34 * math.sin(math.atan2(p[2], p[0]) * 23)))
b.add('bell', lathe([(4.9, 13.0), (5.1, 13.45), (4.5, 14.25), (3.4, 14.8), (2.6, 14.9), (.02, 14.7)], white, 24, hard=70)); b.add('bell', lathe([(.02, 13.7), (3.0, 13.4), (4.9, 13.0)], _t('#e8b890', '#fff0dc', .2), 20, hard=70))
def yc(p, n): return mix(YOLK(p, n), rgb('#fff0a0'), .8 * smooth(.62, .96, n[1] * .74 - n[2] * .5 + n[0] * .32))
b.add('yolk', lathe([(3.3, 14.5), (3.45, 15.1), (3.15, 16.2), (2.3, 17.1), (1.2, 17.55), (.02, 17.7)], yc, 20, hard=80)); b.add('yolk', ball((-1.3, 16.9, -1.7), (.8, .3, .46), '#ffffff', rot(-38, 32, 0), 1), 'g'); b.add('yolk', ring(3.42, .24, '#e87c08', (0, 14.86, 0), None, 22, 4), 'g')
for i in range(LB): # the edge of the egg swims
    a = i / LB * math.tau; d = Vector((math.sin(a), 0, -math.cos(a))); s = Vector((-d.z, 0, d.x)); nm = 'rim' + 'ABCDEFG'[i]; b.seg(nm, tuple(d * 4.5 + Vector((0, 13.5, 0))), 'bell'); L = (8.3, 7.4, 8.8, 7.7, 8.6, 7.3, 8.1)[i]
    top, low = [], []
    for j in range(7):
        u = j / 6; r = 4.1 + (L - 4.1) * u; w = (1.0 + .55 * u - 1.05 * max(0, u - .62) ** 1.3 * 2.0) * 2.35; row, rowl = [], []
        for k in range(9): v = k / 4 - 1; rr = r - .9 * (abs(v) ** 2.5) * u; y = 13.65 - 1.9 * u ** 1.7 + .2 * math.sin(v * 5 + i) * u; p = d * rr + s * v * w + Vector((0, y, 0)); row.append(p); rowl.append(p - Vector((0, .5 * (1 - .6 * u), 0)))
        top.append(row); low.append(rowl)
    b.add(nm, grid(top, white, 70, UP)); b.add(nm, grid(low, _t('#dca880', '#ffeeda', .2), 70, (0, -1, 0))); b.add(nm, grid([[t[-1] for t in top], [t[-1] for t in low]], EGGW, to=tuple(s))); b.add(nm, grid([[t[0] for t in top], [t[0] for t in low]], EGGW, to=tuple(-s))); b.add(nm, grid([top[-1], low[-1]], _t('#a8501c', '#f0a84c'), to=tuple(d)))
def bacon(P, w0, seed): # a rasher, waving. Wide in x and folded back and forth
    C = catmull(P, 18); fr, bk = [], []
    for i, p in enumerate(C): u = i / 18; w = w0 * (1 - .35 * u) * (1 if i else .7); z = .55 * math.sin(i * 1.25 + seed); row = [p + Vector((x * w, .3 * math.sin(i * 1.25 + seed + x), z * (1 if x > 0 else -.5) + .3 * x)) for x in (-1, -.55, -.1, .35, 1)]; fr.append([q + Vector((0, 0, -.08)) for q in row]); bk.append([q + Vector((0, 0, .08)) for q in row])
    return fr, bk
def bac(x0, w):
    def f(p, n): u = (p[0] - x0) / w; return mix(_t('#ffc49c', '#fff0d8', .3)(p, n), _t('#a81c1c', '#f0603c')(p, n), smooth(-.1, .25, abs(math.sin(u * 3.0 + .5 + .35 * math.sin(p[1] * 1.1))) - .42))
    return f
for i, (x, z, a) in enumerate(((-1.5, -.7, 0), (1.5, -.3, 2), (0, 1.3, 4))):
    P = [(x, 13.6, z), (x * 1.2, 10.8, z), (x * 1.0 + .3, 7.4, z + .3), (x * 1.3, 3.4, z)]; fr, bk = bacon(P, 1.15, a)
    for k, (i0, i1) in enumerate(((0, 6), (6, 12), (12, 18))): nm = f'bac{"ABC"[i]}{k + 1}'; b.seg(nm, tuple(catmull(P, 18)[i0]), f'bac{"ABC"[i]}{k}' if k else 'bell'); b.add(nm, grid(fr[i0:i1 + 1], bac(x * 1.1, 1.0), 70, (0, 0, -1))); b.add(nm, grid(bk[i0:i1 + 1], bac(x * 1.1, 1.0), 70, V3))
for g in range(6): # threads of noodle round them
    a = (g + .5) / 6 * math.tau; d = Vector((math.sin(a), 0, -math.cos(a))); s = Vector((-d.z, 0, d.x)); L = (12.4, 10.6, 12.0, 11.2, 12.8, 10.4)[g]
    for k in range(2): b.seg(f'thr{"ABCDEF"[g]}{k + 1}', tuple(d * 4.2 + Vector((0, 13.3 - L * .5 * k, 0))), f'thr{"ABCDEF"[g]}1' if k else 'bell')
    for j in (-1, 0, 1): o = d * (4.2 + .25 * j) + s * j * .85; P = catmull([tuple(o + Vector((0, 13.4, 0))), tuple(o + d * .5 + s * .3 * j + Vector((0, 13.4 - L * .33, 0))), tuple(o - d * .3 + Vector((0, 13.4 - L * .68 + j * .3, 0))), tuple(o + d * .3 - s * .3 + Vector((0, 13.4 - L * (.96 - .1 * abs(j)), 0)))], 12); b.add(f'thr{"ABCDEF"[g]}1', tube(P[:7], [.15, .14], NOOD, 4, 6, 1, V3)); b.add(f'thr{"ABCDEF"[g]}2', tube(P[6:], [.14, .11, .05], NOOD, 4, 6, 1, V3))
for i in range(9): a = i * 2.4; r = 3.9 + .5 * (i % 3); p = Vector((math.cos(a) * r, 14.72 - .32 * (i % 3), math.sin(a) * r)); b.add('chive', box(tuple(p), (.26, .2, .8), SCAL, rot(0, 50 * i, 0)))
for i in range(5): a = i / 5 * math.tau; b.add('sparks', ball((math.cos(a) * 8.4, 11 + 2.4 * math.sin(i * 2.2), math.sin(a) * 8.4), .2 + .06 * (i % 2), '#ffb43c', sub=1), 'g')
out['SunnySideUp'] = b
finish(out, dict(Potsnapper=9.5, ChopstickInsect=14, SunnySideUp=18), sys.argv, (.62, .44, .40))
