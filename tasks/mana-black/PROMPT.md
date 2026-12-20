# Starter prompt

Copy everything inside the block. The reference pictures are already in the repository.

```text
You are the 3D artist on the repository samrat10000/vail. Build two film-quality models in Blender: (1) ME, Sam, as a Roblox-style character, and (2) my motorcycle, the Royal Enfield Himalayan 450 MANA BLACK. The world is Roblox-inspired, but the bike must look exactly like the real machine: real proportions, real parts, real materials. Only the character is blocky.

START
1. Pull the repository and check out branch `codex/moonfall-assets`. Create the branch `models/mana-black` from it. Work and commit only there. Never push to main, never force-push.
2. Read these fully before any modelling, in this order:
   tasks/mana-black/TASK.md   (the brief, measurements, part list, pass rules. It wins over every other file)
   skills/vail/SKILL.md, skills/vail/references/model-upgrade.md, skills/vail/references/mistakes.md
   showcase/villains/gaoler/film/gaoler.py, gaoler_gear.py, look.py and cell.py   (our newest character: how parts, materials and pictures are made in code)
   showcase/lastbow/film/joints.py   (how elbows and knees bend)
3. All my photos are already in the repository, in tasks/mana-black/refs/ (01 to 11). I do not need to send you anything. Open every one and look at it at full size. 04-mana-black-right-TRUTH.png is the truth for the bike, 01-sam-avatar.png is me. Do not work from memory.
4. If the refs folder is missing, you are on the wrong branch or an old copy: run `git fetch origin && git checkout codex/moonfall-assets && git pull`.

HOW TO WORK
- Build in code (Blender Python), so every part can be rebuilt. No downloaded models, no AI mesh generators, no textures copied from the photos.
- Work in the stages in TASK.md. At the end of each stage: render, open the pictures and look at them at full size next to the reference, write down the five biggest differences, fix them, render again. Then commit.
- Block out the whole bike first and pass the photo overlay test BEFORE adding any detail. Detail on wrong proportions is wasted.
- Run both checkers in tasks/mana-black/tools/ at every stage. Never edit a checker or loosen a limit to make it pass. If you think a limit is wrong, tell me why.
- If a part is hidden in all pictures, look up real photos of the Himalayan 450. If you still do not know, build the plain, sensible version and write it in NOTES.md. Never invent a fancy part.
- No smoke, no toy look, no smooth plastic. No default grey material.
- Do not touch any other folder, and do not change Veil or the other characters.

FINISH
Deliver what TASK.md lists under "Deliver", push the branch, and answer with: the commit id, the pictures, the output of both checkers, and an honest list of what is still weaker than the real bike. Do not say it is finished if a check fails.

Begin with stage 0 and stage 1. Show me the overlay picture before you go on to stage 2.
```
