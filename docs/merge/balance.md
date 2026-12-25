# balance: numbers for Underwater and Heaven

**Done**
- `src/shared/NewRegions.luau`: species, regions and weapons in `Config`'s own shapes, plus `apply(cfg, count?)` for tests and the simulation. Nothing in the game requires it, so today's game is unchanged and `Config.regions` stays at three.
- `tools/sim_economy.luau`: `-a new` opens both regions, `-a magma` tries the Magma Turtle proposal. New ways of playing: world bosses, skipping the new shop weapons. New lines: when the shop weapon is bought and when the power lock lets the player in.
- `tests/new_regions.luau`: the ladder rules for the new numbers, and `apply`.
- `docs/economy_new_regions.md`: numbers, times, weak spots.

**Shared files touched:** none (`Config.luau` is untouched).

**Merging:** new files only, apart from `tools/sim_economy.luau`.

**Opening the regions:** copy the three lists into `species`, `regions` and `weapons` of `Config.luau`, at the end of each list, in this order. Models, souls and scenes must be there first; see the `regions` branch's note. If another branch already added one of the weapons, keep one row, with the numbers from here. Then update what counts three regions: `tests/run.luau` and the first check in `tests/new_regions.luau`. The dev menu picks the new numbers up by itself (checked with `DevSpecs.list`).

**For Artemis to decide:** the Magma Turtle proposal is its own commit (a73c525) and changes no game numbers. To use it, copy the six healths into `Config.luau`.

**Not checked:** anything in Studio, long numbers on screen ("1.7T" is within what `Format.short` can write), and weapon attachments together with these prices. The time per world boss (45 s) is assumed.
