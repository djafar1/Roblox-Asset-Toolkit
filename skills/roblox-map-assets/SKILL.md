---
name: roblox-map-assets
description: Plan, build or place Roblox environment assets from a map description, layout, plot, biome list, screenshot or selected gallery object. Use for an individual prop, modular scenery, upgrade variants or a coordinated set of map assets.
---

# Roblox map assets

Read the request and its attachments. Identify the map's purpose, the requested output and how many designs the creator actually wants. Use the existing area names. A description is enough to start.

- For one selected item, follow the [Specific Map Asset skill](../roblox-specific-map-asset/SKILL.md) or use its [prompt](../../maps/prompts/05-specific-map-asset.md) and [input](../../maps/prompts/05-specific-map-asset-input.md). Resolve a [gallery ID](../../maps/style-references/README.md) to the right file, row and column. Inspect the image. Keep the scope to one prop.
- For a set, follow [Map Asset Generator](../../maps/prompts/03-map-assets.md) and its [input](../../maps/prompts/03-map-assets-input.md). Track shared pieces, local landmarks, transitions and optional upgrades by ID. Stop at Plan, References, Build or Place as requested. A plain room needs no biome structure.
- For visual references, read [Asset Reference Images](../../maps/prompts/04-asset-reference-images.md). When the request is image-only, return the actual images with their keys and stop. If a custom mesh is needed, pass its image, dimensions and budget into [Voxel Model Workflow](../roblox-voxel-model-workflow/SKILL.md).
- For a whole playable space, follow [Map Builder](../roblox-map-builder/SKILL.md) in the same editable place. Preserve measured boundaries and test walkable space.

For a full map, use `Place` after the creator approves the complete grayscale layout (A). Use the area dimensions, approach camera and [reference images](../roblox-asset-reference-images/SKILL.md) to build or select the sample's props. Finish its colors, base materials, textures and landmarks (B). Check it in Studio, save the place and screenshots, and stop for creator approval. Keep other areas grayscale until then.

Use the approved sample, camera views, material choices, IDs and placement rules to finish remaining areas (C). Vary the palette, landmarks and small details by theme. Check transitions and access. Skip C for a single area. Save the same place and player views. Pass them with asset IDs and exceptions to [Stud Map](../roblox-stud-map/SKILL.md) for an optional final texture pass. Standalone kits can use any output directly.

For builds, choose a per-instance triangle target from the busiest view. Multiply by visible copies, reuse geometry and preserve silhouettes, collision boundaries, sockets and moving clearances. Reopen exports, inspect the intended camera and check representative clusters. Distinguish measured totals from estimates. Report missing tools or untested steps explicitly. Only place assets in an authorized map. Keep publication separate.
