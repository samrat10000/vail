# Beret girl

Open [Beret-Girl.blend](models/Beret-Girl.blend) in Blender 4.5. In Material Preview select **Beret Girl** in the Outliner. Object Properties → Custom Properties works without scripts. For named buttons, run the embedded BeretControls.py text once per session in Scripting. In the viewport press N → Beret.

| Control | Settings |
|---|---|
| Hair length | 1 Long, 2 Bob |
| Top | 1 Black, 2 Wine |
| Trousers | 1 Ivory, 2 Charcoal |
| Face | 0 Portrait, 1 Calm, 2 Laugh, 3 Sad, 4 Tears, 5 Surprise, 6 Brave |
| Jaw | 1 Previous, 2 Soft, 3 Slim, 4 Narrow, 5 Curved D |
| Beret, Glasses, Pendant, Pleats, Embroidery | Each uses 0 Off, 1 On |
| Pins and Waist chain | Separate switches. Pins follow beret visibility and the waist chain follows the pleats. |

Enable Bones in Overlays for the 17-bone pose rig. The hair follows the head. Check clearance around shoulders in large head turns. The pleats are attached to the hips. Check them when posing deep steps. The black-and-ivory [GLB](models/Beret-Girl.glb) contains one look. Keep the Blender file for the controls.

[Portrait](out/Beret-portrait.png) · [Turnaround](out/Beret-turnaround.png) · [Looks](out/Beret-looks.png) · [Expressions](out/Beret-faces.png) · [Poses](out/Beret-poses.png)

The portrait uses a tilted head. For readability the expression sheet removes the glasses. The trousers use an original night-sky motif.

To regenerate from town-people in PowerShell, preserve hand edits first. The following commands rewrite the model, GLB and preview files.


```powershell
.\run-beret.ps1 88 beretout
```
