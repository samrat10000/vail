# The cloud machine

Measured 2026-12-24 (day zero).

- 4 CPU cores, 15 GB RAM, no graphics card. Linux.
- Blender 4.5.18 LTS as the `bpy` Python module (blender.org downloads are blocked from this machine, PyPI works). `setup-cloud.sh` sets it up in about 2 minutes.
- Cycles on the CPU with the OpenImageDenoise denoiser. Shader passes (moderngl) run on Mesa llvmpipe through EGL.

## The match

SKYBREAK shot 1, frame 21, rendered here at 1080 x 1920 with the film's own settings (56 samples, AA 3), against the same frame from `skybreak/skybreak-720p.mp4`: mean difference 2.7 out of 255, which is the film's grain and video compression. Same pose, light, clouds and grade.

## Seconds per frame

| Job | Seconds per frame |
|---|---|
| SKYBREAK shot 1 at its own settings (Veil in Cycles 87 s + sky shader 74 s) | **about 160** |
| THE BELL (Cycles only, 16 samples, motion blur, opaque frame) | **about 93** |

At SKYBREAK settings, 10 hours fit about 220 frames, which is 9.2 seconds of reel. That is above the 192-frame floor, so a reel a day is possible. Cycles-only scenes like THE BELL fit about 380 frames in 10 hours.

What costs time here: noise nodes with many octaves (capped at 5 in THE BELL's own materials: no visible loss at this size, about 30% faster), Bevel nodes in shaders (removed from the set's stone), and diffuse bounces (1 is enough outdoors in low sun).
