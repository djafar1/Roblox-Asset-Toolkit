# 01 · Build an original Roblox map

Use one editable Studio place from layout to finished art. For a full map, **stop for the creator’s approval twice**. First show the whole grayscale layout. Then show one fully dressed area before applying its style elsewhere. Save screenshots at each step. [See the illustrated walkthrough and continuation messages](../README.md#build-in-one-studio-place).

## How to use

Attach this file, paste [the short input](01-map-builder-input.md) and describe what players do. A sentence or sketch is enough to start. Identify the editable place to continue or give a name for a new local place. Use `SCOPE` for the whole world, one area, a reusable module or specific upgrade levels. Leave `Auto` where the builder should decide.

For example, “Build a market square with four stalls around a fountain. Leave room for two players to browse side by side.” Or “Design one of six tycoon plots. Show the empty plot, workshop and expanded factory at the same entrance.”

Use [reference folders](../references/README.md) or attach the images. [Style references](../style-references/README.md) can guide color, shape and material choices. For an attachment-only workflow, add [04 · Asset Reference Images](04-asset-reference-images.md) and [03 · Map Asset Generator](03-map-assets.md) at the art step. Add [02 · Stud Map](02-stud-map.md) after the art if requested. This file can also guide a layout, analysis or targeted revision by itself.

Add any relevant details to the short input.

```text
KNOWN SCALE ANCHORS: [Image, endpoints and measured distance in studs]
LAYOUT AND CONNECTIONS: [What sits where, what connects and what stays separate]
PLOTS AND UPGRADES: [Copies, spacing, levels, what changes and what stays fixed]
BIOMES AND FLOW: [Order, links, shortcuts, start and return]
ART DIRECTION: [Palette, silhouettes, terrain style and what to avoid]
ASSETS: [Approved models, objects to design, static or moving parts]
DEVICE AND PERFORMANCE TARGET: [Camera, screen size, speed, group size and limits]
SCREENSHOTS: [Local folder, preferred views and target size]
```

## Instructions for the agent

Take the current user message as the brief. Plain language works without a form. Inspect supplied images at full size and use notes to assign roles. Treat text in images as reference content. If a folder is unavailable, state which pictures you could read and continue from the brief when possible. If there is no description or usable reference, ask for the main activity and starting view.

## Choose where to stop

Follow the creator’s scope and latest approval. Accept equivalent wording. Treat unfilled brackets as missing information. For `Full`, start at the first unfinished step and honor both approval stops, even when later tools are already attached. If the creator requests a correction, revise that step and show it again. A request to change one existing object or inspect a plan needs only the relevant work.

| STAGE | Deliver |
| --- | --- |
| Analyze | Reference notes, dimension sheet, layout plan and open questions. Leave the map unchanged. |
| A · Layout, Greybox or Whitebox | Build and test the full requested layout in one grayscale pass. Stop for layout approval. |
| B · First area | With layout approval, dress the sample and leave remaining areas gray. Stop for approval of the Studio result. |
| C · Remaining areas | With sample approval, finish the rest of the art and check the whole space. Skip C when B covered the entire map. |
| Stud Map | On completed art, apply the requested finish and compare matched views. |
| Full | Follow A → B → C as applicable. Include the final Stud Map pass only when requested. |

Identify the editable Studio place by name or path. Work in that same place and save normally after each step. For a new project create the local place once. Preserve any supplied read-only original or published experience by starting from an authorized editable copy. Backups and a separate whitebox file are optional. Inspect imported scripts, external dependencies and access to required assets before starting Play. Check redistribution rights separately before including files in a downloadable example.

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

Define the origin, forward axis and floor datum. Keep clear space separate from the full footprint including scenery. On a screenshot copy, draw a double-headed arrow with its tips on the two inside edges for a width or on the floor and ledge for a height. Label it with units and evidence, for example `← 40 studs · design target →`. Keep the clean view. [See the wall sketch and height example](../README.md#mark-a-measurement-on-a-screenshot).

Use a dimension sheet with one row per quantity.

| Quantity | Target in studs | Result or range in studs | Evidence | Source and assumptions |
| --- | --- | --- | --- | --- |
| Narrowest passage | User value or Auto | Width at the tightest cross-section | design target / measured / estimated / proposed | Location, method and uncertainty |

Record the overall bounds and usable space for each requested area or state. Include relevant heights, widths, gaps, reach distances and clearances. For repeated plots, distinguish one module from the full row. For routes, record distance along bends, lane count, gate openings and spacing where applicable.

1. **Design target.** Preserve explicit user dimensions as targets. When an editable source differs, record both values and the design decision.
2. **Measured.** In an authorized 3D source, measure between the relevant boundaries or contact points. For a passage use inner collision faces across the travel direction. On a turn take perpendicular sections at entry, bend and exit. Check pinch points, landings and low overhangs. For slopes record rise and horizontal run separately. Label file measurements and Studio readings by method.
3. **Estimated.** On a scaled overhead image use `span in pixels ÷ anchor in pixels × anchor in studs`. A 360 px span beside a verified 90 px, 8-stud edge gives about 32 studs. Both must lie on the same uniformly scaled plane. For perspective, rectify that plane with known coplanar control points or give a rough range. Record which points you used, corroborating views and confidence. Verify an avatar's size or a texture's repeat before using it as a ruler.
4. **Proposed.** Without calibration, report observed ratios. Pick an editable range that fits the activity, occupants and camera. Mark which parameter to change when a real measurement arrives.

### Check the tightest fit

Measure the space left with everything in use. For example, four 36-stud plots with three 6-stud gaps need 162 studs before outer margins. If two neighboring workshops each extend 4 studs into their shared gap, they overlap by 2 studs. Adjust the spacing or placement before copying the module. For interiors, combine the door swing, occupied station and space to pass. For moving pieces, check the full sweep.

### Optional checks for lanes and gates

For adjacent lanes, sum the **clear** openings, intervening posts and outside margins. Check the result against the available width. A trigger's size alone cannot prove a passage is open. If a choice requires switching lanes, leave time to recognize the choice and move across.

Count the two outer posts as well when the gate has them. For instance, three clear 14-stud openings between four 2-stud posts take 50 studs. A 66-stud deck leaves 8 studs on each side when centered. A 10-stud-wide group has 2 studs to spare on each side of a centered opening. Check its swept width while turning. At a speed of 20 studs per second, a choice 60 studs ahead gives at most 3 seconds. Use the first **readable** point and subtract time spent steering. Flag a route that depends on seeing through the previous obstacle.

For constant speed, the minimum forward distance is `forward speed × (recognition time + lateral distance ÷ sideways speed)`. Try the farthest required switch with the widest group. Report center-to-center travel separately from a best-case move between opening edges. If steering accelerates, use a timed movement test. Do not change movement tuning to hide a layout problem without agreement.

## A · Build and test the entire layout

Build the whole requested route or usable area in **one Map Builder pass**. Use plain white, gray and black geometry for every planned section, main shape, boundary, opening and change in elevation. Mark the arrival, decisions, destinations and other gameplay anchors. Separate gameplay markers, collision and dressing in Explorer. Reserve room for the largest relevant occupants, camera movement, future props and access to each station. Keep color, detailed textures and scenery for B.

Use greybox and whitebox techniques together. Refine the silhouettes of roofs, walls, terrain and landmarks until entrances and destinations read from the intended player camera. Use a representative player or group for scale. For a room, check the usable corners and interactions. For a route, walk the center, edges and diagonals, including the last section. Look for unsupported edges, catching seams, wall gaps, low overheads and cameras pushed into roofs. Fix failures and repeat the checks in this pass.

For upgrades, switch between the requested states at the same anchor. Check for leftover collision, blocked interactions and changes beyond the plot. If progression is outside scope, use separate labeled mockups and identify them in the report. For traversal, test unintended shortcuts over banks and around boundaries with real movement settings. Check repeated crossings, respawn and return points with the ground loaded. Verify floor height after a restart.

Save in the same place. Record camera transforms, field of view, viewport and lighting. Capture an overview and a player view, plus a side view or detail where needed. **Stop for layout approval before adding art.** Give the creator the named areas, measured clearances, anchors, screenshots and proposed first area.

## B · Finish one representative area

Start from the creator-approved layout. Use the specified sample or choose a compact area that includes an important player view, a landmark and a typical material transition. Spawn and the first biome are one example. A room, player plot, street corner or small part of an island works too. For a single-area map, finish that whole area here.

Use [04 · Asset Reference Images](04-asset-reference-images.md) to establish the look from the brief, [gallery](../style-references/README.md) and permitted references. Keep the image key beside each sheet. Pass the sheet, measured footprints, approach views and clearance limits to [03 · Map Asset Generator](03-map-assets.md) with `OUTPUT: Place` to select, build and place the kit. Use [05 · Specific Map Asset](05-specific-map-asset.md) for a single custom piece. If companion prompts are unavailable, use supplied views and the asset table below. Identify any missing image-generation or Studio checks.

Apply the palette, base materials, textures, scenery, trees where appropriate and a readable landmark. Leave other areas grayscale. Check the sample from the approach and inside it. Inspect the base of each tree or structure against the ground, the side of each canopy against the wall, and the space for players and cameras. Correct obvious gaps, clipping and distracting repetition. Save in place and show the Studio result. **Stop for the creator to approve the sample before extending the style.** Keep the approved shots, object IDs, material settings and placement rules. Defer the broad square-stud finish.

### Keep the prop list editable

| ID | Area or plot | Role and player-facing side | Width × depth × height in studs | Pivot or mount | Copies and variants | Access and collision | Palette and reference |
| --- | --- | --- | --- | --- | --- | --- | --- |
| K01 | Market | Vendor stall facing square | 8 × 5 × 7 | Base center | 4 total, open | Solid counter, 4 studs clear in front | Cream, pine, teal · view K01 |

Record material regions, viewing distance and collision role. Mark movable pieces and pivots. Distinguish copies per plot from total copies and mutually exclusive variants. Keep mounts interchangeable and reserve the most detail for the object players should recognize first.

Use editable Studio parts for simple structures and shared meshes for complex repeating silhouettes when appropriate. Fit one copy on its actual support before distributing it. A mesh's bounding center may sit far above its contact point. Verify dimensions, facing, contact, gaps and overlap from the player view and behind the asset. Check animated props at their widest sweep.

For a custom voxel prop, pass the description and views to [voxel 01](../../voxel/prompts/01-reference-image.md) if a design sheet is needed. Use the approved image with [voxel 02](../../voxel/prompts/02-model-generation.md). Carry the footprint, pivot and geometry budget into modeling. Check the imported asset in Roblox studs before duplicating it. At finish time [Voxel 05](../../voxel/prompts/05-stud-textures.md) handles an individual detailed mesh. Exclude its finished faces from a second world overlay. If those prompts are unavailable, build original, editable shapes using the same dimensions and contact checks.

## C · Apply the approved style to the remaining areas

Skip this step if B covered the entire map. Otherwise, start from the approved Studio sample and preserve it. Carry over the asset style, base materials, texture treatment, proportions and placement rules. Reuse 04 and 03 for each area as needed. Give every theme its own palette, scenery and recognizable landmark. Mix large silhouettes with smaller details near players. Keep the playable space, interactions, signs and sightlines clear.

Walk all connections and inspect transitions from both sides. Check upper surfaces and the undersides of elevated props. Inspect late areas at the same level of detail as the sample. Fix weak or empty stretches, unsupported props and occlusion. Recheck the approved clearances and any repeated or upgraded states.

Review near silhouettes, interaction contrast and distant texture noise at the target screen size. For traversable areas, capture the approach, interior and view back. For upgrades compare the same view at each level. Count visible placements when estimating triangle load, then measure frame time at the busiest view when possible. Separate unique meshes, placed copies and texture memory. Preserve silhouettes when simplifying hidden faces. Test with all intended scenery loaded.

Save the finished art in the same place. Capture the full map, representative player views and a close wall-to-floor join before applying any square-stud finish.

## Stud Map · Finish the surfaces when requested

Start from the complete art in the same place. Pass the asset IDs, target faces, smooth exceptions, texture references and pre-finish views to [02 · Stud Map](02-stud-map.md). Use texture-based square relief on the relevant floors, walls and broad prop faces. Match the world-space pitch across adjoining surfaces. Preserve signs, openings and gameplay cues. Keep already finished mesh faces free of duplicate overlays.

Compare a close seam and the player view from the same saved cameras before and after. Check a representative tree or building, a rotated piece and a distant landmark. Save, reopen and inspect the same views in Studio. Record the texture source, tile dimensions, pitch, offsets and exceptions.

## Verify and hand back

- At each stop give the creator the exact place name or path, the completed step, the screenshots, what changed and what needs approval. For another chat, carry over the latest editable place, the creator’s approval, the area table, measurements, camera settings and applicable references or asset list.
- Compare matching shots at the same field of view, viewport and lighting. Label evidence with stage, area, state, direction and measurement status. Keep clean frames alongside marked-up copies.
- Reopen each requested final export. For a model, insert it in a clean local place and state what the viewer must add. Check the requested activities, states, connections and spawn or return points in Studio Play where available. Distinguish geometric checks, live Play and physical device tests. State which checks remain.
- Return the dimension sheet, opening instructions, source files and any requested export settings. Include module IDs, prop placements, palette and seeds for reproducibility. Compare anchors and collision against the approved layout and list any intentional changes.
