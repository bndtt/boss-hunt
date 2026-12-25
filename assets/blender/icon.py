"""The game icon: a tiny hero with the Dragonfang Scythe before the giant Nine-Tailed Fox. Three versions.
   DRAFT=1 blender -b --factory-startup --python-exit-code 1 -P assets/blender/icon.py -- a b c
Writes assets/store/icon_<x>.png (512) and the phone sizes in assets/store/check."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from store_kit import *
want = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ['a', 'b', 'c']

def ground(col, r=400, **k): solid(lathe([(r, 0), (.01, .02)], col, 24), rough=.9, **k)

MARKS = {**{f'tail{i}b': 1.6 for i in range(1, 10)}, 'legFR': 1.6, 'legFL': 1.6, 'legBR': 1.4, 'legBL': 1.4}
def fox(at, m=None, scale=1.0, pose=None, eyes=4, flame=2.6, fan=0.0, **k):
    """fan closes the nine tails towards the middle: 0 as in the game, 1 all upright."""
    tails = {f'tail{i + 1}a': (0, 0, fan * (0, 27, 49, 70, 90)[abs(i - 4)] * (1 if i > 4 else -1)) for i in range(9)}
    return place('NineTails', at, m, scale, pose={**tails, **(pose or {})}, glows={**{f'flame{i}': flame for i in range(1, 10)}, **MARKS, 'head': eyes}, **k)

def a():
    """Face to face at night: the hero's back, the giant bends down over him."""
    start('#2a2a78', .5, fog=dict(col='#4a2fb0', near=60, far=170, max=.6, top=22, k=.8))
    fox((0, -3, 8), fan=.22, pose={'chest': (-10, 0, 0), 'neck': (-16, 0, 0), 'head': (4, 0, 5)}, rim=[('#58c8ff', 1.8, (0, .7, .7), 2)], sat=1.15)
    ground('#2b2a5e')
    W = place(hero(side=-.6, wind=.5), (8.5, 0, -30), rot(0, 196, 0), 1.6, pose={'armR': (-60, 0, 20), 'foreR': (-25, 0, 0), 'armL': (-10, 0, -26), 'legR': (14, 0, 9), 'legL': (-16, 0, -9), 'head': (16, 0, 0)}, rim=[('#ffc070', 1.6, (-.6, .6, .5), 1.6)])
    hold(W, 'foreR', 'DragonScythe', rot(0, 0, 10) @ rot(0, 90, 0), 1.2, glow=4, rim=[('#b08cff', 1.0, None, 3)])
    sun((-.4, .8, -.8), 1.7, '#e4e0ff', 6); sun((.3, .6, .9), 3, '#86b4ff', 4); area((-4, 14, -34), (0, 25, 0), 7000, '#ffb27a', 14); lamp((9, 7, -38), 900, '#ffd0a0', 2)
    f = shoot((0, 5, -58), (0, 18.5, 0), 38)
    H, Wd = f.shape[:2]; bg = sky(H, Wd, [(0, '#0a0a38'), (.4, '#2a1c94'), (.8, '#7a34d0'), (1, '#c060d8')]); stars(bg, 150, 4); halo(bg, .5, .4, .42, '#5a8cff', .7); rays(bg, .5, .4, '#8ab0ff', .35, 30, 2)
    im = over(bg, f); sparks(im, 60, '#ff9a3a', (.05, .45, .95, .98), 3, col2='#ffd86a'); finish(im, STORE / 'icon_a.png', (512, 512), small=(150, 50))

def b():
    """Under a blood moon, from the side: he leaps at the open jaws."""
    start('#4a1450', .5)
    fox((-13, -20, 10), rot(0, -58, 0), 1.45, fan=.1, pose={'chest': (-8, 0, 0), 'neck': (-10, 0, 0), 'head': (24, 0, 0), 'jaw': (-26, 0, 0), 'earR': (-14, 0, 0), 'earL': (-14, 0, 0)}, rim=[('#ffb060', 2.2, (.5, .5, .6), 1.8)], sat=1.15)
    W = place(hero(side=.9, wind=.6), (15, 14, -16), rot(0, -90, 0) @ rot(-22, 0, 0), 1.9, pose={'armR': (-165, 0, 10), 'foreR': (-10, 0, 0), 'armL': (-120, 0, -10), 'legR': (60, 0, 0), 'shinR': (-85, 0, 0), 'legL': (-25, 0, 0), 'shinL': (-50, 0, 0), 'head': (10, 0, 0)}, rim=[('#ffd070', 1.6, (0, .5, .8), 1.8)])
    hold(W, 'foreR', 'DragonScythe', rot(0, 0, 25) @ rot(0, 90, 0), 1.35, glow=4, rim=[('#ff9a70', .8, None, 3)])
    sun((.7, .6, -.7), 1.8, '#ffe2cc', 5); sun((.3, .5, .9), 4, '#ff9a5a', 4)
    f = shoot((3, 18, -76), (0, 22, 0), 42)
    H, Wd = f.shape[:2]; bg = sky(H, Wd, [(0, '#1a0426'), (.5, '#6a0c34'), (1, '#c81c34')]); halo(bg, .33, .45, .6, '#ff3a2a', .6); disc(bg, .33, .45, .36, '#ffe08a', '#ff7a2a', 1.1)
    im = over(bg, f); sparks(im, 80, '#ff9a3a', (.0, .2, 1, 1), 5, col2='#ffe08a'); finish(im, STORE / 'icon_b.png', (512, 512), small=(150, 50))

def c():
    """Out of the dark: only eyes, flames and edges of the giant, the hero stands on the shrine gate with a burning blade."""
    start('#0a3a50', .25, fog=dict(col='#0f7a90', near=50, far=170, max=.45, top=20, k=.6))
    fox((0, 0, 4), fan=.42, pose={'chest': (-8, 0, 0), 'neck': (-14, 0, 0), 'head': (2, 0, 0), 'jaw': (-12, 0, 0)}, eyes=7, dark=.6, rim=[('#4af0ff', 2.6, (0, .4, .8), 1.5)], sat=1.1)
    place('Scenery', (0, -21.4, -30), rot(0, 0, 0), 1, only=['torii'], dark=.6, rim=[('#ff9a4a', 1.0, (0, .8, .4), 2)])
    W = place(hero(side=-.8, wind=.4, coat=('#7a1420', '#ff4a34'), scarf=('#d88a10', '#ffd24a')), (1.5, 9.1, -30), rot(0, 180, 0), 1.35, pose={'armR': (-20, 0, 50), 'foreR': (0, 0, 10), 'armL': (-5, 0, -30), 'legR': (0, 0, 12), 'legL': (0, 0, -12)}, rim=[('#ffb040', 2.2, (0, .5, .8), 1.8)])
    hold(W, 'foreR', 'DragonScythe', rot(0, 0, 62) @ rot(0, 90, 0), 1.0, glow=6, rim=[('#ffa050', 1.0, None, 3)])
    sun((0, .8, .9), 2.5, '#4ad8ff', 4); lamp((0, 15, -36), 1800, '#ffa040', 2); area((0, 10, -26), (0, 26, -8), 2500, '#ff9a50', 8)
    f = shoot((0, 14, -72), (0, 27, 0), 44)
    H, Wd = f.shape[:2]; bg = sky(H, Wd, [(0, '#021018'), (.5, '#063c50'), (1, '#12a0a8')]); halo(bg, .5, .5, .45, '#18c0d0', .7); rays(bg, .5, .45, '#40e8ff', .35, 26, 6)
    im = over(bg, f); sparks(im, 60, '#ffb03a', (.1, .5, .9, 1), 3); sparks(im, 40, '#5af0ff', (0, 0, 1, .7), 8, (1.5, 4)); finish(im, STORE / 'icon_c.png', (512, 512), small=(150, 50))
for k in want: globals()[k]()
