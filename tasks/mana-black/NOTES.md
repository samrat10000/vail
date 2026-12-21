# Mana Black and Sam: notes

## How to rebuild

```bash
blender -b --factory-startup --python tasks/mana-black/build/bike.py -- tasks/mana-black/models/Mana-Black.blend
blender -b --factory-startup --python tasks/mana-black/tools/check_bike.py -- tasks/mana-black/models/Mana-Black.blend
blender -b --factory-startup --python tasks/mana-black/tools/overlay.py -- tasks/mana-black/models/Mana-Black.blend tasks/mana-black/refs/04-mana-black-right-TRUTH.png tasks/mana-black/out/overlay
blender -b --factory-startup --python tasks/mana-black/build/look.py -- tasks/mana-black/models/Mana-Black.blend tasks/mana-black/out 1.34 64 right left front34 rear34 engine fwheel tank dash exhaust
blender -b --factory-startup --python tasks/mana-black/build/bike.py -- tasks/mana-black/models/Mana-Black.blend --glb tasks/mana-black/models/Mana-Black.glb
blender -b --factory-startup --python tasks/mana-black/build/motion_check.py -- tasks/mana-black/models/Mana-Black.blend
blender -b --factory-startup --python tasks/mana-black/build/together.py -- /tmp/ride.blend ride      # or stand
```

- `build/kit.py`: mesh helpers (sweeps, revolves, lofts, side-outline slabs) and `ph(px, py)`, which turns a pixel of photo 04 into bike metres. Most outlines are traced from photo 04 in pixels, so a part can be moved by editing the pixel list.
- `build/bike.py`: the whole bike. `build/look.py`: studio pictures.
- Blender used: 5.3.1. The build machine could not reach download.blender.org, so Blender runs as the official `bpy` module from PyPI (`pip install bpy==5.3.1`) behind a small `blender` wrapper that understands `-b --factory-startup --python SCRIPT -- ARGS`. Both checkers run unchanged through it. Rendering is Cycles on the CPU.

## Conventions

- Bike nodes follow TASK.md. `Grip_L`, `Peg_L` are on the rider's left (+X), like every other bike part. (Sam's `Arm_L`/`Leg_L` stay on -X as our engine wants.)
- `Steer` uses rotation mode ZXY with X = -26 deg (the rake). Turning the bars is its Z value: Z turns about the tilted steering axis. `Fork_Lower` has the same tilt, so sliding the fork is its local Z. `Wheel_F` and `Wheel_R` spin about X.

## Stage log

### Stage 0
Both checkers start and run. `check_bike.py` with no bike stops at the node list, as it should.

### Stage 1: blockout
Checker: PASS (135 parts, 572k triangles, 20 plain materials, no floating parts). Overlay against photo 04, measured column by column on the outline: tank top line within 4 px (mean 1.4), seat within 7 px, tail within 12 px, beak within 3 px, front tyre within 8 px (tread knobs). The rear tyre's left edge sits about 13 px outside the photo's, exactly as in the example `07-overlay-example.png`: the photo sees the rear wheel slightly from the front, so it looks narrower than it is. The silencer and header line up by eye in `overlay-edges.png`.

Five biggest differences after the first render, all fixed before the commit:
1. Spokes were laced wrong (neighbours met at the rim in V shapes). Now laced three-cross with leading and trailing spokes alternating, as on a real wheel.
2. The rear side panels stopped short of the seat, so light showed through under the seat. The panel top now runs up under the seat.
3. The rear hugger wrapped too far behind the tyre. Photo 04 shows it only ahead of the top of the tyre; it now covers 10 to 64 degrees forward of the top.
4. The front hugger's rear flap reached too low behind the tyre. It now ends where the photo's flap ends.
5. The number plate lay flat. It now hangs off the plate holder, tilted like the plate in photo 04.
Also removed: front frame downtubes I had assumed. No photo shows one; the engine hangs from the twin spars, with short mounts to the cylinder head.

Still a blockout. Known weak points to fix in stage 2 and 3: engine and cylinder are rounded slabs (no fins, covers or bolts yet), fork guard and headlight tower are rough, the tyre tread is a displaced pattern on the tyre surface rather than separate blocks, the tank front lobes and rails are approximate, the side panel grey inset is a plain slab, the floor in the studio pictures is brighter than photo 04's.

### Stage 2: mechanics
Checker: PASS (325 parts, 527k triangles). Overlay: tail within 12 px, seat 7, tank 4, beak 5, front tyre 7, rear tyre top 13.
`build/motion_check.py` turns both wheels 37 deg, the bars 25 deg each way and pushes the fork up 8 cm, and lists any part that starts to cut into another. All five moves are clean.

Built: dual-sport tyres with separate tread blocks that wrap over the shoulder, rim protector line and sidewall ribs; tubeless rims with the spokes in bosses on the outer flanges, 36 spokes each, crossed three times, every spoke with a nipple and a head in the hub flange; drilled discs (front 320 mm on the left with a black carrier and twelve rivets, rear 270 mm on the right), slotted ABS rings and both sensors; upside-down fork (inner tube, outer tube, seals, axle feet with pinch bolts, guards with the orange reflector); clamps, stem, risers; two-piston front caliper over the disc edge; engine with crankcase, right and left covers, clutch and pump covers, stator and sprocket covers, bolts round every cover, finned cylinder, head and ribbed cam cover, throttle body, injector, air box; radiator with 76 fins and 18 tubes, side tanks, cap, seven-blade fan and shroud, hoses with band clamps; steel frame with weld beads, pivot plates and engine mounts; box swingarm with chain adjusters, chain slider and guard; shock with spring, seats, rocker and dog-bones; a 520 chain of real links (figure-eight plates, rollers, pins) on 15 and 45 tooth sprockets; exhaust header with flange and studs, the pressed shield under the engine, the ribbed link-pipe shield, clamps, silencer with angled end cap, outlet and heat shield; tapered bar, ribbed grips, levers on perches with pivot bolts, switch blocks, master cylinder and reservoir, hand guards, mirrors; pegs with rubber, folded pillion pegs, brake pedal with the rear master cylinder, gear lever with the shift rod, side stand with foot and spring; brake lines, ABS wires, clutch cable, two throttle cables, switch wiring and the main loom, each with a fitting at both ends and held by clips.

Lines that cross a moving joint (bars to frame, fork to bars, frame to swingarm) carry a hook to the moving side, so they bend with it instead of breaking or staying behind.

Five biggest differences after the first stage 2 render, fixed:
1. The tread was knobbly like a rally tyre. Now shallower dual-sport blocks with narrow grooves, as on the stock tyres.
2. Moving the bars hit the headlight tower, beak, tank lobes and tank-rail braces. The headlight now hangs on two arms out round the fork's sweep to the front of the tank rails; the lobes moved outward; the braces end on the frame spars.
3. The swingarm arms hit the sprocket nuts and the disc rivets hit the caliper when the wheels turned. The arms now splay from inside the pivot plates to outside the sprocket; the caliper is two halves over the disc edge.
4. The rear side panel, tail and number plate did not match photo 04: the panel outline is now traced from the enlarged rear view (09), with the grey inset in a framed recess, the plate hangs from a short holder, the indicators point back from the tail.
5. The cylinder fins were few and thick, like an air-cooled engine. Now nine thin fins and two vertical bosses as in photo 11; the clutch housing is smaller.

### Stage 3: surfaces
Checker: PASS (333 parts, 545k triangles, 32 materials). Every material is a node tree with its own reason to be rough: orange peel and a light coat on the paint, moulded grain on the guards, a pebbled weave on the seat, a sand-cast skin on the engine with paint thin on sharp edges, brushing on the silencer and the machined parts, concentric marks on the discs, heat colour along the header from straw and gold at the port through bronze to brown. Dust settles only low down (tyres, engine bottom, lower plastics).
The camouflage is generated in `parts/surfaces.py` (noise fields, stepped edges, small broken-off islands), dense on the rear upper tank and fading out toward the front, and also on the small panel under the seat. It is packed into the .blend. Lettering is raised geometry: HIMALAYAN on both fork guards and on the seat, a small 450 on the side-panel insets, size and TUBELESS on both sidewalls of both tyres.

Five biggest differences after the first stage 3 render, fixed:
1. The camouflage covered nearly the whole tank. Coverage is now set by position (about 60 % at the rear top, none at the front).
2. Its patches were smooth blobs. They now have stepped edges and small islands, as in photo 04.
3. HIMALAYAN on the fork guard read mirrored.
4. The studio floor was much brighter than in photo 04; floor and top light are darker now.
5. The front disc and rear disc shared one material; each now has its own wear ring centred on its axle.

### Stage 4: Sam
Built in code from `build/sam.py`: materials in `build/sam_materials.py` (self-contained, so the bike's `materials.py` can change freely), parts in `build/sam_parts/` (body, hair, letters, chains), studio pictures from `build/sam_look.py`, checks in `build/sam_check.py`.

```bash
blender -b --factory-startup --python tasks/mana-black/build/sam.py -- tasks/mana-black/models/Sam.blend --glb tasks/mana-black/models/Sam.glb
blender -b --factory-startup --python tasks/mana-black/build/sam_check.py -- tasks/mana-black/models/Sam.blend
blender -b --factory-startup --python tasks/mana-black/build/sam_look.py -- tasks/mana-black/models/Sam.blend tasks/mana-black/out 1 40 front back 34 face legs chest
```
`sam_pose.py` bends both elbows and knees with `joints.py` and swings the limbs, for a bend test picture (`out/stage4-sam_bend.png`): the sleeves, cuffs, letters, hands, trousers and shoes follow as one skin each. The waist chains stay on Root, as before.

`letters.py` needs the `shapely` module next to `bpy` (`pip install shapely`).

The first Sam (bike thread, commit 0720b77) was rebuilt in its own thread. What changed, judged at full size next to photo 08:
- **Head:** 10 % larger than the stock block (0.60 x 0.59, top at 5.19), as in photo 08, where the face is about a third of the shoulder width. Pivots stay as TASK.md gives them.
- **Hair:** 199 tapered locks plus 184 fine strands, lens-shaped blades with a ridge (the Gaoler's method), in layers: nape and sides, middle, top, crown, 40 side flicks that make the mop wide at eye level, a parted fringe of 18 locks and 16 thin ones that ends at the eyes with gaps, one lock between the eyes. Fibres run root to tip in the material; a matte dark scalp sits under the locks. No point is inside the head.
- **Eyes:** printed as one shaded piece each (iris, dark rim, pupil, lid shadow, catchlight), white only at the corners, heavy upper lash line with a small wing, short brows mostly under the fringe.
- **Mask:** a jersey gaiter pulled up under the eyes, standing forward over the nose, bunched in irregular folds that grow toward the shoulders, with a seam down the front that catches the light.
- **Jacket:** zipped to mid chest with a V open above, as in photo 08; facings along the V, open zip halves above and closed teeth below, slider and pull, side and yoke seams, ribbed hem and cuffs. Washed black twill that fades on high points and edges.
- **Letters:** ROCKSTAR as tall gothic blades with long pointed feet and thorns, merged and clipped to the cloth, laid on the curved sleeves and fronts in narrow strips, cracked screen print. RO on the right sleeve in the picture, CK and ST on the fronts (cut by the V), AR on the left sleeve.
- **Trousers and shoes:** loose legs that flare from the thigh, drape folds, a crease at the knee and folds stacked at the ankle, side seams, pocket lines, waistband and belt loops; high skate shoes with a white sole, pale toe, laces through grommets and a black collar with two pale stripes.
- **Chains:** a pressed curb chain from the left belt loop to a clip right of the fly, a fine chain from its low point to a dagger and a cross, a thin chain with a buckle charm on the right, a side chain on the left hip, clips on the loops. Every link is a closed ring of tube (the checker counts them).

Five biggest differences after the first full-size render of the rebuild, fixed:
1. The fringe ended in a straight line over a dark band (the scalp hung over the forehead), like a bowl cut. The scalp now stops above the hairline and the fringe ends at different lengths with gaps.
2. The mask folds were even horizontal rings. They now come from six crossing waves with their own angles and strengths.
3. The top of the trousers showed through the white shirt hem as black blobs. The legs and waistband now end under the hem.
4. The hair was about half as wide as the reference mop. The shell is wider and 40 side locks flick out at eye level.
5. The black cloth looked beige where the rim light grazed it (too much sheen). Sheen is lower and the rims sit further behind.

Second pass, five biggest differences left after comparing the full-size pictures with photo 08, fixed:
1. The fringe stopped above the brows and left a band of forehead. In 08 it reaches the eyes with locks between them; it is longer now.
2. The black cloth turned beige where the rim lights hit the sides of mask and shoulders. The rims now sit behind him and only draw the edges; the floor is darker and rougher, so it no longer shows a bright pool.
3. The letters were plain blades. Stems and legs now carry thorns, like the print in 08.
4. The jacket looked new and even. It now has washed-out, scuffed patches on top of the faded edges.
5. The bead necklace lay on the zip teeth along the V. It now falls on the shirt inside the V.

`sam_check.py` result: PASS (nodes and pivots, sides, 25 materials, 199 locks, no hair in the head, 42 closed links, no floating parts, both elbows and knees bend with `joints.py`, 4.4 MB).

### Stage 5: together
- `build/together.py -- OUT.blend stand|ride` loads both models, scales the bike by 3 in that scene only, poses Sam with `joints.py` (read, not changed) and counts touching triangle pairs between Sam and the bike. Standing: 0. Riding: 0.
- Riding pose: hands on the outer half of the grips (a block hand is 28 cm wide at bike scale, so it cannot cover the whole grip without passing through the mirror stalk); feet on the pegs with the knees turned out about 50 degrees, because block thighs are as wide as the bike; torso leans 10 degrees.
- The trousers are soft: where a thigh would sit inside the seat, side panel or piping, its cloth is pushed out to the surface, so it presses on the bike instead of passing through it. The waist chains are laid across the lap, the cross lies on it.

### Stage 6: final pictures (bike)
- After stage 5 the bike went through more passes against photo 04, one part at a time: crank case, clutch and pump covers, bolts on the right side, footrest plate, side panel with its crease, tank wings, exhaust heat shield and hanger, rear caliper on top of the disc, disc hole rows, seat running back to the tail with the faint HIMALAYAN print, dash with its sun hood, hand guards as a thin arm into a rounded shield, smoked screen edge.
- `out/final-*.png`: right, left, front three-quarter, rear three-quarter, and close-ups of engine, front wheel, tank, dash and bar, exhaust. `out/final-ride_*.png` and `out/final-pair_34.png`: Sam riding and standing beside the bike. `out/overlay-*.png`: the three overlay pictures, at 1199 px wide: overlay.py writes them at the size of photo 04, and they are left as it made them.
- `build/motion_check.py -- BIKE.blend`: spins both wheels, steers 25 degrees each way and pushes the fork up 8 cm, and lists any new contacts. All clean.

## Weaker than the real bike
- Camouflage: a generated digital pattern of the same kind (light and mid grey patches with stepped square edges and small square islands, on the rear of the tank, a small patch on the front shroud), not the factory pattern. Patch shapes and places differ from 04 one by one. Both sides carry the same pattern (mirrored); the flat top is seen from above, so it is not mirrored about the centre line. Where the tank curves down to the seat, the pattern is drawn out into short streaks.
- Engine: the outline, covers, bolt places, the ribbed cylinder base with its slotted plate and the coolant hose follow 04, but the case has no casting marks, the head is simpler, the silver pressed shield under the engine is a plain wrap, and there are fewer hoses and wires round the cylinder than on the real engine.
- Headlight tower behind the screen: hidden in 04, so it is a plain plate and two arms; the real bike has more brackets and wiring in there.
- Dash: a round pod with a sun hood in the right place and size, with a dim generated display (speed arc, ticks, a panel), not the real TFT screen; simpler buttons.
- Hand guards, switch blocks and levers: right size and place, simpler shapes than the real mouldings.
- Tyres: block pattern and lettering are made by me (CEAT Gripp style), not the real tread.
- Cables and hoses: routed sensibly, fewer than on the real bike.
- Seat: shape follows 04, with stitch lines along the top; the cover's texture is simpler than the real one.

## Parts I was unsure of
- Crash bar upper brace: the real mount is hidden behind the shroud. Here the brace runs over the tank wing and ahead of the shroud to the frame spar, kept clear of the fork at full lock; it meets the spar where the spar goes in under the tank.
- Footpeg position: hidden by the brake pedal and hanger in photo 04. Placed under the front of the seat, 0.44 m up, the usual place for this kind of bike. Check against a real photo in stage 2.
- Rear shock: only a little of the spring shows in photo 04 behind the frame tubes. Built as a near-upright shock above a link on the swingarm.
- Front sprocket position: hidden in every picture. Placed just ahead of and below the swingarm pivot.
- Side stand: folded, on the left, pivot under the engine. Hidden in photo 04.
- Shock linkage: hidden in every picture. Built as a plain rocker under the swingarm with two dog-bones to the frame.
- Radiator fan and the inside of the headlight tower: hidden. Plain seven-blade fan in a round shroud; a flat plate behind the lamp.
- Cable routes at the headstock: hidden behind the screen and headlight. All bar cables run down in one bundle just ahead of the steering axis, inside the fork's sweep, which is how such bikes are usually routed.
- Sam's back: no picture shows it. The jacket back is plain black with a yoke seam and the ribbed hem, no print. The hair at the back hangs to the top of the mask.
- Sam's hands: block hands in skin colour under the cuffs, as in 01; the photo hides the fingers, so there are none.
- Sam's shoes from behind and the soles: hidden in 01. Built as plain high skate shoes.
- The letters: photo 08 shows them only blurred and partly hidden. Their shapes are mine, traced by eye; the order across the four panels (RO, CK, ST, AR) follows TASK.md.
