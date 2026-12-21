# From weak model to hero

`tools/hero.sh IN.glb WORK [hero.json]` runs `engine/hero/upgrade.py`. For a first look at an unknown file, run the script with `--report`: it lists parts, materials, texture sizes and triangles.

Non-GLB input: open it in Blender and export a GLB. Roblox Studio usually exports avatars as OBJ.

## What it does

1. **Joints.** The engine needs seven: `Root, Torso, Head, Arm_L, Arm_R, Leg_L, Leg_R`. If the file has them, they are kept. Otherwise parts are sorted by name (R6, R15, Mixamo and plain English names), by skeleton weights, or by position. `Arm_L` means the arm on the **negative X** side, which is the character's right. Side comes from position, so wrong names do no harm.
2. **Size.** Shoulders end at 4 units, hips at 2. All poses, cameras and powers then fit.
3. **Shape.** Split limbs become one block, hidden walls go, corners get a soft bevel. Parts above 6000 triangles are left alone.
4. **Surface.** Each material is treated as cloth, skin, hair, leather, metal, rubber or glow. The original colours and textures stay underneath.

## hero.json, all optional

```json
{
  "turn": 180,
  "map":   {"Cape": "Torso", "Sword": "Arm"},
  "looks": {"Body_Mat": "metal", "Decal": "keep"},
  "dress": ["cuffs", "hems", "soles", "belt", "collar"],
  "cloth": ["cape", "scarf"],
  "bevel": 0.055, "sat": 0.96, "dense": 6000, "scale": 3.3,
  "chest": [0, -0.6, 0.24], "star": true, "core": [0.22, 0.48, 1.0],
  "bands": true, "thread": false
}
```
- `turn`: degrees, when the front view shows the back. Only for files without the seven joints.
- `map`: part of a node or bone name, and the block it belongs to.
- `looks`: part of a material name, and what it is made of. Use `keep` for faces, logos and prints.
- `dress`: adds real geometry to a bare box body. Only with Sam's yes, because it changes the outfit.
- `cloth`: these parts whip in the wind. They need enough vertices to bend (subdivide a flat cape first).
- `chest`, `star`, `core`: where the power light sits, whether the eight-point star shows, and its colour.
- `bands`, `thread`: Veil's wrist bands and rakhi. Leave them off for other characters.

## When the tool is not enough

Judge the sheet like a casting photo. Then add, in this order, what gives most for the least:
1. **Face.** A flat decal dies in a close-up. Model shallow brows, eyelids and a mouth as raised pieces, or hide the face with hood, hair, mask or shadow.
2. **Hair.** Replace a solid cap with 20 to 60 tapered, overlapping locks, each with a ridge. Vary length and lean.
3. **Layers.** Lapels, pocket flaps, straps, stitched seams, buckles. Anything that casts a small shadow.
4. **One signature item** that reads at phone size: a scarf, a braid, a blade, a pauldron.
5. **Damage with a reason:** edges, knuckles, knees, hem. Not everywhere.

Keep outline, colours, proportions and marks. If a friend of the character would say "that's a different guy", go back.

Faults to look for: pink or grey wash over strong colours (lower the wear), gold turned silver, stretched texture on rounded corners, a part left behind when an arm is raised (fix `map`), holes at the shoulder in an overhead punch. Always test one overhead pose and one swept-back pose before the yes: `VAIL_HERO=WORK/hero.blend bash FILM/stills.sh .4 24 1 WORK/p WORK/p/out 21 23`.

Elbows, knees and ankles bend when the film uses `engine/fight/joints.py` (class `Limb`). The limb stays one skin, so it needs enough loops, which the code cuts itself. SKYBREAK and MOONFALL use rigid limbs.
