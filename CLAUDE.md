# Boss Hunt: project rules

Permanent Roblox project, separate from `../Roblox` (Benchmark Bonanza). Never edit or open that project from here.

1. Read `HANDOFF.md` for the current state and next steps.
2. Design, Artemis' ideas and technical notes: wiki hub `~/wiki/wiki/projects/boss-hunt.md`. Open only the leaf you need. New ideas from Artemis go into `boss-hunt-ideas.md`.
3. Module names and data shapes: `docs/CONTRACT.md`. Numbers: `src/shared/Config.luau`.
4. `GAME_STATE.md` explains the game and Artemis' intentions to outside AIs: Artemis connects ChatGPT to the GitHub repository for ideas. It must stand on its own, without the wiki. Update it whenever a mechanic, region, decision or idea changes.

## Needs Artemis' OK
Publishing, uploads, paid assets, Robux products, DataStores, every git push or remote, and any mouse or keyboard control. Artemis says when to push, at the end of a session; don't push on your own and don't keep asking.

**Allowed since 2026-12-24:** a local git repository, and committing each finished, tested piece without asking.

## How to work
- **Keep Studio open**: load changes through Rojo (port 34873), not by reopening. Never stop a Play session Artemis started. Screenshots through `tools/studio.py` are fine.
- **You are the orchestrator.** Do the 3D models, animation and visual design yourself. Give maths, server, gameplay and menu code to Sonnet helpers on high effort, one or two at a time, each with a complete brief and its own files.
- Heavy jobs one at a time (`nice -n 19`, Blender under `systemd-run --user --scope -p MemoryMax=6G -p MemorySwapMax=0`). This PC has no swap.
- Test only what changed. Look at every visual result in Studio before calling it done, and say what you didn't check.
- Little on-screen text, pictures and numbers instead; rounded-square buttons; nothing cut off on a small phone.
- **Dev settings:** every constant Artemis might want to adjust for looks or gameplay (glow, speeds, sizes, timings, spawn numbers) goes in the dev settings, so it can be changed while playing. Never bury one in a script.
- Weapons change damage, never soul odds. The server decides every result once.
- Explain things to Artemis in plain language. Show images as `[📷](file:///absolute/path)`.
- `HANDOFF.md` is the only status file. Rewrite it in place.
