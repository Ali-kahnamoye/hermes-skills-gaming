# Reading LoL footage — checklist, banners, worked example

## 1. Frame checklist (in this order)

1. **Mode / screen**: SR HUD has a minimap top-right, KDA+CS bottom-right, ability icons bottom-centre.
   ARAM is one lane, no recall. TFT shows Reroll/Buy XP. Client/menu screens have flat UI panels.
2. **Champion**: HUD portrait (bottom-left) → confirm from `data/champions.md`. Weapon silhouette and
   colour help but are unreliable below 480p.
3. **Level & items**: number on the portrait; item slots (component vs completed vs boots tier); elixir.
   A completed item in the slot is a **powerspike** — the moment a clip becomes possible.
4. **Score state**: KDA strip, CS, team gold (TAB scoreboard), turret count, dragon/baron icons.
5. **Event on screen**: kill banner, kill feed icon, damage numbers, objective announcement, plating hit,
   ping spam.
6. **Map context**: minimap (numbers in the fight), wave position (tempo), fog (who is missing).

## 2. Kill banner ladder (the OCR targets)

| Banner | Meaning | Edit value |
|---|---|---|
| `FIRST BLOOD` | first kill of the game | B — context, not climax |
| `DOUBLE KILL` / `TRIPLE KILL` / `QUADRA KILL` / `PENTAKILL` | multi-kills within the window | A → S at quadra/penta |
| `ACE` | one team fully dead | S if it comes from a fight, A if cleanup |
| `SHUTDOWN` | killing a spree/bounty target | A — bounty gold story |
| `EXECUTED` | killed by minions/tower/neutral | comedic or tragic beat |
| `an enemy has been slain` / `you have been slain` | normal kills/deaths | B / context |
| `killing spree` → `dominating` → `godlike` → `legendary` | streak milestones | B — set up the shutdown later |
| `inhibitor destroyed` / `turret destroyed` / `dragon slain` / `baron slain` | objectives | A when contested |
| `VICTORY` / `DEFEAT` | end screen | outro card only |

Banner lifetime is ~2–3 s and the **kill happened before the banner** — cut on the last hit.

## 3. Combat vocabulary (what the play actually was)

- **Trade**: both sides exchange damage and back off — good footage, low stakes.
- **All-in**: commitment to kill; one side dies. This is the highlight unit.
- **Poke / harass**: chip damage before an engage.
- **Gank**: jungler (or a roamer) arrives to make a lane fight unfair.
- **Dive**: killing under the enemy turret; the risk is the story.
- **Invade / counter-jungle**: stealing camps — tempo, not kills.
- **Engage / disengage / peel**: who starts the fight, who saves the carry.
- **CC chain**: overlapping stuns/knock-ups; the clip is the chain, not the final hit.
- **Kite / juke**: spacing and dodges; best shown at 0.5× speed.
- **Ult economy**: an ultimate burned for nothing is the setup for a lost fight 30 s later.

Damage types: **physical / magic / true**; mitigation: armor / magic resist / shields / healing reduction.
Hard CC (stun, knock-up, suppression, fear, charm, taunt, sleep) stops actions; soft CC (slow, root,
silence, blind, disarm, ground) limits them. A caption that says "stun" for a root is a tell that the
agent did not read the frame.

## 4. Worked example (verified clip c08)

`G:/lol video/game play/League of Legends (TM) Client 2026-07-13 00-12-33.mp4`, 30.2 s, Summoner's Rift.
OCR events: `DOUBLE KILL` ~7.5 s; `TRIPLE` 13.0; `ACE` 16.5–17.0; `TRIPLE` 17.5–18; `ACE` 21–24.
Read: a **Yone** (Fighter/Assassin, kit Mortal Steel / Spirit Cleave / Soul Unbound / Fate Sealed)
game where the player wins a multi-kill chain and closes with an ACE. S-tier body = **16.2 → 24.3**
(the ACE plus the fight that sets it up); B-roll = the 7.5 double kill. Captions should use the real
banners (`ACE`), not invented KDA numbers.

## 5. Knowledge → edit mapping

| Question the edit asks | Where the answer lives |
|---|---|
| Is this a highlight? | banner ladder + minimap (numbers) + bounty (`SHUTDOWN`) |
| Where do I cut? | 0.6–1.2 s before first hit → last hit; keep the banner frame |
| Why does it look skilful? | ability wind-up + CC chain + HP bars; keep the setup |
| What is the story? | objective timer on screen (baron/soul point) + build powerspike |
| What must not be faked? | KDA, champion name, kill counts, objective ownership |

If the frame does not answer "who/where/why", say so instead of inventing context — the user will know.
