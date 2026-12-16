---
name: roblox-voxel-model-workflow
description: Design, build or refine an individual Roblox voxel model from a pasted reference, description or game design. Use for creatures, static plot props, interactive mechanisms and hero models, including optional animation, mesh finishes and effects.
---

# Voxel Model Workflow

Choose from the [nine prompt pairs](../../voxel/README.md). Read the relevant production prompt and use its matching input to interpret plain language. Start with the latest usable reference or model and stop at the requested result.

## Choose the starting point

For a named item on a map sheet, resolve just that position with [Specific Map Asset](../../maps/prompts/05-specific-map-asset.md) before voxel 02. Use the selected object as the subject. Preserve the per-copy budget and specify the total across all visible copies. In a full map build, reserve square studs for the final [Stud Map](../../maps/prompts/02-stud-map.md) pass after the main art is ready. For a standalone studded prop, use textures with no added stud geometry. Match the world pitch and skip faces that already have that finish.

- **Pasted image or sheet.** Inspect the subject, silhouette, support, proportions and defining detail. Use a clear design image directly for 02. If the image sets only the style, extract those cues for an original subject. Resolve a conflicting subject before building. Label any inferred hidden surfaces.
- **Description.** Make one aligned sheet in an image-capable chat with [01](../../voxel/prompts/01-reference-image.md) for faithful colors or [01B](../../voxel/prompts/01b-reference-image-colorful.md) for a deliberately richer palette without glow. Check the same rest state, scale and construction across views. For reference-only requests, finish here. If generation is unavailable, supply the runnable image prompt. Stage 02 needs a readable design image.
- **Game design or plot plan.** Identify the object's role, approach view, footprint, height, pivot or mounting face, moving parts and visible copies. Distinguish supplied dimensions from estimates. Use [Map Assets](../../maps/prompts/03-map-assets.md) for one Studio asset or a complete area. Bring individual custom meshes here with their placement constraints. For a set of design sheets use [Asset Reference Images](../../maps/prompts/04-asset-reference-images.md) and any relevant [style references](../../maps/style-references/README.md).

## Build for the object's purpose

For [02 · Model generation](../../voxel/prompts/02-model-generation.md), work on a copy in background Blender. Build the neutral model with −Y forward and +Z up. Compare the large forms before detailing. Preserve meaningful component boundaries. Set the triangle budget for the final visible instances. Reimport the actual static GLB in a clean scene and compare matched views, contact points, pivot, dimensions, materials and gameplay framing.

| Subject | What to keep and test |
| --- | --- |
| Fixed plot prop | Fit the base or mounting face to its reserved space. Check one copy from the approach before repeating it. A static model is complete at 02. |
| Interactive prop | Separate the moving pieces and name their real hinge or axle. Use [03](../../voxel/prompts/03-rigging-animation.md) for requested motion. Check travel, clearance and the return to rest. A scripted interaction can use a fixed model. |
| Creature | For motion, use 03 on the approved model. Choose actions for its role. Check the reimported clips for contact, loop seams and attachment movement. Record event timing for effects. |
| Hero model | Give the defining feature enough detail for a close view. Check its silhouette from across the area and preserve sightlines. A landmark can stay static. |

## Optional stages and retries

- Use [05 · Stud textures](../../voxel/prompts/05-stud-textures.md) for raised square shading across the visible mesh with zero extra triangles. Verify the reimport under a second light before adding outlines. Use [Stud Map](../../maps/prompts/02-stud-map.md) for connected world surfaces.
- For [07 · Black outlines](../../voxel/prompts/07-black-outlines.md), start with one removable Highlight on the imported character. Split only for a visible overlap. This stage requires the intended open Studio session and MCP connection. If unavailable, deliver the setup and name the pending check.
- For [08 · VFX reference art](../../voxel/prompts/08-vfx-reference-art.md), use the 01 or 01B creature image. Make one nine-panel Attack or one persistent Aura per run. Artwork is optional before [04 · Visual effects](../../voxel/prompts/04-visual-effects.md). Assign each effect reference a role, follow the actual attachment and timing, and deliver editable effects with a replayable demo. Studio preview defaults to `Off`.
- Use [06 · Refinement](../../voxel/prompts/06-retry-refinement.md) at any stage. Reproduce the reported issue at the same camera or timestamp. Fix its cause on a copy, preserve approved work and retest affected dependencies. Show the difference and stop when the requested correction holds.

Return the stage's editable files, exports, build instructions and evidence. For a map, pass back the dimensions, pivot, support, orientation, clearance, triangle counts and placement assumptions. Report local inspection, export reimport, Studio import and Play separately. Use supported Roblox Studio MCP operations only for requested Studio work. Keep publication separate.
