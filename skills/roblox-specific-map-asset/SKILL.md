---
name: roblox-specific-map-asset
description: Build, fit or repair one editable Roblox scenery prop from a description, image or gallery position. Use for a single item such as a tree, windmill, bridge or player station.
---

# Specific Map Asset

Read [05 · Specific Map Asset](../../maps/prompts/05-specific-map-asset.md) and its [short input](../../maps/prompts/05-specific-map-asset-input.md). Accept a plain-language request. Resolve relative links from the file containing each link.

1. Identify one object. Inspect the selected image or [gallery position](../../maps/style-references/README.md) and match the name to the row and column. For a concept alone, use [Asset Reference Images](../roblox-asset-reference-images/SKILL.md). For a set, use [Map Asset Generator](../roblox-map-assets/SKILL.md).
2. Record the ID, footprint, height, pivot, approach side, motion clearance, visible copies and budget. Label proposed sizes separately from measured dimensions. Use fitted Studio parts or [Voxel Model Workflow](../roblox-voxel-model-workflow/SKILL.md) for a custom mesh. A standalone asset needs no map. Only place it on request.
3. During [Map Builder](../roblox-map-builder/SKILL.md), keep the same editable Studio place. After creator approval of the full grayscale layout (A), fit the prop in the sample (B). Wait for creator approval of the finished sample before extending its style to remaining areas (C). Skip C for a single area. Carry over base materials, textures and placement rules. Reserve broad square studs for [Stud Map](../roblox-stud-map/SKILL.md) after the art is complete. A standalone prop can take the requested finish directly.
4. Check the support, pivot, opening, camera and silhouette. Test the full sweep for moving parts. Save the editable result, reopen requested exports and return the asset ID, dimensions, material settings, placement instructions and approach screenshot. State which checks ran in Studio.
