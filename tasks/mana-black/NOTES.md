# Mana Black and Sam: notes

## How to rebuild

```bash
blender -b --factory-startup --python tasks/mana-black/build/bike.py -- tasks/mana-black/models/Mana-Black.blend
blender -b --factory-startup --python tasks/mana-black/tools/check_bike.py -- tasks/mana-black/models/Mana-Black.blend
blender -b --factory-startup --python tasks/mana-black/tools/overlay.py -- tasks/mana-black/models/Mana-Black.blend tasks/mana-black/refs/04-mana-black-right-TRUTH.png tasks/mana-black/out/overlay
blender -b --factory-startup --python tasks/mana-black/build/look.py -- tasks/mana-black/models/Mana-Black.blend tasks/mana-black/out 1 48 right left front34 rear34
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
Built in code from `build/sam.py` (materials in `build/sam_materials.py`, parts in `build/sam_parts/`): open boxy jacket with ribbed hem and cuffs and zip teeth, white shirt with a black ROCKSTAR print, bead necklace in a V, block head with printed eyes, high neck mask with folds and a front seam, about 400 flat tapered hair clumps plus fine strands, loose trousers with drape folds, skate shoes with two pale stripes, real closed chain links (waist loop with three charms and a cross, one at the side). The graffiti letters are my own spiky strokes with drips (no font), RO on the left-of-picture sleeve, CK and ST on the jacket fronts, AR on the other sleeve.

```bash
blender -b --factory-startup --python tasks/mana-black/build/sam.py -- tasks/mana-black/models/Sam.blend
blender -b --factory-startup --python tasks/mana-black/build/look.py -- tasks/mana-black/models/Sam.blend tasks/mana-black/out 1 48 sam_front sam_back sam_34 sam_face
```

Five biggest differences after the first Sam render, fixed:
1. The hair read grey and spiky, like quills. It is now darker and less shiny, built from wide flat clumps that rise, fall and flick out, with back and side layers down to the mask and a fringe that parts just off the middle.
2. The eyes were small black balls. They are now printed on the face as in 01: large near-black irises, white at the outer corners, a heavy upper lash line that makes them look calm and a little tired, a catchlight.
3. The mask let the head corners show through and shone grey. It is bigger and squarer now, and matte.
4. The trousers had even horizontal rings, which looked like a toy. They now fall in vertical folds, with creases stacked only at the knee and the hem.
5. The graffiti strokes were thin. They are bolder now, with pointed ends and drips.

### Stage 5: together (work in progress, handed to the Sam thread)
- Fixed in `build/sam.py`: `node()` takes a location in the parent's frame, so Head is (0, 0, 1) under Torso and the arms are (±1.52, 0, .92). Before this the pivots sat 3 units too high (the meshes were right, the joints were not).
- `build/together.py -- OUT.blend stand|ride` loads both models, scales the bike by 3, poses Sam with `joints.py` and counts touching triangle pairs between Sam and the bike (`check()`, must reach 0).
- What works: hands rest on the outer part of the grips with 0 touching pairs (Arm pose 31.4, 16.6, 10.4, elbow 42.7, torso lean 10). The block hand is 28 cm wide at bike scale and cannot cover the whole grip without passing through the mirror stalk, so it sits over the outer end.
- Still open: the thighs press into the seat sides (about 500 pairs). `conform()` lays trouser points on the seat, but faces still cut the seat edge. Feet reach the pegs with the knees turned out about 48 degrees. The waist chains are re-laid across the lap and still touch the tank.

## Parts I was unsure of
- Footpeg position: hidden by the brake pedal and hanger in photo 04. Placed under the front of the seat, 0.44 m up, the usual place for this kind of bike. Check against a real photo in stage 2.
- Rear shock: only a little of the spring shows in photo 04 behind the frame tubes. Built as a near-upright shock above a link on the swingarm.
- Front sprocket position: hidden in every picture. Placed just ahead of and below the swingarm pivot.
- Side stand: folded, on the left, pivot under the engine. Hidden in photo 04.
- Shock linkage: hidden in every picture. Built as a plain rocker under the swingarm with two dog-bones to the frame.
- Radiator fan and the inside of the headlight tower: hidden. Plain seven-blade fan in a round shroud; a flat plate behind the lamp.
- Cable routes at the headstock: hidden behind the screen and headlight. All bar cables run down in one bundle just ahead of the steering axis, inside the fork's sweep, which is how such bikes are usually routed.
- Sam's back: no picture shows it. The jacket back is plain black with the ribbed hem, no print.
- Sam's hands: block hands in skin colour under the cuffs, as in 01; the photo hides the fingers, so there are none.
