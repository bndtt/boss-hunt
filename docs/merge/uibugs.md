# uibugs: client and menu bugs

Every fix is its own commit; each has a test that fails without it, unless it says otherwise.

**Fixed**
- Joining with models still loading: an old State closed the ABSORB/FARM choice for good (server keeps answering `pending`, player stuck). `Main.apply`, `Farm.sync`.
- HUD stayed hidden, and a death was not tidied up, until a farm resident's model had loaded. `Farm.release`, `releaseAll`.
- A rare spawn announced while models load was put on the road twice; one copy stayed for good. `RareSpawns`.
- A seal won while the gates still load stayed dark. `fx/Gates.update`.
- Shop or stats could open over the reward or welcome card, or during a strike that waits for the server, and then lay over the scene. `Hud.openMenu`.
- The reward card and a world boss's soul cut off a held press. `Flow.setHolding`, one line in `Main`.
- E or X pressed during a tap swallowed the next tap. `StrikeControl.begin`.
- A second Nine-Tailed Fox with room on the farm said "FARM FULL 1/6"; now "ONLY 1 PER FARM".
- Farm-full page: a quick second press of a gamepad's A could take the first resident; it now waits 0.45 s, not 0.25 (no test).

**Layout, by calculation** (`tests/layout.sh`: 568x320 to 1920x1080, two top bar heights, notches, six residents, very large numbers)
- Nothing was cut off except the farm-full page's and shop's bottom tassels: both moved up 10 and 4 pixels.
- Close buttons, the farm-full page's green buttons, the shop's farm button, book arrows and the power panel take a finger outside their edges (`Reach` in `Kit.button`): at least 38 pixels now, was 27 to 37. They look the same.
- The rare spawn's card lay over the shop button on phones; it now keeps clear below it.

**Shared files:** `tests/roblox.luau` (Vector2 maths, GUI positions, a few signals), `tests/fx.luau` (one test), `fx/Gates.luau` (five lines), `ui/Kit.luau`, `ui/Screen.luau`. If `phones`, `walk` or `regions` also changed `Farm.sync` or `Gates.update`, keep both sides.

**Run:** `sh tests/client.sh`, `sh tests/layout.sh`, `sh tests/fx.sh`.

**Look at in Studio:** the close button and green buttons still react when tapped just outside their edge; the rare card on the iPhone view; a second fox.
