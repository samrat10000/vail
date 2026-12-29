# Veil reels: the queue

Updated 2026-12-22. Nothing under "Planned" starts until Sam says go.

## Finished

- **MOONFALL**, 24 s: `moonfall/moonfall.mp4`
- **SKYBREAK**, 30 s: `skybreak/`
- **THE LAST BOW**, 18.8 s: Veil against the vampire in a moonlit temple hall: `lastbow/lastbow.mp4`
- **THE APPRENTICE**, 27 s: Veil trains Sam's avatar on a mountain cliff top. Sam dents a far peak, Veil's dropped iron band cracks the ground, Veil punches a hole through the mountain, then flies and offers his hand: `apprentice/`

## In progress

- **MIRROR LAKE**, 29.4 s: Kitsune fights his own reflection on a frozen lake. Work is on the branch `reels/mirror-lake`; the brief is `tasks/mirror-lake/TASK.md` there.

## Planned, in this order

### 1. STILL RAIN

A hunter fires a silver bolt at Veil. Time stops an inch from his face and the rain hangs in the air. Veil walks through the drops, but the hunter's eyes move: he can move too. They fight inside the frozen rain, Veil turns the bolt round, time returns and the hat flies off.

- STOPPED by Sam on 29 December 2026 after moving test 2: "it doesn't looks cool". Do not continue unless he asks. The files are kept (`stillrain/film/srfilm.py`, `srmotion.py`, `sr.sh`).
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

## Idea stage: epic fight reel after THE HUNT (asked 2026-12-29, Sam has not picked yet)

References (learn the technique, never copy the characters):

- Jinwoo vs Beru, Diego Woods: https://youtu.be/wFU2hU7nE0k (one light colour per fighter)
- Kal-El vs Zod, part 2: https://youtu.be/06Qm8cKJ-jo (city, then space, then back down)
- Reze and Denji through the building: https://youtu.be/ZeTlktszpng (fight through a tower, fire as light)
- Tanjiro and Giyu vs Akaza: https://youtu.be/HFAzgHHITVM (huge depth, blue against orange)
- Ekko vs Jinx: https://youtu.be/OkscEokV238 (quiet stand-off, then a sudden change of look)

Options given to Sam: 1. FREEFALL (one fall from space through a storm and a glass tower to the street), 2. ZERO, 3. TITAN (Veil against a mountain-sized stone giant at sea).

Sam, 2026-12-29: the enemy must look super cool first, at the quality of the references; up to about 40-odd seconds is fine, but every second must be unskippable. Working plan: FREEFALL. Order: enemy designs, his pick, shot frames, moving test, full render.

Enemy designs shown to Sam 2026-12-29 (waiting for his pick): A Eclipse King, B Fallen Seraph, C Ember Ronin. Pictures in `freefall/work/foes/OPTION-*.jpg`, model code `freefall/film/foes.py`, picture: `FOE=A VIEW=full|face bash freefall/film/foe.sh SCALE SAMPLES`.

Sam 2026-12-29: first designs refused ("C looks funny, A and B not at the level of Veil"); second designs A (THE ECLIPSE) and B (THE SERAPH) approved. Code `freefall/film/foes2.py`, plan `freefall/PLAN.md`.
Shot frames for FREEFALL, 2026-12-29: all 14 made and sent to Sam. Pages with labels: `freefall/work/shots/fin/FRAMES-1..4.jpg`. Code: `freefall/film/ff.py` (sets, enemies, light), `ff_shots.py` (one entry per shot), `ff_comp.py` (sky, auras, air, grade). Rebuild one frame: `TAG=fin bash freefall/film/shot.sh N .6 36`; labelled pages: `present.py fin`. Next: moving test, then the full render.

FREEFALL VERSION 2, 2026-12-29. Sam refused moving test 1 (notes in `freefall/PLAN-v1-refused.md`). New plan: `freefall/PLAN.md`, 15 shots, one night, one connected fight. Frames sent: `freefall/work/shots/v2/FRAMES-1..4.jpg`. Code: `freefall/film/ff2_shots.py` (shots) and `ff2_move.py` (poses, timing, effects), switched on with `SET=2`. One frame: `SET=2 GPU=1 TAG=v2 bash freefall/film/shot.sh N .6 24`. Motion: `SET=2 TAG=t2 FPS=24 bash freefall/film/move.sh .32 8 N`; look at it with `strip2.py`. Next: moving test 2 to Sam, then the full render.

## Next after FREEFALL: giant machine monster (working title COLOSSUS)

Sam, 2026-12-29: "Next reel will be this, a great giant monster of some kind. Some evil man has built this crazy monster and is going to destroy the world. But whale is ... the only one who can stop it."
Reference he sent: https://www.instagram.com/reel/Dhf1VdHv5zS/ (51 s, an 85 m robot from Pacific Rim; the model there is someone else's). Learn from it, design our own machine.
What works in it: starts at street level between the feet with fire behind, slow heavy steps; the foot comes down over the lens and the same foot lifts off in a hangar; the machine opens up to show pistons, a turning wheel, a reactor and the pilots; hidden weapon in the forearm.
Order: monster designs, Sam's pick, shot frames, moving test, full render. Not started; the FREEFALL render goes first.
Sam, 2026-12-29: "But not just a regular fight." My idea, sent to him, no answer yet: the monster eats power, so every hit makes it bigger. Veil never hits it. He lets it swallow him, chains its heart from the inside and pulls; the whole giant folds inwards until it is a small block of iron in his hand. The evil man is left alone in the empty street, facing him.
