# Roblox visual effects

Use your own approved model and animation. Decide where the effect begins, when it peaks and what the player should still see behind it.

| Goal | Attach | Paste and edit |
| --- | --- | --- |
| 03 · Set movement and contact timing | [Rigging and animation](../voxel/prompts/03-rigging-animation.md) | [Input](../voxel/prompts/03-rigging-animation-input.md) |
| 08 · Plan optional artwork before 04 | [VFX reference art](../voxel/prompts/08-vfx-reference-art.md) | [Input](../voxel/prompts/08-vfx-reference-art-input.md) |
| 04 · Build effects for Studio | [Visual effects](../voxel/prompts/04-visual-effects.md) | [Input](../voxel/prompts/04-visual-effects-input.md) |
| 05 · Add raised studs to a mesh | [Stud textures](../voxel/prompts/05-stud-textures.md) | [Input](../voxel/prompts/05-stud-textures-input.md) |

## From a reference to a preview

1. Supply the rig, frame rate and contact markers. If these are ready, go straight to 04.
2. For a visual target, use 08 in **Attack** mode for a nine-panel sequence or **Aura** for a single image. Label each image in `VFX_REFERENCES`, for example `aura.png = amber rim on the shell`.
3. With the stage 04 input, describe the attachment point and the moment to emphasize. Start at Medium. For a connected local Studio test, set `STUDIO_PREVIEW` to `MCP`. The default `Off` leaves the native preview for you to check.
4. Replay once close up and once from the gameplay camera. Interrupt the animation and start it again. Look for lingering particles, doubled sounds, lost attachments and effects that cover the route.

For floors, walls and props across a 3D world, use [Stud Map](../maps/prompts/02-stud-map.md) and its [short input](../maps/prompts/02-stud-map-input.md).

[All voxel prompts](../voxel/README.md) · [Sources and permissions](../THIRD_PARTY_NOTICES.md)
