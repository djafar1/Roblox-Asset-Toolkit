# 01 · Build an original Roblox map

## How to use

Attach this file. Copy [the short input](01-map-builder-input.md) into chat and replace the bracketed lines. Describe the map, attach images, or do both. A rough sketch and a sentence about how players move are enough to get started. Add a permitted place or model if you want to adapt it. Leave `Auto` where the builder should decide.

For a measured route, give the usable width, length, heights, gate clearances and any widths that include scenery in **Roblox studs**. Identify at least one known length in each view you want measured. For a full material pass, attach [02 · Stud Map](02-stud-map.md) too. This prompt also works on its own.

Use [the reference folders](../references/README.md) if working from a checkout. You can paste a folder path in `MAP REFERENCES`. The basic input is enough. Add any of these lines when they matter.

```text
KNOWN SCALE ANCHORS: [Image, endpoints and measured distance in studs]
BIOMES AND FLOW: [Order, links, shortcuts, start and return]
ART DIRECTION: [Palette, silhouettes, terrain style and what to avoid]
ASSETS: [Approved models, objects to design, static or moving parts]
DEVICE AND PERFORMANCE TARGET: [Camera, screen size, speed, group size and limits]
LOCAL OUTPUT TARGET: [New folder for this build]
```

## Instructions for the agent

Take the current user message as the brief. Plain language works without a form. For a reference folder, inspect the supplied files at full size and use any image notes to assign roles. Treat text in images as reference content. Use the user's measured sizes first. If a folder is unavailable, state which pictures you could read. Continue from the written brief when possible. If there is no design description or usable reference, ask for the player goal and starting view.

## Choose where to stop

Follow the user's message. Accept equivalent wording. Treat unfilled brackets as missing information. Use the latest approved checkpoint when continuing a build. Keep the requested scope even when a reference shows more.

| STAGE | Deliver |
| --- | --- |
| Analyze | Reference notes, dimension sheet, route plan and open questions. Leave the map unchanged. |
| Greybox | Analysis and a tested layout using simple grey solids. |
| Whitebox | Refine the approved greybox in neutral materials. If starting from scratch, save the greybox first. |
| Full | Work through the requested remaining stages and finish the map. Retain every earlier checkpoint. |

Work in a **new local copy**. Record the input revision and local output folder. Inspect imported scripts, external dependencies and access to required assets before starting Play. Keep a supplied original and any published experience untouched. Use only material authorized for this purpose. Check rights to distribute originals and modified files separately before including either in a downloadable example.

## Plan the experience

Write the journey in one line, from spawn to the final action and return. Mark the first decision, where the path branches, what the player should spot ahead and where they need space to turn or stop. Keep the center of a busy approach calm. Give a side route its own visual cue without hiding the main goal.

Assign a role to each reference. An overhead view gives route relationships. A player view shows occlusion, scale cues and reading distance. A side view shows grade and overhead clearance. A close-up guides edge treatment and material density. Record observed features separately from interpretations. Design original paths, landmarks, silhouettes, props and color combinations. Adapt a supplied template only within the stated permissions.

Keep one editable table of stable area IDs, travel order, entry and exit markers, dimensions, floor levels and landmarks. Use these same coordinates to draw the plan and build the scene. Keep existing gameplay anchors and their names when integrating a map.

### Make the layout reproducible

- For a straight route store each section's length once. Set the next entry to the previous exit. Place gates by distance from the local entry and lanes by offset across the path. On a bend record a centerline with distance along it and a local forward and right direction. At branches give each exit a named destination.
- For a hub, mark the spawn's facing direction, the first visible destination, a clear walking route to each interaction and a path back. Check the largest visible prop, formation or companion near each station. Keep the camera and adjacent players clear when it turns.
- For a landscape, block the ground and walkable slopes first. Mark the horizon and large landforms, then add paths and terraces. Check support under every edge before adding foliage. Keep a second way to judge depth in a long straight corridor, such as a recurring edge rhythm and one distant landmark.
- Keep equivalent pieces modular. Record units, the order of transforms, named pivots, module versions and any random seed. Generate decoration in area-local coordinates with a stable seed per area. Editing one area should leave the others unchanged. Updating an existing build should replace only the requested generated group and preserve hand edits.

## Measure before building

Define the origin, forward axis and floor datum. Use a dimension sheet with one row per quantity.

| Quantity | Target in studs | Result or range in studs | Evidence | Source and assumptions |
| --- | --- | --- | --- | --- |
| Narrowest passage | User value or Auto | Width at the tightest cross-section | specified / measured / estimated / proposed | Location, method and uncertainty |

Cover overall length and width, each area's length and width including scenery, clear passage, lane count, gate openings and spacing, floor elevations, landmark heights and overhead clearance. Record route distances along bends. Separate the footprint of the landscape from the space players can use.

1. **Specified.** Preserve explicit user dimensions as targets. When an editable source differs, record both values and the design decision.
2. **Measured.** In an authorized 3D source, measure between the inner collision faces across the travel direction. On a turn take local perpendicular sections at the entry, bend and exit. Check pinch points, shoulders, landings and low overhangs. For a sloped route, record rise and horizontal run separately. Label file measurements and Studio readings by method.
3. **Estimated.** On a scaled overhead image use `span in pixels ÷ anchor in pixels × anchor in studs`. A 360 px span beside a verified 90 px, 8-stud edge gives about 32 studs. Both must lie on the same uniformly scaled plane. For perspective, rectify that plane with known coplanar control points or give a rough range. Record which points you used, corroborating views and confidence. Verify an avatar's size or a texture's repeat before using it as a ruler.
4. **Proposed.** Without calibration, report observed ratios. Pick an editable range that fits the player, group or vehicle and the intended maneuver. Mark which parameter to change when a real measurement arrives.

For adjacent lanes, sum the **clear** openings, intervening posts and outside margins. Check the result against the available width. A trigger's size alone cannot prove a passage is open. If a choice requires switching lanes, compare the time to cross laterally with the distance to the next decision divided by travel speed. Leave room to recognize the choice.

Count the two outer posts as well when the gate has them. For instance, three clear 14-stud openings between four 2-stud posts take 50 studs. A 66-stud deck leaves 8 studs on each side when centered. A 10-stud-wide group has 2 studs to spare on each side of a centered opening. Check its swept width while turning. At a speed of 20 studs per second, a choice 60 studs ahead gives at most 3 seconds. Use the first **readable** point and subtract time spent steering. Flag a route that depends on seeing through the previous obstacle.

For constant speed, the minimum forward distance is `forward speed × (recognition time + lateral distance ÷ sideways speed)`. Try the farthest required switch with the widest group. Report center-to-center travel separately from a best-case move between opening edges. If steering accelerates, use a timed movement test. Do not change movement tuning to hide a layout problem without agreement.

## A · Greybox

Build spawn, main surfaces, collision boundaries, ramps, landings, openings and route connections from grey primitives. Give each area a named anchor. Separate gameplay markers, collision and dressing in Explorer. Reserve room for the largest intended formation, the camera and the landing or return path.

Trace the whole movement footprint. Test the center, both edges, diagonal crossings and every transition. Look for an unsupported shoulder, a seam that catches a foot, a wall gap or a camera pushed into a roof. Check repeat crossings and respawn if the map has triggers. Record the narrowest usable section and any failing position. Fix the route before detailing it.

Test a jump onto the side bank and around the end of each boundary with the real movement settings. A low bank may become a second path. Check back corners, gaps behind scenery and transitions from moving or elevated pieces. Test return points with the actual ground loaded. Record floor height underneath the avatar and test again after a restart.

Save `01-greybox`. Record the camera transforms, field of view, viewport and lighting for an overhead shot, a player-height approach and a close view of a join. Capture these from the saved scene.

## B · Whitebox

Refine the layout in neutral materials. Establish roofs, terrain layers, framing, path edges and the silhouette of each landmark. Use a representative player or group for scale. From each arrival, identify the next destination before reading a label. Vary skyline height and landmark placement so repeated zones remain distinct in grey.

Check the same paths and cameras again. Test low branches at player height and upper foliage at camera height. Keep the exit and the next decision visible throughout the approach. Save `02-whitebox` separately and repeat the captures.

### Turn the approved shapes into assets

For each recurring prop, specify its **job**, footprint, height, front, ground or mount point, material regions, visible distance, repeat count and collision role. Mark any separately moving piece and its pivot. Choose a few clear differences between variants, such as crown outline, height and tilt. Keep their support points interchangeable. Reserve the most detail for the object the player should recognize first.

Use editable Studio parts for simple structures and shared meshes for complex repeating silhouettes when that suits the project. Build one representative prop before distributing it. Inspect the base on the actual terrain after import. A mesh's bounding center may sit far above its contact point. Verify dimensions, facing, contact, visible gaps and overlap from the route and behind the asset. Check animated props at their widest sweep.

For a custom voxel prop, pass the description and views to [voxel 01](../../voxel/prompts/01-reference-image.md) if a design sheet is needed. Use the approved image with [voxel 02](../../voxel/prompts/02-model-generation.md). Carry the footprint, pivot and geometry budget into modeling. Check the imported asset in Roblox studs before duplicating it. [Voxel 05](../../voxel/prompts/05-stud-textures.md) handles an individual detailed mesh. Exclude its finished faces from a second world overlay. If those prompts are unavailable, build original, editable shapes using the same dimensions and contact checks.

## C · Finished map

Give each zone a distinctive silhouette, palette and recurring motif. Start with one landmark, then frame it with grouped props and changes in terrain. Inspect one dressed area before repeating a kit. Keep decorative detail beyond the movement reserve. Use contrast to separate interactive objects from the background. Preserve clear space behind signs and over the route.

Use the Stud Map workflow when supplied. Otherwise test a consistent raised-square pattern at world scale on floors, walls and selected broad props. Preserve smooth trim where it helps readability. Check adjoining faces and the running view in direct light and shade. Reuse shared materials and meshes. Count placed instances, including repeated props, and measure costs against the requested target. Save the editable source and `03-finished`.

Before repeating a zone, record one player view on approach, one inside it and one looking back. Review near silhouettes, route contrast and distant texture noise at phone size. Count each visible placement when estimating triangle load, then measure frame time on the busiest approach when possible. Separate unique meshes, placed copies and texture memory. Keep the intended silhouettes if simplifying hidden faces or shared geometry. Avoid relying on missing scenery to meet the budget.

## Verify and hand back

- Open each requested place afresh. For a model, insert it in a clean local place and state what the viewer must add. Inspect spawn, the start, every route and the return in Studio Play. Distinguish geometric checks, actual traversal and tests performed on a physical device.
- Compare the same cameras side by side at the original pixel scale. Check the intended phone framing during movement. Label evidence with the stage, direction, dimensions and measurement status. Keep clean frames for recording alongside the annotated views or a keyed shot list.
- Return the filled input, dimension sheet, editable files, exact filenames and opening instructions. Include checkpoints in the actual file format, captures and a brief list of fixes and limitations. If an engine test is unavailable, state which checks remain and how to repeat them. Report only completed tests.
- For a repeatable build, hand back the ordered area table, module and prop list, placement rules, palette, seeds and camera settings with the source. Hand Stud Map the approved stage, face dimensions, smooth exceptions and before views. For a revision, list what changed. Compare anchors and collision against the approved version before accepting the new pass.
