# Roblox Asset Toolkit

Build an original map, shape its props in Blender and check the result in Roblox Studio. Each step has a **production prompt** to attach and a **short input** to paste. You can start at any step with your own approved work.

[Map guide](maps/README.md) · [Reference folders](maps/references/README.md) · [Voxel guide](voxel/README.md) · [VFX guide](vfx/README.md)

## Start here

1. Pick a row below. Download its production file from GitHub, or choose **Code → Download ZIP** and extract the toolkit.
2. Attach the production file in chat. Paste the matching short input, replace the brackets and keep `Auto` for decisions you want the builder to make.
3. Describe what the player should see or do. Supply your references and any editable files you have permission to use. For maps, a sketch or a written description is enough to start.
4. Review the result from the player's camera before moving on. Keep each approved stage in a separate local copy.

## Maps

| Goal | Attach | Paste | Optional agent instructions |
| --- | --- | --- | --- |
| Plan the route and build in stages | [Map Builder](maps/prompts/01-map-builder.md) | [Input](maps/prompts/01-map-builder-input.md) | [Map Builder skill](skills/roblox-map-builder/SKILL.md) |
| Align raised squares on floors, walls and props | [Stud Map](maps/prompts/02-stud-map.md) | [Input](maps/prompts/02-stud-map-input.md) | [Stud Map skill](skills/roblox-stud-map/SKILL.md) |

Keep `skills/`, `maps/` and `voxel/` together when using the agent instructions. In a local coding chat, point to the skill file by path. For example, “Read `skills/roblox-map-builder/SKILL.md`. Analyze the pictures in `maps/references/` and give me a dimension sheet before building.” The prompts also work directly in chat.

## Voxel assets and effects

| Goal | Attach | Paste |
| --- | --- | --- |
| Plan a model from a reference | [01 · Reference sheet](voxel/prompts/01-reference-image.md) | [Input](voxel/prompts/01-reference-image-input.md) |
| Explore a brighter palette | [01B · Colorful reference](voxel/prompts/01b-reference-image-colorful.md) | [Input](voxel/prompts/01b-reference-image-colorful-input.md) |
| Build a prop or creature | [02 · Model generation](voxel/prompts/02-model-generation.md) | [Input](voxel/prompts/02-model-generation-input.md) |
| Set poses and timing | [03 · Rigging and animation](voxel/prompts/03-rigging-animation.md) | [Input](voxel/prompts/03-rigging-animation-input.md) |
| Build an effect in Studio | [04 · Visual effects](voxel/prompts/04-visual-effects.md) | [Input](voxel/prompts/04-visual-effects-input.md) |
| Add studs to one mesh | [05 · Stud textures](voxel/prompts/05-stud-textures.md) | [Input](voxel/prompts/05-stud-textures-input.md) |
| Correct a model | [06 · Refinement](voxel/prompts/06-retry-refinement.md) | [Input](voxel/prompts/06-retry-refinement-input.md) |
| Separate overlapping shapes | [07 · Black outlines](voxel/prompts/07-black-outlines.md) | [Input](voxel/prompts/07-black-outlines-input.md) |
| Plan artwork before stage 04 | [08 · VFX reference art](voxel/prompts/08-vfx-reference-art.md) | [Input](voxel/prompts/08-vfx-reference-art-input.md) |

**Building a map with custom props?** Reserve space in the whitebox first. Take the approved size and a reference view into voxel stage 02, then return to the [map guide](maps/README.md#bring-a-voxel-prop-into-the-map) for placement and surface checks.

This release contains prompts, guides and empty folders for your own references. See [sources and permissions](THIRD_PARTY_NOTICES.md) for attribution and reuse.
