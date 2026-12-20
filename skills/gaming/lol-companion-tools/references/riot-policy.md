# Riot's third-party policy, as it applies to a companion app

Source: Riot Games Support, "Third Party Applications" article (support.riotgames.com). Quote it, do not
paraphrase it back at the user — they can check the wording themselves.

## The four prohibited categories

> We only take issue with applications that impede the competitive nature of our games … This includes
> applications that provide a measurable player advantage, such as:
>
> - Exposing information that's intentionally obfuscated
> - Taking actions on your behalf (botting or scripting)
> - Drawing conclusions for you during gameplay (ie we want to see you play the game first, then analyze
>   and reflect later!)
> - Altering your field of intelligence (zoomhacks or global ult alerts)

Detection section, same article:

> If a third party application is approved and built using the official Riot API, players should rarely
> have an issue. However, if the application is unauthorized and interacts with the game in a nefarious
> way, this could flag an account for suspicious behavior.

And the escape hatch they leave open: *"If you have any concern that an application might fall under this
umbrella, better to be safe and not use it."*

## What that means per feature

| Behaviour | Category | Verdict |
|---|---|---|
| Reading game memory, DLL injection, hooks, drivers | "interacts with the game in a nefarious way" | no |
| Fog-of-war / hidden enemy positions | "intentionally obfuscated" | no |
| Live advice: "take Baron", "jungler incoming", "all-in now" | "drawing conclusions during gameplay" | no |
| Timer/alert overlay during the match | "altering your field of intelligence … global ult alerts" | no |
| Automated input, macros, scripting | "taking actions on your behalf" | no |
| Consuming the Live Client Data API on 127.0.0.1:2999 | explicitly sanctioned | yes |
| Recording during the match, analysing after it | "play first, then analyze and reflect" | yes |
| Pre-game plan, out-of-game stats/builds | "tracking your stats" is a named legitimate use | yes |

## How to get an answer from Riot

- There is **no support email address**; the only channel is the ticket form at support.riotgames.com
  → *Submit A Ticket* → League of Legends → third-party applications. Do not invent `support@` addresses.
- Ask for a yes/no on the *shape*, not on the app: (1) recording through the API during a match and
  analysing after it, (2) a window that shows the pre-game plan and the post-game review but is hidden
  during live play, (3) point at the exact feature they dislike if the answer is no.
- Attach the **source** (small zip: code, docs, screenshots), not the compiled binary — reviewers read
  behaviour, and a 50 MB exe usually exceeds the attachment cap anyway. Include the binary's SHA-256.
- Keep the ticket number and the answer; if the answer is "remove X", remove exactly X and ask about the
  remainder. Quote their policy back in the ticket so the agent can see the design intent.

## Honest framing for the user

No third party can promise "unbannable". What you can promise: the app never touches the process, never
reads hidden state, and produces no in-game conclusions — the three things Riot actually punishes — and
that only Riot can formally approve it. Send the ticket and keep the reply.
