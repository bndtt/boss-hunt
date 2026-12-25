# walk: creatures step instead of gliding

**Why it glided.** The walk did play, but its tempo was fixed (feet slid at about twice the ground speed, giants stepped as fast as small ones), the body rose exactly when both feet should be down, half the legs of the scarab, scorpion and lizard swept the wrong way, the Volcano Dragon and Nine-Tailed Fox had no walk at all, the Forest King and Sand Colossus nearly none, and a creature slid sideways while it was still turning.

**Now.** `fx/Creatures.luau` measures how far a creature was really carried and advances its steps by that distance, so feet follow the ground at every speed and size. Knees are solved from where the foot must be. Walking blends in and out, turning on the spot also steps, jumps to another place do not. The dragon leaves its rock and flies low, the fox prowls, the cobra slithers, the Forest King rocks in his robe, the Colossus pulls itself along on its whirl, the jelly hops.

**Shared files**
- `fx/Creatures.luau`: `GAIT` table and leg helpers above `MOVES`; all walk poses; `walked()`; `update()`; the loop at the end.
- `Tune.luau`: group "Walking" (5 lines) and `farmTurnSpeed`.
- `Game/Wander.luau` (own farm and neighbours) and `Game/Targets.luau` (herds): turn first, then walk.
- `dev/Showcase.client.luau`: "walk" now plays `march`. `docs/CONTRACT.md`: `play` modes.

**When merging**
- `phones` rewrites the same loop at the end of `Creatures.luau`. Take theirs (it also counts left-out frames), drop my `walkSmooth` line in Tune, but keep my `update()` body. They reuse one `pose` table: fine with this. The test "far away it updates less often" then needs their numbers.
- New creatures (sea, sky, Thunder God, Phoenix) still work unchanged: `w` is now a blend from 0 to 1. But their steps run on `t`, so their feet may slide. For each: add a line to `GAIT` (tests/walk.sh fails until it is there), take `g` as 4th argument and use `g` in place of `t * number` in the walking terms. Straight legs named `legFL...` or `legL/legR` can just call `legs("Name", PAIRS or TWO, w, g, p)`; sideways legs `crawl(...)`.

**Tests**: `sh tests/walk.sh` (add `poses` for the foot numbers), `sh tests/fx.sh`.

**Look at in Studio**: a farm with a Colossal boar, the dragon and the fox walking; a forest and a desert herd from the side; the dragon's rock sinking when it takes off and coming back when it lands; a giant that turns round.

**Not checked**: nothing was seen in Studio or on a phone; frame cost was not measured. Beyond "Stand still beyond" (220 studs, 100 on phones) neighbours' giants still stand like statues, as before: they do not move, so they do not glide.
