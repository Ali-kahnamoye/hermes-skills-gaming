---
name: lol-companion-tools
description: "Use when building a LoL companion, stat or overlay app."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows]
metadata:
  hermes:
    tags: [league-of-legends, live-client-data-api, riot-policy, companion-app, overlay, desktop]
    category: gaming
    related_skills: [lol-knowledge, py-side6-gui-design]
---

# League of Legends companion apps (stats, coaching, overlays)

Everything here is about **software that reads a player's match**, not about editing footage
(that is `lol-knowledge`). Use it for stat trackers, post-game reviewers, build helpers and overlays.

## When to Use

- The user asks for an app that watches their League match, a "coach", an overlay, a build/win-rate helper.
- Any tool that would read the League client, its local API, or match data.
- The user asks "is this allowed?" / "will I get banned?" about a League tool.

## Rule 0 — the policy gate decides the product, before any code

Riot's Third Party Applications article forbids: exposing intentionally obfuscated information,
taking actions on your behalf, **drawing conclusions for you during gameplay** ("we want to see you
play the game first, then analyze and reflect later"), and **altering your field of intelligence
(e.g. global ult alerts)**.

The design test, one question: *does this thing tell the player something to do while the match is
live?* If yes, it is in the forbidden bucket even though it reads no memory. Move it:

| Product shape | Verdict |
|---|---|
| Pre-game plan (comp read, build order, objective clock) | allowed |
| Passive in-game recording of the official API | allowed (same class as sanctioned stat trackers) |
| Post-game review: gold curve, deaths, missed windows, build check | allowed — the explicitly endorsed order |
| Live gank/objective/"all-in now" advice, timer overlays, voice alerts | **forbidden** |
| Memory read, injection, hook, driver, minimap screen-scrape, scripting | **forbidden** |

Say this out loud to the user on the first turn if their request lands in the forbidden rows, then
propose the pre/post-game equivalent — it usually keeps 80 % of the value. Full quotes, the
feature table and the support-ticket route: `references/riot-policy.md`.

## Rule 1 — there are exactly two legal data sources

1. **Live Client Data API** while a match is running: `https://127.0.0.1:2999/liveclientdata/allgamedata`
   (self-signed cert → `verify=False`), plus its siblings (`/playerlist`, `/eventdata`).
2. **Data Dragon** (`https://ddragon.leagueoflegends.com`) for static champion/item/spell data.

Anything else means either a Riot API key (per-user, asking permission) or a scraped stats site
(ToS problem — do not). Schema, field map and parsing gotchas: `references/live-client-api.md`.

## Procedure

1. **Place the features in time** using Rule 0. Write down what appears pre-game, what is silent, what
   appears post-game — the UI states follow from that decision.
2. **Poll in a worker thread**, once per second, and keep the last snapshot. `404`/connection refused
   means "not in a game" before the match and "match over" afterwards: the same signal drives both the
   empty state and the transition to the review.
3. **Record a timeline** rather than analyzing live: append a sample every ~2 game-seconds (gold, alive
   counts, risk reads, objective states). The review is computed from this list, so a 30-minute match
   costs ~900 rows, not 900 HTTP bursts.
4. **Derive objectives from the event log** (`DragonKill`, `BaronKill`, `HeraldKill` with `EventTime`)
   once the first one happens; only the first spawn comes from a schedule, and that schedule must be
   re-verified per patch. Read the current numbers from the `lol-knowledge` skill (its objectives
   reference) instead of hardcoding them here.
5. **Present**: pre-game plan → a single "recording" state with no analysis → review. Enforce it in code
   (`if phase == "live": hide every advice panel and the overlay`), not by convention.
6. **Test against a fake endpoint** before a real match: `references/fake-endpoint-testing.md`.

## Pitfalls

- **Spells live under `allPlayers[i].summonerSpells`.** Parsing the player dict for `summonerSpellOne`
  returns nothing, so the jungler is never identified and every "enemy jungler" line shows a placeholder.
  Read the nested block, fall back to the flat layout only if it is missing.
- **`KillerName` / `VictimName` are summoner names; `championName` is separate.** Match deaths against
  both sets or the post-game death list silently stays empty in real games while working in a demo that
  used champion names.
- **Enemy coordinates are not in the payload.** Do not write code that assumes you can see them; strip any
  `position` on the opposing team before analysis and state that in the docs — it is the difference
  between "coach" and "maphack" in a reviewer's eyes.
- **`gameTime` restarts near 0 on the next match.** Use that reset (a drop of more than a few seconds) to
  clear the previous recording, or match two games together and produce nonsense.
- **Objective tables age.** Baron 20:00, Dragon 5:00/5:00, Herald 15:00, Voidgrubs 8:00 were current, and
  Atakhan is already removed; hardcoding last season's numbers is the classic wrong answer. Verify on the
  wiki per patch and label first-spawn values as approximate in the UI.
- **Before blaming the server, check the client process.** A simulator that reports zero requests is
  usually talking to nothing because the app was closed — `ps -W | grep -i <AppName>` first.
- **Never ship a live verdict "just because it is only advice".** "Take Baron now" and "jungler is coming"
  are precisely the categories the policy names, regardless of how the data was obtained.

## References

| File | Content |
|---|---|
| `references/riot-policy.md` | exact policy quotes, allowed/forbidden feature table, support-ticket route (there is no support email) |
| `references/live-client-api.md` | endpoint list, payload field map, parsing rules that actually work |
| `references/fake-endpoint-testing.md` | stand up a fake `127.0.0.1:2999` match to test pre/live/post end to end |
