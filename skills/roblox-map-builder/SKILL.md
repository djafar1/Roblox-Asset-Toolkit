---
name: roblox-map-builder
description: Plan, measure or build an editable Roblox route, hub or biome map from reference views, a written brief or a permitted place. Use for layout analysis, greybox, whitebox and finished map checkpoints.
---

# Roblox Map Builder

Read [01 · Map Builder](../../maps/prompts/01-map-builder.md) as the production instructions. Use the [matching input](../../maps/prompts/01-map-builder-input.md) to collect missing details or interpret the request directly. Keep relative paths anchored at this skill folder.

Look in the supplied [reference folders](../../maps/references/README.md) when identified. Use layout, player and height images for different questions. Record the source of each number. Carry area IDs, anchors, camera transforms and placement rules into the next stage. Treat an analysis-only request as read-only.

Identify the player's path, start and destination, target stage, references and editable source permissions. Use supplied dimensions first. Without a verified scale, return ratios and editable proposals. Keep the distinction between the route width, the span of choices and the footprint with scenery.

For a build, use a separate local place. Save the requested stages individually. Check movement, jumps and camera clearance before dressing the path. For a custom voxel prop, pass the approved views, bounds, support point, movable pieces and repeat count to [voxel 02](../../voxel/prompts/02-model-generation.md). Check the imported prop once in place before repeating it. For a full stud finish, read [02 · Stud Map](../../maps/prompts/02-stud-map.md) once the whitebox is ready.

Reopen each requested export. Report measured clearances, route and spawn checks, comparison views and checks still pending. Give the exact local file to open and distinguish Studio Play from offline analysis.
