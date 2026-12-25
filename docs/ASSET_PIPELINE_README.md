# SWARAJYA 3D — Asset pipeline patch

## What this patch contains
- `models/asset_manifest.json`: corrected 44-asset inventory (18 characters, 17 environment assets, 6 props, 3 weapons), target dimensions, priorities, rig requirements, and generation prompts.
- `tools/normalize_glb_batch.py`: Blender 4.x batch import/scale/ground/export utility.
- This patch does not include newly generated GLB meshes. It prepares a repeatable pipeline for replacing placeholder assets with proper models.

## Priority order
**P0:** Shivaji, Adilshahi soldier, war horse, fort main gate, Bhagwa flag, Maratha talwar.
**P1:** Afzal Khan, Rustam Zaman, Aurangzeb, Shaista Khan, fort wall segment, fort bastion.
**P2:** remaining supporting characters, environment, props and weapons.

## Quality gates before replacing repository assets
1. Characters must be full-body, neutral A/T-pose, with clean topology and separate/usable materials.
2. Humanoid characters require a consistent skeleton and tested walk/run/attack animations. A static mesh is not enough for animated gameplay.
3. Horse requires a four-legged rig and tested walk/trot/gallop animations.
4. Check scale, feet at ground level, forward direction, normals, UVs, texture paths, and draw-call count.
5. Open each exported GLB in a GLB viewer and test it in the game before overwriting any current model.
6. Keep a backup of existing GLBs until the replacement passes device testing.

## Run
From the repository root, place source models under `incoming/<category>/<id>.glb`, then run:

```bash
blender -b --python tools/normalize_glb_batch.py -- --input ./incoming --output ./normalized --manifest ./models/asset_manifest.json
```

Copy only reviewed files from `normalized/` into `models/`. Do not bulk-overwrite unreviewed assets.

## Important limitation
The Blender script normalizes scale and ground contact. It does not create models, rig characters, retopologize, generate textures, or guarantee animation compatibility. Blender must be installed on a computer or run in a suitable cloud environment; this workflow is not directly executable on an Android phone.
