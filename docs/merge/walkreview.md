# walkreview: second look at the walk

Contains all of `walk`: merge this branch instead of it. Read `docs/merge/walk.md` too; its notes still hold, with the changes below.

**What was wrong and is fixed**
- Toes and heels were turned into the ground with the leg: 0.2 to 0.9 studs, four times that on a Colossal, 3 on the fox's folded back legs. Each leg now slides up into the hip by exactly what its foot needs.
- Jackal Guard and Obsidian Knight bent their knees backwards.
- The Jackal's staff stabbed the ground, the Cobra's neck tipped off its coil, the fox and turtle rolled their feet into the ground.
- The Fire Lizard's step was longer than its legs reach, so it slid.
- Capped bosses on a farm (Colossal fox, Forest King, Sand Colossus, dragon) hurried at a Colossal's speed; they now walk by their real size (`Game/Wander.luau`, `pace`).

**New files**
- `fx/Soles.luau`: contact points of the feet, made from the meshes by `python3 tools/soles.py`. **Run it again after merging or remodelling a creature with hanging legs** (it reads the `leg =` lines of `GAIT`). A creature that is missing there still walks, but its toes may sink.
- `tests/strips.sh` + `tools/walkstrips.py`: pictures and foot numbers without Studio, in `assets/preview/walk/`.

**Shared files touched**: `fx/Creatures.luau` (`legs`, `limbsOf`, a few walk lines), `Game/Wander.luau`.

**Look at in Studio**
1. A Colossal boar, turtle or sphinx from the side: feet on the grass, legs not poking out of the back or hip.
2. Jackal Guard: the thigh comes through the front of the kilt a little.
3. Volcano Dragon starting and stopping: its rock sinks into the ground in 0.3 s. It flies sitting; its legs are part of the body.
4. Nine-Tailed Fox: the lowest tails dip 2 to 3 studs into the ground, as they partly do when standing.
5. A resident that turns round, and a neighbour's farm when you walk up to it (giants stand still beyond "Stand still beyond").

**Not checked**: Studio, real frame cost, phones. A planted foot still slips about a quarter of the way on average, mostly while one foot takes over from the other.
