---
name: lol-knowledge
description: "Use when watching or editing League of Legends footage."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [league-of-legends, lol, esports, video-analysis, editing, glossary, champions, items, runes, objectives]
    category: gaming
    related_skills: [lol-clip-montage, reels-video-editing, obs-recording-setup]
    data_source: Data Dragon (public CDN), refreshed by scripts/fetch_ddragon.py
---

# League of Legends — model of the game, for reading footage

This skill exists so that when a clip lands, the agent can say **what is happening and why it matters**
instead of describing pixels: which champion, which build, which objective is up, whether the fight was a
trade or an all-in, and whether the moment deserves S-tier placement in an edit.

## When to Use

- A LoL clip/VOD/recording needs to be understood, triaged, or edited (highlights, MVP match cuts, montages)
- Something on screen must be identified: champion, item, rune, buff, objective, kill banner, ability
- The user talks about their game in Persian slang («چمپ»، «کری»، «گنک»، «پاوراسپایک») and the intent
  must be mapped to an edit decision
- A highlight needs ranking (is this a real outplay or just a lucky last hit?)
- Patch questions: what does an item/keystone/objective actually do right now

## Ground truth and how it stays current

- **Bulk data is generated, not remembered**: `references/data/champions.md` (all champions + kit),
  `items.md` (Summoner's Rift shop), `runes.md`, `summoner-spells.md`. Header of each file carries the
  patch (`PATCH.txt`). Never quote a stat from memory when the file is one command away.
- **Refresh after a patch**: `python scripts/fetch_ddragon.py --out <skill>/references/data`
  (public Data Dragon CDN, no key; ~170 champion entries, ~300 items). The script shells out to `curl`
  because python TLS is unreliable on this host.
- **Objective timers and map rules** are in `references/objectives.md`, stamped with the patch they were
  verified against. If a season changes the map, update that file — do not let it silently age.
- **Ambiguity is a finding**: if the patch is newer than `PATCH.txt`, say so rather than guessing.

## The game in one page

- **5v5 on Summoner's Rift**, three lanes (top / mid / bot) + jungle; bot lane carries the marksman and
  support; one jungler farms neutral camps and ganks. Win by destroying the enemy **Nexus** after taking
  **inhibitors**; towers gate the map and grant gold.
- **Economy is the real scoreboard**: gold from minions (CS), kills/assists (with shutdown bounties),
  towers, and objectives. A 2k gold lead at 15 min is bigger than a 3-kill lead.
- **Power comes in spikes**: level 2/3/6/11/16, first completed item, boots upgrade, keystone scaling.
  Highlights almost always coincide with one side hitting a spike or the other side wasting one.
- **Objectives decide the map**: drakes (elemental → soul → Elder), Voidgrubs → Rift Herald → Baron,
  turret plates, scuttle crabs, blue/red buffs. A fight is *for* something — name it.
- **Roles**: top (bruiser/tank/split-push), jungle (tempo/ganks/objectives), mid (roam + burst/DPS),
  bot (marksman DPS), support (engage/enchanter/roam). A clip's meaning depends on the role: a support
  "1v2" is a different highlight from a marksman pentakill.

## Reading a frame (fast pass)

1. **Mode first**: Summoner's Rift HUD (minimap top-right? gold/CS bottom-right, KDA strip) vs ARAM
   (single lane, no recall to base), vs TFT (Reroll/Buy XP), vs client/post-game screens. Never edit a
   menu screen as if it were gameplay.
2. **Champion**: HUD portrait bottom-left + the model's weapon/silhouette; confirm with the splash/kit
   files. Do not guess from colours alone — Yone and Yasuo read alike at 360p.
3. **State**: level (portrait number), HP/mana bars, KDA + CS, item slots (component vs completed vs
   boots tier), trinket/wards, buff icons, dragon/baron timer at top when TAB scoreboard is open.
4. **Event**: the kill banner (see `references/reading-footage.md` for the full ladder), the kill feed,
   damage numbers, objective announcements, turret plating hits, pings.
5. **Context**: minimap tells numbers (is it 2v2 or 4v5?), waves tell tempo, fog tells who is missing.

## Moment value (what an edit should keep)

| Tier | Moment | Why it earns screen time |
|---|---|---|
| S | Pentakill / 1v3+ / Baron or Elder steal / base race / soul-point fight win | the story of the game; open or close on it |
| A | Double/triple kill, shutdown on a fed carry, tower dive survived, perfect engage→ACE | needs 0.3 s pre-roll and the real banner in frame |
| B | Solo kill in lane, flash-out, 2-for-1 trade, drake take under pressure | good B-roll, one beat each |
| Filler | farming, recalling, walking to lane, vision clearing | cut it; only use to set up tempo |

Rule: **the banner is the evidence**. `ACE`, `PENTAKILL`, `SHUTDOWN` are OCR-able; a multi-kill without a
banner is a guess. Keep the real banner frame and never invent a KDA.

## Mapping knowledge → edit decisions

- A kill is only readable if the viewer sees the **setup**: 0.6–1.2 s before the first hit, then the
  banner. Cut on action, keep the ability's wind-up (that is what makes it look skilled).
- **Build matters to the story**: first completed item (e.g. Blade of the Ruined King 3200 g vs
  Immortal Shieldbow) changes what the champion can do; if the clip is about a build, show the item panel.
- **Objective clips need the timer/announcement**, not just the last hit — pull the frame where the
  dragon/baron health bar drops below 10 % or the announcement banner appears.
- **Music/pacing follows stakes**: S-tier gets the drop + slow-mo, B-tier stays on the beat, filler is
  cut. See `lol-clip-montage` for the rendering side and `reels-video-editing` for the vertical cut.
- **Role-aware captions**: a support's engage is "the setup", not "the carry"; don't caption a tank's
  dive as a "1v9" if the minimap shows two allies.

## References

| File | Content |
|---|---|
| `references/data/champions.md` | every champion: tags, passive, Q/W/E/R names, one-line blurb (patch-stamped) |
| `references/data/items.md` | SR shop: name, total gold, tags, effect |
| `references/data/runes.md` | keystones + runes with short effects |
| `references/data/summoner-spells.md` | cooldowns + what a down spell means |
| `references/objectives.md` | map, timers, dragons/soul/Elder, grubs→herald→baron, plates, buffs, ARAM |
| `references/terms.md` | jargon EN→FA + abbreviations (CS, CC, AoE, TP, SS…) |
| `references/reading-footage.md` | HUD checklist, banner ladder, worked example, edit mapping |
| `scripts/fetch_ddragon.py` | refresh all data files for the current patch |

## Pitfalls

- **Don't infer the champion from 360p colours.** Use the HUD portrait crop + kit names; mislabelling a
  champion in an edit is worse than a generic title.
- **ARAM and SR clips are not interchangeable.** ARAM has no recall-to-base economy, constant 5v5, and
  different objective logic (no baron/drakes the same way) — a "macro" read there is nonsense.
- **Removed systems linger in guides.** Atakhan and Feats of Strength are historical now (wiki marks them
  obsolete); verify against the current patch before building a caption around them.
- **Item names are exact**: "Blade of The Ruined King" (not BORK in on-screen text), "Immortal Shieldbow".
  OCR + the items file, not memory.
- **A pentakill banner can outlive the play** by ~2 s: the kills happened before the banner. Cut on the
  last hit, not on the banner's appearance.
- **Persian user vocabulary ≠ literal translation**: «کری» = carry, «گنک» = gank, «پاوراسپایک» = powerspike;
  use `references/terms.md` so the edit matches what they asked for.
