# icon: game icon and store thumbnails

**Pictures** in `assets/store/`: `icon_a.png`, `icon_b.png`, `icon_c.png` (512x512), `thumb_fox.png`, `thumb_strike.png`, `thumb_farm.png`, `thumb_soul.png` (1920x1080). `assets/store/check/` has the icons at 150 and 50 pixels. Nothing was uploaded.

**Scripts**, all new: `assets/blender/store_kit.py` (loads the exported meshes, poses, light, sky, bloom, the hero), `icon.py`, `thumbnails.py`. They only read `src/client/fx/meshes`, so no export changes.

    DRAFT=1 blender -b --factory-startup --python-exit-code 1 -P assets/blender/icon.py -- b
    blender -b --factory-startup --python-exit-code 1 -P assets/blender/thumbnails.py -- farm

**Shared files touched:** none. Merging adds files only; the game is unchanged and needs no Studio test.

**Rule kept:** Roblox forbids "violent contact" in store pictures. The blade never touches a creature; the strike picture is the leap before the hit.

**Favourite icon: b.** The leap and the size contrast read first, and the hero stands out against the moon even at 50 pixels. It shows 5 of the 9 flames; `a` (blue night, face to face) and `c` (dark giant, teal) show all nine.

**Differences from the game:** the hero is our own blocky figure, not a Roblox avatar. The village, farm and lava scenes are composed for the camera, not copies of the real map. The farm holds 6 creatures (the game's maximum), enlarged like Giant catches, and coins float over it. In the icons the tails are drawn a little closer together.

**Not checked:** nothing was compared with Studio, and no Roblox moderation or upload was tried.
