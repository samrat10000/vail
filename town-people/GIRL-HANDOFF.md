# Headphones girl handoff

Work on branch `characters/headphones-girl`. Keep any later improvements on this branch and update this document. The scarf character and beret girl are separate jobs.

## Current state

Open [the editable model](models/Headphones-Girl-Layered.blend). It includes 17 bones, 11 packed texture images, three hairstyles, a separate front-curl control, seven expressions, two tops, detachable sleeves, two trouser colors, and separate accessories. The black outfit and bun are the default. The owner preferred jaw D and requested a rounder end. Jaw 5 is the revised curve, and jaw 4 restores flat D. Further sign-off is pending. No GLB or animation is included.

[Front](out/Girl-front.png) · [Side](out/Girl-side.png) · [Back](out/Girl-back.png) · [Face](out/Girl-face.png) · [Styles](out/Girl-styles.png) · [Poses](out/Girl-poses.png) · [Long hair](out/Girl-Long-360.png) · [Bun](out/Girl-Bun-360.png)

## Rebuild on Windows

Use Blender 4.5 at its standard installation path and Python 3 with Pillow. From the repo root in PowerShell run

```powershell
Set-Location town-people
.\run.ps1 74 girlturn
```

This regenerates the model and preview sheets, overwriting those outputs. Preserve hand edits in a separate file. The launcher uses CPU Cycles, five threads and idle priority. It waits for free memory. The builder opens the saved model again to exercise visibility controls. No private reference files are needed. Keep intermediate numbered frames, logs, local paths and private material out of Git. Check saved Blender metadata for local profile paths before publishing a rebuild.

## Controls

- Select **Headphones Girl** → Object Properties → Custom Properties. [Wardrobe guide](GIRL-WARDROBE.md) lists every switch. Optional embedded film/GirlControls.py gives named buttons in the N sidebar after Run Script.
- film/rig_g.py builds the skeleton, skin weights, garment variants and drivers. Enable Bones under Overlays and use Pose Mode. Suffix 1 means the character’s left, -1 her right. pose() includes elbow, step and grip examples. Set local wrist Z to -0.16 to extend a hand.
- film/girl.py builds the neutral smile, basic body, top, sleeves, jeans and shoes. The six other face meshes live in film/rig_g.py. film/chin_g.py and film/jaw_options_g.py shape the chin and fit each expression.
- film/locks_g.py builds the fringe, bun and curls. film/rig_g.py builds the ponytail. film/layers_g.py builds the loose waves. film/acc_g.py and film/denim_g.py handle accessories and cargo details.

## Remaining issues and next work

The step preview shows a thin loose line near the lifted shoe. Inspect the seam weights around the knee before animating. Long locks move with the head, and the bag follows the chest. Extreme turns can intersect the shoulders or sleeves. The crown still has some regular strand spacing. Sneakers and base fringe each have one fitted version. The grip preview has an empty hand.

Next, check the step and wrist close up, test long hair against shoulders in motion, then vary the crown and check all accessory combinations in motion. Keep expression and outfit controls independent. Recheck the curved jaw with the owner before locking it.
