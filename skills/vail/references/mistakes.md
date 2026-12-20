# Rejected, loved, and why

## Rejected

| What | Sam's words or the problem | Do this instead |
|---|---|---|
| Smoke behind the hero: ribbons, rocket smoke, spiral, shock cone, rings, puffs | "I don't like any smokes at all, they all look too lame" | Torn cloud, bent air, light. The old styles stay in `day.frag` (`sm` 1 to 7) only as a record |
| Red line of light along the flight path | "Thread line looks too lame", like a laser | Keep the rakhi as a real object on the wrist |
| Ghost copies of the hero trailing behind | Read as ice | Motion blur and camera lag |
| Clouds splitting **ahead** of the hero | A fast car drags air behind it | Open the wake behind, then swing the camera round to look back at it |
| Asteroid appearing close up from nowhere; size changing between shots | "It must come from afar", distances must match | One take: a spark, then constant speed, true distance. `gap(s)` in `flight.py` is the model |
| A pause before the launch | Ten frames hardly changed | Something moves from frame 0. `check.py frames` finds it |
| Shots that do not connect, above all the ending | Broke the spell | Rise, hang, tip over, free fall, and the fall is the first shot |
| Hounds jumping in the opening | "That looks so bad" | No creature in a shot without showing it first |
| Remodelled Veil | "Why does this model look different" | `Veil.glb` as shipped |
| Missing wrist bands and rakhi | Noticed at once | The engine adds both. Check the wrists in every close-up |
| Glossy, over-smooth early frames | "Look bad and too AI" | Film response, grain, halation, worn surfaces, believable light |
| Arms and body stiff as a plank, side on | Flying pose had no action | Rocket punch that whips into swept wings |

## Loved

- Speed shot: one 8 s take, every beat faster than the last.
- Rocket punch (P1) snapping into swept wings (P3) in about 0.22 s with a wind-up and overshoot.
- Cloud split like the wake of a fast car, camera orbiting to the front.
- Glass ring of bent air. Glass ball of light, 0.14 s colour negative, tunnel from blue to gold.
- Chains catch the asteroid, he reels it in and it breaks apart: "crazy good".
- Reference reel: https://www.instagram.com/reel/DhF0nduCgR4/ works because it is one non-stop take from behind with speed that keeps rising.

## Technical traps already paid for

- **A lamp seen by the camera** shows as a dark or white smudge. Area lamps need `visible_camera = False`.
- **A lamp touching a rock** leaves a pale patch. Fade it as the rock comes near (`c['lamps']`).
- **The chest star shining through his back.** Draw it only when the chest faces the camera.
- **Dark band at the edge of a speed blur:** the blur read outside the picture. `zoomblur` repeats the edge.
- **Smear where a ring meets the frame edge:** fade the bend near the border.
- **Dark hero on dark rock:** add a rim and a soft fill before changing the pose.
- **Hard cut into bright sky:** let the next shot open out of white.
- **Flashes:** keep them few and short. Several a second can harm viewers with photosensitive epilepsy.
- **Output too large to send:** use `small.sh`.
- **Disk full in the middle of a render:** `reel.sh` stops below 1.5 GB free and can be started again.
