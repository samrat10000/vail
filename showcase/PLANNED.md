# Veil reels: the queue

Updated 2026-12-21. Nothing under "Planned" starts until Sam says go.

## Finished

- **MOONFALL**, 24 s: `moonfall/moonfall.mp4`
- **SKYBREAK**, 30 s: `skybreak/`
- **THE LAST BOW**, 18.8 s: Veil against the vampire in a moonlit temple hall: `lastbow/lastbow.mp4`

## Rendering now

- **THE APPRENTICE**, 27 s: Veil trains Sam's avatar on a mountain cliff top. Sam punches a dent in a far peak, Veil's dropped iron band cracks the ground, Veil punches a hole through the mountain, then flies and offers his hand. Files in `apprentice/`.

## Ready to render

- **MIRROR LAKE**, 29.4 s: Kitsune walks across a black frozen lake at night; his reflection moves a beat late, cracks out of the ice, they fight (a shove across the ice, a chase under it, a clash across the moon, the flail into the lake), he drives it back under, and the last frame loops to the first. Code, 13 shot frames and a low-res test in `mirror-lake/`; Kitsune in `characters/kitsune/`. Next step: `tasks/mirror-lake/TASK.md` (fixes, more realism, full render on Sam's PC).

## Planned, in this order

### 1. STILL RAIN

A hunter fires a silver bolt at Veil. Time stops an inch from his face and the rain hangs in the air. Veil walks through the drops, but the hunter's eyes move: he can move too. They fight inside the frozen rain, Veil turns the bolt round, time returns and the hat flies off.

- Ready: the hunter (`stillrain/models/Hunter.blend`), the rain street, 10 shot frames (`stillrain/frames/`).
- Next step: moving test, then the full render.
- Rebuild the frames: `bash stillrain/film/stills.sh .55 72 WORKDIR 1 2 3 4 5 6 7 8 9 10`

### 2. ZERO

Inspired by the Gojo and Toji fight, with our own rival, place and story. A warrior with no power at all cannot be sensed. He stabs Veil from behind and fights him with a steel whip-sword through a ruined temple at golden hour. Veil falls and the picture goes black and white, except for the red thread. The thread lights up, Veil comes back, the rival is afraid for the first time, and one beam ends it.

- Ready: the rival (`zero/models/Zero.blend`), the temple, 12 shot frames (`zero/frames/`).
- Fix first: in shot 6 the whip-sword is hard to see behind the sparks. In shot 9 the thread needs a stronger glow.
- Next step: those two fixes, a moving test, then the full render.
- Rebuild the frames: `bash zero/film/stills.sh .55 72 WORKDIR 1 2 3 4 5 6 7 8 9 10 11 12`

## Being built elsewhere

Sam's own character and the Himalayan 450 Mana Black. The brief, starter prompt and checkers are in `tasks/mana-black/`. Sam will bring the commit back for review.

## Villain ready, no reel yet

The Gaoler (`villains/gaoler/`), with a dungeon set. Sam has not approved the final look.

## Rules for both

Silent video, no smoke, no dogs, 1080 x 1920 at 24 fps. Veil keeps his look, iron bands and red thread. Each rival changes expression during the fight. Moving test before the full render. Free at least 10 GB of disk space first.
