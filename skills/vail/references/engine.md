# The film engine

Blender Cycles renders the hero, rock and chains to a deep EXR with motion blur. A shader then draws sky, cloud, sea, fire and tunnel at the same camera. numpy joins them with lens effects and film grade.

| File in `film/` | Holds |
|---|---|
| `flight.py` | The shot table. `FLY[n]` start values, `DUR`, `REF` (moment of the still), `at(n, s)` everything at second s |
| `render.py` | Blender pass. Hero pose, lamps, meteor, chains |
| `day.frag` | Sky, cloud (`rip` opens the wake), sea, fire (`burn`), `tunnel` |
| `finish.py` | Composite, `overdrive` (ring, ball, flare), `zoomblur`, `develop` (the film look) |
| `reel.sh`, `stills.sh`, `cut.sh` | Full render, one still per shot, join |

`sky` films borrow `scene.py`, `rig.py`, `comp.py` and `tex/` from `engine/moonfall/film`, found through `VAIL_ENGINE`, so source `tools/env.sh` first.

Environment: `VAIL_HERO` hero.blend (empty = Veil), `VAIL_MODELS` other GLB folder, `VAIL_ENGINE`, `BLENDER`, `PY`, `CPU=1`, `AA` sky samples a frame, `CHUNK` frames per Blender run.

## Space
Z up, chest at the origin, hero about 5.5 units tall. Camera `yaw 0` looks along -Y and **screen right is -X**. `heading 0` flies away from the camera, `climb 90` is upright. The hero stays at the origin; `fly` and `alt` move the world.

## Adding a shot
1. `FLY[100] = dict(BASE, name=..., cam=cam(pos, pitch, fov, yaw, roll), ...)`, `DUR[100]`, `REF[100]`. Use a number from 100 up for a new idea, below 1000.
2. Write `at100(c, s)` and add it to the table in the last `at`.
3. To continue an earlier shot, read its end state (`e = at60(_at2(60, 8.), 8.)`) and start from those numbers. `at80` ends on shot 13 this way, `at90` ends on shot 60.
4. Distance is the running sum of speed (`fly60`), never speed times time, or the sky jumps when speed changes.

Helpers: `ease`, `out`, `mix`, `back_out`, `snap`, `shake`, `alive`, `gap`.

Dials in `c`: `ring` (radius, force), `ball`, `flare`, `whiteout`, `neg`, `tun`, `gold`, `zoom`, `rip`, `core`, `cover` (cloud), `ev` (exposure), `sun`, `lamps` (multiplier per lamp), `M`, `Mr` (meteor place, size), `snare`, `taut` (chains).

## Night engine
`cliff` films use `shots.py` (framing) and `timeline.py` (motion), shots 1 to 12. Powers: void eclipse, crystal orbit, chain seals, aura, beam, crown. Shot 8 throws the chains.

## New effect checklist
Draw it in the shader if it is air, light or water; in Blender if it has a hard surface or must shadow the hero. Let it light the hero through a lamp in `lamps`. Test one still at scale .5, then twelve frames at .3, before a full render.
