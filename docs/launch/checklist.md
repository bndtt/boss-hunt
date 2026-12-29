# Launch checklist

Work from top to bottom. Written 2026-12-25; every Roblox rule below was read that day in Roblox's own documents (list at the end). Roblox moves its menus often: if a button isn't where this says, look for the same word nearby.

**Who does it:** 👤 = only you, Artemis. 🤖 = an agent can do it once you say so. ❓ = I couldn't confirm it in an official source.

**Two websites and one program**
- **Creator Hub** = https://create.roblox.com/dashboard/creations. Click your game there to see its left-hand menu.
- **roblox.com** = your normal account.
- **Studio** = the program the game is built in.

## The road in one look

| Stage | Who can play | What it needs |
|---|---|---|
| A. Published, still private | You, plus up to 10 invited friends | Parts 1 to 5 |
| B. Public for 16+ | Everyone Roblox has age-checked as 16 or older | Parts 6 to 9 |
| C. Ages 9 to 15 (Roblox Select) and 5 to 8 (Kids) | Almost everyone | Part 10: a fee or subscription, a good rating and **100 engaged players within 60 days** |

The wiki said both 100 and 500 engaged players. **The current number is 100.** It was 500 in summer, then 250, and dropped to 100 in November 2026.

---

## 1. Your account 👤
- [ ] **ID verified.** Your notes say this was done on 2026-12-06 for Bonanza. It belongs to your account, so it counts here too. Check: roblox.com → gear icon → **Settings** → **Account Info**; it shows a verified birthday. If not: **Continue with ID** and follow the phone steps.
- [ ] **2-Step Verification on.** Also done on 2026-12-06. Check it in the account's security settings. It is needed for ages under 16 and protects the game from being stolen.
- [ ] **Publish Boss Hunt from this same account.** Many permissions depend on who owns the game.

## 2. Finish before anyone else plays 🤖
- [ ] All branches you want are merged, tested in Studio and committed.
- [ ] **Saving works** (part 4). Without it, everyone loses everything when a server closes.
- [ ] A complete play from the first Jelly Spirit to the Volcano Dragon without errors.
- [ ] Unfinished things stay off: Underwater and Heavenly Palace, weapon attachments, daily tasks.
- [ ] **The locked regions are not in the published file.** 34 regions (6 to 39) are built and locked. While they are in the place file it has 34.5 MB (since the models are packed, 80.1 before), and Roblox publishes places up to 100 MB; players would not download them (`Locked.server.luau` removes them when a server starts), but the file on Roblox would hold all of them. This step isn't set up yet: the agent has to make a build that leaves out their files (meshes, `fx/regions`, `shared/regions`), and test that build from the first to the fifth region. If you want to open a region later as an update, it goes in with the next publish. 👤 decides how, 🤖 does it.
- [ ] Your gear button (dev menu) shows only for you. The code allows it in Studio and for the owner's account; check it with a friend's account in the private test.

## 3. Publish privately for the first time 👤
Publishing puts a copy on Roblox. It does **not** make the game public: a new game is only visible to you until you release it.

1. Ask the agent to build the place file, then open `~/Documents/BossHunt/BossHunt.rbxl` in Studio.
2. **File → Publish**. The *Game details* window opens.
3. Fill in the name, genre and description from `store_text.md`. Icon and pictures can wait for part 6.
4. Click **Save**. If it says "Save failed", wait a minute and try once more (this happened with Bonanza).

Then set these:

- [ ] **Mesh / Image APIs: ON.** Studio → **File → Experience Settings → Security → Allow Mesh / Image APIs**. *Why:* all our creatures, weapons and interface pictures are built from data while the game runs. With this off, the published game has **no models at all**, although everything looks fine in Studio. Official documentation confirms the switch. ❓ Our notes also say the owner must be ID verified for it; I didn't find that sentence in the current documents, but you are verified anyway.
- [ ] **Server size: 8.** Creator Hub → your game → **Configurations → Places** → the place with the star → **Access** → **Maximum Visitor Count**: `8` → **Save Changes**. *Why:* the village has 8 farms. A ninth player would have none. Use the website: older forum posts report that Studio refused numbers this low.
- [ ] **Avatar type: R15.** Studio → **Avatar** tab → **Avatar Settings** → top bar → **R15 Only**, then publish again. *Why:* the weapon scenes move R15 arms and legs. The older R6 body has fewer parts and would break them.
- [ ] **Voice chat: leave off.** It adds nothing here and only brings more to look after.
- [ ] **Copying: leave off.** Configurations → Places → your place → **Permissions** → *Allow users to download a copy* must be off, or anyone can take the game.
- [ ] **Screen direction:** nothing to do. Roblox games are landscape by default and we haven't changed that.

## 4. Switch on saving 👤 decides, 🤖 does it
DataStore is Roblox's permanent storage. It is off until you say yes, by project rule.

- [ ] You say: "Switch on saving for Boss Hunt." The agent does it as described in the saving branch's notes (`docs/merge/store.md`, once merged).
- [ ] **Test in the published private game, not in Studio.** Roblox warns that Studio uses the same storage as the live game, so **Enable Studio Access to API Services** stays **off** for the real game.
- [ ] Do this test yourself in the Roblox app:
  1. Beat three creatures, farm one, absorb one, buy something. Take a screenshot of power and gold.
  2. Leave, wait two minutes, join again. Everything must be there.
  3. Leave for 30 minutes. The welcome-back card must show gold.
  4. Join on your phone while the PC is still in the game. Nothing may double or vanish.
  5. Publish a small change, restart the servers (part 11), join again. Everything must still be there.
- [ ] **Deleting a player's data on request.** When Roblox receives such a request it can clean up for you, if it knows where the data is: Creator Hub → **Configurations → Data stores manager → RTBF Deletion → Create Template**. Type: **Standard Key**. The agent gives you the exact store name and key with `{UserId}` in it. Compare the sample output with a real key before **Create**.

**Don't go public until all five save tests pass.** A lost save is the one mistake players rarely forgive.

## 5. Sounds 👤 uploads or approves, 🤖 connects them
- [ ] Listen to every sound and piece of music first and throw out what you don't like.
- [ ] Creator Hub → **Development Items → Audio → Upload Asset**. Choose the file, give it a plain name ("Village music calm"), then **Upload**.
- Limits: `.mp3`, `.ogg`, `.wav` or `.flac`; under 20 MB; under 7 minutes; at most 48 kHz. An ID-verified account may upload 2,000 files per 30 days for free.
- Only upload what we made or have the right to use. "Found on YouTube" is not a right.
- [ ] Each file waits for moderation. Send the agent the list of asset numbers when they are approved.
- [ ] Listen once in the published game, on PC and phone. Files uploaded by you should work in your own game; a silent one usually means it isn't approved or lacks permission.

## 6. Icon, pictures and store page 👤
- [ ] **Icon:** square, 512 x 512. Creator Hub → **Configurations → Places** → starred place → **Icon** → **Change** → **Save Changes**. Look at it as small as 150 x 150 first: can you still see the hero and the fox?
- [ ] **Thumbnails:** 1920 x 1080, at most 3 MB for the home page. Same place → **Thumbnails**. Fill both tabs, **Home Page** and **Experience Detail Page**. Keep important things away from the bottom edge, where Roblox puts the player count.
- [ ] Activate 2 to 5 home-page thumbnails (**Edit active thumbnails** → tick **Active** → **Save changes** → **Start**). Roblox then shows each one to different people and prefers what works. Leave several active.
- [ ] **What these pictures may not show:** "violent contact", lots of blood, horrifying characters, or gambling machines. So show the moment **before** the hit: the hero facing the giant, not the blade inside it. Never call the soul opening a slot machine or show it that way.
- [ ] **Name, description, genre:** `store_text.md`. Creator Hub → **Publish settings → Game details**. Choose the genre with care: it can only be changed once every 30 days.
- [ ] **Search roblox.com for the name you want** before you decide. If a known game already has it, take another.
- [ ] A store video is optional. It must show real gameplay, without voice-over, songs with lyrics or advertising text, and you get 3 uploads a month. The clips in `clips.md` with big text on them are for TikTok and YouTube, **not** for here.

## 7. Age rating 👤
Creator Hub → **Publish settings → Content ratings → Get a rating**. Plan 15 to 60 minutes. The game needs a name, description and genre first.

**Do the whole questionnaire, although the first question is enough for 16+.** If you only answer that one, you get "Content May Vary": 16+ only, and no way to younger players. The full one tells you now whether we reach our target.

**Target: Mild.** Roblox describes Mild as "repeated mild violence ... mild fear-based content". That fits. Minimal says "occasional mild violence", and we fight all the time.

Answers from what the game contains today. Always answer for the strongest moment in the game; wrong answers can get the game and your account punished.

| Question | Answer | Why |
|---|---|---|
| Type of app | Game | |
| Violence? | Yes | You strike creatures |
| Against whom | Non-humans | Animals, monsters, golems. Players can't hurt each other. Look at the Jackal Guard and Obsidian Knight and check you agree: they walk upright but are monsters |
| World | Fantastical | |
| Style | Animated | Cartoon 3D |
| Reactions | Unrealistic | They burst into light and leave a soul |
| How it is shown | Often and close up, and also often and far away | Roblox suggests "Rarely and close up" for normal cameras, but our weapon scenes go close on purpose |
| Direct violence | Yes | A weapon hits a creature |
| Blood, gore | No | There is none |
| Scary parts | Yes, scary (not horrifying). Pick "not often" only if the examples beside the question agree | Roblox lists "non-realistic monsters" and "ominous music" as scary. The world boss darkens the sky |
| Gambling | No | Souls are won by playing. No betting, no casino pictures |
| Sexual content, bad language, alcohol or drugs, crude humour | No | |
| Buying digital goods | No, today | **Change this before the first Robux product goes on sale** |
| Paid random items | No, today | Souls can't be bought. See the warning below |
| Can players talk to each other | Yes | Roblox's normal chat |
| Block, report, chat moderation | Yes, yes, yes | Roblox has these built in |
| Limited to invited friends | No, unless you switch on private servers | |
| Hangout, free building, sensitive topics, links to other games, AI, sharing media, endless video feed | No to each | |

- [ ] Read the **Preview** page before **Send**. If it says Moderate, stop and find out which answer did it. Moderate still allows ages 9 to 15, but not the youngest.
- [ ] Repeat the questionnaire whenever an update changes an answer.

I couldn't test the questionnaire, so Mild is a well-founded guess, not a promise.

**Warning for later:** the wiki plans to sell a world boss summon for 99 Robux. Its soul has a random rarity, so Roblox may treat it as a *paid random item*, with rules about showing the odds and countries where it is banned. The same goes for selling gold if gold ever buys something random. Decide this before building the shop for Robux.

## 8. Devices 👤
- [ ] Creator Hub → **Audience → Access Settings**, look for **Devices**. ❓ Roblox's current pages mention this list there only for paid games, so it may sit somewhere close by.
- **On:** computer, phone, tablet. Most of our audience plays on phones.
- **Off for now:** console, until someone has played with a controller from start to end. VR stays off.
- [ ] Play 20 minutes on a real phone, best an old or cheap one: is anything cut off, is it smooth, does it get hot, can you hit Perfect with a thumb?

## 9. Private test with 5 to 10 people 👤
Use `test_session.md`.

1. Studio → **File → Invite early testers** → choose up to 10 Roblox friends → **Invite**. This works before the game is public or rated. They see a "preview" watermark.
2. **Age rule:** testers must be age-checked. If you are 18 or older, you can invite friends who are 16+. Younger testers must be your **Trusted Friends** on Roblox, and under 9 a parent has to approve. Ask the parents of every child, in person, before anything else.
3. At least two people must play **at the same time** on one server: real multiplayer has never been tested.
4. Fix what stopped people. Test again with new people, because the first ones already know how it works.

**Go on only if** most testers reach the Moon Wolf without your help, nobody loses progress, and at least half want to keep playing when you say stop. These limits are my suggestion, not a Roblox rule.

## 10. Going public 👤

### Day 1: ages 16 and up (free)
- [ ] Look at the store page as a stranger would, on a phone.
- [ ] Studio → **File → Publish** → **Continue** → answer the first question (**No** age-restricted content) → **Publish**.
- [ ] Creator Hub → **Publish settings → Manage Audience → Manage access → Public**. Make sure **Friends** is off (on would mean friends only) → **Save Changes**.
- [ ] **For the first day or two:** **Audience → Advanced Settings → Recommendations → Exclude from recommendations: ON.** People with the link can play, but Roblox doesn't show the game to strangers yet. When a day goes by without serious bugs, switch it **off**. *Why:* Roblox judges a game by whether strangers stay. Leaving within the first three minutes counts against it, so don't spend that first look on a broken day.
- [ ] Join from a friend's account that is 16+ and never tested the game.

### The same day: start towards ages 9 to 15
The review looks at 16+ players first, so start at once. Needed:

1. ID and 2-Step Verification: see part 1.
2. The full questionnaire with Minimal, Mild or Moderate: part 7.
3. **One** of these:
   - Roblox Plus or Premium that has been active for 2 months or more, or
   - a refundable fee of **1,000 Robux per game**: Creator Hub → your game → **Audience → Reach → Refundable publishing fee → Pay → Pay 1,000**. You paid this for Bonanza; it doesn't carry over.
   *My advice:* pay it only after the private test went well. You need it to reach under 16, not to release to 16+.
4. **100 plays by different "highly engaged players" within 60 days.** Such a player is age-checked 16+, has an account of some age, really spends time in Boss Hunt, and has bought something small **anywhere** on Roblox in the last 60 days. They don't have to buy anything from us. So 100 is harder than 100 visitors.
5. Roblox's safety review of the game.

- [ ] Follow the counter: Creator Hub → **Publish settings → Manage Audience**. It is updated about every hour.
- Once you are in, you need to keep at least 25 such players (staff post, July 2026).
- **Fee back:** Roblox's two pages disagree. One says automatically after 90 days, even if you never qualify. The other says after keeping 25 engaged players for 60 days. Both say: not if the game is removed for breaking rules.
- **Skip this:** the express review for 50,000 Robux. Never buy or trade fake plays; the check exists to catch them.
- **Ads, only if you want:** Ads Manager has a goal called *Roblox Kids and Select* that looks for exactly these players and stops when you have enough. It costs real money or Robux, and Robux turned into ad credit can't be turned back. First see whether people stay.

## 11. The first week 👤 + 🤖

**Every update, in this order:** commit → tests → try it in Studio → build → **File → Publish** with a one-line note → Creator Hub → **Configurations → Server management** → tick the place → **Restart Servers** → tick **Restart only servers with outdated versions** and **Delay server restart** (10 minutes) → **Restart**. Without the restart, old servers keep the old game.

| Day | Do | Don't |
|---|---|---|
| 1 (best a Friday afternoon) | Release. Post clip 1. Play on a public server for an hour and watch | Change prices or health |
| 2 | Fix crashes and lost progress only. Post clip 2 | Add new things |
| 3 | Switch recommendations on if day 2 was quiet. Look at the funnel | Judge by a handful of players |
| 4 | Fix the step where most people stop. One change, so you can see what it did | Change five things at once |
| 5 | Post the clip style that did best again, with another creature | |
| 6 | Thank players and read every comment. Write down what is asked twice | Argue |
| 7 | Compare with the days before. Decide on the next update | |

**Where to look:** Creator Hub → your game → **Analytics**. Data only comes from the published game, never from Studio, and takes a while.

| Page | Question it answers | What we already send |
|---|---|---|
| Funnel | Where do new players stop? | Joined, First strike, First soul, First choice, Second species, First weapon bought, Forest King, Sand Colossus, Volcano Dragon |
| Retention | Do they come back the next day (D1), after a week (D7)? | Automatic |
| Engagement | How long do they stay? How many are gone after 5 minutes? | Automatic |
| Acquisition | Where do they come from? Did the clip help? | Automatic |
| Economy | Do players have gold and nothing to buy? | Gold from the farm, spent in the shop |
| Custom events | How strong are players when a boss falls? | BossBeaten, SoulsInSession |
| Performance, Error report | Does it run badly on phones? | Automatic |

- Compare with the **benchmark** Roblox draws in the charts (games with similar players), not with numbers from videos.
- With fewer than about 100 new players a day, one group of friends can move every number. Watch people instead.
- Roblox names the early leavers (about the first 1 to 3 minutes) as one of its most important signals. So the first fight and the first soul come before everything else.

## 12. When an update goes wrong

**First decide: is progress being lost or are people cheating?**

**Yes → close the game first.** Creator Hub → **Publish settings → Manage Audience → Manage access** → **Playtest** → **Save Changes**, then **Configurations → Server management → Restart Servers**, this time without "only outdated", so everybody leaves. Ten closed minutes are better than a thousand broken saves.

**Then, or if it is only annoying, go back:**
1. **Clean way (a few minutes, with the agent):** say "undo the last update". The agent reverts it in git, runs the tests and builds. You publish and restart the servers. Git and the game stay the same.
2. **Quick way (without the agent):** Creator Hub → **Configurations → Places** → starred place → **Version History** → **Restore** next to the last good one. **This alone changes nothing for players.** Open the place in Studio from the Creator Hub, **File → Publish**, then restart the servers. Tell the agent afterwards, or the next update brings the bug back.
3. Join and check that power, gold and farm are right.
4. Tell players in one honest sentence (`store_text.md` has one ready).

**Before every update that changes how saves look:** going back is risky. Our save code refuses a save written by a newer version, on purpose, so nothing is destroyed. Players would see "This server is out of date" until a fixed new version is out. Today every save is version 1 (`Save.VERSION`), so there is nothing to worry about yet. When that number goes up, fix forward instead of going back.

---

## What I couldn't confirm
- Where the device list is in today's Creator Hub.
- That Mesh / Image APIs need an ID-verified owner.
- Which of the two refund rules for the 1,000 Robux applies.
- How many minutes a "highly engaged player" must play: Roblox doesn't say.
- The rating itself, until you fill in the questionnaire.
- Anything inside the Creator Hub: I read the documents, not your account.
- Your notes of 2026-12-06 describe a "Beta mode" switch. The current documents describe "Exclude from recommendations" instead; I think it is the same idea.

## Sources, all read 2026-12-25
Official documents, in the version Roblox published on 2026-12-24:
- [Kids and Select](https://create.roblox.com/docs/production/publishing/kids-and-select) (100 players, what counts, fees; page last changed 2026-12-09)
- [Create and publish games](https://create.roblox.com/docs/production/publishing/publish-games-and-places) (release steps, early testers, fees, audience)
- [Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings), [Account verification](https://create.roblox.com/docs/production/publishing/account-verification)
- [Icons](https://create.roblox.com/docs/production/publishing/experience-icons), [Thumbnails](https://create.roblox.com/docs/production/publishing/thumbnails), [Genres](https://create.roblox.com/docs/production/publishing/experience-genres)
- [EditableMesh](https://create.roblox.com/docs/reference/engine/classes/EditableMesh) (Mesh / Image APIs), [Avatar settings](https://create.roblox.com/docs/studio/avatar-settings), [Voice chat](https://create.roblox.com/docs/chat/voice-chat) (where Maximum Visitor Count is), [Mobile](https://create.roblox.com/docs/input/mobile)
- [Data stores](https://create.roblox.com/docs/cloud-services/data-stores), [Right to be forgotten](https://create.roblox.com/docs/cloud-services/data-stores/right-to-be-forgotten), [Audio](https://create.roblox.com/docs/audio/assets)
- [Update games](https://create.roblox.com/docs/projects/update-games), [Version history](https://create.roblox.com/docs/projects/version-history), [Discovery](https://create.roblox.com/docs/discovery), [Analytics](https://create.roblox.com/docs/production/analytics/analytics-dashboard), [Ads Manager](https://create.roblox.com/docs/production/promotion/ads-manager)
- [Paid random items](https://create.roblox.com/docs/production/monetization/paid-random-items)

Roblox staff on the DevForum:
- [Making Publishing Easier](https://devforum.roblox.com/t/making-publishing-easier-our-vision-and-whats-coming/4865780), 2026-09-11: 250 down to 100 in November 2026, early testing, express fee 50,000
- [Kids and Select Global Launch](https://devforum.roblox.com/t/roblox-kids-and-select-global-launch-upcoming-updates-to-eligibility-ads-manager-and-expedited-review/4685717), 2026-06-16: the older 500 (update of 2026-07-16), and 25 to stay in

Not official: [forum thread on small server sizes in Studio](https://devforum.roblox.com/t/unable-to-set-server-sizes-to-below-11/2486632).
