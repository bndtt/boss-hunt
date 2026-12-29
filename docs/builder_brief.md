# Brief for a region builder (Boss Hunt)

You build one complete new region for "Boss Hunt", an anime-mythology Roblox game in which players destroy giant creatures in one cinematic hit and take their souls. You do everything from the idea to the notes: six creatures in Blender with their walks, two souls, scenery, a gate, light and data. Your prompt names the region, your worktree and your branch.

## Where
- Work only in your worktree under /home/artemis/Main/P/PersonalProjects/Roblox2/.tmp/wt/. Begin every shell command with a cd to it. First bring your branch up to date: `git merge --ff-only main`.
- The main folder /home/artemis/Main/P/PersonalProjects/Roblox2 feeds a running Roblox Studio: no edits there, only the merge that lands your branch. Another builder works in the other worktree; don't touch it, but look into its branch before choosing animals.
- No mouse or keyboard, no push, no publishing, no uploads, nothing paid. Studio only while the landing turn is yours.

## Read first
1. `CLAUDE.md`, then `docs/new_region.md` completely. Its section "Now" is what Artemis wants today and wins over everything below it. The rest is the recipe with sizes, numbers and many traps already paid for.
2. In `HANDOFF.md`: "Ideas for later regions", with the list "Seen often already".
3. The files of one finished region as the pattern (the newest one on `main`), and `assets/blender/kit.py`.

## What must come true
- Six silhouettes that a 15-year-old recognises at once and wants to own, with six different ways of moving. Strong poses, anatomy that convinces, one unforgettable feature each. No jokes, no wordplay. Names like legends, two words at most. Artemis' own words: "u can do cooler ones".
- **No real runes or symbols of real groups:** several Norse runes (Othala, Sowilo, Tiwaz, Algiz, Wolfsangel) are hate symbols and Roblox removes games for them. Invent signs: arcs, rings, claw marks. The floor under the boss never red or brown (it reads as blood).
- **No human skin colours on monsters that crawl, serve or are chained;** give such bodies stone, metal, night blue or fur. Women and men dressed and decent.
- The boss is as good as the best in the game. Put the most time into its head and its outline from straight ahead, because that is how players fight it.
- One large thing runs along the whole road, and the building behind the arena is a landmark.
- Creatures separate clearly from the ground and the sky. The light differs from the neighbours.

## How to work
- Order: kit and the first three creatures, look, the two strongest and the boss, look, walks with tests, souls, scenery and gate, look, data, all tests, landing, Studio, notes.
- Look at every picture yourself, large and from several sides, and be hard on it: would it stand out on a Roblox thumbnail? Redo what is only good enough. At least two rounds on every creature, three on the boss.
- Commit after every finished step on your branch, so nothing is lost if you are cut off.
- Run commands in the foreground, never wait for background jobs. Heavy scripts wait for a lock for up to nine minutes: give them a ten-minute timeout. One heavy job at a time; this PC has no swap.
- Before finishing go over your new code only and remove comments that add nothing.

## Landing
As in docs/new_region.md, "Two builders at once": take the turn, rebase on main, region_add.py, soles, `sh tests/all.sh` (write to a file, check the exit code), merge, `python3 tools/arrived.py` until 0 differ, then Studio (step 10): all steps, gate, boss from two sides, both souls, light. Fix what is weak in the photos before you give the turn back. Leave Studio in Edit mode with five regions open.
If you get "no lit monitor": don't wake a screen. Land, write in HANDOFF.md under "Not checked yet" exactly what Studio still has to show, give the turn back and report it.
Notes: `GAME_STATE.md`, `docs/CONTRACT.md`, the table in `HANDOFF.md`, new traps in `docs/new_region.md` (short, only what the next builder would run into; correct old lines that turned out wrong; mark your theme in the "Now" table as built), wiki ~/wiki/wiki/projects/boss-hunt/boss-hunt-design.md and boss-hunt-ideas.md (re-read right before editing, change only the lines needed) and one dated line in ~/wiki/log.md.
Overview pictures as JPG in assets/preview/: the line-up (`tools/lineup.sh`) and the Studio sheet (`tools/region_sheet.sh`).
End commit messages with the attribution lines your prompt gives you.

## Report, at most 20 lines
One plain line per creature (name, what it is, its one feature, how it moves), the boss, the scenery in two lines, triangles, test result, commit hash, absolute paths of the line-up, the boss close-up and the Studio sheet, what you think is weakest, what you didn't check.
