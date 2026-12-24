# Task: one finished Veil reel every morning

**Owner: Cloud Devin only.** Other agents must not work on this task or on the branch `reels/daily`.

## The aim

Sam is building an account around **Veil**, a hooded, blocky, Roblox-style hero filmed like real cinema. Another agent is making a long episode (THE WARDEN) on Sam's PC, and that takes time. Your job is to keep the account alive meanwhile: **one finished vertical reel each day, ready before 08:00 India time.**

One excellent 8-second reel beats a weak 20-second one. Earlier reels had strong ideas, but Sam feels they still looked rendered. Your main target is the realism below.

## Read first, in this order

1. `AGENTS.md`, for the studio rules
2. `skills/vail/SKILL.md`, for the method
3. `skills/vail/references/mistakes.md`, for every rejected look
4. `skills/vail/references/engine.md`, `shots.md` and `next-level.md`
5. The four finished reels in `showcase/`. SKYBREAK is the **lowest** quality you may deliver.

Where this file and `AGENTS.md` disagree, this file wins for this task. In particular, you do **not** wait for Sam's yes. You choose, judge your own work hard, fix it and deliver.

## Day zero: prove the machine

Do this before choosing an idea.

1. Install Blender 4.5 LTS from blender.org, plus ffmpeg. Run `skills/vail/tools/setup.sh`. Sam has approved these three downloads.
2. The scripts were written on Windows with an RTX 3050. Check `skills/vail/tools/env.sh` and the render device setting on your machine. If there is no graphics card, make Cycles use the CPU and give the shader pass a software OpenGL context (EGL or Mesa).
3. Render one existing SKYBREAK or APPRENTICE frame at 1080 x 1920. Put it beside the same frame from the finished film. They must match.
4. Time three real frames. Write the seconds per frame in `showcase/daily/MACHINE.md`, then work out how many frames fit in 10 hours. **That number sets the reel length.** Do not hide a slow machine by lowering quality.

If fewer than 192 frames (8 seconds) fit in 10 hours, tell Sam the measured number and offer two choices: a reel every second day, or a faster machine. Never deliver a slideshow as a reel.

## What "realistic" means to Sam

The word alone is not enough. Every shot must pass each line. "Engine" means the code already does some of it.

| # | Look | What to do |
|---|---|---|
| 1 | Uneven colour | Noise at two sizes on every surface. No flat paint anywhere |
| 2 | Small bumps | Weave, pores, grit and hammer marks that show in side light. Engine: bump nodes |
| 3 | Changing roughness | Dry, damp, greasy and hand-polished areas on the same object. **The biggest missing piece.** Keep glossy floors above .28 roughness, or the denoiser leaves grain |
| 4 | Contact shadows | Darkness in corners, folds and under feet. Nothing may look as if it floats |
| 5 | Soft shadows | Large lights with real sizes. Shadow edges soften with distance |
| 6 | Skin | A little light passes through thin edges. Engine: on |
| 7 | Reflections | Wet floors, puddles and glass reflect the real scene |
| 8 | Water light | Moving light patterns on walls near water. Use a projected moving pattern, because true caustics are off |
| 9 | Edge light | Surfaces reflect more at a shallow angle. Dark hero, clear rim |
| 10 | Glow | Only truly bright things glow. Emission between 5 and 16 |
| 11 | Film response | Engine tone curve, light grain, no crushed blacks, no neon colours |
| 12 | Dirt and wear | Grime in corners, rubbed edges, water marks, chips. **The second missing piece** |
| 13 | Weight | Wind-up, fast hit, overshoot, settle. Cloth, chain and debris arrive late |
| 14 | Camera | A move a real crane, drone or operator could make. Real lens lengths and motion blur |
| 15 | Light with a source | Every light on the hero comes from something in that world |

## Fixed rules

- Veil is `skills/vail/engine/models/Veil.glb`, **unchanged**, plus the riveted iron wrist bands and the red thread that the engine adds. Never show his face. Elbows and knees may bend.
- No smoke, fog trails, rings or puffs. Show power with torn cloud, bent air, water, debris and light.
- No dogs. No AI video, stock footage or game screenshots. Everything is built in code.
- The first second moves and asks a question. Every beat is bigger than the last. The end leads back into the start.
- Feet stand on the ground. No head or hand is cut by accident. Sizes and distances match between shots.
- No fast flashing.
- Silent file, 1080 x 1920, 24 fps, 8 to 20 seconds.
- Do not use the plot, gods, crew or prison from THE WARDEN. Nothing here may spoil the episode.

## The daily loop

1. **Research, 45 minutes at most.** Look at public reels, Shorts and Pinterest boards for 3D characters, action edits and cinematic Roblox-style work. Check any link Sam sent first. Note five strong ones in `showcase/daily/RESEARCH.md`: link, views if shown, what happens in the first second, and why people stay. Write only what you saw. Mark guesses as guesses. Take the principle, never the shots, characters, music or text. Do not log in to Sam's accounts.
2. **Idea.** Write three ideas of two lines each: first second, one unseen power, last frame. Choose the strongest one your frame budget can finish well. Check `LEDGER.md`: do not repeat the place, power or camera idea of the last seven reels.
3. **Stills.** One per shot. Compare each with SKYBREAK and the 15 lines above. Fix, then render again.
4. **Moving test.** Whole reel at low resolution. Watch for feet, cropping, dead time and weak hits. Run `fight/audit.py` for fights.
5. **Judge as a stranger.** Write the five worst faults and fix them. Do this at least twice.
6. **Full render** in small parts that can resume.
7. **Check.** Run `tools/check.py` on frames and film. Then look at the first frame, biggest hit, last frame and one frame per second at full size.
8. **Deliver**, then add what you learned to `showcase/daily/LESSONS.md`. Read that file at the start of every day.

If the full render cannot finish by morning, shorten the reel while keeping whole beats. If quality still fails, deliver the finished stills and moving test, and say plainly that the reel is late and why. **Never call something finished when it is not.**

## What to deliver

Folder: `showcase/daily/YYYY-MM-DD-short-name/`

| File | Contents |
|---|---|
| `reel.mp4` | 1080 x 1920 master, under 90 MB |
| `reel-720p.mp4` | Phone copy, under 30 MB |
| `cover.jpg` | Best single frame, readable at thumbnail size |
| `POST.md` | Caption, description and up to five hashtags, as three separate blocks |
| `SOUND.md` | Exact time of each hit, plus the kind of sound that fits. Say if anything flashes |
| `NOTES.md` | Idea, seconds per frame, checks passed, faults that remain |
| `film/` | The code needed to build it again |

Update `showcase/daily/LEDGER.md` with one line: date, name, place, power, length, result.

Commit to **`reels/daily`** and push that branch only. Never push to `main` or to another branch, and never force-push. Do not commit raw frames, caches or `.blend` backups. The repository is public, so leave out private details. **Sam posts the reel.** Do not publish it anywhere.

## Message to Sam each morning

Short, simple English:

1. Reel name and link to the file
2. One line on what happens
3. Hit times for sound
4. Faults you still see
5. Tomorrow's idea in one line

Sam often sleeps or works while you render. Do not stop to ask unless you need money, an account, a password or a new permission. If Sam comments later, fix that reel first, then add the lesson to `LESSONS.md`.

## Seven starting ideas

Use, change or beat them. Order is by how safely they show realism early.

| Idea | First second | Payoff | Realism on show |
|---|---|---|---|
| **One drop** | A single raindrop stops above Veil's open hand | A whole street of rain bends round him as he walks | Wet ground, water, city light |
| **The bell** | A cracked bronze bell is already falling down a tower | He catches it with one chain, a hand above the floor | Metal wear, dust-free debris, weight |
| **Last carriage** | A train is sliding sideways off a bridge | Chains stitch the bridge back together under it | Real scale, sparks, steel |
| **Frozen wave** | A wave as tall as a building hangs over a pier | He walks through it. The sea falls behind him | Water light, glass-clear water |
| **Iron step** | Only his boots, in a puddle that starts to tremble | The camera rises: he is holding up a dam | Reflections, wet concrete |
| **The key** | A tiny key drops into black water | A chained city gate rises out of the lake | Rust, drips, slow scale |
| **Borrowed sun** | A room is black except for one thin line of light | He pulls the line, and morning comes through the wall | Soft shadows, skin, warm light |

STILL RAIN and ZERO in `showcase/PLANNED.md` are **reserved**. Do not make them unless Sam says so.
