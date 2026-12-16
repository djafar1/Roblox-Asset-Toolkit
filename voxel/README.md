# Voxel Model Workflow

Choose the stages you need for one model, whether it's a sign on a player plot, an animated creature or the centerpiece of a plaza. All nine prompt pairs come from [Roblox Voxel Asset Toolkit v2.8](../THIRD_PARTY_NOTICES.md).

**In chat**, attach the production prompt. Paste its short input, fill the brackets and leave `Auto` where you want the builder to choose. Plain language works too.

**With a local coding agent**, point to the [Voxel Model Workflow skill](../skills/roblox-voxel-model-workflow/SKILL.md) in the extracted toolkit. For example, “Read `skills/roblox-voxel-model-workflow/SKILL.md`. Build the kiosk in my pasted drawing. Fit a 6 × 4 stud plot, put the pivot at the center of the base and keep it static.”

## Where to start

- **Pasted picture.** Go straight to **02** with a clear design image. Use **01** if you need more views.
- **Written description.** Use **01** or **01B** in an image-capable chat. “Make a colorful sheet of a squat mountain goat with a copper bell. Show where the strap meets the bell.”
- **Game design.** Describe what players need to see or do. “Players collect tickets at a clock tower. Make the clock readable from spawn and leave the walkway clear.” Use [Map Assets](../maps/prompts/03-map-assets.md) for a single Studio prop or a complete area. Plan matching designs with [Asset Reference Images](../maps/prompts/04-asset-reference-images.md) and your [style references](../maps/style-references/README.md).
- **Existing model.** Jump to the change you want. For **03**, try “Animate only the lid on this chest. Keep the base fixed.” For **06**, supply the current result and a precise correction. “At frame 18 the lid clips the handle. Keep the opening speed.”

## Choose a stage

| Stage | Attach | Paste |
| --- | --- | --- |
| 01 · Create aligned views from words or an image | [Reference sheet](prompts/01-reference-image.md) | [Input](prompts/01-reference-image-input.md) |
| 01B · Choose a richer palette without glow | [Colorful reference](prompts/01b-reference-image-colorful.md) | [Input](prompts/01b-reference-image-colorful-input.md) |
| 02 · Build a static Blender model from a design image | [Model generation](prompts/02-model-generation.md) | [Input](prompts/02-model-generation-input.md) |
| 03 · Animate a creature or mechanism | [Rigging and animation](prompts/03-rigging-animation.md) | [Input](prompts/03-rigging-animation-input.md) |
| 04 · Build Roblox effects and a replayable demo | [Visual effects](prompts/04-visual-effects.md) | [Input](prompts/04-visual-effects-input.md) |
| 05 · Shade a mesh with raised square studs | [Stud textures](prompts/05-stud-textures.md) | [Input](prompts/05-stud-textures-input.md) |
| 06 · Retry a specific detail at any stage | [Refinement](prompts/06-retry-refinement.md) | [Input](prompts/06-retry-refinement-input.md) |
| 07 · Outline a character through Studio MCP | [Black outlines](prompts/07-black-outlines.md) | [Input](prompts/07-black-outlines-input.md) |
| 08 · Plan creature Attack or Aura art before 04 | [VFX reference art](prompts/08-vfx-reference-art.md) | [Input](prompts/08-vfx-reference-art-input.md) |

## Decide when to stop

**For a fixed prop or landmark**, review the editable Blender file and reimported static GLB from **02**. Check the footprint, support, pivot and silhouette from the player's approach. A close-up hero model also needs a detail view. Check one placement before repeating a prop across plots.

**For moving parts**, use **03** with the approved model. Check a mechanism's hinge and travel or a creature's contacts and loop. For [effects](../vfx/README.md), pass the approved timing and attachment points to **04**. Optional **08** uses the creature sheet from **01** or **01B** in an image-capable chat. Stage **04** defaults to a local package with Studio preview off.

**For a stud finish**, use **05** on the approved mesh. If you also want a character outline, check the studs first, then use **07** with the intended model open in a connected Roblox Studio session.

Building a whole environment? Use [Map Builder](../maps/prompts/01-map-builder.md) for the route and [Stud Map](../maps/prompts/02-stud-map.md) for the floors, walls and props.
