# Lessons from the daily reels

Read this at the start of every day.

## 2026-12-25, THE BELL (day zero)

- **Setup:** blender.org is blocked from the cloud machine. `setup-cloud.sh` installs Blender 4.5 LTS as the `bpy` module from PyPI (Python 3.11), Mesa EGL for the shader passes, and a `~/bin/blender` stand-in, so the engine scripts run unchanged.
- **Name clash:** MOONFALL's `scene.py` puts its own `timeline.py` on the path, and `rig.py` uses the globals `BX` and `BY` for the iron bands. A reel's own timing module needs another name (`belltime.py`), and must not import names that `rig.py` uses.
- **Speed:** a Cycles-only scene renders in about 93 s a frame at 16 samples with motion blur. Capping noise octaves at 5 in the set's own materials saved about 30%. Veil's own materials stay as the engine makes them.
- **Physics first:** a bell falling 20 m takes about 2 s. Writing the motion as real numbers (gravity, braking in bites, the chain locking at speed, a spring-back) made the hit feel heavy. A brake that slows to zero gives no hit at all, so the chain must lock while the bell is still moving.
- **Composition:** a top-down look at the lock does not read; the gap "a hand above the floor" only reads from the setts, looking toward the low sun, so light shows under the lip.
- **Veil holding weight:** leaning only the torso looked broken. Leaning the whole body about the hips, with straight legs set so the lower foot stands on the stone, reads as a man on a rope.
- **Check the chain against geometry:** a hanging chain must clear the balcony edge. Print the hand and hook positions before rendering.
- **Render order:** render the longest, most settled shots first and the hero shots last, so fixes to his pose and framing can still land. Two shots were re-rendered at the end (shot 1's first second, shot 2's framing) for 35 minutes, well inside the night.
- **The first second:** a camera that tracks a falling object cancels its motion. Let the operator only half follow it, so it visibly drops through the frame from frame 0.
- **Do not edit a file a running chunk may load half-written:** write to a new file and move it into place.
