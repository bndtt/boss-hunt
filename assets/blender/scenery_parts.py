"""roof, clump, two and grad from scenery.py, which builds the Forest when it is imported whole."""
import pathlib
from kit import *
_src = (pathlib.Path(__file__).parent / 'scenery.py').read_text()
for a, b in (('def two(', "gold = two("), ('def clump(', 'def blossom('), ('def roof(', "S.seg('lantern'")): exec(compile(_src[_src.index(a):_src.index(b)], 'scenery.py', 'exec'), globals())
