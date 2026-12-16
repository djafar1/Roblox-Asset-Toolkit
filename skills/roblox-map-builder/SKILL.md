---
name: roblox-map-builder
description: Plan, measure or build an editable Roblox map or part of one. Use for layout analysis, greybox or whitebox work, a first art sample or a complete world, including rooms, plots, upgrades, routes and islands.
---

# Roblox Map Builder

Read [01 · Map Builder](../../maps/prompts/01-map-builder.md) first. Use the [short input](../../maps/prompts/01-map-builder-input.md) or an equivalent brief. Resolve every link relative to the file containing it. The [map guide](../../maps/README.md#build-in-one-studio-place) includes copyable messages and the [Straight Course example](../../maps/examples/straight-course/README.md) shows the Studio results.

Identify the requested activity, scope, editable place, player camera and latest creator approval. Accept an individual analysis, layout, area or prop task without running a full build. Analysis is read-only. Routes and biomes are optional.

Use [local references](../../maps/references/README.md) for framing and [the gallery](../../maps/style-references/README.md) for appearance. Preserve supplied dimensions as design targets. Record measured values and estimates separately. On a screenshot copy, draw a double-headed arrow between the intended edges and label the span in studs and its source. Without a verified scale, give proportions or propose a target.

## Full map

Work in **one editable Studio place**. Save in place and capture each step from reusable cameras. Keep area IDs, gameplay anchors, clearances and camera settings with the screenshots. Continue from the latest approved work. A request for a full map still includes both creator reviews.

1. **A · Layout.** Build all planned sections, usable space, main shapes, boundaries and connections together in white, gray and black. Test the activity and player view, fix issues and repeat the check. Greybox and whitebox fit in this pass. A separate whitebox file is optional. **Stop for layout approval before adding art.**
2. **B · First area.** Use [Asset Reference Images](../roblox-asset-reference-images/SKILL.md) to establish the look and [Map Asset Generator](../roblox-map-assets/SKILL.md) to select, build and place the kit. Finish the sample’s colors, base materials, textures, scenery and landmark. A room, player plot, street corner, island patch or spawn and Biome 1 can serve as the sample. Leave the rest gray. **Show the result in Studio and stop for creator approval before extending the style.**
3. **C · Remaining areas.** Keep the approved sample. Reuse its asset style, material treatment and placement rules, with a palette and landmark for each area. Inspect all transitions, access and sightlines from player height. Fix issues and capture pre-finish views. Skip C when B covered the whole map.
4. **Stud Map · Optional.** After the art, use [Stud Map](../roblox-stud-map/SKILL.md) for texture-based squares on the relevant floors, walls and props. Keep openings and signs clear. Compare a seam close up and from player height with the same cameras before and after.

For one item use [Specific Map Asset](../roblox-specific-map-asset/SKILL.md). Carry asset ID, area, dimensions, pivot or mount, count, role, access, collision, palette and reference key into the build. Include visible copies in triangle budgets. For custom meshes send those details to [voxel 02](../../voxel/prompts/02-model-generation.md). Fit one copy in Studio before repeating it.

At each stop, report the exact place, approved scope, measured clearances, changes, screenshots and next decision. Keep the approved sample’s asset list, materials and placement rules for C. Pass target faces, exceptions and matched views to Stud Map. Reopen final exports and distinguish Studio Play checks from offline measurements and pending device tests.
