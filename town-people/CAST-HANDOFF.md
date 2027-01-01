# Town cast • Blender 4.3.2

Five standalone, metre-scale characters face −Y with Z up. From left to right in out/Town-Cast.jpg and out/Portraits.jpg are Ren the rider, Rika with the copper ponytail, Jun the skater, Noa in the dark skirt and Kei in the store uniform. Racer07, Helmet07 and Deck are separate static props. No reference photos or downloaded textures are needed.

## Build and check

From town-people with Blender 4.3.2 on PATH, run the following command. Rebuilding replaces the generated models and per-character JPEGs, so keep any manual edits elsewhere.

    powershell -NoProfile -ExecutionPolicy Bypass -File ./run.ps1

Or run the same steps in a shell.

    mkdir -p models out
    blender -t 8 -b --python-exit-code 1 -P film/cast.py -- Ren Rika Jun Noa Kei
    blender -t 8 -b --python-exit-code 1 -P film/props.py
    blender -t 8 -b --python-exit-code 1 -P film/check.py

For just one character supply only that name after --. Blender includes NumPy. The two overview sheets are optional. To regenerate them with ImageMagick in Bash use

    montage out/{Ren,Rika,Jun,Noa,Kei}-front.jpg -tile 5x1 -geometry 360x576+0+0 -background '#79828d' -quality 94 out/Town-Cast.jpg
    montage out/{Ren,Rika,Jun,Noa,Kei}-face.jpg -tile 5x1 -geometry 360x360+0+0 -quality 94 out/Portraits.jpg

## Editing

- Use Material Preview to see the eight packed paint maps. The native files are saved before the preview lights and camera are added. Select the armature named for the character, enter Pose Mode and turn on In Front. Pelvis is the root. UpperArm, Forearm and Hand carry .L and .R suffixes. Index1.L through Index3.L bend the left index finger. Each digit has three FK joints. The 24 fps gesture begins at frame 1, reaches the raised hand and opposite curl at 25 and returns at 49. Edit gesture() in film/cast.py to change the shared action.
- Select Face • Portrait and open Object Data Properties → Shape Keys for blink, brow, smile, smirk, open, pout and jaw_wide. Start around 0.3. The pose preview adds a manual smirk. Change head() for the profile and chin, portrait() for painted eyes, brows, mouth and shading, expressions() for deformation.
- In the Outliner hide all objects whose names begin with Outer to reveal the base shirt. Hide Fringe and Hat for the swept-back variant. Toggle both viewport and render visibility. Roots and Lengths stay on. The alt previews use frame 25 with those three groups hidden. Hair is made in hair(), clothing in outfit(), arms() and legs(), palettes in cast(). All parts of a given costume share their rig. Export selected visible parts for an alternate GLB.
- film/props.py builds the bike, helmet and skateboard. Their materials are solid or metallic. No texture files are required.
- film/check.py opens every native file and reimports every GLB. It checks packed images, embedded glTF images, 46 bones, seven facial controls and left fingertip displacement for each character.

## Next pass

These are first-pass models. The shared proportions and gesture are easy to spot across the lineup. Compare Ren’s jaw angle, lips and fringe in front and profile against the approved concept. Refine the angular hair clumps and the sleeve transitions. The painted eyes and lip line deform with the face and have no independent gaze, teeth or mouth cavity. Check close-ups before dialogue shots. The skirt, chain and long hair have no collision simulation. Test deep crouches and raised shoulders for clipping. Fit a riding pose and handlebar grips to the bike, rig the wheels and steering, and create individual actions for the other four. The wardrobe provides removable layers, not a library of interchangeable full outfits. Roblox Studio import and in-engine playback still need a separate test.
