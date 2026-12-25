"""What everything at the Spirit Festival is made of: paper, lacquer, lantern light, cherry blossom. Use after `from kit import *`."""
from kit import *
from cosmos_kit import star4, crescent
WARM, ROSE, LIME, SKY = '#ffb04a', '#ff6aa8', '#b8f25a', '#5ad8ff'
LACQ = lambda p, n: mix(rgb('#a3142c'), rgb('#ff5a48'), .48 + .42 * n[1] - .14 * n[2]); INK = lambda p, n: mix(rgb('#241436'), rgb('#6a4a92'), .45 + .46 * n[1] - .14 * n[2]); GOLD = lambda p, n: mix(rgb('#b06414'), rgb('#ffdc6a'), .52 + .45 * n[1] - .18 * n[2]); PAPER = lambda p, n: mix(rgb('#cfa98a'), rgb('#fff6e0'), .58 + .4 * n[1] - .1 * n[2]); TIMBER = lambda p, n: mix(rgb('#5a2c2a'), rgb('#c98658'), .46 + .38 * n[1] - .14 * n[2] + .08 * math.sin(p[1] * 3 + p[0]))
def tone(lo, hi, k=.44): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .5 + k * n[1] - .14 * n[2])
def paper_lantern(a, seg, c, r, h, lo='#ff4a3c', hi='#ffc86a', cap=None, tassel=True, sides=12, mat='g', m=None):
    """A ribbed paper lantern, bright in the middle, with two black hoops and a tassel."""
    c, m = Vector(c), m or Matrix.Identity(3); inv = m.inverted(); n = 7; prof = [(r * (.52 + .48 * math.sin(math.pi * (i / n * .84 + .08))) * (1 if i % 2 == 0 else .95), h * (i / n - .5)) for i in range(n + 1)]
    a.add(seg, lathe(prof, lambda p, nn: mix(rgb(lo), rgb(hi), smooth(.52, .08, abs((inv @ (Vector(p) - c)).y) / h) * .9), sides, tuple(c), m, 60), mat)
    for q in (1, -1): a.add(seg, lathe([(r * .5, -h * .05), (r * .56, 0), (r * .5, h * .05)], cap or INK, sides, tuple(c + m @ Vector((0, q * h * .5, 0))), m))
    if tassel: a.add(seg, tube([c + m @ Vector((0, -h * .54, 0)), c + m @ Vector((0, -h * .72, 0)), c + m @ Vector((0, -h * .98, 0))], [r * .07, r * .13, r * .03], LACQ, 5, 2, 1, (0, 0, 1)))
def petals(a, seg, n, R_, y0, y1, r=.3, col='#ffc0d8', mat='m', sd=1):
    """Cherry petals drifting in a ring."""
    r_ = random.Random(sd)
    for i in range(n): t = i / n * math.tau; k = R_ * r_.uniform(.7, 1.1); a.add(seg, plate([(0, -r), (r * .7, -r * .1), (r * .45, r * .8), (0, r * .55), (-r * .45, r * .8), (-r * .7, -r * .1)], r * .2, col, rot(r_.uniform(-60, 60), r_.uniform(0, 360), 0), (math.cos(t) * k, r_.uniform(y0, y1), math.sin(t) * k)), mat)
def bell(a, seg, c, r, col=None): c = Vector(c); a.add(seg, ball(tuple(c), r, col or GOLD, sub=1 if r < .3 else 2, hard=80)); a.add(seg, ring(r * 1.02, r * .13, col or GOLD, tuple(c), None, 12, 4)); a.add(seg, ball(tuple(c - Vector((0, r * .8, 0))), r * .3, '#3a1c18', sub=1))
