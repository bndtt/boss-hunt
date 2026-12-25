# sea2: Shark Guard, Tide Kraken, Sea Dragon King

`main` with the walking animations (e06cc65) is already merged in here.

**Done:** models, pictures, `INFO`, idle and walk for all three.
- `SeaDragonKing` (56 studs, 27,500 triangles, 43 parts): a crowned serpent wound around the pearl that makes the tides, on a turning whirlpool. Body, tail and pool reach about 15 studs from the centre; whiskers and hands reach 18 to the front.
- `SharkGuard` (16; the lance tip is at 17): a hammerhead with a glowing clam shield and a swordfish-bill lance. Marches.
- `TideKraken` (19.5): carries a ball of sea with fish over its head, walks on its six other arms.

**Files:** `assets/blender/creatures_underwater2.py` (`-- look <name>` = pictures only); pictures `assets/preview/<name>.png`, `_front`, `_back`, `_face`, and `assets/preview/walk/`; meshes in `src/client/fx/meshes/`.

**Shared files**
- `Creatures.luau`: three lines each in `INFO` and `GAIT`, three `MOVES` blocks, at the end of each table.
- `Preload.client.luau`: one new `Mesh.preload` line after `FxReady`, so the start doesn't wait for a closed region. `sea1` may add its own line: keep both. If `regions` loads regions on approach, move the three names there and drop the line; until then every phone loads 1 MB of mesh text it can't use yet.
- `tools/soles.py`: the Kraken counts as sprawling. `Soles.luau` is generated: after merging other creatures run `python3 tools/soles.py` again instead of solving a conflict by hand.

**Not here:** names, health, prices, souls and `Config` entries (other branches).

**Look at in Studio**
- The King's pearl, spots and pool foam are neon: check they don't blow out to white under the palace light.
- The King in the arena: do his coils and waves leave room for each weapon's scene?
- His gold bands cover the joints between the coils; they must not open while he walks on a farm.
- The Kraken's water ball is see-through in the game but solid in the Blender pictures.
- The King's pool dips up to 1.5 studs into the ground, which hides its edge.

**Not checked:** anything in Studio or on a phone. The speeds sit in `MOVES` and `GAIT` like every other creature's; the "Walking" dev settings apply to them too.
