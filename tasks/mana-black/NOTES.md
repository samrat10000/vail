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

## Parts I was unsure of
- Footpeg position: hidden by the brake pedal and hanger in photo 04. Placed under the front of the seat, 0.44 m up, the usual place for this kind of bike. Check against a real photo in stage 2.
- Rear shock: only a little of the spring shows in photo 04 behind the frame tubes. Built as a near-upright shock above a link on the swingarm.
- Front sprocket position: hidden in every picture. Placed just ahead of and below the swingarm pivot.
- Side stand: folded, on the left, pivot under the engine. Hidden in photo 04.
