# Beret girl | Claude handoff

Continue this character on `characters/beret-girl`. The headphones girl lives on her own branch. The scarf character is a separate job. Keep this branch scoped to the beret girl and update this handoff when changing her.

## Start here

- [Editable Blender 4.5 master](models/Beret-Girl.blend) with independent wardrobe controls, a 17-bone rig, seven expressions and five jaw options.
- [GLB](models/Beret-Girl.glb) with the default black jacket, silver details, long hair, beret, glasses, pleats and ivory trousers. This is one rigged look with no animation.
- [Portrait](out/Beret-portrait.png) · [Front, sides and back](out/Beret-turnaround.png) · [Outfits](out/Beret-looks.png) · [Faces](out/Beret-faces.png) · [Poses](out/Beret-poses.png)
- [Control guide](BERET-GIRL.md) and [review history](BERET-NOTES.md).

The owner asked for another girl while Claude works on the scarf character. The beret design, moon and star embroidery, bob and wine jacket are proposals. The owner has not signed off on a final look. Show stills before animation.

## Rebuild from the repo root

Use Windows PowerShell, Blender 4.5 in the standard location and Python 3 with Pillow. The launcher looks for the studio Python environment and falls back to python on PATH. No reference pictures or downloads are needed.

```powershell
Set-Location town-people
.\run-beret.ps1 88 beretout
```

The command overwrites both model files and the preview sheets. Work on a copy if preserving hand edits. It runs CPU Cycles at idle priority with five threads, checks controls after reopening the saved file and imports the GLB into an empty scene. Look for PASS messages in out/88-beretout.log. The optional roundtrip mode re-exports the existing Blender master. Keep numbered renders, logs, private references and local profile paths out of commits. Check Blender metadata before republishing.

## Where to edit

- Select **Beret Girl** in the Outliner and open Object Properties → Custom Properties. For labelled buttons, run the embedded BeretControls.py from the Text Editor once, then open N → Beret. The numeric controls work without scripts.
- [beret.py](film/beret.py) builds the bones, weights, pose examples, expression variants and visibility drivers. Enable Bones in Overlays. Suffix 1 is character left, -1 is right. In Pose Mode local wrist Z of -0.042 extends the grip.
- [beret_detail.py](film/beret_detail.py) builds the portrait face, long hair and bob, glasses, hat, pins, jacket, pleated overskirt, belt, pendant, trousers and embroidery. Pins follow the beret and the waist chain follows the pleats. The two jacket and trouser materials are selected in beret.py.
- [chin_g.py](film/chin_g.py) and [jaw_options_g.py](film/jaw_options_g.py) shape the face. The default is Curved D. [BeretControls.py](film/BeretControls.py) defines the optional panel.
- [beret_publish.py](film/beret_publish.py) packs images, tests the rig and exports. GLB export turns off the velvet sheen because the imported hat was too bright. The Blender master retains the sheen.

## Next checks

The hair follows the head and the pleats follow the hips. Check shoulder contact on deep turns and the upper thigh against the hem during a high step. The beret and glasses can obscure expressions from above. The face sheet deliberately removes glasses. The step and grip are still poses. No full movement test has been rendered.

First review the portrait with the owner, then run a short turn and walking test. Check the chain and embroidery at the knee bend. Preserve independently swappable parts and keep the original look available.
