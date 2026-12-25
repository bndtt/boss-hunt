# Phoenix (branch `phoenix`)

**Merge `thunder` first.** This branch contains `thunder` up to `845fa23` and uses its hooks. If `thunder` gained commits since then, conflicts can only be the neighbouring lines for the two bosses in `Creatures`, `Palette`, `Preload` and `Config`: keep both.

**Done:** model (`assets/blender/creatures_phoenix.py`), warning, arrival, idle, hit reaction, fall, leaving, farm walk; own soul (`souls_phoenix.py`) with its own opening.

- Arrival: a new star circles over the place while the bell warns, then dives and lands as the bird; its feathers catch fire one by one.
- Health: ten burning wing feathers go out from the tips inwards; a charred quill stays under each.
- Fall: last cry, a heap of ash with a glowing heart, then a small golden phoenix rises and flies away. Not beaten: it flies off.
- Soul: a cold black egg in ash. Every tap heats it in the colour of that rarity, up to white-hot, and lights one of seven flame feathers. The last tap sends a wall of fire up the screen, and the silhouette comes out from behind it.

## Files
- New: `fx/worldbosses/Phoenix.luau`, `fx/worldbosses/SoulPhoenix.luau`, meshes `Phoenix*`, `SoulPhoenix`.
- `fx/WorldBoss.luau`: one more hook, `onHit(chest, power)`, called when the leap lands, if the boss has it. The fox has none.
- `fx/SoulOpening.luau`: a soul's trick may have `burst(color)`; it answers how many seconds to wait before the silhouette.
- `Creatures` (info, moves), `Palette`, `Preload`, `Tune` (group "Phoenix", 6 settings), `Config.world.bosses` (third, so it comes after the Thunder God).

## Look at in Studio
1. `world` three times (fox, Thunder God, Phoenix), then `world hit 0.6`: do the dark feathers read as health from the player's distance?
2. The dive (`phoenixDive`): is the bird in view, and does it land without a jump?
3. The ash: does the squashed body look like a heap (`phoenixAsh`, `phoenixReborn`, `phoenixFlight`)?
4. Its soul at Normal and Celestial, on a phone and on a wide screen: does the fire cover everything and is the silhouette seen after it (`phoenixBlaze`)? The egg glows by itself from Legendary on.
5. On a farm, size 3 with `limit`: feet on the ground while walking, wings and train inside the plot.

## Not checked
Nothing was seen in Studio: neon brightness, particles, sounds and frame rate are untested. It has 68 meshes, the fox 73.
