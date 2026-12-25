"""What everything on the Frozen Peaks is made of: ice, snow, fur, northern light. Use after `from kit import *`."""
from kit import *
from cosmos_kit import crystal, glass, star4, crescent
AURORA, TEAL, GLOW, EMBER = '#5dffb0', '#3fe0ff', '#dffaff', '#ffb04a'
SNOW = lambda p, n: mix(rgb('#86a8d8'), rgb('#f4fbff'), .58 + .42 * n[1] - .1 * n[2]); ICE = lambda p, n: mix(rgb('#2f7fc8'), rgb('#d6f6ff'), .46 + .42 * n[1] - .2 * n[2] + .1 * n[0]); DEEP = lambda p, n: mix(rgb('#153a78'), rgb('#6ab4ec'), .44 + .46 * n[1] - .16 * n[2])
STEEL = lambda p, n: mix(rgb('#2c3c66'), rgb('#a8bce0'), .46 + .46 * n[1] - .16 * n[2]); GOLD = lambda p, n: mix(rgb('#a4570f'), rgb('#ffd65e'), .52 + .45 * n[1] - .18 * n[2]); RED = lambda p, n: mix(rgb('#8a1a34'), rgb('#ff5a5a'), .48 + .44 * n[1] - .14 * n[2])
def fur(lo, hi, belly=None, y0=0, y1=1): lo, hi = rgb(lo), rgb(hi); return lambda p, n: (lambda c: mix(c, rgb(belly), .9 * smooth(.05, -.7, n[1])) if belly else c)(mix(lo, hi, .5 + .44 * n[1] - .14 * n[2]))
def tufts(c, r, count, L, thick, color, seed=1, drop=.3, low=-1.0, high=1.0, seg=5):
    """Locks of fur round an oval, each pointing out and hanging a little. low..high = which part of the oval, by height."""
    c = Vector(c); out = []
    for i in range(count):
        y = low + (high - low) * (i + .5) / count; a = i * 2.39996 + seed; k = math.sqrt(max(0, 1 - y * y)); d = Vector((math.cos(a) * k, y, math.sin(a) * k)); p = c + Vector((d.x * r[0], d.y * r[1], d.z * r[2])) * .88; q = d * L * (.85 + .3 * ((i * 7) % 5) / 4); out.append(tube([p, p + q * .6 - Vector((0, drop * L * .3, 0)), p + q - Vector((0, drop * L, 0))], [thick, thick * .8, .02], color, seg, 3, .75))
    return out
def icicles(a, seg, pts, L, r, color=ICE, mat='c'):
    for i, p in enumerate(pts): k = (1, .6, .82, .5)[i % 4]; p = Vector(p); a.add(seg, tube([p + Vector((0, .15, 0)), p - Vector((0, L * k * .5, 0)), p - Vector((0, L * k, 0))], [r, r * .62, .01], color, 5, 2, 1, (0, 0, 1)), mat)
