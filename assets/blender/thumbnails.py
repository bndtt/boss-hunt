"""Store thumbnails, 1920x1080, from the game's own meshes.
   DRAFT=1 blender -b --factory-startup --python-exit-code 1 -P assets/blender/thumbnails.py -- fox strike farm soul
Roblox allows no violent contact in store pictures: strike shows the moment before the hit."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from store_kit import *
from icon import fox, ground
want = (sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []) or ['fox', 'strike', 'farm', 'soul']
SIZE, OUT = (2400, 1350), (1920, 1080)
RARITY = ('#d6e0f0', '#48e876', '#3a96ff', '#b24eff', '#ff8e0e', '#ff2854', '#96faff')
def prop(n, at, yaw=0, k=1.0, lib='Scenery', **mk): return place(lib, at, rot(0, yaw, 0), k, only=[n], **mk)

def fox_village():
    """Night: lanterns burn in the village, the fox sits right behind the roofs."""
    start('#2a2a78', .6, fog=dict(col='#4a34b8', near=60, far=330, max=.75, top=70, k=.75)); rm = [('#7ab8ff', .7, (0, .7, .7), 2)]
    fox((4, -4, 78), None, 1.9, fan=.06, pose={'chest': (-6, 0, 0), 'neck': (-14, 0, 0), 'head': (-2, 4, 5), 'jaw': (-10, 0, 0)}, rim=[('#58c8ff', 1.8, (0, .7, .7), 2)], eyes=4.5, flame=3, sat=1.12)
    ground('#2c3a5e', 900); solid(box((2, .06, -10), (15, .1, 110), '#6a5f8e', rot(0, 4, 0)), rough=.9)
    prop('smith', (37, 0, 14), 28, 1.0, 'Landmarks', glow=4, rim=rm); prop('bell', (-34, 0, 12), -24, 1.0, 'Landmarks', rim=rm); prop('book', (-19, 0, -18), -20, .9, 'Landmarks', glow=3, rim=rm); prop('board', (52, 0, -14), 50, 1, 'Landmarks', rim=rm); prop('torii', (3, 0, 30), 0, .95, rim=rm)
    for x, z in ((13, -26), (-11, -30), (13, 0), (-9, 2), (14, 24), (-9, 26)): prop('lantern', (x, 0, z), 10, .9, glow=5, rim=rm); lamp((x, 6, z - 2.4), 900, '#ffa850', 1)
    for x, z, y in ((25, -14, 0), (-26, 2, 180)): prop('paperlamp', (x, 0, z), y, 1, glow=4); lamp((x, 9, z - 3), 1100, '#ff9a50', 1)
    for i, (n, x, z, k) in enumerate((('blossom', -44, -8, 1.0), ('blossom', 27, 38, 1.0), ('maple', -30, 40, 1.05), ('pine1', 66, 40, 1.1), ('pine2', -58, 28, 1.2), ('pine1', -76, 52, 1.2), ('pine2', 80, 20, 1.2), ('maple', 62, 4, .9), ('blossom', -66, 6, .9), ('bamboo', 50, 40, 1))): prop(n, (x, 0, z), i * 67, k, rim=rm)
    for i in range(6): prop('fence', (-24 - i * 7.6, 0, -24 + i * 2), 8, .9, rim=rm)
    for i in range(16): prop(('grass', 'flowerA', 'flowerB', 'bush')[i % 4], (((i * 37) % 60) - 30 + (12 if i % 2 else -12), 0, -40 + (i * 23) % 50), i * 50, 1.1)
    W = place(hero(side=-.5, wind=.6), (4.5, 0, -42), rot(0, 184, 0), 1.25, pose={'armR': (-15, 0, 40), 'foreR': (-10, 0, 0), 'armL': (-8, 0, -24), 'legR': (12, 0, 8), 'legL': (-12, 0, -8), 'head': (14, 0, 0)}, rim=[('#ffc070', 1.6, (-.4, .6, .6), 1.7)], fog=False)
    hold(W, 'foreR', 'DragonScythe', rot(0, 0, 70) @ rot(0, 90, 0), .85, slide=1.2, glow=3.5, dark=.8, rim=[('#a07cff', .5, None, 4)], fog=False)
    sun((-.4, .8, -.8), 1.5, '#cfd0ff', 5); sun((.3, .6, .9), 2.6, '#86b4ff', 4); lamp((9, 9, -52), 900, '#ffc890', 2); area((0, 26, 10), (4, 60, 70), 60000, '#ff9a60', 40)
    f = shoot((3, 8, -70), (3, 29, 40), 27, SIZE); H, Wd = f.shape[:2]
    bg = sky(H, Wd, [(0, '#07082e'), (.45, '#241a86'), (.8, '#6a34c8'), (1, '#c070d8')]); stars(bg, 260, 4); disc(bg, .5, .36, .36, '#fff2d8', '#b8b0ff', .85); halo(bg, .5, .36, .6, '#6a80ff', .5)
    im = over(bg, f); sparks(im, 90, '#ffb05a', (0, .4, 1, 1), 3, col2='#ffd86a'); finish(im, STORE / 'thumb_fox.png', OUT, vignette=.35)

def strike():
    """The breath before the hit: the hero is highest in the air, blade behind him; the dragon opens his wings."""
    start('#5a2030', .6, fog=dict(col='#c03a1c', near=60, far=300, max=.7, top=90, k=.7)); rm = [('#ff8a3a', 1.2, (0, .5, .8), 2)]
    place('VolcanoDragon', (-26, -4, 18), rot(0, -32, 0), 1.35, pose={'neckA': (14, 0, 0), 'neckB': (-6, 0, 0), 'head': (-4, -8, 0), 'jaw': (-22, 0, 0), 'wingR': (0, 0, 14), 'wingL': (0, 0, -14), 'armR': (-30, 0, 20), 'armL': (-30, 0, -20)}, glow=4, sat=1.1, rim=[('#ffb050', 2.0, (0, .4, .9), 1.8)])
    ground('#3a1c2c', 900)
    W = place(hero(side=.7, wind=.8), (25, 31, -14), rot(0, -78, 0) @ rot(-16, 0, 0), 2.0, pose={'armR': (-172, 0, 14), 'foreR': (-14, 0, 0), 'armL': (-150, 0, -14), 'foreL': (-20, 0, 0), 'legR': (64, 0, 0), 'shinR': (-95, 0, 0), 'legL': (-22, 0, 0), 'shinL': (-55, 0, 0), 'head': (8, 0, 0)}, rim=[('#ffd070', 1.6, (0, .5, .8), 1.7)], fog=False)
    hold(W, 'foreR', 'DragonScythe', rot(0, 0, -34) @ rot(0, -90, 0), 1.35, glow=4, dark=.9, rim=[('#ff9a70', .7, None, 3)], fog=False)
    for i, (n, x, z, k) in enumerate((('basalt2', 60, 20, 1.6), ('basalt1', 40, 4, 1.3), ('dead2', 74, 44, 1.3), ('vent', 34, 60, 1.6), ('crystal', 22, -8, 1.2), ('basalt2', -76, 30, 1.5), ('basalt1', -62, -4, 1.2), ('dead1', -86, 50, 1.3), ('skull', 47, -18, 1.2), ('firepot', 14, 12, 1.4), ('fireflower', 34, -22, 1.4), ('ashgrass', 8, -24, 1.4))): prop(n, (x, 0, z), i * 40, k, 'LavaScenery', glow=4, rim=rm)
    place('LavaScenery', (70, -10, 330), None, 1.1, only=['volcano'], glow=4)
    sun((.6, .7, -.7), 2.4, '#ffe0c8', 4); sun((.2, .5, .9), 4, '#ff8a4a', 4); lamp((-10, 6, -10), 20000, '#ff7a2a', 5)
    f = shoot((8, 14, -78), (2, 26, 0), 30, SIZE); H, Wd = f.shape[:2]
    bg = sky(H, Wd, [(0, '#1c0524'), (.45, '#7a1436'), (.8, '#ff5a24'), (1, '#ffb04a')]); n = np.clip((cloud(H, Wd, 7, 4) - .48) * 4, 0, 1); bg[..., :3] *= (1 - .65 * n[..., None]); sx, sy = CAM['screen']((14, 36, -12)); halo(bg, .42, .4, .5, '#ff9a3a', .8)
    im = over(bg, f); rays(im, sx, sy, '#ffd08a', .35, 90, 5, .7, 9); sparks(im, 170, '#ff8a2a', (0, 0, 1, 1), 6, (1.5, 6), 4, '#ffe07a', 1.5); finish(im, STORE / 'thumb_strike.png', OUT, vignette=.4, at=(.5, .45))

def farm():
    """A sunny farm where the caught giants live."""
    start('#a8d0ff', .9, fog=dict(col='#bfe0ff', near=90, far=520, max=.7, k=.95)); rm = [('#fff0c0', .5, (.3, .6, .7), 2.2)]
    ground('#6cc04e', 900)
    for i, (n, x, z, yaw, k, p) in enumerate((('JadeGolem', 27, 20, -18, 2.6, dict(armR=(0, 0, 26), foreR=(0, 0, 0))), ('StoneSphinx', -31, 26, 24, 2.3, {}), ('BambooBear', 9, 6, -6, 1.6, dict(armR=(-20, 0, 60))), ('MoonWolf', -11, -4, 18, 1.6, {}), ('MagmaTurtle', 25, -9, -28, 1.3, {}), ('LavaHound', -27, -7, 30, 1.45, {}), ('BullDemon', -3, 46, 0, 2.6, dict(armR=(-30, 0, 40), armL=(-30, 0, -40))))):
        place(n, (x, 0, z), rot(0, yaw, 0), k, pose=p, glow=2.4, sat=1.08, rim=rm)
    for i in range(12): prop('fence', (-46 + i * 8, 0, 62), 0, 1)
    for s in (1, -1):
        for i in range(10): prop('fence', (50 * s, 0, 58 - i * 8), 90, 1)
    for i, (n, x, z, k) in enumerate((('blossom', 64, 40, 1.4), ('blossom', -64, 34, 1.4), ('maple', 70, 6, 1.2), ('pine1', -76, 70, 1.3), ('pine2', 84, 74, 1.5), ('pine1', 42, 90, 1.3), ('blossom', -30, 92, 1.4), ('pine2', -50, 100, 1.5), ('maple', -72, 2, 1.1), ('blossom', 14, 104, 1.4))): prop(n, (x, 0, z), i * 67, k, rim=rm)
    prop('palace', (50, 24, 420), 170, 1.3, 'Landmarks'); prop('peak1', (-150, -10, 560), 20, 1.5, 'Landmarks'); prop('peak2', (230, -10, 600), 70, 1.5, 'Landmarks')
    for i, (x, y, z, k) in enumerate(((-120, 130, 330, 1.7), (150, 150, 360, 1.8), (20, 175, 420, 1.6))): prop('cloud', (x, y, z), i * 30, k)
    rnd = random.Random(4)
    for i in range(60): prop(('grass', 'flowerA', 'flowerB', 'grass')[i % 4], (rnd.uniform(-46, 46), 0, rnd.uniform(-34, 40)), i * 50, 1.1)
    W = place(hero(side=.6, wind=.35), (1.5, 0, -25), rot(0, 14, 0), 1.35, pose={'armL': (-12, 0, -150), 'foreL': (0, 0, -8), 'armR': (-10, 0, 30), 'legR': (0, 0, 7), 'legL': (0, 0, -7), 'head': (-4, 0, 4)}, rim=rm)
    hold(W, 'foreR', 'JadeSaber', rot(0, 0, 40) @ rot(0, 90, 0), .7, rim=rm)
    gold_ = lambda p, n: mix(rgb('#c87a10'), rgb('#ffe98a'), .55 + .3 * n[1] - .3 * n[2])
    for i in range(16):
        x, y, z = rnd.uniform(-34, 34), rnd.uniform(6, 24), rnd.uniform(-20, 2); m = rot(rnd.uniform(60, 120), 0, rnd.uniform(-40, 40)); q = lathe([(.02, -.18), (.8, -.18), (.95, -.26), (1.1, 0), (.95, .26), (.8, .18), (.02, .18)], gold_, 20, (x, y, z), m, 25); solid(q, mat='c', rim=[('#fff0a0', .6, None, 2)])
    sun((-.5, .8, -.7), 4.2, '#fff2d8', 3); sun((.6, .4, .6), 1.2, '#a8d0ff', 6)
    f = shoot((0, 9, -52), (0, 15.5, 10), 26, SIZE); H, Wd = f.shape[:2]
    bg = sky(H, Wd, [(0, '#2a86ff'), (.5, '#84ccff'), (.8, '#e4f6ff'), (1, '#ffffff')]); rays(bg, .2, -.05, '#fff6d0', .5, 24, 3, 1.0)
    im = over(bg, f); sparks(im, 40, '#fff2a0', (0, 0, 1, 1), 3, (2, 5), 1.6); finish(im, STORE / 'thumb_farm.png', OUT, bloom=(1.1, .3), vignette=.12, expo=.95)

def soul():
    """A soul breaks open; behind it the seven rarity colours."""
    start('#241a50', .5); a = load('Soul'); rnd = random.Random(2); pose = {}
    for n in a.order:
        p = Vector(a.segs[n]['pivot'])
        if n != 'core': d = Vector((p.x, (p.y - .5) * .8, p.z)); d = d.normalized() if d.length > .01 else d; k = rnd.uniform(1.2, 2.6); pose[n] = (rnd.uniform(-40, 40), rnd.uniform(-40, 40), rnd.uniform(-40, 40), d.x * k, d.y * k, d.z * k * .6, 1)
    place('Soul', (0, 9.6, 0), None, 1.55, pose=pose, tint=('#ff9a1e', .0), glows={'core': 14}, rim=[('#ffb03a', 3.0, None, 1.6)], sat=1.2)
    ground('#1c1440', 60)
    W = place(hero(side=0, wind=-.4), (0, 0, -10), rot(0, 180, 0), 1.15, pose={'armR': (-20, 0, 118), 'armL': (-20, 0, -118), 'foreR': (0, 0, 16), 'foreL': (0, 0, -16), 'legR': (0, 0, 10), 'legL': (0, 0, -10), 'head': (18, 0, 0)}, rim=[('#ffd27a', 2.6, (0, .4, .9), 1.5)])
    for s, n, x, z, y, k in ((1, 'VolcanoDragon', 25, 20, 22, .5), (-1, 'NineTails', -25, 20, -22, .5)): place(n, (x, 0, z), rot(0, y, 0), k, dark=.35, glow=2, rim=[(('#ff8a3a' if s > 0 else '#6ad0ff'), 1.6, (-.6 * s, .4, .5), 1.7)])
    lamp((0, 10, 0), 9000, '#ffb050', 1.5); lamp((0, 10, -5), 2500, '#ffd890', 1); sun((0, .6, -.8), .8, '#a8a0ff', 6)
    f = shoot((0, 5.5, -27), (0, 8.2, 0), 27, SIZE); H, Wd = f.shape[:2]; cx, cy = CAM['screen']((0, 10, 0))
    X, Y = grid(H, Wd); dx, dy = (X - cx) * Wd / H, Y - cy; ang = (np.arctan2(dx, -dy) / math.tau * 7 + .5) % 7; i = ang.astype(int); fr = ang - i; col = lin(np.array([rgb(c) for c in RARITY]))[(i + 3) % 7]; edge = np.clip(np.minimum(fr, 1 - fr) * 9, 0, 1); beat = .75 + .25 * np.sin(ang * math.tau * 4); d = np.hypot(dx, dy)
    bg = np.zeros((H, Wd, 4), 'f4'); bg[..., :3] = np.array(L('#120a30')) + col * (edge * beat * (1.25 * np.exp(-d / .55) + .10))[..., None]; halo(bg, cx, cy, .3, '#ffd070', 1.6)
    im = over(bg, f); halo(im, cx, cy, .22, '#ffe0a0', .5)
    for j, c in enumerate(RARITY): sparks(im, 22, c, (.08, 0, .92, .85), 20 + j, (2, 7), 3.5)
    finish(im, STORE / 'thumb_soul.png', OUT, vignette=.35, at=(cx, cy))
SHOTS = dict(fox=fox_village, strike=strike, farm=farm, soul=soul)
for k in want: SHOTS[k]()
