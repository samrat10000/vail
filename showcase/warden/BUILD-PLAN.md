# THE WARDEN, Episode 1: build plan

Script: `tasks/warden/EPISODE-01-V2.md`. Working length: about 12 minutes, 16:9, 24 fps.
Codex pictures are reference only. Everything here is local: no commit, no push, and `art-v2` is never edited.

## Order, and why
A rough of the whole film comes before detailed models. It shows which props come close to the camera, how long each line needs and which shots fail. Detail is then spent where the audience will see it.

| Step | What | Done when |
|---|---|---|
| 1 | Story timeline: every shot, line, sound and music slot in one file (`film/shots.py`) | The cut has no holes |
| 2 | Rough video: simple block characters and sets, real cameras and timing, temporary computer voices, subtitles | Sam has watched it |
| 3 | Characters at film quality: hoodie Veil, Mira, Kit, Tess, Bram, Ines, Yuna. `Veil.glb` untouched. Same joints as the rough, with bending elbows and knees | Turnaround and movement test pass |
| 4 | Props: link, lunch box, pack, rope, rescue gear, bus, van, drones, creature | Close-up test passes |
| 5 | Places: shaft, kitchen and hall, prison with Distance and Gravity, stadium, entrance, lift | One finished still per place |
| 6 | Sound: cast voices, final lines, effects, then music written to the locked cut | Mix passes a listening check |
| 7 | Acting pass: replace rough poses, add faces, fingers of rope and cloth, weight | Low-resolution moving test |
| 8 | Full renders, scene by scene, in small resumable parts | Each scene is checked, compressed, then cleared |
| 9 | Subtitles, final mix, episode master, vertical cuts | Checks pass |

## Realism list (every finished shot is checked against it)
1. Uneven surface colour (noise), no flat paint.
2. Small bumps in cloth, concrete, iron and skin.
3. Roughness changes: dry, damp, polished by hands, greasy.
4. Dark contact shadows in corners and under feet.
5. Soft shadows from large lights.
6. Light passing slightly through skin.
7. True reflections in wet floors and glass.
8. Moving water light on walls.
9. Edges catch more light at a shallow angle.
10. Gentle glow around bright lights only.
11. Film tone curve and grain.
12. Dirt in corners and wear on edges.
13. Real sizes, real weight, a camera that could exist, and light with a visible source.

## Sizes
One block unit is 0.31 m. Hands are 0.31 m wide, so close props are enlarged for reading: link 0.20 m, lunch box 0.46 m, rope 0.045 m. Shaft 65 m. Distance 1,200 m, 1,600 m away. Gravity 420 m.

## Fixed choices
- Red band: true left wrist, two wraps. Iron bands on final Veil only.
- Drops float or fall as leaks inside the shaft. There is no rain indoors.
- The giant chain runs from Distance's wrist into the broken concrete beside Veil.
- Gold light in the hoodie fades when `Veil.glb` appears.
- No smoke, no stars before scene 7, no white flash.

## Sound tracks (kept separate)
Voices, effects, room tone, music. In the rough, voices are computer stand-ins and music uses the old sketches as place holders.

## Shorts
Every scene must hold one moment that works alone, with a question in its first second. Vertical cameras are made for those moments; they are not simple crops.

## Status, 24 December 2026

- Rough episode done: `work/WARDEN-E1-ROUGH-v1.mp4` (12:26, all 75 shots, voices, subtitles, empty music slots).
- Film cast done in `film/people.py` (first version): Veil before, Mira, Kit, Tess, Bram, Ines, Yuna, Teen, Judge. Limbs bend, crew faces act (`film/cine.py`, table `ACT`).
- Film materials, light and air: `film/cine.py`. Set detail and props: `film/dress.py`.
- Film test of one shot: `CINE=960x540x32 bash film/run.sh OUT still 7B`.
- Whole episode as a moving film test: `bash film/night.sh ../work/film1 640x360x20`. Finished shots are skipped, so start it again after any stop.

Still weak, in this order: bus and van models, city towers, Warden wrist bands and star, back of Veil's neck, stiff poses in scenes 5 and 6, music.
