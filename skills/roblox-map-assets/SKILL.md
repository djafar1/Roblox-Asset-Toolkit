---
name: roblox-map-assets
description: Plan, build or place Roblox environment assets from a map description, layout, plot, biome list, screenshot or selected gallery object. Use for an individual prop, modular scenery, upgrade variants or a coordinated set of map assets.
---

# Roblox map assets

Read the request and its attachments. Identify the map's purpose, the requested output and how many designs the creator actually wants. Use the existing area names. A description is enough to start.

- For one selected item, follow [Specific Map Asset](../../maps/prompts/05-specific-map-asset.md) and its [input](../../maps/prompts/05-specific-map-asset-input.md). Resolve a [gallery ID](../../maps/style-references/README.md) to the right file, row and column. Inspect the image. Keep the scope to one prop.
- For a set, follow [Map Asset Generator](../../maps/prompts/03-map-assets.md) and its [input](../../maps/prompts/03-map-assets-input.md). Track shared pieces, local landmarks, transitions and optional upgrades by ID. Stop at Plan, References, Build or Place as requested. A plain room needs no biome structure.
- For visual references, read [Asset Reference Images](../../maps/prompts/04-asset-reference-images.md). When the request is image-only, return the actual images with their keys and stop. If a custom mesh is needed, pass its image, dimensions and budget into [Voxel Model Workflow](../roblox-voxel-model-workflow/SKILL.md).
- For a whole playable space, respect [Map Builder](../roblox-map-builder/SKILL.md) measurements and test walkable boundaries. Use [Stud Map](../roblox-stud-map/SKILL.md) to match surface pitch. Use broad, square, texture-only studs on suitable faces, with no added stud geometry. Keep glass and fine trim clear.

For builds, choose a per-instance triangle target from the busiest view. Multiply by visible copies, reuse geometry and preserve silhouettes, collision boundaries, sockets and moving clearances. Reopen exports, inspect the intended camera and check representative clusters. Distinguish measured totals from estimates. Report missing tools or untested steps explicitly. Keep source work and live experiences intact. Place only in a local copy with permission.
