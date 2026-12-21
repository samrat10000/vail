# Veil production handoff

Keep this repository separate from Block-roblex. Veil is the hooded chain bearer. Vale is a different Studio 2 character. The repository slug is vail. Treat the new story beats as a creative draft for Sam.

Read dist/SEASON.md, dist/ASSETS.md and dist/SEASON-2.md, then dist/ACTIONS.md for movement and docs/RIG.md for historical technique. Studio 2 filenames, counts and build steps in the historical memo apply to the old project only. The original Studio 2 source revision is d7cb516d0ce63751a13287b68908b55ad893579e. Three.js license is in dist/LICENSE.

## Reproduce

Use Python with numpy and Pillow and a current Node runtime. Run commands from this directory. No network needed after dependencies are installed.

1. Run python -B refine.py for the seven supporting bipeds and hound, python -B relics.py for eight props, then python -B chapter_one.py for the kitchen, street and evacuation bus. Keep the original Veil.glb immutable. craft.py batches geometry by socket and material. The archived forge.py and world.py are legacy dependencies. Running them directly will restore the simpler studies. To rebuild every set from scratch run world.py FIRST and rerun all three detail generators after it.
2. node test-combat.mjs samples all 100 actions on the eight biped files. Add new rig paths without the extension to dist/references.json. A passing test checks transforms, not collisions or story quality.
3. python package.py validates paths and writes dist/Veil-Kit.zip. The hosted source kit links to GitHub main.
4. python -m http.server 8245 --bind 127.0.0.1 --directory dist. Check the story, enlarged panels, model changes, action, powers, download and phone layout. Keep dist/season.json and Markdown in sync.

## Art contract

Use the original four-panel PNGs as composition guides. Each panel is portrait 9:16. Block torsos are 2 by 2 by 1, arms and legs about 1 by 2 by 1. Clothing lives on beveled rigid blocks. Use mesh layers for silhouette, hardware, scarf, chains and hair. Face +Z and keep Root, Torso, Head, Arm_L, Arm_R, Leg_L and Leg_R pivots. Place the thread consistently on anatomical left in production even when a concept image mirrors it. Veil needs Heart, Brow and both Palm sockets for his power layers. Preserve the red braid, eight-point sun and white fringe. No realistic fingers or human joint bending.

The boards are concept images. The viewer animates rigid GLB nodes in JavaScript. Exporting GLB alone does not export the action system. Roblox Studio requires a separate rig and animation import pass. Preserve camera, scale and lighting references for each approved shot. List errors instead of claiming a study is final.

## Chapter 1, The red thread

The 60-second film opens at #stage/1. Beats start at 0, 14, 31 and 48 seconds. dist/edit.js contains the camera paths, dramatic purpose and time remapping. dist/red-thread.js maps those times to the original rig poses. Keep them together. The first and last close-ups on the red thread are continuity anchors. At 58 seconds, the kitchen returns in colder light without the opening steam. The repeated angle pays off Veil’s line about the tea. The chime carries across the impact. The 28 markers include nine new camera setups. Camera 15 looks down on the boarding steps so Veil’s arm stays clear of Mira. Keep the bus on screen right and avoid reversing their direction through the chase.

Keep the one GLB per asset in dist/models. Both modes and the asset download links load modelURL from dist/models.js. Run python sync-models.py after exports, then python sync-models.py --check, python check-assets.py, node test-chapter.mjs and node test-combat.mjs. The chapter test checks all 28 markers and samples 1,441 poses including the end point. Check actual renders too. Test the portal, bus steps, return glance and impact from both ends of each shot. Powered Veil stays untouched.

For the offline film use Linux with Node 22, Python with Pillow, NumPy and SciPy, GCC with OpenMP, ffmpeg with libx264 and drawtext, and DejaVu Sans. Run bash render/build.sh then bash render/encode.sh at the repository root. Use an isolated workspace with a free ../frames directory, about 2 GB scratch space and a free ../cut path. This rerenders the MP4 from the GLBs and camera tracks. Never ship a new model with a stale MP4. The offline master is 720 × 1280 at 24 fps. Keep the 1,440 frame count consistent in render/cut.cpp and render/poses.mjs. The software film renderer has its own shading, depth blur, rain, contact shadows and grading. Live WebGL uses physical material maps, reflected puddles and steam. Compare framing and motion across both. They have different lighting.

The storyboard remains the original concept. Outstanding production work includes detailed crowd choreography, an additional pass on fingerless wrist contact and step planting, recorded dialogue and a higher-resolution master. Keep the current synthesized audio and subtitle available.
