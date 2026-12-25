"""Everything a creature file needs in one line: `from sculpt import *`. Gathers helpers that grew inside older files."""
import sys, pathlib; sys.dont_write_bytecode = True; sys.path.insert(0, str(pathlib.Path(__file__).parent))
_src = (pathlib.Path(__file__).parent / 'creatures_heaven2.py').read_text(); exec(compile(_src[:_src.index('# ----')], 'creatures_heaven2.py', 'exec'))
from underworld_kit import stamp, finish, flame, carve, chain
from cosmos_kit import star4, crescent, crystal
del out
V3 = (0, 0, 1)
def tone(lo, hi, k=.44): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .5 + k * n[1] - .14 * n[2])
def both2(a, sg, sh, mt='m'): a.add(sg, sh, mt); a.add(sg, mirror(sh), mt)
def along(d, up=(0, 0, 1)):
    """A turn that takes +y to d."""
    d = Vector(d).normalized(); s = d.cross(Vector(up))
    if s.length < 1e-3: s = d.cross(Vector((1, 0, 0)))
    s.normalize(); return Matrix((s, d, s.cross(d))).transposed()
def circle(n, r=1.0, start=0.0): return [(math.cos(start + i / n * math.tau) * r, math.sin(start + i / n * math.tau) * r) for i in range(n)]
