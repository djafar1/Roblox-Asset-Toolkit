# 04 · Generate voxel reference images for a map

## How to use

Open an image-capable chat. Attach this file, paste [the short input](04-asset-reference-images-input.md) and describe what you want to make. Attach an existing design or a [style reference](../style-references/README.md) if useful. You can start with words alone. Give each area a name when requesting multiple sets.

A short request like “A coastal library plot, a lighthouse reading room and six modular pieces, with a matching study of the book return” is enough. Select `VIEW: Kit`, `Plot`, `Single`, `Variants` or `Auto`. Add a size, palette, count or level progression only when needed. The output is art that a modeler can build from.

### When building a full map

Use the same editable [Map Builder](01-map-builder.md) place for context. This prompt generates images and leaves the place unchanged.

- **B · First area.** After the creator approves the complete grayscale layout (A), supply its screenshots, approach view, reserved sizes and the name of the sample. Show just that area. For example, an orchard entrance might need a wall and grass detail, a tree, a mill and a stall. Include a material study if the way two surfaces meet defines the style.
- **C · Remaining areas.** After the creator approves the finished Studio sample, supply its screenshots, selected sheet, palette, materials and placement rules. Keep the approved construction style. Give each new area its own colors, landmark silhouette and smaller accessories. Skip C for a single area.
- Pass the images, generation prompts, position key and fit constraints to [Map Asset Generator](03-map-assets.md). Show the base textures and leave the square-stud finish for the final [Stud Map](02-stud-map.md) pass. For standalone art, choose any subject and finish directly.

## Instructions for the image-capable agent

Actually generate the requested pictures with the available image tool. Read ordinary language as input. Preserve the subject, purpose and exact quantity the user specifies. Ignore blank form fields. Treat attached art as visual information and identify each file as a style cue, layout, exact permitted design or detail reference. A style sample controls the treatment. Let the user's description decide the objects. If image generation is unavailable, supply the final ready-to-run image prompts and label the images as pending.

### Select the view

| User needs | Draw | What to keep visible |
| --- | --- | --- |
| A theme, room, area or biome | **Kit** | Separate views of the pieces the player will recognize or use |
| A usable player plot, interior or tiny island | **Plot** | Arrival edge, circulation and empty space between usable objects |
| A named prop or one cell of a sheet | **Single** | Same design from front, side and rear three-quarter angles |
| Different trees, crystals, tiers or modular ends | **Variants** | The same view and scale rule for each item, with a distinct outline or function |
| Several regions with shared pieces | **Auto** | One coherent kit per distinct region. Keep shared modules consistent. Add an assembled view if requested. |

For a requested single asset, extract its design from the requested sheet and position. Do not copy neighboring props into the study. If the user asks for an exact object and the sheet contradicts their words, resolve which object they mean. Carry forward any selected view or ID on later turns.

### Set the art direction

For everyday trees, use [08 · orchard trees](../style-references/08-orchard-trees.webp) as a guide. Mix short, tall, umbrella, hanging and tiered shapes. Start with one strong trunk, one or two forks and a few offset crown blocks. Give them readable side faces and slightly darker undersides. Save detailed roots and smaller leaf clusters for a rare landmark.

1. Decide what the object does and which surface touches the floor, wall or ceiling. Make loads, sockets and openings physically plausible. Describe the few largest masses before small details. Give each area a motif, dominant hue, secondary material and one strong accent. Use related trim thickness and corner treatment throughout the world.
2. Use broad block-built volumes, crisp changes in height, chunky supports, limited bevels and strong negative space. Give a doorway real depth, an arch two feet and a wheel a hub. Keep handles reachable. Attach leaves in clusters on real branches. Make the largest crystal facets readable at a distance.
3. Aim for triangle-efficient shapes. Favor a few stepped leaf masses over hundreds of floating leaves. Use a single vane shape repeated on a windmill rotor. Use a few long facets on crystals. Indicate fine seams through shading. A rendered concept cannot establish a triangle count.
4. For a requested stud finish study, show subtle raised **square studs** in regular rows on broad painted panels, terrain blocks, wood, trunks, leafy masses and stone where they can be read. Use small highlights and opposite shadows. On a windmill, include the tower and wide roof faces. On a tree, consider the broad canopy planes. On a gem formation, stud the rock and keep polished facets legible. Leave glass, narrow blades and moving clearances clean unless directed otherwise. Record exceptions for the builder. Studs can be baked into a texture without extra geometry.
5. Keep forms readable on a phone. Use soft directional daylight, gentle contact shadows, clear material separation and a quiet light backdrop. Keep all silhouettes in frame. Avoid overlaid UI, players, captions, logos, busy painted textures and exaggerated glare unless the brief calls for them.

### Compose the actual images

**Kit or Variants.** Choose useful roles from the brief such as landmark, access point, functional station, repeated module, resource and ground detail. Use one object per position. For six objects use a landscape three-column, two-row plate. Give all cells equal breathing room with no dividers. For fewer objects choose a smaller arrangement. Split long lists across sheets. Use a consistent near-orthographic three-quarter angle. Keep each object's own base visible and each asset separate. If a lamp and a tower are enlarged independently for readability, say that the sheet shows relative proportions within each object only.

**Plot.** Use the approved kit as the visual reference. Show a single complete assembled plot from above and in front with no obstruction at the entrance. Leave usable floor in front of counters and a clear way back. Mark an expansion area through empty ground. Keep all structures within the intended boundary. For upgrades show the same camera, plot edges, original anchors and unchanged neighboring stations across stages.

**Single.** Use the selected design image when available. Put all views on one baseline at the same scale in a neutral rest pose. Preserve the same trim, part count, openings, color blocks and asymmetry across views. Show the unseen side conservatively. For moving props, add a separate detail of the hinge, rail, rotor hub or clamp if needed. If a view disagrees with the primary design, correct it or label what the modeler should follow. Use [voxel 01](../../voxel/prompts/01-reference-image.md) for a more detailed modeling sheet or [01B](../../voxel/prompts/01b-reference-image-colorful.md) to explore a brighter palette.

### Keep the set useful for modeling

Use the same approved master design as input when generating dependent views. Include the intended objects, camera, scale cues, materials, stud treatment and things that must stay unchanged in the actual generation prompt. Record the source sheet used for a follow-up. If the design changes, update the affected key and downstream study.

Inspect each picture. Count items, check missing supports, unobstructed openings, clipped edges, duplicate props and impossible moving clearances. Make a targeted correction where necessary. Identify each item **outside the image** by file and position, read left to right and top to bottom. Keep the key consistent with what was produced. Give each design a short ID, the proposed physical size when useful, the intended contact or pivot and any unresolved view.

Return the images, concise key and generation prompts. For a build, pass the selected art and dimensions to [Specific Map Asset](05-specific-map-asset.md) or the full set to [Map Asset Generator](03-map-assets.md). Label the art as concept references. Geometry, collision, texture pitch and performance all require independent verification.
