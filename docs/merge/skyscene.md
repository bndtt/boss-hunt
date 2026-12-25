# skyscene: scenery and gate of the Heavenly Palace

**Done.** `HeavenScenery` (24 pieces, 4 files) and `HeavenGate`, made by `assets/blender/scenery_heaven.py`. Five steps: peach orchard (green), sea of clouds (sky blue), golden colonnade (cream), lantern garden (violet), star court (deep blue). Stairs on every ramp, low cloud banks instead of cliffs, floating islands beside the road, a great palace behind the arena. The region is still closed: `Layout.REGIONS` is unchanged.

**Data, in the shape of the `regions` branch**
- `src/shared/regions/Heaven.luau`: ground colours. `pools = { [step] = { color, neon? } }`.
- `src/client/fx/regions/Heaven.luau`: pieces, `gate`, `mood`, and two fields only this region has:
  - `stairs = "stairs"`: a piece laid on every ramp.
  - `behind = { seg, back, up, scale }`: a building `back` studs past the arena's centre.
- `src/client/fx/RegionExtras.luau` places those two (`place`) and says when the far summit palace must go (`hidesSummit`).

**Shared files touched**
- `Scenery.client.luau`: `SET.Heaven`, `set.flat`, one `RegionExtras.place` call in `region()`, `closed` instead of "last region" in the arena ring, folder `Summit` for the far palace and its peak.
- `Gates.luau`, `Mood.client.luau`: one line each. `World.luau`: `LOOK.Heaven`, and pools are now `{ color, neon? }`.
- `tests/fx.sh`: also hands over `fx/regions` and `shared/regions` (same line as in `regions`).

**Merging with `regions`:** take its version of those four files, keep the new files here, then add to its Scenery:
1. the type fields `stairs` and `behind` in `RegionLook`;
2. `RegionExtras.place(look, id, put)` where a region is dressed;
3. arena ring: treat the last region as closed only if it has no `behind`, or cloud banks and islands stand in front of the palace;
4. far palace and peak hidden while `hidesSummit` is true. The peak is so large by then that it reaches into the arena.

**Opening it:** `"Heaven"` in `Layout.REGIONS`, the entry in `Config.regions`, `HeavenScenery` and `HeavenGate` in `Preload`.

**Tests:** `sh tests/region.sh Heaven closed` (no model loaded), `sh tests/region.sh Heaven open` (every piece known and used). Whole-region pictures without Studio: `assets/blender/region_view.py`.

**Cost:** about 420 meshes for the whole region and arena, 120 of them casting a shadow, 207,000 triangles (Forest, Desert and Lava were not counted the same way).

**Look at in Studio:** is any ground or cloud too white in the low sun; do feet sink into the stair treads (at most a quarter stud); do the five statues stand clear of the gate's gold beam; does the palace show through the gap behind the arena; fight cameras in the star court and the arena.

**Not checked:** anything in Studio, on a phone, or with the creatures and the Star Emperor in place.
