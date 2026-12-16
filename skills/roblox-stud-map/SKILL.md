---
name: roblox-stud-map
description: Apply or repair raised square stud finishes on Roblox world floors, walls, trim and props. Use for physical repeat size, orientation, seam alignment and gameplay-camera checks. Excludes screen UI and character texture work.
---

# Roblox Stud Map

Read [02 · Stud Map](../../maps/prompts/02-stud-map.md) as the production instructions. Use the [matching input](../../maps/prompts/02-stud-map-input.md) for a handoff or take the same information from the conversation. Resolve paths from this folder.

Identify the approved editable stage, permitted materials, target faces, exceptions and player camera. Measure the baseline in studs. Check how many cells the source tile contains before setting physical tile spans. For a fixed native surface, verify its rendered repeat. For an unspecified pitch, compare three samples at the same camera.

Use the supplied [stud close-ups](../../maps/references/04-studs/) when available. With images alone, plan a treatment and identify what editable source is needed for application. For an already textured mesh, check its imported scale before choosing whether it needs [voxel 05](../../voxel/prompts/05-stud-textures.md). Avoid a second layer over baked studs.

Edit a separate local copy. Preserve the collision layout, pivots, cues and approved geometry. Inspect which source assigns the finish at runtime. Check a floor join, a reversed face and a corner in both direct light and shade. Reapply on a small sample to confirm no duplicate finish is added.

Reopen the saved map and compare matching close, seam and phone-sized running views. Return the editable result, per-surface values and exceptions, changes in rendering cost where measured, and any unverified Studio or device checks.
