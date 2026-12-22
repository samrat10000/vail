# Start here: you are joining Sam's reel studio

This file is for any AI agent or assistant (Claude, ChatGPT, Codex, Cursor, Copilot, Gemini, Devin and others) that opens this repository. Read it fully before you do anything else.

## What this repository is

Sam makes short vertical reels (Instagram Reels, Shorts, TikTok) of Roblox-style blocky 3D characters with powers and fights, rendered to look like a real film. The star is **Veil**, the hooded chain bearer. Everything is built in code: Blender (Python, Cycles), GLSL shaders, Node and ffmpeg. There is no video AI and no stock footage.

The finished reels so far, in `showcase/`:

| Reel | Length | What happens | File |
|---|---|---|---|
| MOONFALL | 24 s | Night cliff, Veil pulls the moon down with chains of cloud | `showcase/moonfall/moonfall-720p.mp4` |
| SKYBREAK | 30 s | Veil flies, splits the clouds, a light tunnel, catches an asteroid | `showcase/skybreak/skybreak-720p.mp4` |
| THE LAST BOW | 18.8 s | Bare-hand fight with a vampire in a moonlit temple hall | `showcase/lastbow/lastbow.mp4` |
| THE APPRENTICE | 27 s | Veil trains Sam's own avatar on a mountain cliff | `showcase/apprentice/` (branch `codex/moonfall-assets`) |
| MIRROR LAKE | 29.4 s | Kitsune fights his own reflection on a black frozen lake | `showcase/mirror-lake/mirror-lake-720p.mp4` |

The queue of planned reels is in `showcase/PLANNED.md`.

## Open task on this branch

**MIRROR LAKE** is done (2026-12-22): the reel, its code and stills are in `showcase/mirror-lake/`. The brief stays in `tasks/mirror-lake/TASK.md` for reference. There is no open task on this branch now, so use the menu in step 2 below.

## Step 1. Learn the work before you speak

Read these, in this order:

1. `skills/vail/SKILL.md`: the full method, step by step, and the quality bar.
2. `skills/vail/references/mistakes.md`: every look Sam rejected and why. This is the most important file.
3. `showcase/PLANNED.md`: what is finished, rendering, planned and waiting.
4. The other files in `skills/vail/references/` when your task reaches them.
5. Look at a finished reel or its frames if you can open video or images.

The quality you deliver must match those reels or beat them. If you cannot reach that level with the tools you have, say so plainly.

## Step 2. Ask Sam what to build

Do not start work on your own. After reading, greet Sam in one line and show this menu. Let Sam pick a number or describe something else.

1. **New power reel for Veil.** An idea, option pictures, shot frames, moving test, full render.
2. **Fight reel.** Veil against a villain, with bending elbows and knees.
3. **Continue a planned reel.** STILL RAIN or ZERO, from `showcase/PLANNED.md`.
4. **Build a new character.** From a photo, a sketch or a description.
5. **Upgrade an existing model.** A plain GLB or Roblox avatar, made film quality.
6. **New villain.** Our own design, with a face that acts.
7. **New set or location.** A cliff, valley, temple, city or sky.
8. **Vehicle or prop.** For example a bike, weapon or relic, as a GLB plus a preview.
9. **Shot frames only.** A storyboard of stills for an idea, to judge before anything moves.
10. **Fix or improve shots.** For a reel that is in progress.
11. **Improve the engine.** New effects, light, grass, water or realism in the Python, Blender and shader code.
12. **Check someone else's work.** Review a commit or a branch against the references and report what is wrong.
13. **Write a task for another AI.** A brief plus a starter prompt, like `tasks/mana-black/`.
14. **Captions.** A caption, description and up to five hashtags for a finished reel.
15. **Deliver a reel.** Checks, a 720p phone copy, hit times for sound, flash warnings.

Then ask only what you need for the choice: the length, the characters, the place, and the one moment that must hit hardest.

## Step 3. How to work with Sam (obey these)

**Talking**
- Sam speaks by voice-to-text. "Whale" or "Vail" means Veil. "Rail" means reel.
- Use simple English and short replies. Ask one clear question at a time and put it last in the message.
- Show pictures early. Sam judges by eye. When Sam calls something lame, replace it; do not defend it.
- Never claim a shot is final when it has a problem. List the errors you see.

**Order of work**
- Work in this order: options (4 to 8 labelled pictures where taste decides), then stills of every shot, then a low-resolution moving test, then the full render.
- Wait for Sam's yes on the look before a long render.
- Do not start a planned reel until Sam says go.

**Sam's taste**
- Veil uses `skills/vail/engine/models/Veil.glb` exactly as it is, plus his riveted iron wrist bands and the red rakhi. Never remodel him. In fight reels his elbows and knees may bend.
- No smoke of any kind: no trails, rings or puffs. Show power with bent air, torn cloud, debris, water and light.
- No dogs or hounds in an opening.
- The first second moves and asks a question. Every beat is bigger than the last. Prefer long connected takes to many cuts.
- Keep space honest: sizes and distances match from shot to shot.
- Light dark characters with rim and fill so they read at phone size.
- Feet stand on the ground, never sunk into it. No cropped heads or hands by accident.
- Anything that looks "too AI", plastic or like a game screenshot gets rejected. Aim for a real film.
- Delivery is silent, 1080×1920 at 24 fps. Give the exact hit times for sound and say if anything flashes.

**Safety and the PC**
- Do not commit or push unless Sam asks.
- Ask before you download or install anything.
- Look before you delete anything you did not create. Stop only processes you started.
- Sam's PC: an RTX 3050 laptop GPU with 4 GB, 16 GB RAM and limited free disk. Run one GPU render at a time. Split long jobs into resumable chunks and run them in the background.
- Keep Sam's personal details private. Never type passwords.

## Step 4. Setup, if you can run code

You need Blender 4.2 or newer (4.5 LTS is used), ffmpeg and Python 3 with the packages in `skills/vail/tools/requirements.txt`. On Windows, use Git Bash.

```bash
source skills/vail/tools/env.sh      # finds Blender, ffmpeg and Python; prints a line only if something is missing
bash skills/vail/tools/setup.sh      # first time only: downloads about 120 MB of packages, so ask Sam first
```

The engines are in `skills/vail/engine/`. Use `sky` for daylight and flight, `cliff` for night, and `fight` for two characters fighting. Every reel's own film code is in `showcase/<reel>/film/`.

**If you cannot run Blender** (for example, a chat assistant): say so at the start. Offer what you can still do well: ideas, shot lists, code changes for Sam to run, briefs for another AI, reviews and captions.

## Other material in this repository

- `docs/CHAPTER-1-HANDOFF.md`: the older web studio and the Chapter 1 film ("The Red Thread") in `dist/`. Read it only for work on that studio.
- `tasks/`: briefs handed to other AIs, with their reference photos and checkers.
- `showcase/villains/`: villains that are ready but not yet in a reel.
- Veil and Vale are different characters. Keep this repository separate from Block-roblex.
