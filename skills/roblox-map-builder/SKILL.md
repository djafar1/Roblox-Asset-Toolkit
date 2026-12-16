---
name: roblox-map-builder
description: Plan, measure or build an editable Roblox map or part of one from a brief, images or a permitted place. Use for layout analysis, greybox, whitebox and finished builds, including rooms, plots, upgrade levels, routes and open worlds.
---

# Roblox Map Builder

When a brief includes scenery, route its area names and footprint limits to [Map Assets](../roblox-map-assets/SKILL.md). Use the [gallery](../../maps/style-references/README.md) for visual targets. Include repeat counts in triangle budgets and use texture-only square studs on appropriate surfaces.

Read [01 · Map Builder](../../maps/prompts/01-map-builder.md) as the production instructions. Use the [matching input](../../maps/prompts/01-map-builder-input.md) to collect missing details or interpret the request directly. Keep relative paths anchored at this skill folder.

Identify the requested area, activity, camera, stage and editable source permissions. Use a single space, linked areas, repeat placements, upgrade states or a sequence as appropriate. Keep routes and biomes optional. Treat an analysis-only request as read-only.

Use supplied [reference folders](../../maps/references/README.md) for layout, scale and views, and [style references](../../maps/style-references/README.md) for appearance. Preserve supplied dimensions and record the source of each number. Without a verified scale, return ratios and editable proposals. Separate total bounds, usable space and clearances.

Build in a separate local copy. Save stages individually with stable IDs, anchors, camera transforms and placement rules. Check activities, access, movement and sightlines before dressing. For upgrades check the largest occupied space, changed interactions and adjacent plots at different levels.

For a prop list use [03 · Map Asset Generator](../../maps/prompts/03-map-assets.md). For new views use [04 · Asset Reference Images](../../maps/prompts/04-asset-reference-images.md). Carry each ID, area or plot, role, footprint and height in studs, base or mount, count, access clearance, variant and palette. Send approved views and moving parts with those details to [voxel 02](../../voxel/prompts/02-model-generation.md) for custom voxel models. Fit one copy before repeating. For a raised square finish use [02 · Stud Map](../../maps/prompts/02-stud-map.md) on the approved shapes.

Reopen each requested export. Report measured clearances, relevant activity and state checks, comparison views and pending tests. Give the exact local file to open and distinguish Studio Play from offline analysis.
