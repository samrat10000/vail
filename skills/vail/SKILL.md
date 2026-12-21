---
name: vail
description: Make an ultra-realistic, cinematic vertical reel (Instagram Reels, Shorts, TikTok; 10-60 s) of a Roblox-style or any blocky / low-poly 3D character flying, fighting or showing powers, like MOONFALL and SKYBREAK, with a bundled Blender + shader film engine. It first upgrades the character model (even a plain box avatar) to film quality, then goes idea, option pictures, moving test, full 1080x1920 render, checks and caption. Use whenever the user types /vail, says "make a reel like Skybreak/Moonfall", "another reel with Veil/Vail", asks for a power showcase, flying, superhero, anime-power or epic 3D character reel, gives a GLB / Roblox avatar to turn cinematic, or wants a character model to look more realistic, even when they do not name this skill.
---

# /vail: a power reel that looks like a film, with any character

Usage: `/vail <idea or character> [hero=<file.glb>] [length=<s>] [engine=sky|cliff]`

- `/vail new power reel for Veil, something unique`
- `/vail hero=C:/models/knight.glb flying through a thunderstorm, 20 s`
- `/vail fight between Veil and a new villain`
- `/vail hero=avatar.glb model only` (stops after the model upgrade)

This is the working method behind two approved reels: **MOONFALL** (24 s, night cliff, moon, power aura) and **SKYBREAK** (30 s, flight, cloud split, light tunnel, asteroid catch, "super cool"). Nearly every rule here comes from a version that was rejected, so treat the reasons as more important than the wording.

## Who it is for

Sam directs; you build. Sam writes fast, with typos, and judges by eye. Show pictures early, keep messages short, ask one clear question at a time. Never defend a look Sam calls "lame": replace it.

Read these when you reach the step that needs them:

| File | When |
|---|---|
| [references/mistakes.md](references/mistakes.md) | Before planning any reel. What was rejected, why, and the fix |
| [references/model-upgrade.md](references/model-upgrade.md) | Step 1, every time the hero is not Veil |
| [references/shots.md](references/shots.md) | Steps 2 to 4: hooks, beats, camera moves, poses |
| [references/engine.md](references/engine.md) | Writing or changing a shot, effect or light |
| [references/next-level.md](references/next-level.md) | Any asteroid, light tunnel, or when the goal is "more realistic than last time" |

## Step 0. Set up

```bash
source ~/.claude/skills/vail/tools/env.sh      # prints a line only when something is missing
bash ~/.claude/skills/vail/tools/new.sh PROJECT REELNAME sky     # copies the film code, about 100 KB
```
`sky` is SKYBREAK's engine (daylight, clouds, sea, storm, tunnel, meteor). `cliff` is MOONFALL's (night, moon, rock, seals). Edit the copy in the project. Change the skill's own engine only to fix a bug or to keep an improvement Sam approved, so the next reel starts from a better place.

Check free disk space. A 30 s reel needs about 3 GB of working room. Renders delete their own bulky files as they go.

## Step 1. The hero first

A great shot of a weak model still looks like a game screenshot, so the model is judged on its own before any shot exists.

**Veil:** use `engine/models/Veil.glb` exactly as it is, plus the riveted iron wrist bands and the red rakhi, which the engine adds. Sam rejected every remodel. Skip to step 2.

**Any other character:**
```bash
bash tools/hero.sh CHARACTER.glb WORK/hero [hero.json]     # about 15 s
```
This writes `hero.blend` and `before-after.png`. It never touches the original file. It finds the joints from names, from a skeleton, or from where the pieces sit; lays T-pose arms down; merges split limbs; rounds the corners; and gives every surface its own weave, wear, pores, strands or scratches. Look at the sheet, correct it with `hero.json`, and go past what the tool does by hand when the model needs it. Show Sam the before/after and get a yes. Then set `VAIL_HERO=WORK/hero/hero.blend` for every later command.

Pass when: still the same character at a glance; no plain flat surface in the close-ups; cloth, skin and metal clearly differ; nothing floats or pokes through when an arm goes overhead.

## Step 2. The idea

Offer two or three ideas, each in two or three lines: the hook in the first second, the one power nobody has seen from this character, how it escalates, how the last frame meets the first. Recommend one. Do not repeat the centrepiece of an earlier reel (Moonfall: the moon and chains of cloud. Skybreak: cloud split, tunnel, asteroid).

## Step 3. Options, then stills

Where taste decides (pose, power look, colour, setting), make 4 to 8 labelled pictures and let Sam pick: `tools/sheet.py options DIR OUT.png P "Rocket punch" "Swept wings" ...`. Then one still per shot with `stills.sh` and a contact sheet. A still passes when you would stop scrolling for it at phone size.

## Step 4. Moving test

```bash
bash tools/test.sh FILM WORK SHOT FROM TO [STEP] [SCALE]     # seconds to a couple of minutes
```
Look at the numbered strip it makes. Then build a rough cut of the **whole** reel at low resolution and show it to Sam before any full render. Problems of timing, connection and distance only show in motion, and a full render of a wrong shot wastes hours.

## Step 5. Full render

```bash
CHUNK=24 AA=3 bash FILM/reel.sh 1 56 1 WORK SHOT...     # in the background; resumes where it stopped
```
About 8 to 12 s a frame on an RTX 3050 laptop, so a 30 s reel takes about two hours. Run one graphics-card job at a time. `CPU=1` lets small tests run beside it. Python code is loaded again for each chunk, so replace a file in one move and never leave it half-edited while a render runs.

## Step 6. Check, cut, deliver

```bash
"$PY" tools/check.py frames WORK/frames SHOT...      # in cut order: frozen, missing, broken frames, seams
bash FILM/cut.sh WORK/frames OUT.mp4                 # set the shot order inside it
"$PY" tools/check.py film OUT.mp4 FRAMECOUNT
bash tools/small.sh OUT.mp4 OUT-720p.mp4             # phone copy, under 30 MB, for sending
```
Also look at the frames yourself: a sheet of every shot, plus full-size views of the first frame, the biggest hit and the last frame. Numbers do not see a cropped hand or a lamp in shot.

Deliver **silent** 1080x1920 at 24 fps, because Sam adds the sound. With it, give the exact times of the hits so the sound can land on them, and mention any flashing so Sam can add a warning. Write the caption, description and up to five hashtags as three separate blocks when asked; the `ig-caption` skill helps.

## Fights: two characters, bending joints, acting faces

`engine/fight/` is THE LAST BOW's film code: `film.py` (timing, poses, camera), `motion.py` (Blender pass), `joints.py` (elbows, knees, planted feet), `faces.py` (painted expressions), `develop.py` (grade). Copy the folder into the project. Before any full render:
```bash
NOFIT=1 "$BLENDER" -b --factory-startup --python audit.py -- AUDIT 1 1 SHOT:1 ...    # feet, cropping. No rendering, about a minute
"$PY" fit.py AUDIT                                                                  # writes fit.json, the camera correction. Run the audit again without NOFIT
CHUNK=200 FACEPX=1024 bash reel.sh .3 12 4 TEST SHOT ...                              # every fourth frame, small
```
Review every shot at full size before the long render. Villains are our own designs, with a face that acts.

## Quality bar

1. **The first second moves and asks a question.** No slow fade, no standing still.
2. **It escalates.** Every beat is bigger or faster than the last. A breath before the biggest one makes it hit harder.
3. **Shots connect.** Each one starts from the position, speed, light and height where the last ended. Prefer one long take to three clever cuts.
4. **Space is honest.** A threat is seen far away first and grows at a constant speed. Sizes and distances match from shot to shot.
5. **Weight.** Wind-up, fast hit, overshoot, settle. Linear moves look like a toy.
6. **The hero reads at phone size.** Clear silhouette, rim light against dark, face or hood visible in at least the key shots, no cropped hands by accident.
7. **Real light.** One sun direction per place, power light falls on the hero, bright things bloom and dark things keep detail.
8. **No smoke.** No trails, rings or puffs behind the hero. Use torn clouds, bent air, light, water and debris.
9. **The end loops into the start.**

## Keep learning

After Sam reviews a reel, add what was rejected and what was loved to `references/mistakes.md`, with the reason. When a new effect is approved, copy the finished code into `engine/` and note it in `references/engine.md`. This is how the skill keeps its quality forever.
