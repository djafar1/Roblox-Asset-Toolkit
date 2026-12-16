# Roblox maps and environment assets

Start from a sentence, a sketch, a [picture in the gallery](style-references/README.md) or an existing map. Pick one step or connect several. Use your own area names and choose the scale for a single interior, a stack of platforms, a neighborhood, an island or a world with multiple biomes.

| Workflow | Attach in chat | Paste and edit | Optional skill |
| --- | --- | --- | --- |
| Layout to finished world | [01 · Map Builder](prompts/01-map-builder.md) | [Input](prompts/01-map-builder-input.md) | [Map Builder](../skills/roblox-map-builder/SKILL.md) |
| Raised square surfaces | [02 · Stud Map](prompts/02-stud-map.md) | [Input](prompts/02-stud-map-input.md) | [Stud Map](../skills/roblox-stud-map/SKILL.md) |
| Matching sets for a map or plot | [03 · Map Asset Generator](prompts/03-map-assets.md) | [Input](prompts/03-map-assets-input.md) | [Map Assets](../skills/roblox-map-assets/SKILL.md) |
| Original concept images | [04 · Asset Reference Images](prompts/04-asset-reference-images.md) | [Input](prompts/04-asset-reference-images-input.md) | [Reference Images](../skills/roblox-asset-reference-images/SKILL.md) |
| One editable prop | [05 · Specific Map Asset](prompts/05-specific-map-asset.md) | [Input](prompts/05-specific-map-asset-input.md) | [Map Assets](../skills/roblox-map-assets/SKILL.md) |

## Pick a starting point

**I only have a description.** Attach 04 to an image-capable chat and add the [tree sheet](style-references/08-orchard-trees.webp) as a style cue. Try “Generate six original props for a floating tea garden. Include a tea kiosk, a roofed bridge and a flowering shade tree. Place each separately on a clean sheet. Give me the position key outside the image.” For a plot, continue with “Show the same kit assembled on a 32 × 32 stud plot with a free entrance and room for an upgrade.”

**I need several areas.** Attach 03. Try “Plan a canal town, an ice harbor and a cave railway. Reuse railings and lantern sockets. Give each area a different landmark, two functional props, a tree or rock family and a transition to its neighbor.” Choose `OUTPUT: Plan`, `References`, `Build` or `Place`. Keep the approved object IDs throughout. Placement needs a permitted map copy.

**I know the exact object.** Attach 05 and the [mill sheet](style-references/07-windmill-country.webp). Try “Build 07-A1 only. Keep the rotor separate and clear of the roof. Use square studs on broad faces without modeling each stud. Up to three mills will appear at once.” Give the builder a budget for one copy and for the busiest view.

[Studio objects and concept sheets](style-references/README.md) · [Image generation prompts](style-references/generation-prompts.md) · [Local reference folders](references/README.md)

## Give the builder a route

In `MAP DESCRIPTION`, describe the journey from spawn through the first decision to the destination and return. Say whether a player, vehicle or group must fit. Use `MAP REFERENCES` to identify each view, or start with words alone. The [reference folder guide](references/README.md) shows where to keep your images locally.

Use `MEASUREMENTS IN STUDS` for known dimensions. Distinguish the full width of the scene from the clear distance between the nearest obstacles. Mark a known span on a plan if you want the builder to estimate other distances. Without a scale, request proportions and proposed dimensions. Supply an `EXISTING MAP` only if you have permission to adapt it.

For a complete pass, attach 01 and 02 together and include 03 for custom props. Paste the Map Builder input and add “Use Stud Map on the approved layout. Keep the same camera positions. Give me the editable map, the placement rules for the props and the texture settings for each surface.” To resume later, pass the saved area table, the latest approved map and your new pictures to the next chat.

For a visual study, see [Snipe For Animals by Marde Studios on Roblox](https://www.roblox.com/games/134649509355224/Snipe-For-Animals). From a player's viewpoint, what draws your eye down the route? Which landmarks stay visible while you move? Use those observations to design your own layout and silhouettes.

## Choose a stopping point

Set `STAGE` to the last step you want. Keep each build in its own local copy. Save the camera position, field of view and viewport size so you can compare changes fairly.

| Stage | What to review before continuing |
| --- | --- |
| `Analyze` | Read the route plan and dimension sheet. Check which values were measured, estimated or proposed. |
| `Greybox` | Walk the center, edges and turns in Studio. Check the narrowest opening, transitions and return path. |
| `Whitebox` | Check the skyline and landmarks in neutral materials. Can you spot the next destination before reading a sign? |
| `Full` | Compare color, props, route visibility and material detail at player height. Reopen the result and repeat the walk. |

## Bring a voxel prop into the map

1. Mark the footprint and maximum height in the whitebox. Leave space for the camera and the largest group that will pass beside it.
2. Select an approved view from [05-assets](references/05-assets/) or make a [reference sheet](../voxel/prompts/01-reference-image.md) with its [short input](../voxel/prompts/01-reference-image-input.md).
3. Attach that image with [Model generation](../voxel/prompts/02-model-generation.md). Put the footprint, height, base position and viewing distance in the [asset description](../voxel/prompts/02-model-generation-input.md). Choose a geometry budget that accounts for how many copies will be visible together.
4. Fit one copy in Studio. Check its base, orientation, collision and silhouette from the approach. For a textured mesh, use [Stud textures](../voxel/prompts/05-stud-textures.md) and its [input](../voxel/prompts/05-stud-textures-input.md). Check the pitch against nearby surfaces before repeating the prop.

## Finish connected surfaces

Give Stud Map the approved `MAP`, any `STUD REFERENCES` and the desired `PITCH IN STUDS`. Pitch is the distance from one square's center to the next. If a texture contains four squares across and the target pitch is 1.5 studs, the tile spans **6 studs**. With `Auto`, compare three densities from the same camera.

Try one floor seam, a wall corner and a broad prop in sun and shade. Check both a close view and a phone-sized running view. Keep signs and interaction cues readable. Reopen the saved map and walk the same path again. Record any checks you still need to run on a real device.

[All workflows](../README.md) · [Voxel assets](../voxel/README.md) · [Visual effects](../vfx/README.md) · [Sources and permissions](../THIRD_PARTY_NOTICES.md)
