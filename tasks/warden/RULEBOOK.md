# Rule book: how our films must look, move and sound

Written on 26 December 2026 from a study of three Roblox-style videos that Sam chose. The evidence, shot by shot, is in `VIDEO-NOTES.md`.

| Name here | Video | Use it as our target for |
|---|---|---|
| **V1** | "Hired." by Kuto, 149 s, 89 thousand views | Fighting, impact, timing |
| **V2** | "Animate with me 5" by Moxyy, 33 min, 10 thousand views | Working method only. It is a screen recording of an unfinished test |
| **V3** | "Fugitive" by GibbsonTV, 111 s, 4.3 million views | Light, sets, camera, story. **This is the main target.** It is made in Blender and Cycles, like ours |

We learn the techniques. We do not copy their characters, story, shots, words or music. Where a rule meets Sam's own taste, Sam's taste wins (see part 12).

---

## 1. What makes these videos work

**In one sentence:** simple toy bodies, strong poses, light like a real film, and every shot tells one clear thing.

**V1 and V3 share these:**
1. Simple block characters. Detail goes into light, cloth, hair and the place, not into realistic bodies.
2. Almost everything is dark, with one or two bright things that show the eye where to look.
3. People hold clear poses and move fast between them. They do not float.
4. The camera is often low, and often has something dark and blurred close to the lens.
5. Objects tell the story: a staff, a sword, a drawing, money, a bill.
6. Sound almost never stops. When it does stop, it stops on purpose, just before something big.
7. Humour sits inside a serious scene.

**V2 shares only these with them:** a low camera near the feet, an object as the goal, a fast close pass, and a held last pose.

**Only in V1:** a 33-second fight in one side-on take, frames of flat colour on hits, a nearly grey picture, music that carries the whole film.

**Only in V3:** spoken voices, a separate colour for each place, real lens blur, lights that move, places full of objects, and a quiet emotional ending.

---

## 2. Style names to use

| Say this | It means |
|---|---|
| **Stylised characters, realistic light** (3D cinematic short) | Toy people in a world lit like a film. This is V3 and it is what we make |
| **Neo-noir** | Night, wet streets, neon signs, black shapes, one strong light. V1 and V3 |
| **Anime-style fight animation** ("sakuga" for the best moments) | Held poses, sudden speed, flat-colour hit frames. V1 |
| **Pose-to-pose animation** | Make the strong poses first, then the movement between them |

---

## 3. Animation

**R1. Build every action from strong poses.** *(Pose to pose; key poses.)*
Make 3 to 5 clear poses for each action before any movement. The biggest pose must read as a black shape.
Evidence: V1 34.0-35.4, a lunge almost level with the ground. V2 0:19, the whole action is planned in one sentence first.
In our engine: put named poses in a list with times. Render the poses alone as a contact sheet and check them before motion.

**R2. Move fast, then hold.** *(Snappy timing; moving hold.)*
A strike takes 2 to 5 frames at 24 frames a second. The pose after it stays for 8 to 30 frames. While it holds, only cloth, hair, rain and a slow camera move.
Evidence: V1 34.0-35.4 holds a lunge for more than 1 s. V1 75.0-76.8 holds for about 1.8 s. The frame numbers for the strike are our working values, not measured ones.
In our engine: replace the even smooth curve (`ss`) in fights and gestures with a new `snap(t, start, frames, overshoot)` curve.

**R3. Go the other way first.** *(Anticipation.)*
Before a big move, the body moves a little in the opposite direction for 4 to 8 frames.
Evidence: V1 36-38, the step and turn before the slash.
In our engine: add a pose at −10 to −20 % before every strike, jump, turn or throw.

**R4. Go a little too far, then settle.** *(Overshoot and settle.)*
Pass the final pose by 5 to 10 % and come back in 4 to 6 frames.
Evidence: our own approved punch (0.22 s with wind-up and overshoot) and the V2 method at 6:37.
In our engine: build it into `snap()`.

**R5. Parts arrive at different times.** *(Overlapping action; follow-through.)*
Hips start, then chest, shoulder, hand, weapon. Hair and cloth arrive last. Use 1 to 3 frames between parts.
Evidence: V2 24:20, the maker repairs an arm that was forgotten.
In our engine: give each joint its own delay in `pose()`. Never drive the whole body with one curve.

**R6. Hands draw curves.** *(Arcs; motion path.)*
Show the path of the hand and the weapon. Remove sharp corners, except at a hit.
Evidence: V2 20:24.
In our engine: draw the hand positions of every frame as a line in one still picture.

**R7. Feet do not slide.** *(Foot planting; inverse kinematics, or IK.)*
A foot on the ground stays there until it lifts. The body moves forward by exactly the length of the step.
Evidence: V2 13:08 and 17:05-18:11.
In our engine: the walk already follows the distance. Add a test that prints how far a planted foot moves. Limit: 1 cm.

**R8. Every spoken phrase gets one new pose.** *(Acting beats; gesture on the stressed word.)*
A hand, a head turn or a lean on the strong word. Then stay still.
Evidence: V3 70-75, the boss changes pose and face about every second. V1 98.4-115.7, one arm at a time.
In our engine: add a gesture time for each line in the shot list. No constant swaying.

**R9. Emotion can live in the body.** *(Body language.)*
A head that drops, a hand that closes, a back turned to us. A face is not always needed.
Evidence: V1, the printed smile never changes. V3 80-81, a closing hand. V3 96-99, a man seen only from behind.
In our engine: this is perfect for Veil, whose face is never shown. Plan one hand shot or back shot for each of his emotional moments.

**R10. When a face is seen, it acts.** *(Facial animation; expression change.)*
At least one clear change in each close-up with speech: eyebrows, eyes, mouth.
Evidence: V3 70-75 and 82-86.
In our engine: the `ACT` table already changes moods. Give each talking close-up two or more changes.

**R11. Keep the toy body.** *(Rigid segments; stylised rig.)*
Arms and legs stay blocky, with a clean bend at the elbow or knee. Do not turn them into rubber.
Evidence: all three.

**R12. Think about frame stepping, but do not use it by accident.** *(Animating on twos; stepped keys.)*
Some action styles show each body pose for two frames while the camera stays smooth. We did not manage to prove how these videos do it. Use full 24 frames unless a test looks better to Sam.

---

## 4. Impact

**R13. Every big hit is a chain, not one effect.** *(Impact sequence.)*
Use this order:
1. wind-up, 4 to 8 frames
2. strike, 2 to 4 frames
3. **impact frame**, 1 or 2 frames
4. **hit stop**, 2 to 6 frames when both bodies freeze
5. push away with camera shake
6. result, held for 1 s or more

Evidence: V1 31.2-32.6, 72.1-79.8.
In our engine: `power.impact()` and the `hit` helper hold parts of this. Make one function, `blow()`, that does all six.

**R14. The impact frame is flat and graphic.** *(Impact frame; threshold frame; silhouette frame.)*
For one or two frames the picture becomes two or three flat colours, or black and white.
Evidence: V1 31.30 (false colours), 72.8 (white), 77.33 (red and black), 79.59 (white).
In our engine: turn the finished frame into two or three tones in `auracomp.py`. Keep it to the two or three largest hits in an episode.
**Safety:** no more than three flashes in any one second, avoid strong red flashing, and always tell Sam the times. V1 needs a warning card at the start. We must not need one.

**R15. Show the person who was hit.** *(Hit flash.)*
The body turns pale for one or two frames.
Evidence: V1 38.46, 42.75, 43.23.
In our engine: raise the brightness of that body only, by its object mask.

**R16. Take colour away to make one moment special.** *(Selective desaturation.)*
Evidence: V1 45.0-47.8, the picture goes red, then grey, and colour comes back when the body lands.
In our engine: a colour-strength curve for each shot. Once per episode.

**R17. After the biggest hit, do nothing.** *(Aftermath; breathing space.)*
Hold 1.5 to 3 s with rain, dust or falling stones only.
Evidence: V1 79.8-82.0.

**R18. A weapon or fist leaves a thin curve for 2 to 4 frames.** *(Smear; slash trail.)*
Evidence: V1 38.2 and 44.2.
In our engine: a thin bright strip along the hand path. No ghost copies of Veil, because Sam rejected them.

---

## 5. Camera

**R19. One shot says one thing.** *(Shot purpose; staging.)*
Write what the viewer must understand in seven words or fewer. If that is not possible, change the shot.
Evidence: every shot in V3.

**R20. Use these shot sizes in turn.** *(Shot sizes.)*

| Name | What we see | Use it for |
|---|---|---|
| Extreme wide shot (EWS) | Tiny person, huge place | Scale. V3 87-89 |
| Wide or establishing shot (WS) | Whole place | A new location. V3 0-6, 57-59 |
| Medium shot (MS) | Waist up | Action with the hands. V3 68 |
| Close-up (CU) | Head and shoulders | Feeling. V3 70-75, 94 |
| Insert | One object | Proof. V3 42, 63, 80, 100 |

Never place two shots of the same size and angle next to each other, unless it is a talk between two people.

**R21. Start each scene with an object or a dark shape.** *(Cold detail; delayed reveal.)*
Evidence: V3 9-17 (wheel, door, shape, profile), 18-19 (cards), 26-28 (two headlights), 63-65 (money).

**R22. Put something close to the lens.** *(Foreground framing; dirty frame.)*
A shoulder, bottle, door or pillar, dark and out of focus, on one edge. Use it in at least half of the talking shots.
Evidence: V3 20-24, 35-37, 78-79. V1 11.5, 84.7-115.7.
In our engine: add `near=` to a shot, which places one prop 0.4 to 0.9 m from the lens. It must never cover a face or the main action.

**R23. Go low for power, high for loneliness.** *(Low angle; high angle; overhead or top shot.)*
Evidence: low in V3 9-17 and 70-75, V1 12.8-16.3, V2 0-2 s. High in V3 87-89. Straight down in V3 42, 63, 76 and V1 20.8.

**R24. Choose the lens for a reason.** *(Focal length.)*
A wide lens (18-24 mm) near a face or hand feels dangerous. A normal lens (35-50 mm) feels calm. A long lens (85 mm or more) brings a far giant close.
Evidence: V3 66-67 and 82-86 look wide. The millimetres are our estimate.

**R25. The camera moves because something moves.** *(Motivated camera: push in, pull back, tracking shot, pan, tilt, crane, orbit.)*
Slow push for a thought. Tracking for a walk or fight. Whip pan for speed. If there is no reason, let it stand almost still.
Evidence: V3 0-6 slow move in, 103-107 slow push. V1 33.0 whip, 33.9-67.3 tracking.
In our engine: name the move and its reason in the shot list. Reduce the constant sine sway to a very small hand-held feel.

**R26. Let the camera arrive late.** *(Camera lag; follow delay.)*
It follows a fast body 2 to 4 frames late and passes it slightly.
Evidence: V1 fight take, the bodies change place inside the picture.

**R27. Shake only after a hit.** *(Camera shake; impulse.)*
Strong for 3 or 4 frames, gone within 0.5 s.
In our engine: a shake that fades, in place of a constant `W.shake`.

**R28. Let something pass in front of the camera.** *(Parallax; wipe by foreground.)*
Evidence: V1 37.96, 41.2, 43.5. V3 55, a dark post passes the car.

**R29. Keep each person on one side.** *(180-degree rule; the line.)*
Imagine a line between two people. Keep the camera on one side of it.
Evidence: V1 33.9-67.3 stays on one side with a poster as a landmark. V3 66-86 keeps the hero opposite the three men.

**R30. Use depth of field to choose.** *(Shallow focus; rack focus.)*
One thing is sharp. Move the focus once when attention moves.
Evidence: V3 18-19, 35-37, 70-75.
In our engine: `focus()` chooses one person for the whole shot. Add focus times so that it can change during the shot.

**R31. Move the lens angle as well as the camera.** *(FOV animation; dolly zoom when they go in opposite directions.)*
Evidence: V2 27:22.

---

## 6. Editing

**R32. Match shot length to the feeling.** *(Average shot length, ASL.)*

| Scene | Target length | Evidence |
|---|---|---|
| Investigation or story | 1.5 to 4 s | V3 18-46.5, about 2.4 s average (measured cuts checked by eye) |
| Insert | 1 to 2 s | V3 42, 80 |
| Important entrance | 6 to 9 s | V3 9-18 |
| Emotional peak | 5 to 7 s | V3 90-95 |
| Fight | one long take, or 0.5 to 2 s | V1 33.9-67.3 |
| Talk | 2 to 5 s for us | V1 holds 11 to 17 s, but the lines there are jokes and text |

**R33. Cut on movement, a look or a sound.** *(Cut on action; eyeline cut; sound bridge.)*
Evidence: V3 63, money falls as we enter the next place. V2 B to D, the hand sweeps the lens and the shot opens wide.

**R34. Join two places with an object.** *(Match cut; insert transition.)*
Evidence: V3 47 to 63, the case, then the money from it.

**R35. No fancy transitions.** *(Straight cut; fade.)*
Only cuts inside the story. Fades only at the start and end.

**R36. Long take rule.** *(Oner; long take.)*
A long take must bring something new every 2 to 3 s: a new pose, distance, side, light or fact.
Evidence: V1 fight take.

---

## 7. Light and colour

**R37. Light with one main lamp that exists in the scene.** *(Motivated light; key light.)*
Neon, torch, street lamp, headlights, table lamp, lightning. The viewer can see or guess where it is.
Evidence: V3 in every shot.

**R38. Use three layers on people.** *(Key, fill and rim light.)*
Strong key on one side. Weak fill, about one eighth. A thin bright rim behind dark hair and dark clothes.
Evidence: V3 7-8 and 62.

**R39. Let half of the picture be dark.** *(Low-key lighting; negative space.)*
But one important shape must always be readable.
Evidence: measured average brightness is 26 to 68 of 255 in V3 and mostly 30 to 50 in V1.
In our engine: print the average for each still. Night scenes: 30 to 60. If it is lower, check it at phone size.

**R40. Lights move.** *(Practical light effects; kinetic lighting.)*
Police lights, a torch beam, a passing car, lightning, a flickering tube.
Evidence: V3 0-6, 18-21, 31-34, 44-46, 88, 97.
In our engine: animate at least one light in every scene.

**R41. Give each place its own two colours.** *(Colour script; complementary palette.)*
Evidence: V3 has orange in the bar, blue on the road, green in the card room, blue and pink in the hospital.
Ours: arena white and amber; kitchen amber and blue night; van cold white and orange; shaft blue-grey and orange; prison deep blue and burning orange; awakening black and moon blue.

**R42. Keep one strong colour for power.** *(Accent colour.)*
Evidence: V1 is nearly grey (colour strength 6 to 15), then doubles to 26 when the red attack comes.
In our engine: in Veil's scenes lower the colour of the set, so his blue is the strongest thing.

**R43. Make air visible, softly.** *(Atmosphere; volumetric light.)*
Light beams and soft distance are allowed. Smoke is not.
Evidence: V3 19.6, the torch beam.
In our engine: `haze()`, dust specks and beams.

**R44. Finish it like film.** *(Colour grade; bloom; halation; vignette; film grain.)*
Soft glow on lamps, dark edges, a little grain, no pure white except on a hit.
Evidence: V3 throughout. Exact settings are unknown.

---

## 8. Places, objects and people

**R45. Three layers in every place.** *(Foreground, middle ground, background.)*
Something dark near, the action in the middle, something lit far away.
Evidence: V3 0-6: car, police, bar.

**R46. Ten things that prove people live here.** *(Set dressing; environmental storytelling.)*
Posters, rubbish, cables, bottles, chairs, signs, scratches, plants. Place them unevenly.
Evidence: V3 0-6, 20-24, 66.

**R47. Nothing is new or clean.** *(Surface imperfection; roughness variation.)*
Worn edges, dirt in corners, dust, water marks. Wet ground doubles every light.
Evidence: V3 wet road, worn table, old carpet. V1 wet street.

**R48. Readable signs, once.** *(Diegetic text, which means text that exists inside the scene.)*
Large, inside its board, on screen for at least 1.2 s, with nothing covering it.
Evidence: V3 87 (hospital sign), 100 (bill), 107 (note).

**R49. Each person has a shape and a colour.** *(Silhouette; character design.)*
We must know them as black shapes. Add one object that belongs to each.
Evidence: V3, the hat, the cap, the pale green boss, the blond hair. V1, antlers against spiky hair.

**R50. People in a group do different things.** *(Staging; crossing the line of heads.)*
Different height, direction and action. Never a row.
Evidence: V3 0-6 and 66: standing, leaning, holding, looking away.

---

## 9. Effects

**R51. Effects change the light around them.** *(Interactive light.)*
Evidence: V3 88, headlights sweep the ground. V1 31.2, the beam lights the road.
In our engine: each `W.fx['ev']` event needs a real lamp in the 3D scene for the same moment.

**R52. Thick, thin and tiny.** *(Primary, secondary and tertiary effects.)*
One big shape, some thin lines, many small pieces.
Evidence: V1 31.4: beam, rings, sparks.

**R53. Bend the world.** *(Shock wave; refraction; speed lines.)*
Clear rings, bent air, streaks. No smoke.
Evidence: V1 31.4, 73.5.

**R54. Fast start, slow end.** *(Attack and decay.)*
Full strength within 1 to 3 frames, then fade over 0.5 to 1.5 s.
Evidence: V1 31.2-32.6.

**R55. Weather gives free movement.** *(Ambient motion.)*
Rain, drops, leaves, dust in light.
Evidence: V1 all of it, V3 87-95.

---

## 10. Story

**R56. Ask a question in the first 3 seconds.** *(Hook.)*
Evidence: V3, police, torches and neon by 1 s. V1 loses about 5 s to a warning card. Do not copy that.

**R57. Others talk about the hero before we meet him.** *(Delayed introduction.)*
Evidence: V3, the first clear view of the driver comes at about 44 s of 111.

**R58. Want, wall, price.** *(Goal, obstacle, stakes.)*
The viewer can say all three after one minute.
Evidence: V3 63-101: he needs money, he is short, and then we see the hospital bed.

**R59. Explain with an object.** *(Show, don't tell.)*
Evidence: V3 100, one bill explains the whole film.
Ours: the lunch box must do this job in one close shot.

**R60. Put one small joke in each serious scene.** *(Comic relief.)*
Evidence: V3 7-8, a doughnut. V1 33.8, a poster.

**R61. Go quiet after loud.** *(Contrast; tonal shift.)*
Evidence: V3 from threat (82-86) to rain and hospital (87-107).

**R62. End on an object with a new question.** *(Cliffhanger; button.)*
Evidence: V3 103-107, a note on the floor.

**R63. Subtitles: short, small, one place.** *(Subtitles; safe area.)*
Two lines at most. One important word may have a colour. Never cover a sign, phone or face.
Evidence: V1 uses white text low in the picture with red words, but the text is too small for a phone.
Ours: at least 4 % of the picture height.

---

## 11. Sound

We could not hear the videos. Rules marked * rest on measurement.

**R64. No empty sound, except on purpose.*** *(Sound bed; room tone.)*
Evidence: V3 stays between -16 and -22 dB for the first 48 s. V1 stays near -17 dB from 12 to 30 s.

**R65. Silence just before the biggest moment.*** *(Dropout; negative space in sound.)*
0.4 to 2 s, then the hit.
Evidence: V3 18.0-18.4 with a jump of about 38 dB. V1 109.2-111.1 and 135.5-136.3 with jumps of about 30 dB.
This agrees with Sam's note against silence, because it is short and has a clear reason. Never use it in a talk without a purpose.

**R66. One tempo for a scene.*** *(Beats per minute, BPM; cutting on the beat.)*
Evidence: V1 is at about 82 beats a minute, which is 0.73 s for each beat, and from 117.7 to 124.3 s the hits follow it.
In our engine: choose the tempo first. Place hits and important cuts on beats, within one frame.

**R67. Bass for danger, high sounds for speed.*** *(Frequency balance.)*
Evidence: V3 bass falls from 57-72 % to 28 % of the energy when the car leaves at 28-30 s.

**R68. Four layers for each scene.** *(Ambience, foley, effects, music.)*
Place, body sounds (cloth, steps, hands), special sounds, music. Voice sits on top.
This is normal film practice. We could not separate the layers in the videos.

**R69. Three layers for each hit.** *(Sound layering: transient, body, tail.)*
A sharp click, a deep body and a long tail in the size of the room.

**R70. Real voices matter.** *(Voice acting.)*
Evidence: V3 credits its maker with all the voices. A computer voice is our weakest point in sound.

**R71. Music style to ask for.**
For fights in the spirit of V1: *Japanese alternative rock, about 82 or 164 beats a minute, driving drums, electric guitars.* The song named in V1 is by Eve. The style description is general knowledge of that artist, not something we measured. For story scenes in the spirit of V3: *dark, bass-heavy crime-film underscore that turns soft for the family scene.* This is inferred. **Never use their music.** Use only music that we make or have the right to use.

---

## 12. Size, title and where Sam's taste wins

**R72. Format.** V1 and V3 are wide pictures (V1 also has black bars, about 2:1) and 1 minute 51 to 2 minutes 29 long. Our episode is 16:9. Our reels stay 9:16, 1080 by 1920, 24 frames a second.

**R73. Title.** One strong word, then what it is: "Hired." and "Fugitive". Thumbnails were not studied.

**R74. Put the name inside the world.** *(Diegetic title; integrated credit.)*
Evidence: V3 53-55, solid letters stand in the street while the car passes. V1 31.4, a sign.
Ours: one short title in the scene, after the opening and never as a menu.

| The videos do this | Our rule |
|---|---|
| Tyre smoke (V3 29, 53) | **No smoke.** Use water spray, sparks, stones and bent air |
| Afterimages (V1 38.5) | No ghost copies of Veil. Use motion blur and a thin trail |
| Many flashes and a warning card (V1) | Few flashes, times always given to Sam |
| Printed faces that never change (V1) | Our villains and crew must act with their faces |
| Hero's face shown in the rain (V3 94) | Veil's face is never shown. Use his hands, head and back |
| Shiny plastic skin in places (V3) | Nothing plastic. Keep cloth, worn stone and matt skin |
| Changes to the body model | `Veil.glb` stays exactly as it is, with wrist bands and red rakhi |

---

## 13. Where our version 4 is weaker, worst first

This compares the videos with the sample of the first 3 min 33 s, its contact sheet, our shot list and our code. The later scenes were not reviewed.

| # | Gap | Why it hurts | Fix |
|---|---|---|---|
| 1 | **Movement is too even.** Our code moves bodies and camera with one smooth curve and adds constant sine sway | People look like they float. This is the clearest sign of a computer | R1 to R5. Write `snap()`, joint delays and holds. Test on 3 shots before all 104 |
| 2 | **Shots are too long and too alike.** Our average is 6.3 s, with 104 shots in 652 s. V3's investigation scenes average about 2.4 s | The story feels slow | R19, R20, R32. Cut talking shots to 2-5 s and add inserts. Aim for about 4 s on average outside long takes |
| 3 | **Flat framing.** Many shots are a person in the middle at eye level with nothing in front | Looks like a game screenshot | R22, R23, R45. Add `near=` and use low or high angles |
| 4 | **People stand in a row** in the van and lift | Looks like a toy shelf | R50. Turn the bodies, change heights, let one stand and one sleep, and shoot from inside the group |
| 5 | **Light is too even** in the shaft, van and entrance | No mood, and black clothes disappear | R37 to R40. One main lamp, moving torch beams, rim light. Turn the ring lights down |
| 6 | **Computer voices** | Breaks the feeling at once | R70. Sam must choose the voice |
| 7 | **The danger does not read.** The creature in 5A hardly shows, and the start of 5B is dark | The first scare fails | R21, R38. Show an object first (the bent grate), then an outline against light, then the creature |
| 8 | **Hits do not land as a chain** | Effects look added on top | R13 to R17, R27, R51. Use `blow()` for every big hit |
| 9 | **Large areas are empty**, mainly shaft walls and floor | Feels like a test room | R46, R47. Pipes, cables, tools, water marks, stains, old signs |
| 10 | **Text problems.** The subtitle covers YES on the phone, and one sign runs over its edge | Looks careless | R48, R63 |
| 11 | **Every scene has the same colour balance after the kitchen** | Places blur together | R41 |

**What we already do well:** readable light in the kitchen, wet floors with reflections, real depth blur, powers that have their own colours, and a strong landing pose that Sam approved.

**Order of work:** gaps 1, 3 and 5 on three trial shots. Show Sam before and after. Then the edit (2), then the rest.

---

## 14. Checklist before any shot is rendered

**Story**
- [ ] I can say what the shot tells in seven words or fewer.
- [ ] It differs from the last shot in size or angle.
- [ ] Its length fits R32.

**Pose and movement**
- [ ] The main pose reads as a black shape.
- [ ] Every big move has a wind-up, a fast part, an overshoot and a hold.
- [ ] Body parts do not all start and stop together.
- [ ] Planted feet move less than 1 cm and stand on the ground.
- [ ] Both arms have been animated.
- [ ] Nobody sways without a reason.

**Camera**
- [ ] The move has a name and a reason.
- [ ] There is a near, a middle and a far layer.
- [ ] No head or hand is cut by accident.
- [ ] Focus is on the right thing at the right time.
- [ ] We stay on the correct side of the line.

**Light**
- [ ] There is one main light that makes sense.
- [ ] Dark hair and clothes have a rim.
- [ ] One light moves.
- [ ] The two colours of this place are correct.
- [ ] The still reads at phone size.

**Place and people**
- [ ] Ten signs of life, and no clean surface.
- [ ] People do different things.
- [ ] Text stays inside its sign and nothing covers it.

**Effects and sound**
- [ ] Each effect lights the scene around it.
- [ ] No smoke. Flash times are written down.
- [ ] Place, body, effect and music sounds are planned.
- [ ] Any silence has a reason and is under 2 s.

**Veil**
- [ ] Original model, both iron bands, red rakhi, no face.

---

## 15. What we could not verify

- **Nothing was heard by ear.** Voice quality, instruments, song sections and single sound effects are not confirmed.
- **V3 sound after 48 s** was not measured. V1 loudness figures were read only for the first part, but its silences, hits and tempo cover the whole film.
- **V3 music titles** were not read. The page has two links.
- **V3 cut times after 48 s** can be wrong by up to a second. Its last 45 s were seen only as small frames one second apart.
- **V1 cuts** were found by a script. A fast camera whip can hide a cut, so the 33.4 s take may contain a hidden join.
- **Frame stepping, exact strike frames, wind-ups and overshoot** were not measured frame by frame. The frame numbers in part 3 and part 4 are our working values from normal animation practice.
- **Lens sizes, light power and colour settings** are estimates.
- **V1's program** is known only from the video's tags.
- **View counts** do not prove quality. V3 also has a large channel behind it, and V2 is a teaching video with few views.
- **Reader comments and thumbnails** were not studied.
- `snap()`, `blow()`, `near=` and focus times are proposals. They are not in our code yet.
