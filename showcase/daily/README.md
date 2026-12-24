# Daily reels: handoff for a fresh session

Read `tasks/daily-reels/TASK.md` first, then `LESSONS.md`. This file is how to repeat a day cold on the cloud machine.

## Setup (about 3 minutes)

```bash
git clone --branch reels/daily https://github.com/samrat10000/vail && cd vail
bash showcase/daily/setup-cloud.sh                 # bpy 4.5 LTS from PyPI, Mesa EGL, ~/bin/blender stand-in
export BLENDER=~/bin/blender CPU=1 VAIL_ENGINE=$PWD/skills/vail/engine PY=~/.cache/vail/venv/bin/python
```

## Speed (see `MACHINE.md`)

- SKYBREAK-style frame (Cycles + sky shader): about 160 s. Cycles-only set like THE BELL: about 91 s at 16 samples with motion blur.
- 192 frames (8 s) of a Cycles-only set take about 5 hours. Start the full render by about 00:30 India time to have slack before 08:00.

## A day, in order

1. Read `LESSONS.md`, `LEDGER.md` (do not repeat the last seven places, powers or camera ideas).
2. Research 45 minutes at most, write `RESEARCH.md`. Instagram does not open from this machine.
3. Copy the last reel's `film/` as a starting point. It builds Veil through MOONFALL's `scene.py` and `rig.py` unchanged, so Veil, his iron bands and the red thread are always right.
4. Stills at scale .3 to .45 and 16 samples take 5 to 18 s each. Judge them, fix, repeat. A low-res moving test of the whole reel at .25 scale and every second frame takes about 4 minutes.
5. Full render: `CHUNK=12 bash film/reel.sh 1 16 WORKDIR 1 2 3 4 5` in the background. It resumes. Do not run tests beside it for long: there are only 4 cores.
6. `film/cut.sh WORKDIR/frames OUTDIR`, then `tools/check.py frames` and `tools/check.py film`, then look at frames yourself.
7. Deliver as `TASK.md` says, update `LEDGER.md` and `LESSONS.md`, push `reels/daily` only.

## THE BELL's film code (`2026-12-25-the-bell/film/`)

| File | Holds |
|---|---|
| `belltime.py` | All motion as real numbers: the bell's fall, three-bite brake, lock and spring-back, swing; Veil's pose; the five cameras |
| `bell.py` | Blender pass: Nishita sky and one sun, tower, balcony, square, bell, chain, chips, Veil holding the chain |
| `finish.py` | Dusk air by depth, sun glare, SKYBREAK's film print (halation, shoulder, split tone, vignette, grain) |
| `reel.sh`, `cut.sh` | Full render in resumable chunks; join, phone copy |
