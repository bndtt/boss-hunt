"""What everything in Pumpkin Hollow is made of: pumpkins and their faces, crooked timber, candles, witches' hats, bats. Use after `from kit import *`."""
from kit import *
def _t(lo, hi, k=.4, z=.12): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .52 + k * n[1] - z * n[2])
def grain(lo, hi, f=1.1): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .5 + .34 * n[1] - .12 * n[2] + .09 * math.sin(p[1] * f + p[0] * .7 * f + 1.3 * math.sin(p[2] * f)))
PUMP = _t('#9a3206', '#ffa23c'); PUMPR = _t('#8a2408', '#f87a30'); GHOSTP = _t('#9a94b0', '#fbf8ff'); STEMG = _t('#3a5418', '#a4c848'); PURP = _t('#2e1650', '#9a68dc'); NIGHTC = _t('#140e22', '#4e4070'); BONEH = _t('#a89a90', '#fff8e6'); WOODH = grain('#2e1a20', '#9a7068'); WOODL = grain('#5a3424', '#d0966a'); ROOFH = _t('#2a1644', '#7e58c0'); WALLH = grain('#5e4a60', '#c8a8b0', .5); SLIMEC = _t('#2e7a18', '#b8f84c'); IRONH = _t('#15111d', '#5a5270'); FALL = _t('#8a3008', '#ffb048'); FALLR = _t('#7a1818', '#f06a48'); STONEH = _t('#4a4660', '#a8a2c4'); REDH = _t('#7a1024', '#f04858'); BLACKH = _t('#0e0a16', '#423a58'); GOLDH = _t('#a4601a', '#ffd868'); MINTH = _t('#2a7a6c', '#a0f0d8'); PINKH = _t('#b0406c', '#ffb0d0')
# neon turns pale: these are two steps darker than they should look
FLAME, FLAME2, GOO, MOONH, DARKH = '#e06a08', '#e88a14', '#5ed01c', '#e8b860', '#1a1020'
CANDY = (PUMP, PURP, SLIMEC, REDH, GHOSTP, PINKH)
V3 = (0, 0, 1)
def turn_to(d, up=(0, 0, 1)):
    d = Vector(d).normalized(); s = d.cross(Vector(up))
    if s.length < 1e-3: s = d.cross(Vector((1, 0, 0)))
    s.normalize(); return Matrix((s, d, s.cross(d))).transposed()
def gourd(at, r, color=PUMP, m=None, flat=.8, ribs=8, fine=2, stem=True, rows=8, hard=60):
    """A ribbed pumpkin, its middle at `at`."""
    at, m = Vector(at), m or Matrix.Identity(3); pr = [(max(.02, math.cos(a) ** .8 * r), math.sin(a) * r * flat - (.12 * r if abs(a) > 1.5 else 0) * (1 if a > 0 else -1)) for a in [-math.pi / 2 + i / rows * math.pi for i in range(rows + 1)]]; out = [lathe(pr, color, ribs * fine, tuple(at), m, hard, lambda a, h: 1 + .11 * abs(math.cos(a * ribs / 2)) - .07)]
    if stem: P = [at + m @ Vector(v) * r for v in ((0, flat * .8, 0), (.02, flat * 1.08, .02), (.16, flat * 1.34, .06))]; out.append(tube(P, [.17 * r, .11 * r, .13 * r], STEMG, 6, 3, 1, tuple(m @ Vector((0, 0, 1)))))
    return out
GRIN = [(-.62, .1), (-.4, -.06), (-.26, .04), (-.12, -.12), (.12, -.12), (.26, .04), (.4, -.06), (.62, .1), (.5, -.26), (.3, -.36), (.18, -.24), (0, -.42), (-.18, -.24), (-.3, -.36), (-.5, -.26)]
FROWN = [(-.6, -.3), (-.42, -.1), (-.28, -.2), (-.14, -.02), (.14, -.02), (.28, -.2), (.42, -.1), (.6, -.3), (.44, -.36), (.26, -.38), (.14, -.24), (-.14, -.24), (-.26, -.38), (-.44, -.36)]
OOH = [(math.cos(a) * .24, -.18 + math.sin(a) * .22) for a in [i / 8 * math.tau for i in range(8)]]
def face(at, r, m=None, flat=.8, mood='grin', color=FLAME2, ribs=8, lift=1.0):
    """The cut-out face of a pumpkin of that size, looking along m's -z; glowing, for material g."""
    at, m = Vector(at), m or Matrix.Identity(3)
    def on(x, y): # lies on the pumpkin's skin
        y1 = max(-.92, min(.92, y / flat)); w = math.cos(math.asin(y1)) ** .8; x1 = max(-.96, min(.96, x / max(.2, w))); return at + m @ Vector((x, y, -w * math.sqrt(1 - x1 * x1) * 1.03 * lift)) * r
    def cut(o):
        sh = bmesh.new(); sh.faces.new([sh.verts.new((x, y, 0)) for x, y in o]); bmesh.ops.triangulate(sh, faces=sh.faces)
        for _ in range(2):
            L = [e for e in sh.edges if e.calc_length() > .3]
            if L: bmesh.ops.subdivide_edges(sh, edges=L, cuts=1); bmesh.ops.triangulate(sh, faces=sh.faces)
        for v in sh.verts: v.co = B(on(v.co.x, v.co.y))
        sh.normal_update(); mid = B(at)
        for f in sh.faces:
            if (f.calc_center_median() - mid).dot(f.normal) < 0: f.normal_flip()
        return Shape(sh, color, 60)
    ey = [(-.5, .3), (-.16, .12), (-.2, .44)] if mood in ('grin', 'mean') else [(-.46, .14), (-.18, .16), (-.3, .46)] if mood == 'sad' else [(-.32 + math.cos(a) * .15, .26 + math.sin(a) * .17) for a in [i / 7 * math.tau for i in range(7)]]
    return [cut(ey), cut([(-x, y) for x, y in ey]), cut([(-.07, .02), (.07, .02), (0, .16)]), cut(GRIN if mood in ('grin', 'mean') else FROWN if mood == 'sad' else OOH)]
def jack(at, r, m=None, mood='grin', color=PUMP, flat=.8, ribs=8, fine=2, light=FLAME2): return [(s, 'm') for s in gourd(at, r, color, m, flat, ribs, fine)] + [(s, 'g') for s in face(at, r, m, flat, mood, light, ribs)]
def candle(at, r, h, color=GHOSTP, lean=0):
    at = Vector(at); t = at + Vector((lean, h, 0)); return [(tube([at, t], [r, r * .92], color, 7, 1, 1, V3), 'm'), (ball(tuple(at + Vector((r * .8, h * .55, -r * .3))), (r * .3, h * .2, r * .3), color, sub=1), 'm'), (tube([t, t + Vector((r * .3, r * 1.5, 0)), t + Vector((0, r * 2.9, 0))], [r * .4, r * .62, .01], FLAME2, 6, 4, 1, V3), 'g')]
def bat(at, k, color=BLACKH, m=None, up=.5):
    """A bat with its wings spread, k from the middle to a wing tip."""
    at, m = Vector(at), m or Matrix.Identity(3); P = lambda x, y, z: tuple(at + m @ Vector((x, y, z)) * k); W_ = [(0, .12), (.34, .3), (.62, .22), (1.0, .34), (.9, -.02), (.72, -.12), (.6, .0), (.46, -.18), (.32, -.06), (.16, -.2), (0, -.1)]
    return [plate([(x, y) for x, y in W_][::-1], .05 * k, color, m @ rot(0, 0, up * 20) @ Matrix.Diagonal((k, k, 1)), tuple(at)), plate([(-x, y) for x, y in W_], .05 * k, color, m @ rot(0, 0, -up * 20) @ Matrix.Diagonal((k, k, 1)), tuple(at)), ball(P(0, .02, 0), (.14 * k, .2 * k, .14 * k), color, m, 1), ball(P(0, .22, -.05), .13 * k, color, sub=1)] + [lathe([(.05 * k, 0), (.005, .16 * k)], color, 4, P(q * .07, .3, -.04), m, 30) for q in (1, -1)]
def bateyes(at, k, m=None): at, m = Vector(at), m or Matrix.Identity(3); return [ball(tuple(at + m @ Vector((q * .055, .25, -.16)) * k), .035 * k, FLAME2, sub=1) for q in (1, -1)]
def witchhat(at, r, h, m=None, color=PURP, band=PUMP, bend=.5, seg=14, buckle=True):
    """Brim r wide, h high, its tip fallen over to m's +x."""
    at, m = Vector(at), m or Matrix.Identity(3); up = tuple(m @ Vector((0, 0, 1))); P = [at + m @ Vector(v) for v in ((0, 0, 0), (.03 * h * bend, .34 * h, 0), (.12 * h * bend, .66 * h, .03 * h), (.5 * h * bend, .92 * h, .05 * h), (.86 * h * bend, .8 * h, .05 * h))]
    return [lathe([(.02, -.05 * r), (r * .96, -.02 * r), (r, .05 * r), (r * .7, .07 * r), (.02, .1 * r)], color, seg, tuple(at), m, 40, lambda a, hh: 1 + .06 * math.sin(a * 3 + 1)), tube(P, [r * .56, r * .42, r * .26, r * .13, .02], color, max(8, seg - 4), 9, 1, up), lathe([(r * .57, .06 * r), (r * .6, .1 * r), (r * .55, .3 * r), (r * .5, .32 * r)], band, max(8, seg - 4), tuple(at), m, 40)] + ([box(tuple(at + m @ Vector((0, .2 * r, -.58 * r))), (.34 * r, .3 * r, .1 * r), GOLDH, m, .02)] if buckle else [])
def window(at, w, h, m=None, bars=2, color=FLAME2, frame=WOODH, thick=.3):
    """A lit arched window in m's x/y plane; returns [(shape, material)...]."""
    at, m = Vector(at), m or Matrix.Identity(3); O = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h * .2), (w * .34, h * .4), (0, h / 2), (-w * .34, h * .4), (-w / 2, h * .2)]; P = lambda x, y, z=0: tuple(at + m @ Vector((x, y, z))); up = tuple(m @ Vector((0, 0, 1)))
    return [(plate(O, thick, color, m, tuple(at)), 'g'), (tube([P(x, y, -thick * .5) for x, y in O + O[:1]], [w * .055] * 8, frame, 4, 7, 1, up), 'm')] + [(box(P(0, -.02 * h, -thick * .7), (w * .07, h * .9, w * .05), frame, m), 'm')] + [(box(P(0, h * (-.3 + .3 * i), -thick * .7), (w * .94, w * .07, w * .05), frame, m), 'm') for i in range(bars)]
def sweet(at, r, color, m=None, color2=GHOSTP):
    """A wrapped sweet."""
    at, m = Vector(at), m or Matrix.Identity(3); return [ball(tuple(at), (r * 1.1, r * .86, r * .86), color, m, 1, 80)] + [lathe([(r * .1, 0), (r * .7, r * .85), (r * .5, r * .8), (.01, .1 * r)], color2, 6, tuple(at + m @ Vector((q * r * .9, 0, 0))), m @ rot(0, 0, -90 * q), 40) for q in (1, -1)]
def corn(at, r, m=None): at, m = Vector(at), m or Matrix.Identity(3); return [lathe([(.02, 0), (r, .1 * r), (r * .98, r * .5), (.02, r * .5)], GOLDH, 7, tuple(at), m, 40), lathe([(r * .98, r * .5), (r * .66, r * 1.2), (.02, r * 1.2)], PUMP, 7, tuple(at), m, 40), lathe([(r * .66, r * 1.2), (r * .2, r * 1.9), (.02, r * 1.95)], GHOSTP, 7, tuple(at), m, 40)]
def put(a, sg, things): [a.add(sg, s, mt) for s, mt in things]
