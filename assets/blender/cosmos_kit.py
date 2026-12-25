"""What everything in the Celestial region is made of: night sky, planets, crystals, constellations. Use after `from kit import *`."""
from kit import *
SUN, HOT, ROSE, MINT, ICE = '#ffc24a', '#ff7a3c', '#ff4f9a', '#6dffd0', '#bfe9ff'
GOLD = lambda p, n: mix(rgb('#a4570f'), rgb('#ffd65e'), .52 + .45 * n[1] - .18 * n[2])
VOID = lambda p, n: mix(rgb('#0a0820'), rgb('#3a3478'), .4 + .48 * n[1] - .14 * n[2])
MOON = lambda p, n: mix(rgb('#7d7ba6'), rgb('#f7f2e6'), .55 + .42 * n[1] - .16 * n[2] + .05 * math.sin(p[0] * 2.7 + p[1] * 1.9) * math.cos(p[2] * 2.3))
def sky(k=1.0, shift=0):
    """Deep space with rose and amber clouds in it; k = how large the clouds are."""
    def f(p, n):
        q = Vector((p[0] * .2 / k + shift, p[1] * .16 / k, p[2] * .2 / k)); v = noise.noise(q) + .5 * noise.noise(q * 2.3); c = mix(rgb('#0c0a2c'), rgb('#2c1f74'), smooth(-.3, .5, v)); c = mix(c, rgb('#d83a94'), .8 * smooth(.14, .6, v)); c = mix(c, rgb('#ff9a4a'), .7 * smooth(.42, .8, v)); c = mix(c, rgb('#1f7fa8'), .6 * smooth(.25, .75, -v)); return mix(c, rgb('#ffffff'), .12 * max(0, n[1]))
    return f
def star4(at, r, color='#ffffff', m=None, points=4, inner=.28, thick=.2):
    return plate([(math.sin(i * math.pi / points) * r * (inner if i % 2 else 1), math.cos(i * math.pi / points) * r * (inner if i % 2 else 1)) for i in range(points * 2)], thick * r, color, m, at, .5)
def planet(c, r, bands, m=None, sub=3):
    """A ball in stripes. bands = colours from the south pole to the north pole."""
    c, m = Vector(c), m or Matrix.Identity(3); inv = m.inverted(); L = [rgb(b) for b in bands]
    def f(p, n):
        q = inv @ (Vector(p) - c); u = (q.y / r + 1) / 2 + .025 * math.sin(math.atan2(q.z, q.x) * 3 + q.y * 5); x = max(0, min(.999, u)) * len(L); i = int(x); t = smooth(.72, 1, x - i); a = mix(L[i], L[min(i + 1, len(L) - 1)], t); return mix(tuple(v * .62 for v in a), a, .6 + .5 * n[1])
    return ball(tuple(c), r, f, sub=sub)
def saturn(c, r0, r1, m, lo='#c97a4a', hi='#ffe6b0', thick=.12, seg=30):
    """A flat ring round a planet, in stripes from r0 to r1."""
    c = Vector(c); f = lambda p, n: mix(rgb(lo), rgb(hi), .5 + .5 * math.sin(((Vector(p) - c).length - r0) / (r1 - r0) * 11)); return lathe([(r0, -thick), (r1, -thick * .5), (r1, thick * .5), (r0, thick), (r0, -thick)], f, seg, tuple(c), m, 30)
def crystal(p0, p1, r, color, seg=5):
    p0, p1 = Vector(p0), Vector(p1); d = p1 - p0; u = d.normalized(); s = u.cross(Vector((.3, .1, 1))).normalized(); m = Matrix((s, u, s.cross(u))).transposed(); L = d.length; return lathe([(r * .62, 0), (r, L * .22), (r * .86, L * .72), (.01, L)], color, seg, tuple(p0), m, 12)
def glass(lo, hi, y0, y1): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, smooth(y0, y1, p[1]) + .3 * n[1] - .12 * n[2])
def lines(pts, r=.09, color=ICE, dot=.38):
    """A constellation: thin lines and a star at every point. pts may hold None to lift the pen."""
    out = []
    for a, b in zip(pts, pts[1:]):
        if a and b: out.append((tube([a, tuple((Vector(a) + Vector(b)) / 2), b], [r] * 3, color, 4, 2), 'g'))
    return out + [(ball(p, dot * (1.35 if i % 3 == 0 else .9), '#ffffff', sub=1), 'g') for i, p in enumerate(q for q in pts if q)]
def crescent(c, r, thick, color, m=None, cut=.82, shift=.42, open_=132, n=20):
    """A crescent moon in x/y, its horns pointing up before m turns it. cut and shift = size and offset of the bite."""
    c, m = Vector(c), m or Matrix.Identity(3); bm = bmesh.new(); R_ = []
    for i in range(n + 1):
        a = math.radians(-open_ + 2 * open_ * i / n); o = Vector((math.sin(a) * r, -math.cos(a) * r, 0)); k = math.cos(math.radians(abs(math.degrees(a)) / open_ * 90)); i_ = o * (1 - (1 - cut + shift) * max(0, k)); th = Vector((0, 0, thick / 2 * max(.08, k))); R_.append([bm.verts.new(B(c + m @ v)) for v in (o - th * .3, i_ - th, i_ + th, o + th * .3)])
    for a, b in zip(R_, R_[1:]):
        for j in range(4): bm.faces.new((a[j], a[(j + 1) % 4], b[(j + 1) % 4], b[j]))
    bm.faces.new(R_[0]); bm.faces.new(R_[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return Shape(bm, color, 30)
