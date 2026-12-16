# Roblox maps and environment assets

Build the whole layout first. Get the creator’s approval, finish one area and review it in Studio before dressing the rest. Use the same editable place throughout.

**[Straight Course · Studio place, GLB and build notes](examples/straight-course/README.md)**

| A · Early layout | B · Spawn and Biome 1 |
| --- | --- |
| [![Early grayscale spawn, drop and six planned sections](examples/straight-course/screenshots/layout.jpg)](examples/straight-course/screenshots/layout.jpg) | [![Colored orchard, mill and market stands with later sections still gray](examples/straight-course/screenshots/orchard-spawn.jpg)](examples/straight-course/screenshots/orchard-spawn.jpg) |
| The first layout had six 80-stud sections and a 32-stud lane. | By the art review the approved layout had twelve 100-stud sections and a 40-stud lane. |

| C · All areas dressed | Stud Map · Same camera |
| --- | --- |
| [![Completed route from spawn before the stud finish](examples/straight-course/screenshots/before-spawn.jpg)](examples/straight-course/screenshots/before-spawn.jpg) | [![Matching view with square relief on the ground, walls and trees](examples/straight-course/screenshots/after-spawn.jpg)](examples/straight-course/screenshots/after-spawn.jpg) |

## Start with a skill or an attachment

**Local agent.** Clone the repository, open its root in your coding chat and point the agent to [skills/roblox-map-builder/SKILL.md](../skills/roblox-map-builder/SKILL.md). Keep `skills/`, `maps/` and `voxel/` together. The skill links to the production instructions and companion tools. You can also extract **Code → Download ZIP**.

```sh
git clone https://github.com/djafar1/Roblox-Asset-Toolkit.git
cd Roblox-Asset-Toolkit
```

**Attachments.** Download [01 · Map Builder](prompts/01-map-builder.md), attach it in chat and paste the [short input](prompts/01-map-builder-input.md). Fill in the description, place and any known dimensions. Leave `Auto` for choices the builder may make. Attach the companion files listed below as you reach each step. A chat without filesystem access needs the actual images or files. For live edits and Play checks, use an agent connected to Studio.

## Build in one Studio place

Use the messages below in order. Replace brackets with your own details. For the local route, start with “Read `skills/roblox-map-builder/SKILL.md` and follow its relative links.” If you switch chats, resend the place name or editable file, the last approved screenshots and camera settings, the approval itself and the items listed for your next step.

### A · Build the whole layout

**Provide** the place to edit or a name for a new local place, what players do, the full scope and any hard dimensions. Include a sketch or [reference views](references/README.md) if available.

```text
Use Map Builder in [place]. Players [activity]. Build the entire layout
in white, gray and black, including [sections, boundaries and main shapes].
Check it at player height, fix the layout now and save in this place.
Show an overview and a player view. Stop for my approval before adding art.
```

Check every intended connection and the tightest usable space. Try the activity in Play where available. Request changes while the whole map is still grayscale. Greybox and whitebox both belong to this pass. A separate whitebox file is optional.

**Pass to B** the approved area names and dimensions, gameplay anchors, clearances, camera positions, field of view and screenshots. Pick one area that shows the important decisions at player height.

### B · Finish one representative area

**Provide** your layout approval, the sample’s boundaries and visual references. With attachments, add [04 · Asset Reference Images](prompts/04-asset-reference-images.md) and [03 · Map Asset Generator](prompts/03-map-assets.md). Set `OUTPUT: Place` in 03 for Studio assembly. If a separate chat makes the images, bring the sheet and its object key back to the Studio agent.

```text
I approve the layout. In the same place, finish only [area].
Use Asset Reference Images for the look and Map Asset Generator to build
or select and place the props. Apply color, materials, textures and a landmark.
Leave other areas gray. Save and show the result in Studio for my approval.
```

Straight Course paired spawn with the orchard. The checker pattern and overhanging turf belonged to this step. The square-stud relief came later. A room, player plot, street corner or small patch of an island works just as well. If the entire map is one area, finish it here and go straight to Stud Map if requested.

**Pass to C** the approved views and reference sheets, asset IDs, sizes, pivots, colors, material settings and placement rules. Note what must stay clear and which parts of the sample must stay fixed.

### C · Finish the remaining areas

**Provide** your sample approval, the remaining area list and any theme or landmark requests. Reuse 01, 04 and 03 with the approved sample. A short list of destinations is enough if you want the agent to choose the art.

```text
I approve [sample]. Continue in the same place. Finish [remaining areas]
using the approved asset style, materials and placement rules. Give each
its own palette, scenery and landmark. Check the full playable space at
player height, fix issues and save screenshots before the square-stud pass.
```

Check transitions in both directions. Look for large props that block the view and stretches with no detail near the player. Walk under bridges and inspect their decks from above. Preserve the approved sample.

**Pass to Stud Map** the finished place, asset list, matched pre-finish views and a list of faces that need to stay smooth.

### Stud Map · Add the optional finish

**Provide** [02 · Stud Map](prompts/02-stud-map.md), the finished art, target surfaces, any close-up references and a desired center-to-center pitch or `Auto`.

```text
Use Stud Map in the same place. Add texture-based square studs to the
floors, walls and broad prop faces, including trees and buildings.
Keep openings and signs clear. Compare a seam close up and at player
height from the saved cameras. Save, reopen and check the result.
```

In Straight Course, four squares across a two-stud tile give **0.5 studs between centers**. With `Auto`, compare three spacings in the same light. Check adjoining faces, one rotated prop and the busiest gameplay view. Keep matching before and after frames at the same field of view and viewport size.

## Mark a measurement on a screenshot

[![Red lines on the original course layout indicate taller inner and outer walls](examples/straight-course/screenshots/measure.png)](examples/straight-course/screenshots/measure.png)

The red lines show where the creator wanted taller walls. To specify a dimension, draw a double-headed arrow on a copy of the screenshot. Put each tip on the exact edge you mean. Label the arrow with a number, **studs** and the source of the value. Keep the clean frame too.

```text
left inside wall  ←──── 40 studs · design target ────→  right inside wall

top of inner shelf  ↑
                    │  32 studs · measured in Studio
lower lane floor    ↓
```

- **Design target** means the size you want. The first request chose 32 studs for the lane. The creator later asked for more width. The final lane measures 40 studs between collision faces.
- **Measured** means verified in the editable place. Name the two surfaces and the method. The inner shelf top is 32 studs above the lower floor.
- **Estimated** means inferred from a calibrated image. Give the known span, plane and uncertainty. With no scale, describe proportions or choose a target. A red line alone gives direction.

## Pick a single tool

Use any prompt on its own for a smaller task. File numbers identify tools. A full build uses 01 for layout, 04 and 03 for art, then 02 for an optional finish.

| Workflow | Attach in chat | Paste and edit | Optional skill |
| --- | --- | --- | --- |
| Layout to finished world | [01 · Map Builder](prompts/01-map-builder.md) | [Input](prompts/01-map-builder-input.md) | [Map Builder](../skills/roblox-map-builder/SKILL.md) |
| Raised square surfaces | [02 · Stud Map](prompts/02-stud-map.md) | [Input](prompts/02-stud-map-input.md) | [Stud Map](../skills/roblox-stud-map/SKILL.md) |
| Matching sets for a map or plot | [03 · Map Asset Generator](prompts/03-map-assets.md) | [Input](prompts/03-map-assets-input.md) | [Map Assets](../skills/roblox-map-assets/SKILL.md) |
| Original concept images | [04 · Asset Reference Images](prompts/04-asset-reference-images.md) | [Input](prompts/04-asset-reference-images-input.md) | [Reference Images](../skills/roblox-asset-reference-images/SKILL.md) |
| One editable prop | [05 · Specific Map Asset](prompts/05-specific-map-asset.md) | [Input](prompts/05-specific-map-asset-input.md) | [Specific Map Asset](../skills/roblox-specific-map-asset/SKILL.md) |

### Examples for smaller tasks

**I only have a description.** Attach 04 to an image-capable chat and add the [tree sheet](style-references/08-orchard-trees.webp) as a style cue. Try “Generate six original props for a floating tea garden. Include a tea kiosk, a roofed bridge and a flowering shade tree. Place each separately on a clean sheet. Give me the position key outside the image.” For a plot, continue with “Show the same kit assembled on a 32 × 32 stud plot with a free entrance and room for an upgrade.”

**I need several areas.** Attach 03. Try “Plan a canal town, an ice harbor and a cave railway. Reuse railings and lantern sockets. Give each area a different landmark, two functional props, a tree or rock family and a transition to its neighbor.” Choose `OUTPUT: Plan`, `References`, `Build` or `Place`. Keep the approved object IDs throughout. For placement, identify the editable place and the area you want changed.

**I know the exact object.** Attach 05 and the [mill sheet](style-references/07-windmill-country.webp). Try “Build 07-A1 only. Keep the rotor separate and clear of the roof. Use square studs on broad faces without modeling each stud. Up to three mills will appear at once.” Give the builder a budget for one copy and for the busiest view.

[Studio objects and concept sheets](style-references/README.md) · [Image generation prompts](style-references/generation-prompts.md) · [Local reference folders](references/README.md)

## Bring a voxel prop into the map

1. Mark the footprint and maximum height during the layout pass. Leave space for the camera and the largest group that will pass beside it.
2. Select an approved view from [05-assets](references/05-assets/) or make a [reference sheet](../voxel/prompts/01-reference-image.md) with its [short input](../voxel/prompts/01-reference-image-input.md).
3. Attach that image with [Model generation](../voxel/prompts/02-model-generation.md). Put the footprint, height, base position and viewing distance in the [asset description](../voxel/prompts/02-model-generation-input.md). Choose a geometry budget that accounts for how many copies will be visible together.
4. Fit one copy in Studio. Check its base, orientation, collision and silhouette from the approach. During Stud Map, use [Stud textures](../voxel/prompts/05-stud-textures.md) and its [input](../voxel/prompts/05-stud-textures-input.md). Match the pitch to nearby surfaces and exclude already finished faces from a second overlay.

[All workflows](../README.md) · [Voxel assets](../voxel/README.md) · [Visual effects](../vfx/README.md) · [Sources and permissions](../THIRD_PARTY_NOTICES.md)
