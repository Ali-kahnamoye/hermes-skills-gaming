# Ability & animation tells — reading gameplay from broadcast footage

Goal: recognise *what a champion is doing* in a recorded match (not just "a fight happened"), so an
edit can place champion-specific memes/SFX on the right frame.

Ability names/roles below come from the local Data Dragon dump (`references/data/champions.md`,
patch 16.24.1). The visual/audio tells are field notes from watching broadcasts — treat them as
hypotheses to confirm on the actual footage, never as proof of what happened.

## Detection ladder (cheapest first)

1. **Text evidence (strongest).** The kill callout at 1280x720 y≈151-167 reads
   `<icon> KILLER has slain VICTIM!`; the portrait left of the text is the killer's champion.
   OCR the band with `tesseract crop.jpg stdout --psm 6` at 3x upscale.
2. **Icon match.** Crop the circular portrait (centre ~x 435-465, y 156, r≈20) and compare against
   Data Dragon squares with a 12x12 LAB descriptor; accept only when the runner-up is ≥0.1 behind.
3. **Colour-burst profile.** `work/vfx_burst.py <t0> <t1>` prints the fraction of a chosen hue per
   0.1 s; a spike 0.5-1 s before a kill line is the ability that landed it. Violet = Void/Darkin,
   red = Noxus/bruiser damage, cyan = shields/heals, gold = executes.
4. **HP-chunk test.** A champion's health bar dropping >50% between two frames without a visible
   projectile = a burst/execute ability (Feast, Noxian Guillotine, Chronobreak rewind is the opposite).
5. **Manual frame read.** Crop the fight area and step 0.1 s at a time; the cast animation is the
   pose change *before* the damage numbers.

## Champions seen in STG vs Inks (from the scoreboard portraits)

| Champion | Ult (local data) | Ult tell to look for | Meme hook |
|---|---|---|---|
| Cho'Gath | Feast (R) | maw opens wide and snaps shut on the target; huge violet bite VFX; victim's HP vanishes in one chunk; Cho'Gath grows slightly afterwards | "om nom nom" (his own Feast voice line) |
| Ekko | Chronobreak (R) | afterimage trail, then a flash back to a ghost position; a violet dome rewinds everyone | tape rewind |
| Darius | Noxian Guillotine (R) | jumps, axe overhead, red-black slash; resets on kill | "get dunked" |
| Jhin | Curtain Call (R) | opens a long barrel, four shots with a cone indicator | the number four |
| Aphelios | Moonlight Vigil (R) | throws a moon projectile that blooms; weapon-swap ring on his model | "200 years" |
| Fizz | Chum the Waters (R) | throws a fish that grows into a shark fin and erupts from below | shark/Jaws |
| Galio | Hero's Entrance (R) | leaps into the air and slams down a huge circle, knocking everyone up | — |
| Nami | Tidal Wave (R) | a wave rolls across the screen, knocking up everyone in a line | — |
| Viego | Heartbreaker (R) | dashes and slams a spectral blade; on kill he takes the victim's body | "simply better" |
| Xerath | Rite of the Arcane (R) | floats up and fires several arcane artillery beams | — |

## Two-stage ID beats icon→DataDragon alone

Match the kill-callout portrait to the **scoreboard cells of the same broadcast** first (same skins,
same rendering), then read the champion off that cell. Scores jump from ~0.5 to 0.75 with wide margins.

| killer | champion | cell match | margin | second signal |
|---|---|---|---|---|
| ForeXxers | **Cho'Gath** | 0.752 | +0.619 | DataDragon 0.63 / 0.53 |
| Ink Lykko | **Ekko** | 0.453 | +0.245 | DataDragon 0.60 |
| aphebotsolocary | **Aphelios** | 0.392 | +0.250 | player name contains "aphe" |
| Tarzan Rammus | **Viego** | 0.351 | +0.100 | — |
| 7paparak8 | Galio | 0.331 | +0.064 | weak — flag it |
| Masiha | — | 0.230 | — | rejected: Cho'Gath already assigned |

Draft constraint: a champion appears at most once per team, so two icons matching the same champion
means the weaker one is a false positive. Use it to prune.

## Champion HP bars are not separable at 720p

`work/hp_bars.py` (colour-mask bar finder + fill-ratio tracking) found only the stream overlay's own
bars, not world-space champion bars — they are 3-4 px tall and semi-transparent at this resolution.
A ">30% HP drop" detector therefore needs a real tracking pass over a per-champion ROI, not a colour
mask. Until then, big-damage moments cannot be located automatically.

## Verified instance in this VOD

Cho'Gath Feast, STG vs Inks:

- kill callout at **5137.0 s** reads `ForeXxers has slain MEHRAVAN!`
- ForeXxers' callout portrait matches **Cho'Gath** with two independent descriptors
  (RGB-patch 0.627 top-1; LAB-12 0.530 with +0.161 margin)
- violet-burst profile over 5136.0-5138.4 shows a bump at **5136.3 s** (0.0216 vs 0.0058 median),
  i.e. the bite lands ~0.7 s before the kill registers — place the SFX on the *bite*, not the text.

## Limits

- 720p broadcast + spectator camera: ability VFX are small and partly covered by the HUD.
- Skins recolour the tells; treat colour as a hint, not a signature.
- Do not claim a specific ability fired unless at least two of the steps above agree; otherwise label
  the moment by what is provable (a kill confirmed by the score counter / kill line).
