# Veil production handoff

Keep this repository separate from Block-roblex. Veil is the hooded chain bearer. Vale is a different Studio 2 character. The repository slug is vail. Treat the new story beats as a creative draft for Sam.

Read dist/SEASON.md, dist/ASSETS.md and dist/SEASON-2.md, then dist/ACTIONS.md for movement and docs/RIG.md for historical technique. Studio 2 filenames, counts and build steps in the historical memo apply to the old project only. The original Studio 2 source revision is d7cb516d0ce63751a13287b68908b55ad893579e. Three.js license is in dist/LICENSE.

## Reproduce

Use Python with numpy and Pillow and a current Node runtime. Run commands from this directory. No network needed after dependencies are installed.

1. Run python -B refine.py for the seven supporting bipeds and hound, python -B relics.py for eight props, then python -B chapter_one.py for the kitchen, street and evacuation bus. Keep the original Veil.glb immutable. craft.py batches geometry by socket and material. The archived forge.py and world.py are legacy dependencies. Running them directly will restore the simpler studies. To rebuild every set from scratch run world.py FIRST and rerun all three detail generators after it.
2. node test-combat.mjs samples all 100 actions on the eight biped files. Add new rig paths without the extension to dist/references.json. A passing test checks transforms, not collisions or story quality.
3. python package.py validates paths and writes dist/Veil-Kit.zip. This generated file is delivered on the hosted site. Rebuild it locally for the download button in a Git checkout.
4. python -m http.server 8245 --bind 127.0.0.1 --directory dist. Check the story, enlarged panels, model changes, action, powers, download and phone layout. Keep dist/season.json and Markdown in sync.

## Art contract

Use the original four-panel PNGs as composition guides. Each panel is portrait 9:16. Block torsos are 2 by 2 by 1, arms and legs about 1 by 2 by 1. Clothing lives on beveled rigid blocks. Use mesh layers for silhouette, hardware, scarf, chains and hair. Face +Z and keep Root, Torso, Head, Arm_L, Arm_R, Leg_L and Leg_R pivots. Place the thread consistently on anatomical left in production even when a concept image mirrors it. Veil needs Heart, Brow and both Palm sockets for his power layers. Preserve the red braid, eight-point sun and white fringe. No realistic fingers or human joint bending.

The boards are concept images. The viewer animates rigid GLB nodes in JavaScript. Exporting GLB alone does not export the action system. Roblox Studio requires a separate rig and animation import pass. Preserve camera, scale and lighting references for each approved shot. List errors instead of claiming a study is final.

## Next Claude task

Use #stage/1 for the Chapter 1 portrait animatic. The four entry points are 0, 4, 9 and 15 seconds. Scrub to check the two short pulls and long pull, portal, hound charge, sliding doors, blade and seal. Sound is optional synthesized timing cues. dist/red-thread.js computes absolute poses from time. dist/stage.js handles playback and orbit. Door_A and Door_B are children of the bus. Blade sits on the Regent's Arm_L. Keep powered Veil immutable.

Run node test-chapter.mjs and python -B check-assets.py. The chapter test samples 481 time points, approximate wrist and strike distances and doorway clearance. Add --proof for a rough, untextured contact sheet in ../proof.ppm. Review the live portrait camera separately. Next check precise foot and hand contact, the full blade sweep, and the cut to the empty crossing. Add crowd layers, wet reflections, rain audio and recorded dialogue before final film approval.

For silhouette review run node inspect.mjs Regent Hound Aurelius from the root. The output rig.ppm is a flat geometry proof with neutral stand-ins for fabric textures. For final approval check actual PBR materials, motion and shadow contact in the browser as well.
