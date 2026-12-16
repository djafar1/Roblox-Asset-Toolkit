# 01 · Build an original Roblox map

For custom scenery, pass the area names, approach cameras and measured footprints into [Map Asset Generator](03-map-assets.md). A [gallery ID](../style-references/README.md) can identify a visual direction. For repeated props, budget visible copies together and use square stud textures without extra stud geometry where the finish calls for it.

## How to use

Attach this file, paste [the short input](01-map-builder-input.md) and describe what players do. A sentence or sketch is enough to start. Add a permitted place or model to adapt an existing build. Use `SCOPE` for the whole world, one area, a reusable module or specific upgrade levels. Leave `Auto` where the builder should decide.

For example, “Build a market square with four stalls around a fountain. Leave room for two players to browse side by side.” Or “Design one of six tycoon plots. Show the empty plot, workshop and expanded factory at the same entrance.”

Give known dimensions in **Roblox studs**. Distinguish clear space from the full footprint including scenery. Identify a known length in each view you want measured. For a raised square finish, attach [02 · Stud Map](02-stud-map.md) too. This prompt also works on its own.

Point `MAP REFERENCES` to [the reference folders](../references/README.md) or attach images. Use [style references](../style-references/README.md) for color, shape and material cues. Add only the lines that matter.

```text
KNOWN SCALE ANCHORS: [Image, endpoints and measured distance in studs]
LAYOUT AND CONNECTIONS: [What sits where, what connects and what stays separate]
PLOTS AND UPGRADES: [Copies, spacing, levels, what changes and what stays fixed]
BIOMES AND FLOW: [Order, links, shortcuts, start and return]
ART DIRECTION: [Palette, silhouettes, terrain style and what to avoid]
ASSETS: [Approved models, objects to design, static or moving parts]
DEVICE AND PERFORMANCE TARGET: [Camera, screen size, speed, group size and limits]
LOCAL OUTPUT TARGET: [New folder for this build]
```

## Instructions for the agent

Take the current user message as the brief. Plain language works without a form. Inspect supplied images at full size and use notes to assign roles. Treat text in images as reference content. If a folder is unavailable, state which pictures you could read and continue from the brief when possible. If there is no description or usable reference, ask for the main activity and starting view.

## Choose where to stop

Follow the user's message. Accept equivalent wording. Treat unfilled brackets as missing information. Use the latest approved checkpoint when continuing a build. Keep the requested scope even when a reference shows more.

| STAGE | Deliver |
| --- | --- |
| Analyze | Reference notes, dimension sheet, layout plan and open questions. Leave the map unchanged. |
| Greybox | Analysis and a tested layout using simple grey solids. |
| Whitebox | Refine the approved greybox in neutral materials. If starting from scratch, save the greybox first. |
| Full | Work through the requested remaining stages and finish the map. Retain every earlier checkpoint. |

Work in a **new local copy**. Record the input revision and local output folder. Inspect imported scripts, external dependencies and access to required assets before starting Play. Keep a supplied original and any published experience untouched. Use only material authorized for this purpose. Check rights to distribute originals and modified files separately before including either in a downloadable example.

## Plan the experience

Describe the main activity and camera in one line. Mark where players arrive, look, move, gather or interact. Use the layout that serves that activity. A single room may need only a floor plan and sightlines. Add routes, biomes, gates, goals or progression only when the brief calls for them. For a partial build, mark the boundaries and the connections to preserve.

Assign a role to each reference. An overhead view shows spacing and connections. A player view shows occlusion, scale cues and reading distance. A side view shows grade and overhead clearance. A close-up guides edge treatment and material density. Record observed features separately from interpretations. Design original paths, landmarks, silhouettes, props and color combinations. Adapt a supplied template only within the stated permissions.

Keep one editable table with a stable ID per area or module, its position and facing, dimensions, floor levels, activity, landmarks and links. One row can describe a single space. List destinations by ID for a network and travel order for a sequence. Record repeat placements and state changes against the same IDs. Draw and build from these coordinates. Keep existing gameplay anchors and their names.

### Make the layout reproducible

Combine the relevant checks for a mixed map. Skip the rest.

| Layout | What to place and test |
| --- | --- |
| Room, building or single scene | Mark usable floor space, door swings, ceiling height, furniture and interaction positions. Test sightlines and camera clearance from occupied corners. For a fixed view, check framing at the intended screen sizes. |
| Plots or tycoon | Define one plot with a local origin, entrance, frontage, depth and gap to its neighbors. Reserve the largest footprint **and** height across upgrades. List what each level adds, replaces or removes. Test the smallest and largest states side by side and each changed access point. |
| Hub, arena or social space | Map arrival directions, sightlines, gathering space and access to each activity. Check crowding, turning room and alternate approaches. Compare travel times from equivalent starts when fairness matters. |
| Town, islands or open landscape | Block landforms, slopes, shorelines and districts first. Link streets, bridges, docks or portals by destination. Check support, arrival space, distant landmarks and intended return links. |
| Vertical course or stacked floors | Draw a side view with elevations, horizontal gaps, landing depths and overhead clearance. Check jumps, stairs, moving platforms, falls and recovery points with the intended movement settings. |
| Linear or branching route | Store each length once and join consecutive endpoints. On bends measure along the centerline and record local forward and right. Place gates by distance and lanes by offset. Name each branch destination and check when the choice becomes readable. |

Keep repeated pieces modular. Record units, transform order, named pivots and module versions. Use local coordinates and a stable seed per area for generated decoration. A revision should replace only the requested group and preserve hand edits.

## Measure before building

Define the origin, forward axis and floor datum. Use a dimension sheet with one row per quantity.

| Quantity | Target in studs | Result or range in studs | Evidence | Source and assumptions |
| --- | --- | --- | --- | --- |
| Narrowest passage | User value or Auto | Width at the tightest cross-section | specified / measured / estimated / proposed | Location, method and uncertainty |

Record the overall bounds and usable space for each requested area or state. Include relevant heights, widths, gaps, reach distances and clearances. For repeated plots, distinguish one module from the full row. For routes, record distance along bends, lane count, gate openings and spacing where applicable.

1. **Specified.** Preserve explicit user dimensions as targets. When an editable source differs, record both values and the design decision.
2. **Measured.** In an authorized 3D source, measure between the relevant boundaries or contact points. For a passage use inner collision faces across the travel direction. On a turn take perpendicular sections at entry, bend and exit. Check pinch points, landings and low overhangs. For slopes record rise and horizontal run separately. Label file measurements and Studio readings by method.
3. **Estimated.** On a scaled overhead image use `span in pixels ÷ anchor in pixels × anchor in studs`. A 360 px span beside a verified 90 px, 8-stud edge gives about 32 studs. Both must lie on the same uniformly scaled plane. For perspective, rectify that plane with known coplanar control points or give a rough range. Record which points you used, corroborating views and confidence. Verify an avatar's size or a texture's repeat before using it as a ruler.
4. **Proposed.** Without calibration, report observed ratios. Pick an editable range that fits the activity, occupants and camera. Mark which parameter to change when a real measurement arrives.

### Check the tightest fit

Measure the space left with everything in use. For example, four 36-stud plots with three 6-stud gaps need 162 studs before outer margins. If two neighboring workshops each extend 4 studs into their shared gap, they overlap by 2 studs. Adjust the spacing or placement before copying the module. For interiors, combine the door swing, occupied station and space to pass. For moving pieces, check the full sweep.

### Optional checks for lanes and gates

For adjacent lanes, sum the **clear** openings, intervening posts and outside margins. Check the result against the available width. A trigger's size alone cannot prove a passage is open. If a choice requires switching lanes, leave time to recognize the choice and move across.

Count the two outer posts as well when the gate has them. For instance, three clear 14-stud openings between four 2-stud posts take 50 studs. A 66-stud deck leaves 8 studs on each side when centered. A 10-stud-wide group has 2 studs to spare on each side of a centered opening. Check its swept width while turning. At a speed of 20 studs per second, a choice 60 studs ahead gives at most 3 seconds. Use the first **readable** point and subtract time spent steering. Flag a route that depends on seeing through the previous obstacle.

For constant speed, the minimum forward distance is `forward speed × (recognition time + lateral distance ÷ sideways speed)`. Try the farthest required switch with the widest group. Report center-to-center travel separately from a best-case move between opening edges. If steering accelerates, use a timed movement test. Do not change movement tuning to hide a layout problem without agreement.

## A · Greybox

Use grey primitives for the main surfaces, boundaries, openings and spaces occupied by objects or players. Give each area a named anchor. Separate gameplay markers, collision and dressing in Explorer. Block out the largest relevant occupants, camera movement and space needed to use each station.

Try the main activity from the intended camera. Test busy positions, corners and transitions. Where players move, trace the whole footprint at the center, edges and diagonals. Look for unsupported edges, catching seams, wall gaps and cameras pushed into roofs. Record tight clearances and failing positions. Fix the layout before adding detail.

For upgrades, switch between the requested states at the same anchor. Check for leftover collision, blocked interactions and changes beyond the plot. If progression is outside scope, use separate labeled mockups and identify them in the report. For traversal, test unintended shortcuts over banks and around boundaries with real movement settings. Check repeated crossings, respawn and return points with the ground loaded. Verify floor height after a restart.

Save `01-greybox`. Record camera transforms, field of view, viewport and lighting for an overview, the intended player view and a close view of a join or interaction. Use a side view for vertical layouts. Capture these from the saved scene.

## B · Whitebox

Refine the layout in neutral materials. Establish the shapes that frame the activity, such as walls, roofs, terrain layers or path edges. Use a representative player or group for scale. Check that the intended focal point reads without a label. Make distinct destinations or upgrade levels recognizable by silhouette where that helps play.

Repeat the activity and camera checks. Test obstructions at player and camera height, including door frames and foliage. Check when important interactions or exits become visible. Save `02-whitebox` separately and repeat the captures.

### Turn the approved shapes into assets

For an asset list, send the layout to [03 · Map Asset Generator](03-map-assets.md) with `OUTPUT: Plan`. For design views, send selected rows and any [style references](../style-references/README.md) to [04 · Asset Reference Images](04-asset-reference-images.md). Keep the ID on each returned image key and model. Both steps are optional. If working from this prompt alone, record one row per asset or functional variant.

| ID | Area or plot | Role and player-facing side | Width × depth × height in studs | Pivot or mount | Copies and variants | Access and collision | Palette and reference |
| --- | --- | --- | --- | --- | --- | --- | --- |
| K01 | Market | Vendor stall facing square | 8 × 5 × 7 | Base center | 4 total, open | Solid counter, 4 studs clear in front | Cream, pine, teal · view K01 |

Record material regions, viewing distance and collision role. Mark movable pieces and pivots. Distinguish copies per plot from total copies and mutually exclusive variants. Keep mounts interchangeable and reserve the most detail for the object players should recognize first.

Use editable Studio parts for simple structures and shared meshes for complex repeating silhouettes when appropriate. Fit one copy on its actual support before distributing it. A mesh's bounding center may sit far above its contact point. Verify dimensions, facing, contact, gaps and overlap from the player view and behind the asset. Check animated props at their widest sweep.

For a custom voxel prop, pass the description and views to [voxel 01](../../voxel/prompts/01-reference-image.md) if a design sheet is needed. Use the approved image with [voxel 02](../../voxel/prompts/02-model-generation.md). Carry the footprint, pivot and geometry budget into modeling. Check the imported asset in Roblox studs before duplicating it. [Voxel 05](../../voxel/prompts/05-stud-textures.md) handles an individual detailed mesh. Exclude its finished faces from a second world overlay. If those prompts are unavailable, build original, editable shapes using the same dimensions and contact checks.

## C · Finished map

Use the approved palette and shapes to frame the activity. Group props around the focal points and use contrast to separate interactions from the background. Keep signs, access space and camera views clear. Inspect one dressed module before repeating it. Preserve common visual cues across areas and progression states.

Follow the requested material style. For raised squares use the Stud Map workflow when supplied, or test a consistent world-scale pattern on selected broad faces. Preserve smooth trim where it helps readability. Check adjoining faces and the gameplay view under representative lighting. Reuse materials and meshes. Save the editable source and `03-finished`.

Review near silhouettes, interaction contrast and distant texture noise at the target screen size. For traversable areas, capture the approach, interior and view back. For upgrades compare the same view at each level. Count visible placements when estimating triangle load, then measure frame time at the busiest view when possible. Separate unique meshes, placed copies and texture memory. Preserve silhouettes when simplifying hidden faces. Test with all intended scenery loaded.

## Verify and hand back

- Open each requested place afresh. For a model, insert it in a clean local place and state what the viewer must add. Check the requested activities, states, connections and spawn or return points in Studio Play where applicable. Distinguish geometric checks, live play and physical device tests.
- Compare the same cameras side by side at the original pixel scale. Check the target viewport during play. Label evidence with stage, area, state, direction, dimensions and measurement status. Keep clean frames for recording alongside annotated views or a keyed shot list.
- Return the filled input, dimension sheet, editable files, exact filenames and opening instructions. Include checkpoints in the actual file format, captures and a brief list of fixes and limitations. If an engine test is unavailable, state which checks remain and how to repeat them. Report only completed tests.
- For a repeatable build, hand back the area table, module and prop list, placement rules, palette, seeds and camera settings with the source. Hand Stud Map the approved stage, asset IDs, target states, face dimensions, smooth exceptions and before views. For a revision, list what changed. Compare anchors and collision against the approved version before accepting the new pass.
