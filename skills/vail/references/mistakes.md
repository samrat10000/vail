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

| A villain with one fixed expression | "Constant expression" | Paint the face per frame: anger, overconfidence, shock, pain, fear. `fight/faces.py` is the model |
| A rough, unattractive villain | "Vampire looks too bad" | Jawline, clear eyes, real hair. Fix the character before any frame |

## Loved

- Speed shot: one 8 s take, every beat faster than the last.
- Rocket punch (P1) snapping into swept wings (P3) in about 0.22 s with a wind-up and overshoot.
- Cloud split like the wake of a fast car, camera orbiting to the front.
- Glass ring of bent air. Glass ball of light, 0.14 s colour negative, tunnel from blue to gold.
- Chains catch the asteroid, he reels it in and it breaks apart: "crazy good".
- Reference reel: https://www.instagram.com/reel/DhF0nduCgR4/ works because it is one non-stop take from behind with speed that keeps rising.

## Technical traps already paid for

Found by the full review of THE LAST BOW, after hundreds of frames were already rendered. Run `audit.py` first next time:
- **Fighters cut off by the frame edge.** Portrait is narrow: 121 of 270 checked frames cropped a body. `fight/audit.py` projects both bodies for every frame without rendering, and `fit.py` turns that into a smooth camera correction (`fit.json`).
- **Feet that seem to hover.** One toe touched the floor and the other foot hung 10 to 25 cm up. Straighten the knee of the hanging foot until it stands, and let the ankle turn up to 56 degrees.
- **Jagged sparks, star and flames.** Emission of 22 to 160 cannot be smoothed at the edges. Keep it between 5 and 16 and let the bloom do the rest.
- **A prop in front of the lens.** Candle stands hid the hero after the camera moved. Look at the first frames of every shot, not only the middle.
- **The villain hidden at the biggest moment.** Place the camera so his eyes show past the hero's arm.
- **A held pose that stops.** Keep the camera creeping and the cloth settling, and cut the hold to about 1.2 s.
- **Grey veil over a lit room.** Start the haze behind the fighters (15 units), and deepen only the darkest tones.
- **Open chain links.** Look at props at full size.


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

## Speckled patches on a glossy floor
Small dotted grain beside board edges, the same shape in every frame, that edge wear changes do not remove. Cause: plank roughness below about .27; the denoiser follows the sharp reflection and leaves grain. Fix: keep wood roughness at .295 or more. Find such faults by rendering a small border region and switching one thing off per render (denoiser, coat, each bump node, motes).
