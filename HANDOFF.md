# Boss Hunt: handoff

Updated 2026-12-24, evening. Rules: `CLAUDE.md`. Design: wiki `boss-hunt`.

## Right now
Forest road, village and boss work from start to finish. The interface has the **palace look** Artemis chose on 2026-12-24 (style 1 of 3): lacquer panels, gold frames, curved roofs, 3D icons. Desert and Lava are designed, not started.

- Studio was open on `~/Documents/BossHunt/BossHunt.rbxl` with Rojo connected on port 34873. After a PC restart, start Rojo again (wiki `boss-hunt-tech`); Artemis then types 34873 over 34872 and clicks Connect. After closing Studio, run `tools/build.sh` before opening the place.
- Local git repository on `main`, no remote. Commit each finished, tested piece. No push.

## Checked in Studio 2026-12-24
- Whole Forest run through real server requests (`tools/check.py forest_run`): seals, sealed boss, King, Jingu Bang, farm, replace, retire. This was before the retune.
- Real client flow once: strike, opening, farm, absorb, seal lighting, a new creature arriving, Home and shrine jumps.
- Rare spawn: beam, card, countdown, leaving after 60 s, refusals. Openings of Bamboo Bear and Wild Boar. Colossal Forest King capped at 70 studs on the farm.
- Fights at step edges: 30,060 setups calculated, none off level ground (`tools/check.py fight_room`); Sun Spear on a giant and Jade Saber photographed.
- Palace interface: HUD, choice, shop, timing bar, rare, retire, reward and popup cards, on a narrow window.
- Dev menu: opens, a health change shows at once, bad values refused.

## Not checked yet
1. **Real clicks and drags:** strikes by hand, travel buttons, dev menu sliders.
2. **Phone layout (667x375):** only calculated. "Current device" menu in Studio.
3. Thunder Hammer and Jingu Bang at step edges; winning a rare spawn; the boss coming back.
4. The retuned Forest played by a person. The simulation says 6:45 with taps, 4:52 with perfect hits, at most 12 fights in a row in a typical run (1 in 10 runs reaches 15).
5. The choice of which resident to replace, in the new look. Frame rate since the new interface.

## Known problems
- **Other players can't see your giants.** Artemis wants everyone to see them; residents are only drawn for their owner.
- Tapping the dev menu during a soul opening also skips a step.
- Buying only the Hammer is as fast as buying both weapons, so the Spear isn't needed.
- Server doesn't check distance to a creature, because herds only exist on each client.
- Server size must be set to 8 in Studio's game settings.
- Smith, soul book, bell and board are scenery only. The Boar shares the Bull Demon's soul.
- Sounds are Roblox's few built-in ones.

## Next steps, in order
1. The checks above, with Artemis playing.
2. **Show other players' giants** on their farms. Then the **Desert** (5 creatures, boss, souls, theme, gate), then Lava. Lists in `boss-hunt-design`.
3. Artemis hasn't judged the weapons yet. Ask again once they have tried all four, then polish the weakest.
4. Retune the economy per region, then world bosses by the balance rules in the design.
5. Launch must-haves: saves (then offline gold), sound, phones, first-minute guidance, analytics.

## Commands
- Compile check and place file: `tools/build.sh`. Rules tests: `tools/bin/luau tests/run.luau`
- Photograph a scene: `python3 tools/show.py out.png "strike JinguBang ForestKing full" 1.0 2.0 2.7` (also `open|absorb|farm <creature> <rarity 1-7> <size 1-4>`)
- Photograph places: `python3 tools/views.py out.png "spawn|0 9 30 0 14 -60" "do|gate 3"` (also `do|herd`)
- Photos from this session: `.tmp/2026-12-24/`
- Checks in the running game: `python3 tools/check.py forest_run --fresh` (stops after 52 s; run again without `--fresh` until the King falls) or `fight_room`
- Studio-only commands (workspace attribute `Show`): listed at the top of `src/client/dev/Showcase.client.luau`, e.g. `hunt 0.6`, `choose farm`, `shop`, `ui reward`
- Interface art: `python3 assets/ui/build.py`; icons first with `assets/blender/icons.py`
- Rebuild models and restart live sync: wiki `boss-hunt-tech`
