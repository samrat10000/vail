# Task: Sam and the Mana Black

Two models for future Veil reels. V1 is the models only. No reel, no animation.

| Model | Style | Judge it against |
|---|---|---|
| Sam | Roblox blocks with film-quality cloth, hair and metal | `refs/01` |
| Himalayan 450 Mana Black | Exactly the real motorcycle. No blocky parts | `refs/04`, then 03, 05, 06, 02 |

Passing test for the bike: an owner of this bike sees the side picture and takes a moment to notice it is a render.

## References

All pictures are in `refs/`. Open every one at full size before you start.

| File | Shows | Use it for |
|---|---|---|
| `01-sam-avatar.png` | Sam's avatar, floating in front of a sunset | The whole character |
| `02-bike-rear-loaded.png` | Rear, loaded with bags | Tail, lamps, mirrors, bar, dash, exhaust end |
| `03-bike-left-loaded.png` | Left side, loaded | Chain side, side stand, front brake, camouflage |
| `04-mana-black-right-TRUTH.png` | Right side, studio, standard Mana Black | **The truth for shape, parts and colour** |
| `05-bike-right-engine.png` | Right side, a plain black bike | Engine, exhaust, spokes |
| `06-bike-right-rally.png` | Right side, rally bike | Frame, radiator, screen |
| `07-overlay-example.png` | Output of `overlay.py` with a plain test dummy | How a correct wheel match looks. The box shapes are only the dummy |
| `08-sam-avatar-zoom.png` | 01, enlarged | Face, jacket letters, chains, shoes |
| `09`, `10`, `11` `-mana-black-…-zoom.png` | 04, enlarged: rear, front, engine | Small parts |

When pictures disagree, 04 wins. **Do not copy from 05 and 06:** red subframe, white panels, Acerbis and other sponsor stickers, the round aftermarket exhaust, knobbly rally tyres, the large black skid plate. **Do not copy from 02 and 03 in V1:** bags, tank bag, phone, helmet. Pictures 02 and 03 are drawn, so trust them for where parts sit and not for small mechanical detail. Leave the number plate blank.

## Measurements of the real bike

Build the bike in metres.

| | |
|---|---|
| Wheelbase | 1510 mm |
| Length, width, height | 2285, 852, 1316 mm. Height is without mirrors |
| Ground clearance | 230 mm |
| Rider's seat height | 860 mm. This is the rally seat; the standard seat is lower |
| Front tyre | 90/90-21, so about 695 mm across and 90 mm wide |
| Rear tyre | 140/80-17, so about 656 mm across and 140 mm wide |
| Front brake | One 320 mm disc, **left** side, two-piston caliper |
| Rear brake | One 270 mm disc, **right** side |
| Engine | One cylinder, 452 cc, liquid cooled |
| Kerb weight | 196 kg, so the tyres flatten slightly where they touch the ground |

Length, width and height come from Royal Enfield's specification sheets. Photo 04, scaled by its wheelbase, gives about 2195 mm long and 1273 mm to the top of the screen. **Follow the photo** for the outline; `check_bike.py` accepts both. Wheelbase and tyres are strict, and the photo agrees with them exactly.

**Sides:** left and right are always the rider's. Chain, side stand, clutch lever, gear lever and front disc are on the left. Exhaust, rear disc, brake pedal and front brake lever are on the right.

## Scene rules

- Blender, Z up, ground at z = 0. Both models **face -Y**. The rider's right is **-X**.
- Bike: midpoint between the axles at x = 0, y = 0. Front axle at y = -0.755, rear axle at y = +0.755.
- Sam uses our character units: hips at 2, shoulders at 4. Sam is about 5.2 units tall and stands for a 1.75 m person, so **1 metre = 3.0 units**. Scale the bike by 3.0 only in the scene that shows both. Keep `Mana-Black.blend` in metres.

### Bike nodes (empties, exact names)

| Node | Where | Turns |
|---|---|---|
| `Bike` | Origin, parent of everything | |
| `Steer` | On the steering axis, tilted with the fork | Bar, dash, mirrors, levers, hand guards, fork, front wheel |
| `Fork_Lower` | Child of `Steer` | Slides along the fork: lower legs, guards, hugger, caliper |
| `Wheel_F` | Front axle, child of `Fork_Lower` | Tyre, rim, spokes, hub, front disc |
| `Swingarm` | Swingarm pivot | Swingarm, rear caliper |
| `Wheel_R` | Rear axle, child of `Swingarm` | Tyre, rim, spokes, hub, rear disc, rear sprocket |
| `Stand` | Side stand pivot | Side stand |
| `Seat_Point`, `Grip_L`, `Grip_R`, `Peg_L`, `Peg_R` | Contact points for the rider | |

Headlight, screen, tank rails and the high beak belong to the body on this bike. Check the pictures before you attach them to `Steer`. Name the tyre meshes `Tyre_F` and `Tyre_R`.

### Sam's nodes

The seven our engine uses: `Root, Torso, Head, Arm_L, Arm_R, Leg_L, Leg_R`. In our engine **`Arm_L` and `Leg_L` are on the negative X side**. Keep that, although it is the character's right. Pivots: Torso z 3, Head z 4, arms z 3.92 at x ±1.52, legs z 2. Limbs are single skins with enough loops for `joints.py` to bend them at elbow and knee.

## The bike, part by part

Everything here is visible in 04 unless another picture is named.

**Wheels**
- 21 inch front, 17 inch rear, black rims with bright steel spokes. These are the tubeless wheels: spokes fix to the **outer flanges of the rim**, not through its middle. Count the spokes and copy the crossing pattern. Every spoke has a nipple and reaches the hub flange.
- Dual-sport tyres with separate tread blocks that wrap over the shoulder. Sidewall: raised lettering, ribs, a rim protector line. Build the tread as geometry.
- Discs with real drilled holes, a black carrier with rivets, ABS ring and sensor.

**Front**
- Upside-down fork, about 43 mm tubes, black. Long matte black guard on the lower leg with "HIMALAYAN" running along it and an orange reflector. Bare metal slider visible beside it.
- Two mudguards: a high beak under the headlight, and a hugger close to the tyre with a long rear flap and its bracket.
- Round LED headlight with a ring, reflector and lens depth. Tall clear screen with bolts and a bracket behind it. Round dash.
- Black tube rails around the front of the tank, with their clamps.
- Wide bar, ribbed grips, levers with pivots, switch blocks, brake reservoir, black rally hand guards, round mirrors on stalks.
- Every cable and hose has a start and an end: brake lines, clutch cable, throttle, wiring. They hang in natural curves and are held by clips.

**Body**
- Tank: high in the middle, cut in for the knees, with the lower black edge and the filler cap. This is the hardest shape. Work on it longest.
- Camouflage: ragged patches of cool grey on matte black, with small broken-off islands at their edges. It covers the rear upper part of the tank and fades out toward the front. The small panel under the seat has it too. Paint it as a texture you generate. Compare patch size and placement with 04.
- One-piece rally seat: flat, long, rises to the tail, slightly rough cover, piping, faint "HIMALAYAN" near the back.
- Side panels with the grey inset, three large bolts, and the small printed mark.
- Short tail, plate holder. The tail lamps are inside the rear indicators (02).

**Engine and frame**
- Upright single cylinder with real fins and cover shapes, round clutch cover and smaller round cover on the right, bolts around every cover, radiator with fins and fan, hoses with clamps, air box, throttle body.
- Steel tube frame with weld beads at the joints. Rear shock with spring and link, placed as in the picture. Box-section swingarm with chain adjusters.
- Chain built from links, running on both sprockets, with guard and slider (03).
- Exhaust: header with heat colour from gold to brown, curved shield along the bottom, silver brushed silencer with its angled end, heat shield, clamps and outlet. The silencer is the only large bright part.
- Foot pegs with rubber, gear lever, brake pedal, side stand with foot and spring.

**Materials**
- At least twelve different ones: matte paint, grey camouflage, satin plastic, grained plastic, seat cover, rubber tread, polished rubber sidewall, powder-coated steel, cast aluminium, brushed steel, heated header, machined bolts, clear screen, lens, orange reflector.
- The bike is nearly all black, so it only reads through **differences in roughness** and edge light. If two neighbouring blacks look the same in the picture, change one.
- Small wear only: light dust low down, rubbed edges on pegs, fine scratches. The bike is new and looked after.

## Sam, part by part

- **Outline:** classic block body with wide square arms and slim legs. Slightly bevelled corners as in 01.
- **Hair:** dark brown, close to black, thick and messy, short to medium. Spiky locks go out in every direction, a few stand up on top, the fringe splits over the forehead. Build 150 or more tapered locks, plus fine loose strands. See the Gaoler's hair code. No helmet-shaped cap.
- **Face:** warm skin, only a strip visible. Large round, near-black eyes with white at the outer corners, calm and slightly tired. Short dark brows. Thin shadow under the fringe.
- **Mask:** black high neck mask that covers nose and mouth, loose folds, with a seam down the front that catches the light.
- **Jacket:** black, open, boxy, short. Big spiky off-white graffiti letters run across sleeve, chest, chest and sleeve, long points hanging down like drips. Together they read ROCKSTAR. Trace the letter shapes by eye from 01. No ordinary font. Thick ribbed cuffs and hem, zip with teeth.
- **Shirt:** white, black block print partly hidden by the jacket, and the hem shows under it.
- **Necklace:** thin dark bead chains that form a V over the shirt.
- **Trousers:** black, loose and heavy, folds stacked at the knee and ankle. Silver chains: a loop at the front, small charms, a hanging cross, and one chain at the side. Real linked chains. Check every link is closed.
- **Shoes:** black and white skate shoes with two pale stripes at the ankle as in 01.
- **Hands:** plain block hands, as in 01.

Sam's outfit is mostly black as well. Use cloth weave, folds and roughness to separate jacket, mask and trousers.

## Stages

Commit at the end of each one, with its pictures in `out/`.

0. **Set up.** Blender 4.2 or newer. Run both checkers once to see that they start.
1. **Bike blockout.** All large parts, correct size and place, plain materials. Pass the overlay on wheels, tank, seat, tail, beak and exhaust. Show Sam.
2. **Bike mechanics.** Wheels, engine, frame, suspension, chain, exhaust, controls, cables.
3. **Bike surfaces.** Materials, camouflage, lettering, bolts, welds, wear.
4. **Sam.** Body, hair, clothes, chains, face.
5. **Together.** Sam stands beside the bike. Then Sam sits on it: both hands on the grips, feet on the pegs, body on the seat, knees and elbows bent, nothing passing through anything. Build a new pose file for this.
6. **Final pictures** and the honest list.

## Checks

```bash
blender -b --factory-startup --python tasks/mana-black/tools/check_bike.py -- tasks/mana-black/models/Mana-Black.blend
blender -b --factory-startup --python tasks/mana-black/tools/overlay.py -- tasks/mana-black/models/Mana-Black.blend tasks/mana-black/refs/04-mana-black-right-TRUTH.png tasks/mana-black/out/overlay
```

`check_bike.py` measures size, wheels, nodes, materials, sides and floating parts, and ends with PASS or FAIL. `overlay.py` renders the bike from the side at the scale of photo 04 and writes `-render.png`, `-blend.png` and `-edges.png` (your outline in red over the photo). The photo has a little perspective, so small shifts near the bar and mirrors are normal. Wheels, tank line, seat line, tail and beak should sit within about 15 pixels.

A pass from the scripts is the minimum. The pictures decide.

Check by eye as well:
- Turn `Wheel_F` and `Wheel_R` by 37 degrees, `Steer` by 25 degrees each way, and slide `Fork_Lower` up by 8 cm. Nothing may cut through anything else or stay behind.
- Look at close-ups of each side from 60 cm away. No open chain links, no bolts in the air, no pipes that end in nothing, no flickering double surfaces.

## Deliver

In `tasks/mana-black/`:
- `models/Mana-Black.blend` and `models/Sam.blend`, each below 90 MB, textures packed
- `models/Mana-Black.glb` and `models/Sam.glb`
- `build/`: the scripts that make them
- `out/` at 1600 px or more on the long side:
  - bike: right side like 04, left side, front three-quarter, rear three-quarter
  - bike close-ups: engine, front wheel, tank, dash and bar, exhaust
  - Sam: front, back, three-quarter, face
  - both: standing, riding
  - the three overlay pictures
- `NOTES.md`: parts you were unsure of, what is weaker than the real bike, how to rebuild

Light the pictures like 04: dark studio, large soft lights, clear edge light along tank, seat and tyres. A black bike on a black ground without edge light is a failed picture.

## Mistakes we already made

- Pillowy, rounded shapes look like toys. Panels need crisp edges and controlled curves.
- One noise texture on everything looks like AI. Each material has its own reason to be rough.
- Chain links were open on one side for a whole version, because nobody looked at full size.
- Ends that float: straps, hoses, bolts, jaw bones. Follow each part to where it is fastened.
- Judging from small contact sheets hides faults. Open every picture at full size.
- Sam rejects "too AI", weak detail and smoke. Sam likes real light, weight and true materials.

## Sources for the measurements

- https://www.royalenfield.com/content/dam/open-pdf/royal-enfield-himalayan-technical-specifications-uk.pdf
- https://www.royalenfield.com/content/dam/open-pdf/royal-enfield-himalayan-450-updated-technical-specifications-india.pdf
- https://www.team-bhp.com/new-bikes/royal-enfield/himalayan-450/specifications/
- https://cycleworld.com/royal-enfield/himalayan-450
