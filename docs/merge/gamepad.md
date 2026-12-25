# gamepad: playing with a controller, and two players on one server

Contains `servermerge` (cheats, store, daily, attach) and `uibugs`, conflicts in `Hud` and `StrikeControl` solved. Merge those first or take this branch for all. The daily and attachments pages, still switched off, pass the same controller tests.

**Controller, fixed** (`sh tests/pad.sh`: real menus and controls, Roblox's selection imitated)
- Tapping the soul open with A went on to press ABSORB. The choice now waits until the tapping stops.
- D-pad and stick left every menu for the HUD behind it. A menu keeps the selection, also with a controller picked up later.
- R2 also clicks at the pointer in Roblox (known bug, devforum 32334). Triggers are held back while a menu is open.
- B did nothing on the farm-full page; it goes back. The pictures there, which do nothing, are passed by.
- The shop started on its close button; now on the weapon in the hand. Buying the last place kept a hidden button selected.
- A jump closed a reward or welcome card unseen (`padCardWait`, dev menu).
- After Home, shrine or a strike the HUD button stayed selected: stick and A dead. Now let go, also with B.
- Hint on PlayStation said X, its square button. New: Y shown on the resident it would retire, for controllers only.

**Two players, fixed** (`sh tests/together.sh`: real server, up to nine clients)
- A slow loader saw too many seconds for rare, bell and world boss (12 s of loading = 12 s wrong). Messages carry `sentAt`.
- A player who came into a full server before the last one was gone never got a plot.
- Others had no weapon in their hand: attribute `Weapon`, new `Game/OthersWeapons.luau`.
- All jumps put everybody on one spot: new `src/server/Bodies.server.luau` lets players walk through each other.

**Shared files:** `Main.server.luau`, `Net`, `Flow`, `Farm`, `Travel`, `Modal`, `Choice`, `Shop`, `Main.client.luau` (2 lines), `Tune` (1 line), `tests/roblox.luau`. A module added to `Main.client` needs its name in `tests/client.luau`. A new menu needs its own ScreenGui and `Modal.focus`.

**Look at in Studio:** the Y on a resident's tag; the □ in our font; a second player's weapon (Studio, Test, 2 players).
**Only a real controller shows:** Roblox's own selection path and frame, whether R2 is held back, whether R2 strikes at all (X does), whether walking stops when a menu opens.
**Only two real players show:** how another's strike looks from outside, somebody standing in your scene, positions arriving late.
**Open:** Home, shrine, shop button and boss card need the controller's View button first; nothing tells so. D-pad left, right and down are free for them.
