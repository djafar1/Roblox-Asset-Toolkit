# Roblox Asset Toolkit

Build an original Roblox map, create voxel props and check the result in Studio. Start with the [full map walkthrough](maps/README.md) or pick a single prompt below.

**[Straight Course · Download the GLB and editable Studio place](maps/examples/straight-course/README.md)**

See the 12-section tutorial map, the prompts that shaped it and the same view before and after the square-stud finish.

[![View from spawn into the orchard on the finished Straight Course](maps/examples/straight-course/screenshots/after-spawn.jpg)](maps/examples/straight-course/README.md)

[Map guide](maps/README.md) · [Object gallery](maps/style-references/README.md) · [Your references](maps/references/README.md) · [Voxel Model Workflow](voxel/README.md) · [VFX guide](vfx/README.md)

## Start here

**With a local agent**, clone the toolkit or extract **Code → Download ZIP**. Keep the folder structure intact. Open the repository root in your coding chat and send this with your map idea.

```text
Read skills/roblox-map-builder/SKILL.md and follow its relative links.
Use my editable Studio place. Build the whole layout in grayscale,
check it from player height and show me screenshots for approval.
```

**With attachments**, download [Map Builder](maps/prompts/01-map-builder.md), attach the Markdown file in chat and paste the [short input](maps/prompts/01-map-builder-input.md). Describe the activity and attach any references. Use a chat with Studio access for live building and checks. The [map guide](maps/README.md#build-in-one-studio-place) includes the next messages and files to attach at each step.

## Maps

Keep **one editable place** throughout. Save screenshots from reusable cameras as you go.

1. **A · Layout.** Build the full playable space, boundaries and every planned section in white, gray and black. Fix the route in Studio and wait for the creator to approve the layout.
2. **B · First area.** Use Asset Reference Images and Map Asset Generator to finish one area with color, materials, textures and props. Get the creator’s approval in Studio before extending that style.
3. **C · Remaining areas.** Carry the approved style and placement rules into the other areas. Give each its own palette and landmarks. Skip C for a single area.
4. **Stud Map · Optional finish.** Add texture-based square studs after the main art. Compare matching camera views.

Choose any one row for a smaller task. Each prompt also works independently.

| Goal | Attach | Paste | Optional agent instructions |
| --- | --- | --- | --- |
| Build a map in one Studio place | [Map Builder](maps/prompts/01-map-builder.md) | [Input](maps/prompts/01-map-builder-input.md) | [Map Builder skill](skills/roblox-map-builder/SKILL.md) |
| Align raised squares on floors, walls and props | [Stud Map](maps/prompts/02-stud-map.md) | [Input](maps/prompts/02-stud-map-input.md) | [Stud Map skill](skills/roblox-stud-map/SKILL.md) |
| Create a kit for a room, plot, region or entire world | [Map Asset Generator](maps/prompts/03-map-assets.md) | [Input](maps/prompts/03-map-assets-input.md) | [Map Assets skill](skills/roblox-map-assets/SKILL.md) |
| Generate concept art in ChatGPT | [Asset Reference Images](maps/prompts/04-asset-reference-images.md) | [Input](maps/prompts/04-asset-reference-images-input.md) | [Reference Images skill](skills/roblox-asset-reference-images/SKILL.md) |
| Build a selected prop from a sheet or description | [Specific Map Asset](maps/prompts/05-specific-map-asset.md) | [Input](maps/prompts/05-specific-map-asset-input.md) | [Specific Map Asset skill](skills/roblox-specific-map-asset/SKILL.md) |

### Pick an object

[![Apple tree, pine, birch, acacia, willow and blossom tree](maps/style-references/08-orchard-trees.webp)](maps/style-references/README.md)

**Try it.** Attach the [tree sheet](maps/style-references/08-orchard-trees.webp) with [Specific Map Asset](maps/prompts/05-specific-map-asset.md). Ask “Build only 08-B2, the willow in the lower middle. Make it 12 studs tall and keep the path under its hanging leaves clear. I can see 15 at once.”

[Explore the entire gallery](maps/style-references/README.md) · [Reuse the image prompts](maps/style-references/generation-prompts.md)

## Voxel Model Workflow and effects

Start from an image, description or approved map design with the [workflow guide](voxel/README.md) or [Voxel Model Workflow skill](skills/roblox-voxel-model-workflow/SKILL.md).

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

**Building a map with custom props?** Reserve space during the grayscale layout. Take the approved size and a reference view into voxel stage 02, then return to the [map guide](maps/README.md#bring-a-voxel-prop-into-the-map) for placement and surface checks.

This release includes prompts, illustrated references and separate folders for your own pictures. See [sources and permissions](THIRD_PARTY_NOTICES.md) for attribution and reuse.
