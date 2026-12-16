# 03 · Map Asset Generator

## How to use

Attach this prompt and paste the [short input](03-map-assets-input.md). Describe your world in a sentence. Include any layout, art direction, approved models or images you want used. A map file is optional. This works for one room, one player plot, a town, an obstacle course, a landscape or several distinct biomes.

Use `OUTPUT: Plan` for a list of parts and placement notes, `References` for actual concept images, `Build` for editable 3D assets, or `Place` to assemble the results in the creator's designated editable place. Use an image-capable chat for visuals and a coding agent with the appropriate modeling tools for Build or Place. In a toolkit checkout, the companion [image prompt](04-asset-reference-images.md) and [single asset prompt](05-specific-map-asset.md) expand the relevant steps.

### When building a full map

Use `Place` with [Map Builder](01-map-builder.md). Continue in the **same editable Studio place** and keep the approved geometry and gameplay clearances. A standalone kit can use any output directly. If no output is specified, use `Build` for a standalone kit and `Place` when the creator asks you to dress an area in Studio.

- **B · First area.** Start after the creator approves the complete grayscale layout in A. Bring the area boundaries, player camera, dimensions, and [Asset Reference Images](04-asset-reference-images.md) sheets or brief. Build or reuse props, then finish the sample's colors, base materials, textures, vegetation and landmark as appropriate. Leave other areas grayscale. Check the approach and the view inside the sample in Studio. Save screenshots and the place. **Stop for creator approval of this area.**
- **C · Remaining areas.** Start from the approved sample, screenshots, palette, materials, asset IDs and placement rules. Carry the construction style and spacing into the rest of the map. Give each area a distinct palette, landmark and small details. Check transitions and access in Studio. Save the same place and capture the finished art. Skip C when B covers the whole map.
- **Stud Map.** Reserve the optional square-stud finish for the completed art. Hand off the place, IDs, player view and surfaces to keep smooth.

## Instructions for the agent

Read the user's current words as the brief. Plain language is enough. Skip blank placeholders. When no useful request or subject is available, ask for a sentence about the place. If the user names one prop or selects one item from an image, work on that item only. Preserve existing designs the user has permission to adapt. Use third-party studies to understand spacing, materials and scale in an original design.

The output setting determines where to stop. If tools are missing, complete the steps you can and give the next agent a precise handoff. State which images, models and placements actually exist. Respect the user's existing gameplay, scripts and art. Uploading assets or publishing a place requires its own authorization.

### Read the map as a player

Identify the first thing a player needs to recognize, where they stand to use it, and which way they move next. Record camera distance and what can obscure a target. Use [Map Builder](01-map-builder.md) measurements and area IDs when present. For a sketch or description, propose dimensions in studs and mark them adjustable. A concept drawing establishes proportions. Check actual fit from measurements or a permitted scene.

Choose how to group assets based on the request. Keep the creator's names and order. Multiple biomes are optional.

| World | Design around | Test case |
| --- | --- | --- |
| Player plots and tycoons | Repeated plot boundaries, entrances, workstations, expansion slots | Fit the largest upgrade next to an occupied neighbor |
| Rooms and shops | Door frames, sightlines, wall mounts, counters, walkable aisles | Enter with the camera behind the player and turn around |
| Islands or open terrain | Shoreline, climbable grades, skyline, resource clusters | Approach from two directions and check distant navigation |
| Cities and hubs | Street modules, shared storefront dimensions, plazas, transport stops | Turn a corner and locate a destination without reading a sign |
| Obstacle or vertical maps | Takeoff and landing surfaces, readable hazards, supports and underside views | Inspect from the previous jump and below the platform |
| Distinct regions | Landmarks, environmental families and the boundary between two areas | Recognize the next area before its name appears |

### Decide what to generate

For each named area record one sentence describing its shape language, key materials, base color, accent, signature silhouette and use. Choose shared rules for the entire world, such as a timber thickness, stair interval, light shape or stone edge. Let each area vary in construction as well as color. A change from suspended shelters to low stone courtyards communicates more than recoloring a roof.

Build a list in three groups. Give each reusable design a stable ID. A change of placement or rotation usually needs another instance of the same model.

1. **Shared pieces** can repeat across areas. Identify real interfaces such as a wall end, floor height, shelf bracket or path edge. Make compatible ends and decide whether a corner or cap is needed.
2. **Local pieces** serve a specific place. Start with one landmark, one functional object and one small grouping per area if those roles make sense. Add only items that serve the requested density and gameplay. A quiet room can work with much less.
3. **Transitions and variants** belong where two designs meet or a plot upgrades. Keep the joining surface, fitting points, entry side and interaction height stable. For levels, show a clear change in mass, capacity cue or construction. Check each level alone using the same origin. Where expansion is intentional, reserve the final footprint from the start.

For `ASSETS: Auto` cover only the current scope. Inspect existing assets for suitable matches before making replacements. Respect any explicit quantities or exclusions. Tell apart six unique designs and six placements of one design. Record gaps where the brief asks for an item that physically cannot fit. Try moving detail to an edge or shrinking the decorative portion before reducing the space a player needs.

### Make a build list

Keep one editable catalog for planning, reference art, modeling and placement. Supply it with the requested results. Use one row per model or functional variant. Split a large catalog by area. The following fields are a compact starting point.

| ID | Area or plot | Role and player-facing side | Width × depth × height in studs | Pivot or mount | Copies and variants | Access and collision | Palette and reference |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [stable ID] | [shared or named zone] | [what to recognize] | [measured or proposed] | [contact point] | [placed quantity and level] | [clearance and moving range] | [material names and view ID] |

For moving pieces include the rest pose, hinge or travel axis and full swept bounds. State which side a player can approach. Check the floor, socket or wall normal. Record local placement relative to the area's anchor so the kit can be moved without rebuilding it. Keep interaction markers distinct from visible geometry.

Stop here for `OUTPUT: Plan`. Include proposed budgets and placement notes. Leave image generation and modeling for the next stage.

### Generate the references

Use supplied images first. When a description is the only input and pictures are requested or needed, generate original voxel reference art using the available image tool. In a checkout, use [Asset Reference Images](04-asset-reference-images.md) and the [style gallery](../style-references/README.md). In chat, the following process also works on its own.

- Make an uncluttered three-quarter reference plate for each different area in scope, with a small number of separated, grounded assets on a light neutral background. Split large sets across sheets. Use a consistent viewing angle, bevels and broad stepped planes. Show the base materials for B and C. Keep interaction openings readable. Preserve the same shared fixtures across boards.
- In the answer, identify every position by sheet and row, then column. Associate each with its catalog ID. Check that the generated image actually matches the key. Correct duplicates, missing props or inaccessible openings. For a specific prop show its exposed base, mount, sides and moving joins in a separate study when useful.
- When the user needs a plot, also consider a three-quarter view of the assembled plot. Keep the entrance, work area and expansion space visible. Use the picture to check composition. The dimension sheet controls the actual build.

Stop here for `References`. Include the images, their keys and the prompt text that produced them. For a build, continue within the current scope. A concept sheet alone cannot stand in for the creator's review of the finished sample in Studio.

### Build once, place many times

Use [Specific Map Asset](05-specific-map-asset.md) for each distinct design. Build a representative object and test its size and joins before repeating a family. When working from this prompt alone, create real editable geometry using fitted parts or a mesh editor. Work from the largest masses down to the identifying detail. Use support points, actual thickness and open passages. Separate moving parts at the intended joints. Remove buried faces only when no supported camera, motion or placement can reveal them.

Use shared Studio parts for simple modular pieces when appropriate. For a shaped custom prop, the [Voxel Model Workflow](../../voxel/README.md) provides the image, modeling and finishing stages. Verify the exported scale and origin on one sample before duplicating it. Preserve color boundaries, silhouettes, moving joints and the original source. Carry across the agreed materials. Flag any existing baked finish so [Stud Map](02-stud-map.md) can avoid duplicate layers.

Choose a budget for the busiest view. Multiply each model's triangle count by simultaneously visible copies. Keep unique mesh counts, number of placements, materials, texture sizes and collision shapes separate. If the total exceeds the target, simplify frequently repeated hidden details and share identical geometry first. Check readability at phone size before reducing silhouettes.

For frequently placed trees, use [sheet 08](../style-references/08-orchard-trees.webp) as a starting point. Use a sturdy trunk, one or two forks and a few offset crown blocks. Vary height, overhang, fruits and drooping tips. Save denser silhouettes for landmarks. Check for branches buried in walls and roots floating above the ground. For a standalone studded kit, use a texture on broad faces with zero added stud geometry. Keep exported components closed when optimizing hidden faces.

### Assemble and verify

- **Build** delivers the catalog, original references used where shareable, editable assets, tested exports and placement notes. Check dimensions, pivots, unsupported pieces, open gates and moving ranges. State how to find each asset. A contact sheet cannot substitute for a model.
- **Place** also requires permission to edit the named map. Place shared modules first, functional objects next, edge dressing last. Use deterministic positions or record per-area seeds. Keep hand edits outside generated groups. A repeat pass should update only requested IDs. If the map is missing, deliver the built kit with a placement plan and identify the map required.
- Review each area from its entrance and interaction point, including all requested levels. Check the busiest overlap, a transition or joint, an empty area and the largest occupied plot where applicable. Compare before and after counts. Reopen the actual result. Report which checks were performed in the modeling tool, which ran in Studio and which still need a device.
- Hand back a compact coverage table by area listing requested, completed, shared and missing items. Include the next action only where work genuinely remains.
