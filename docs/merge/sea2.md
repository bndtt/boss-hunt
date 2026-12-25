# sea2: Shark Guard, Tide Kraken, Sea Dragon King

**Done:** models, pictures, `INFO`, idle and walk for all three.
- `SeaDragonKing` (56 studs, 27,500 triangles, 43 parts): a crowned serpent wound around the pearl that makes the tides, on a turning whirlpool. Body, tail and pool reach about 15 studs from the centre, whiskers and hands reach a little further to the front (18).
- `SharkGuard` (16; the lance tip is at 17): a hammerhead with a glowing clam shield and a swordfish-bill lance.
- `TideKraken` (19.5): carries a ball of sea with fish over its head, walks on six arms.

**Files:** `assets/blender/creatures_underwater2.py` (`-- look <name>` = pictures only), `assets/preview/<name>.png`, `_front`, `_back`, `_face`; meshes in `src/client/fx/meshes/`.

**Shared files**
- `Creatures.luau`: three `INFO` lines, three `MOVES` blocks, placed at the end of each table.
- `Preload.client.luau`: one new `Mesh.preload` line after `FxReady`, so the start doesn't wait for a closed region. `sea1` may add its own line: keep both. If the `regions` branch loads regions on approach, move the three names there and drop the line; until then every phone loads about 980 KB of mesh text it can't use yet.

**Not here:** names, health, prices, souls and `Config` entries (other branches).

**Look at in Studio**
- The King's pearl, spots and pool foam are neon: check they don't blow out to white under the palace light.
- The King from the player's side in the arena: do the coils and waves leave room for each weapon's scene?
- His coils while he walks on a farm: gold bands cover the joints, they must not open.
- The Kraken's water ball uses the see-through material; in the Blender pictures it looks solid.
- Feet and pool dip up to 1.5 studs (King) or 0.7 (the others) into the ground in some poses. That hides the edge, but check it on sloped or thin floors.

**Not checked:** anything in Studio or on a phone. Speeds sit in `MOVES` like every other creature's, not in the dev settings.
