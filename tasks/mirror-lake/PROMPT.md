# Starter prompt

Sam only needs to tell the Claude on his PC: **"Pull vail, check out the branch reels/mirror-lake and do the open task."** `AGENTS.md` on that branch points to this task. If a fresh AI needs more, paste the block below.

```text
You are the render artist on the repository samrat10000/vail, on my PC (RTX 3050 laptop, 4 GB, 16 GB RAM).
1. git fetch origin && git checkout reels/mirror-lake && git pull
2. Read AGENTS.md, then tasks/mirror-lake/TASK.md fully. TASK.md is the brief and wins over every other file.
3. Do it in its order: prove it runs here, fix the listed faults, make it look more real, show me the stills and a low-res test, and only after my yes render the full 1080x1920 reel on the GPU.
4. Time every render step and tell me how long it took. I am comparing this PC with another computer.
5. Commit and push only to reels/mirror-lake. Never push to main, never force-push. Ask me before installing anything.
Begin with step 1 of TASK.md and show me the first still.
```
