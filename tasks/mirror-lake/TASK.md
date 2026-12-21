# Task: MIRROR LAKE, finish and render on Sam's PC

Kitsune fights his own reflection on a black frozen lake at night. The reflection moves a beat late, cracks out of the ice, they fight, he drives it back under, and the last frame is the first frame, so the reel loops.

Everything is built in code and already works end to end. The shot frames and a low-resolution moving test of the whole reel exist. Your job, in order:

1. **Set up and prove it runs** on this PC (a small test).
2. **Fix** the faults listed below.
3. **Make it look more real** (the list below), checking with stills.
4. **Show Sam** the stills and a short moving test, and get his yes.
5. **Render** the full 1080x1920 reel on the RTX 3050 and deliver it.

Sam renders the same reel on another computer to compare speed, so keep a note of how long each step takes here.

Read `AGENTS.md`, `skills/vail/SKILL.md` and `skills/vail/references/mistakes.md` first. Their rules hold here: no smoke of any kind, first second moves, every beat bigger than the last, feet on the ice, no cropped heads or hands by accident, rim light on dark characters, real film and not a game screenshot, silent 1080x1920 at 24 fps.

## What is where

| Path | What |
|---|---|
| `showcase/mirror-lake/film/lake.py` | The set and the characters: night sky, mountains, black ice, the reflection double, cracks, ice plates, water, sparks, bending elbows and knees |
| `showcase/mirror-lake/film/shots.py` | The 13 shots: timing, every pose as a function of time, cameras, effects. **Most fixes happen here** |
| `showcase/mirror-lake/film/film.py` | Renders any shot: every frame, every Nth frame, or the still at the shot's key moment |
| `showcase/mirror-lake/film/develop.py` | Film print: halation, bloom, vignette, grain |
| `showcase/mirror-lake/film/test.sh` | Low-res moving test of the whole reel, cut to mp4 |
| `showcase/mirror-lake/film/render.sh` | Full render, resumable, develops and cuts the final mp4 and the 720p phone copy |
| `showcase/mirror-lake/film/board.py` | Storyboard sheet from stills |
| `showcase/mirror-lake/frames/` | The 13 approved shot frames and `board.png`. Judge your stills against these |
| `showcase/mirror-lake/test/` | The low-res moving test Sam has seen, and a strip of its frames |
| `showcase/characters/kitsune/Kitsune.blend` | Kitsune, film-quality materials. Sam approved this look (film real, no marker outlines). Do not remodel him |
| `showcase/characters/kitsune/kitsune.py`, `../common.py` | How Kitsune was built, if a part must be rebuilt |

How the reflection works: the ice is a window into a mirrored world. The sky shader mirrors itself below the horizon, the mountains have a camera-only mirror copy, and the double stands upside down under the ice, lit only by mirrored lamps (Cycles light linking). So the reflection can move on its own. Do not replace the ice with a glossy mirror; that would kill the idea. The double is a linked copy of Kitsune with colder materials: ice-white eyes, red runes, and it holds the cleaver **left-handed**, the first thing wrong with it.

## The reel

| # | Shot | Time | What happens |
|---|---|---|---|
| 1 | under-the-ice | 0.0 to 2.0 | His reflection stands alone under the ice and looks up at us. He walks in; it does not move with him |
| 2 | the-lake | 2.0 to 5.0 | Wide. One small figure on a black mirror lake under the moon; the reflection walks a beat late |
| 3 | a-beat-late | 5.0 to 7.0 | Boots at ice level: his boot lands, the reflected boot is still in the air |
| 4 | he-stops | 7.0 to 9.0 | He stops and looks down. It stops late, looks up and reaches back for its cleaver |
| 5 | crack | 9.0 to 11.0 | The reflection drops away; a cleaver point punches up through the ice; he springs back |
| 6 | it-climbs-out | 11.0 to 13.0 | It hauls itself out of the black water, cleaver first |
| 7 | cleaver-on-cleaver | 13.0 to 16.0 | Orbiting take; the cleavers meet twice |
| 8 | shoved-back | 16.0 to 18.4 | It drops on him from the air; the blow drives him back across the ice, cutting two grooves |
| 9 | the-chase | 18.4 to 21.0 | It hunts him from under the ice; its cleaver punches up behind his heels again and again |
| 10 | moon-clash | 21.0 to 23.4 | They leap and meet high above the lake, across the face of the moon. Then a breath: only the moon |
| 11 | the-flail | 23.4 to 25.8 | The biggest hit: flail into the lake, a ring of ice plates tears up, the double is thrown into the hole |
| 12 | back-under | 25.8 to 27.8 | He drives it under; one reaching hand is the last thing above the water |
| 13 | still-water | 27.8 to 29.4 | The hole has frozen into a white scar. The reflection looks up at us. Last frame = first frame |

## 1. Set up and prove it runs

```bash
git fetch origin && git checkout reels/mirror-lake && git pull
source skills/vail/tools/env.sh          # finds Blender, ffmpeg and $PY. If it says Python is not set up, ask Sam before running setup.sh
W=~/mirror-lake-work                    # any folder with about 6 GB free, outside the repository
"$BLENDER" -b --factory-startup --python showcase/mirror-lake/film/film.py -- $W/stills .5 64 still:10
```

Set `GPU=OPTIX` (or `GPU=CUDA` if OptiX fails) in front of any command to use the RTX 3050. The still lands in `$W/stills/shot_10.png` and must look like `showcase/mirror-lake/frames/shot_10.png`. Time it. Then the whole low-res test, which should take minutes on the GPU:

```bash
GPU=OPTIX bash showcase/mirror-lake/film/test.sh $W/test .25 16 2       # every 2nd frame, quarter size -> $W/test/test.mp4
```

Blender 4.2 or newer works (the code was written on 5.3). If the 4 GB card runs out of memory, render that shot on the CPU (leave out `GPU=`) and say so.

## 2. Fix

| Shot | Fault | What to do |
|---|---|---|
| 3 | The boot shot does not read: the legs fill the frame and you cannot see that the reflected boot lands late | Frame both boots and both reflected boots from the side at ice level, the reflection's lag clear (it is `LAG` = 0.35 s in `shots.py`). If it still does not read, ask Sam whether to cut the shot (the reel becomes about 27 s) |
| 8 | At the block the two bodies stand very close and read as one shape | Keep the camera side-on and push them apart by half a unit, or turn the camera so a gap of moonlit sky shows between them |
| 9 | The cleaver punching up through the ice is small behind him | Camera lower and closer to the line of eruptions, bigger bursts, the cleaver catching the moon as it comes up |
| 11 | Kitsune is small at the flail hit, and the flail does not read as a flail | Tighter camera on the hit, the flail's chain and head clear against the sky at the top of the swing |
| 1, 13 | The reflection's ice-white eyes are only a few pixels | Make sure they read at phone size in both: they are the hook of the first second |
| all | Check every shot for cropped heads and hands and for feet above or inside the ice | Look at the first, middle and last frame of each shot at full size |

## 3. Make it look more real

Sam's words: make it "more real". The test looks like a clean 3D render. Aim for a real night film:

1. **Motion blur.** `film.py` sets poses frame by frame, so there is none yet. Key the moving objects (both roots and joints, the limb `Low` empties, camera, particles) on frames f-1, f, f+1 before rendering frame f and turn on Cycles motion blur (shutter 0.5). `skills/vail/engine/fight/motion.py` does exactly this for THE LAST BOW. Fast swings, the leap and the ice plates need it most.
2. **The ice.** Real black ice: frozen-in bubbles and white fracture planes deep inside it, fine scratches, faint frost and powder snow lying in patches (still, never blowing; no smoke). The broken plates need real thickness, chipped white edges and light passing through them.
3. **The water** in the hole: black, with rings spreading from every splash and a real meniscus of water over the ice edge as the double climbs out.
4. **Light.** One moon. Keep a clear cold rim on both dark figures so they read at phone size. The sparks and the flail hit light the ice and their faces for a moment (brightness 5 to 16 only, see mistakes.md).
5. **The mountains** look generated. Give them real ridgelines, rock and snow detail, and depth from colour and contrast (no fog, no haze that reads as smoke).
6. **Grade.** Use the studio's film print (`skills/vail/engine/skybreak/film/finish.py`, `develop`) through `$PY` if it looks better than `develop.py`. Grain, halation round the moon and sparks, deep blacks that keep detail.
7. **Samples.** 128 or more on the GPU with the OptiX denoiser. Check dark areas for crawling noise in motion.

Every change: render the stills of the shots it touches with `film.py ... still:N`, put them next to `showcase/mirror-lake/frames/` and only keep what is clearly better.

## 4. Show Sam

Send him a board of all 13 stills (`"$PY" showcase/mirror-lake/film/board.py STILLDIR board.png`, after developing them with `develop.py`) and a fresh low-res test. List every fault you still see. Wait for his yes before the long render.

## 5. Render and deliver

```bash
GPU=OPTIX bash showcase/mirror-lake/film/render.sh $W/full 1 128      # all shots; add shot numbers to render only some
```

It resumes where it stopped, so run it again after any stop. Output: `$W/full/mirror-lake.mp4` (1080x1920, 24 fps, silent, about 29 s) and `$W/full/mirror-lake-720p.mp4`. If you cut shot 3 or change timings, it follows `shots.py` by itself.

Check before you deliver: `"$PY" skills/vail/tools/check.py frames $W/full/frames 1 2 3 4 5 6 7 8 9 10 11 12 13` (frozen, missing, broken frames and seams), then `"$PY" skills/vail/tools/check.py film $W/full/mirror-lake.mp4 FRAMECOUNT`, and look at the first frame, the moon clash, the flail hit and the last frame at full size. The first and last frame must match.

Commit the code changes, the new stills and the 720p copy to `showcase/mirror-lake/` on this branch, and push the branch. Never push to main or force-push. Keep the full-quality mp4 out of git unless it is under 90 MB.

Give Sam:
- the mp4 and the 720p copy,
- how long the render took here (Sam is comparing machines),
- the hit times for sound (below, corrected for any timing change),
- the flashes (below).

## Hit times (current cut)

| Time | Hit |
|---|---|
| 9.42 s | Cleaver punches up through the ice |
| 13.86 s | First clash |
| 15.05 s | Second clash |
| 16.50 s | It drops on him; blow on the block, he slides |
| 18.68, 19.23, 19.78, 20.33, 20.88 s | The cleaver punches up behind his heels |
| 21.90 s | Clash across the moon |
| 24.35 s | Flail into the lake (biggest hit, camera shake) |
| 25.52 s | The double falls into the hole |
| 27.5 s | Its hand goes under |

Flashes: a short orange glow at each clash and at the flail hit (under half a second each). Tell Sam if more are added.
