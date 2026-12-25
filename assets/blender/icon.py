"""The game icon: a tiny hero with the Dragonfang Scythe before the giant Nine-Tailed Fox. Three versions.
   DRAFT=1 blender -b --factory-startup --python-exit-code 1 -P assets/blender/icon.py -- a b c
Writes assets/store/icon_<x>.png (512) and the phone sizes in assets/store/check."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from store_kit import *
want = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ['a', 'b', 'c']

def ground(col, r=400, **k): solid(lathe([(r, 0), (.01, .02)], col, 24), rough=.9, **k)

FIRE = {f'flame{i}': 5 for i in range(1, 10)}
MARKS = {**{f'tail{i}b': 1.6 for i in range(1, 10)}, 'legFR': 1.6, 'legFL': 1.6, 'legBR': 1.4, 'legBL': 1.4}
def fox(at, m=None, scale=1.0, pose=None, eyes=6, flame=5, **k): return place('NineTails', at, m, scale, pose=pose, glows={**{q: flame for q in FIRE}, **MARKS, 'head': eyes}, **k)

def a():
    """Face to face at night: the hero's back, the giant bends down over him."""
    start('#2a2a78', .5, fog=dict(col='#4a2fb0', near=60, far=170, max=.6, top=22, k=.8))
    fox((0, 0, 6), pose={'chest': (-8, 0, 0), 'neck': (-14, 0, 0), 'head': (-2, 0, 0), 'jaw': (0, 0, 0)}, rim=[('#58c8ff', 1.8, (0, .7, .7), 2)], sat=1.12)
    ground('#2b2a5e')
    W = place(hero(side=.5, wind=.7), (6, 0, -36), rot(0, 172, 0), 2.0, pose={'armR': (-60, 0, 20), 'foreR': (-25, 0, 0), 'armL': (-10, 0, -22), 'legR': (12, 0, 7), 'legL': (-14, 0, -7), 'head': (14, 0, 0)}, rim=[('#ffb060', 1.4, (-.6, .6, .5), 2)])
    hold(W, 'foreR', 'DragonScythe', rot(0, 0, 14) @ rot(0, 90, 0), 1.25, glow=4, rim=[('#b08cff', 1.0, None, 3)])
    sun((-.4, .8, -.8), 1.5, '#d8d6ff', 6); sun((.3, .6, .9), 3, '#86b4ff', 4); area((-4, 16, -34), (0, 27, 0), 9000, '#ffb27a', 14)
    f = shoot((0, 6, -74), (0, 21, 0), 42)
    H, Wd = f.shape[:2]; bg = sky(H, Wd, [(0, '#0a0a38'), (.4, '#2a1c94'), (.8, '#7a34d0'), (1, '#c060d8')]); stars(bg, 150, 4); halo(bg, .5, .4, .42, '#5a8cff', .9); rays(bg, .5, .4, '#8ab0ff', .35, 30, 2)
    im = over(bg, f); sparks(im, 60, '#ff9a3a', (.05, .45, .95, .98), 3, col2='#ffd86a'); finish(im, STORE / 'icon_a.png', (512, 512), small=(150, 50))

def b():
    """Under a blood moon, from the side: he leaps at the open jaws."""
    start('#5a1a40', .5, fog=dict(col='#ff5a3a', near=60, far=190, max=.5, top=30, k=.7))
    fox((-15, -6, 12), rot(0, -48, 0), 1.15, pose={'neck': (6, 0, 0), 'head': (2, 0, 6), 'jaw': (24, 0, 0), 'earR': (-12, 0, 0), 'earL': (-12, 0, 0)}, rim=[('#ff9a50', 1.6, (.2, .7, .7), 2)], sat=1.12)
    W = place(hero(side=.9, wind=.6), (19, 14, -18), rot(0, 105, 0) @ rot(-18, 0, 0), 1.7, pose={'armR': (-150, 0, 10), 'foreR': (-15, 0, 0), 'armL': (-140, 0, -10), 'legR': (50, 0, 0), 'shinR': (-80, 0, 0), 'legL': (-25, 0, 0), 'shinL': (-50, 0, 0)}, rim=[('#ffd070', 1.6, (-.3, .6, .6), 2)])
    hold(W, 'foreR', 'DragonScythe', rot(0, 0, -30) @ rot(0, 90, 0), 1.35, glow=4, rim=[('#ff9a70', 1.0, None, 3)])
    sun((.6, .7, -.7), 2.4, '#ffe2cc', 5); sun((-.2, .6, .9), 3.5, '#ff8a5a', 4)
    f = shoot((3, 16, -80), (0, 24, 0), 42)
    H, Wd = f.shape[:2]; bg = sky(H, Wd, [(0, '#2a0626'), (.5, '#a01838'), (1, '#ff7a3a')]); disc(bg, .56, .42, .36, '#ffb04a', '#ff5a2a', 1.15); halo(bg, .56, .42, .6, '#ff5a2a', .35)
    im = over(bg, f); sparks(im, 80, '#ff9a3a', (.0, .2, 1, 1), 5, col2='#ffe08a'); finish(im, STORE / 'icon_b.png', (512, 512), small=(150, 50))

def c():
    """Out of the dark: eyes and nine flames light a black giant, the scythe lights the hero."""
    start('#0a3a50', .25, fog=dict(col='#0f7a90', near=50, far=170, max=.55, top=26, k=.6))
    fox((0, 0, 4), pose={'chest': (-10, 0, 0), 'neck': (-22, 0, 0), 'head': (4, 0, 0), 'jaw': (16, 0, 0)}, eyes=9, dark=.55, rim=[('#4af0ff', 2.6, (0, .5, .7), 1.6)], sat=1.1)
    ground('#0d3040')
    W = place(hero(side=-.6, wind=.6, coat=('#6a1420', '#e8402c'), scarf=('#d88a10', '#ffd24a')), (0, 0, -36), rot(0, 180, 0), 1.7, pose={'armR': (-10, 0, 62), 'foreR': (0, 0, 10), 'armL': (-5, 0, -25), 'legR': (0, 0, 12), 'legL': (0, 0, -12)}, rim=[('#ffb040', 2.2, (0, .5, .8), 1.8)])
    hold(W, 'foreR', 'DragonScythe', rot(0, 0, 8) @ rot(0, -90, 0), 1.2, glow=6, rim=[('#ffa050', 1.0, None, 3)])
    sun((0, .8, .9), 2.5, '#4ad8ff', 4); lamp((0, 9, -40), 2600, '#ffa040', 2); area((0, 6, -26), (0, 24, -8), 3000, '#ff9a50', 8)
    f = shoot((0, 2.6, -62), (0, 19, 0), 32)
    H, Wd = f.shape[:2]; bg = sky(H, Wd, [(0, '#021018'), (.5, '#063c50'), (1, '#12a0a8')]); halo(bg, .5, .5, .45, '#18c0d0', .7); rays(bg, .5, .45, '#40e8ff', .35, 26, 6)
    im = over(bg, f); sparks(im, 60, '#ffb03a', (.1, .5, .9, 1), 3); sparks(im, 40, '#5af0ff', (0, 0, 1, .7), 8, (1.5, 4)); finish(im, STORE / 'icon_c.png', (512, 512), small=(150, 50))
for k in want: globals()[k]()
