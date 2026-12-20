# Live Client Data API — what it actually returns

While a match is running (loading screen included) League exposes an HTTPS server on the loopback
interface with a self-signed certificate. It is the sanctioned source behind every stat tracker.

```
https://127.0.0.1:2999/liveclientdata/allgamedata
https://127.0.0.1:2999/liveclientdata/playerlist
https://127.0.0.1:2999/liveclientdata/activeplayer
https://127.0.0.1:2999/liveclientdata/eventdata
```

Requests need `verify=False` (+ suppress `urllib3` warnings). **404 / connection refused is normal**: it
means "not in a game" before the match and "match over" after it — one signal, two states.

## Payload shape

```
{
  "activePlayer": { summonerName, currentGold, level,
                    championStats: { currentHealth, maxHealth, resourceValue, resourceMax } },
  "allPlayers":  [ { championName, rawChampionName, summonerName, team, level, isDead, respawnTimer,
                     items: [{ itemID, count }],
                     scores: { kills, deaths, assists, creepScore, wardScore },
                     summonerSpells: { summonerSpellOne: { displayName },
                                       summonerSpellTwo: { displayName } },
                     position: { x, z }            // allies only
                   } ],
  "events":   { "Events": [ { EventName, EventTime, KillerName, VictimName, DragonType, Stolen } ] },
  "gameData": { gameTime, gameMode, gameVersion, mapName }
}
```

`team` is `ORDER` (blue, bottom-left) or `CHAOS` (red, top-right). Coordinates are Rift units
(0…~14800); the two axes are `x` and `z`, with the minimap's vertical axis inverted relative to z.

## Parsing rules that prevent silent bugs

1. **Summoner spells are nested** — `player["summonerSpells"]["summonerSpellOne"]["displayName"]`.
   Reading `player["summonerSpellOne"]` returns nothing, no error, and the summoner-spell-based role
   inference (jungler = has Smite) silently fails.
2. **Kill feed uses summoner names.** `KillerName`/`VictimName` are account names while `championName`
   is the champion; map both directions before attributing kills/deaths, and display the champion.
3. **Enemy coordinates do not exist.** Allies carry `position`; the opposing team does not. Delete any
   `position` found on the enemy team *before* analysis so no code path can use it.
4. **`gameTime` resets.** A new match starts near 0 again — detect the drop and reset your recorder.
5. **Event types worth parsing**: `GameStart`, `MinionsSpawning`, `ChampionKill`, `DragonKill`
   (`DragonType` ∈ Fire/Ocean/Earth/Air/Hextech/Chemtech/Elder), `BaronKill`, `HeraldKill`,
   `TurretKilled`, `InhibKilled`, `Ace`.
6. **Patch string** comes from `gameData.gameVersion` (e.g. `16.24.588.9420` → `16.24`); the client and
   Data Dragon share that numbering, wiki patch notes use the season numbering (`26.01`) — do not mix
   them in one label.

## Minimal poller

```python
session = requests.Session(); session.verify = False
r = session.get("https://127.0.0.1:2999/liveclientdata/allgamedata", timeout=2)
if r.status_code == 404:
    state = "not in game"          # or "match over" if you were already recording
```

Poll at 1 Hz — fast enough for timers, gentle enough to run for a whole evening. Never poll the
endpoint from the GUI thread; a 2 s timeout on a dead port freezes the window.
