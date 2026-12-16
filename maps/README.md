# Map Builder and Stud Map

Start with **Map Builder** if you need to decide where players move, what they see and how much space they have. Start with **Stud Map** if the layout already works and you want to finish its surfaces.

| Workflow | Attach in chat | Paste and edit | Optional skill |
| --- | --- | --- | --- |
| Layout to finished world | [01 · Map Builder](prompts/01-map-builder.md) | [Input](prompts/01-map-builder-input.md) | [Map Builder](../skills/roblox-map-builder/SKILL.md) |
| Raised square surfaces | [02 · Stud Map](prompts/02-stud-map.md) | [Input](prompts/02-stud-map-input.md) | [Stud Map](../skills/roblox-stud-map/SKILL.md) |

## Give the builder a route

In `MAP DESCRIPTION`, describe the journey from spawn through the first decision to the destination and return. Say whether a player, vehicle or group must fit. Use `MAP REFERENCES` to identify each view, or start with words alone. The [reference folder guide](references/README.md) shows where to keep your images locally.

Use `MEASUREMENTS IN STUDS` for known dimensions. Distinguish the full width of the scene from the clear distance between the nearest obstacles. Mark a known span on a plan if you want the builder to estimate other distances. Without a scale, request proportions and proposed dimensions. Supply an `EXISTING MAP` only if you have permission to adapt it.

For a complete pass, attach both production prompts together. Paste the Map Builder input and add “Use Stud Map on the approved layout. Keep the same camera positions. Give me the editable map, the placement rules for the props and the texture settings for each surface.” To resume later, pass the saved area table, the latest approved map and your new pictures to the next chat.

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
