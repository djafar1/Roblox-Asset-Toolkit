# 02 · Finish a Roblox map with raised square studs

For prop examples see the [reference gallery](../style-references/README.md). Add the square relief as a texture on the existing surface with zero extra triangles for the pattern. Check the sides of trees, the tower of a windmill and the rock behind a crystal as carefully as the top faces. Use [Specific Map Asset](05-specific-map-asset.md) if the underlying mesh also needs work.

## How to use

Attach this file, paste [the short input](02-stud-map-input.md) and identify the editable place or model. Select anything from one face to a whole world. Include dimensions and reference crops when available. `Auto` lets the agent choose and explain a setting. This stage treats **3D world surfaces**. It leaves screen UI and character artwork alone.

On a full [Map Builder](01-map-builder.md) project, use this optional pass after the creator has approved the grayscale layout in A and the first finished area in B, and the remaining art in C is complete. A single-area map can go straight from approved B to Stud Map. Continue in the **same editable place**. Bring the finished asset IDs or names, any existing texture settings, exceptions and a saved player view. For a standalone finish or repair, start directly with the requested object and its surroundings.

For example, set `TARGET SURFACES` to “Workshop walls on all six plots, levels 2 and 3” and `EXCEPTIONS` to “Leave windows, signs and purchase pads smooth.” For one room, name just the floor or walls. Omit plot, route and level details when they do not apply.

Point `STUD REFERENCES` to [04-studs](../references/04-studs/), attach close-ups, describe the finish or select cues from [style references](../style-references/README.md). The short input is optional. Edit existing fields or add controls as needed.

```text
TARGET SURFACES: [Area, object IDs, faces, copies and upgrade levels to include]
COLOR AND RELIEF: [Keep current colors or give a palette and edge treatment]
EXCEPTIONS: [Signs, gameplay cues, smooth trim and meshes already finished]
CAMERA AND DEVICE: [View, distance, speed and target screen size]
SCREENSHOTS: [Where to save matching before and after views]
```

## Instructions for the agent

Accept equivalent plain-language requests. Treat blank fields and unfilled brackets as unspecified. Use the attached or latest approved editable map identified by the user. When only screenshots are available, give a proposed surface plan and request the editable map for application. For an analysis request stop at the plan. For a build, actually apply the finish, reopen it and report what you verified.

## Preserve the approved map

Use the editable place the creator selected. An optional backup can preserve the previous revision. Save normally in the same place and leave publishing to the creator. Record the original revision, reference roles and material permissions. Inspect imported scripts and dependencies before Play. Capture a wall-to-floor seam up close and the same spot from the player camera before changing anything. For an isolated prop, choose a visible corner and a normal viewing distance. Preserve transforms, pivots, collision, access, gameplay markers, state changes and art outside the requested finish.

With `Auto`, start with broad visible faces inside the requested scope. Reserve smooth areas for labels, action cues and deliberate trim. Select one representative surface and a join or corner if present. Record each face's width and height along its **local surface axes**. Use an owned or permitted texture, an approved material or a built-in Studio surface that passes the target views.

Inventory textures, native face surfaces, material variants and baked finishes. For generated worlds or upgrades, inspect active assignments in Play and find what recreates each one. Edit the persistent source in the selected place. When a shared material or template also affects excluded objects, isolate the selected assignments first. Record previous values for a reversible pass.

If supplied, match the [03 · Map Asset Generator](03-map-assets.md) rows by ID, area or plot and variant. Carry over the footprint and height in studs, base or mount, count, role, access or interaction clearance and palette. Use approved views from [04 · Asset Reference Images](04-asset-reference-images.md) to choose material breaks and smooth exceptions. Measure the actual imported faces for tiling. Return finish settings against the same IDs. Neither file is required.

### Choose checks that fit the map

| Surface or layout | Representative check |
| --- | --- |
| Single room or prop | Check a visible edge at the closest camera distance. Compare light and dark corners under the normal interior lighting. |
| Repeated plots or upgrades | Try one original and one rotated copy if present. Compare empty, intermediate and expanded states. Recreate the plot and confirm only selected levels changed. |
| Vertical course or moving platforms | Check top, side and underside as seen from above and below. Verify the pattern stays attached in motion and landing edges stay legible. |
| Streets, islands or open terrain | Follow a connected curb, bridge or slope through its joins. Check distant repetition from the widest view. Disconnected islands may each use a local origin. |
| Route, arena or hub | Check the busiest turn or interaction from the intended camera. Keep directional cues, boundaries and other players easy to see. |

## Choose pitch from a real view

**Pitch** is the center-to-center distance between adjacent squares, in world studs. **Stud footprint** is the width of one raised top. **Relief** is how strongly the edge catches light. A Roblox texture tile can contain many squares.

- Use supplied values first. If only a photo or screenshot is available, measure across several intervals on a known plane. Divide the calibrated distance from the first center to the last by the number of intervals. Six centers span five gaps. Record uncertainty for oblique views. Without a verified scale, use the image to judge density and mark your size as proposed.
- With `Auto`, compare a fine, medium and coarse sample in the same framing. Choose one that reads during play without overpowering interaction cues or flickering in the distance. Use a common pitch across connected surfaces. Document intentional changes on props.
- For a tile containing `nU × nV` evenly spaced squares, set its physical span to `nU × pitch` by `nV × pitch`. For example, a 4 × 4 tile at 1.5 studs between centers spans 6 × 6 studs. A 24-stud face shows four full tiles and sixteen cells along that axis. Verify the actual pattern before entering a value.

If there is no reference pitch, choose a representative visible span and divide it by the desired number of cells. Try that pitch and options roughly 20% finer and coarser. Keep the camera, lighting and cell art unchanged. Count center intervals again on a known flat span. Save the selected pitch, measured result, viewing distance and why the other samples were weaker.

A non-square image may still contain square studs. A tile with four columns and six rows at pitch 1.25 needs spans of 5 and 7.5 studs respectively. Keep the spans attached to the image axes as the part rotates. Verify how those axes meet the neighboring face.

### Shape the square

When making a new motif, start with the square occupying roughly two thirds of the cell width. Let a narrow bevel catch light along the top and one side. Use a softer opposite edge and a gap to the next square. For a 2D overlay use a restrained highlight and shadow over the base color. Keep the background transparent. For a material with normals, check the sign of the relief under a moving light. An inverted bevel can look like a hole. Inspect the full tile repeated three times in each direction for a visible border.

Use the brightest target face to set contrast. A saturated channel can clip away the highlight. Check that the opposite edge still defines the square in bright light and in shade. Preserve the approved palette and lighting unless the user requests changes. Keep the cell spacing fixed when tuning contrast. Use [voxel 05](../../voxel/prompts/05-stud-textures.md) for a detailed mesh that needs a UV finish, and coordinate its pitch at the final imported scale.

## Align connected surfaces

Prefer a tiled texture or shared material on large areas. Keep the underlying palette. A printed grid should have a visible cue for which side rises. Test the sample under representative lighting before extending it to the other selected faces.

| Method | Authoring and verification |
| --- | --- |
| Roblox Texture | Set the intended face and the full tile spans with `StudsPerTileU` and `StudsPerTileV`. Use `OffsetStudsU` and `OffsetStudsV` to align neighboring rows. Check both axes at each change of orientation. See [Roblox Texture](https://create.roblox.com/docs/reference/engine/classes/Texture). |
| Existing opaque SurfaceGui pattern | A texture on the underlying part can be hidden. Add one tiled ImageLabel above the color pattern, beneath any lettering. Convert the desired tile span to a fraction of each local face dimension. Keep the same pitch as adjoining Texture faces. |
| Built-in surface | Confirm the selected face renders as expected in the saved place and at the intended graphics settings. Measure the visible repeat. If fixed spacing cannot meet the brief, use an approved tile or record the limitation. |
| Mesh or material | Check scale after import on flat and sloped samples, including a diagonal. Keep color and relief maps registered. Check for stretching where a UV chart turns or ends. Record the material dependency and asset access. |

Choose a shared origin for each connected surface. For independent modules or moving pieces, anchor the pattern to the module. If a plot meets a continuous street, check the joint at each placement or end the pattern at a deliberate trim. Measure from the origin along each face's U and V directions. Carry the pattern through each joint. On a rotated or reversed face, check a marked corner and the next row by eye. A shared numerical offset can still mirror a pattern. Keep spacing square. Let an edge band absorb a leftover strip without stretching a module or moving collision.

For an aligned row of modules calculate the phase from the **signed distance** to the common origin, modulo the tile span. A 10-stud module with a 6-stud tile leaves the next module starting 4 studs into the tile. The third 10-stud module starts 2 studs into the tile. Mark one cell in a temporary test copy to check the actual offset direction, then remove the mark. On a 90-degree floor-to-wall join, carry the row spacing along the common edge. Orient the other axis up the wall. Align at least two consecutive centers across each join. Recheck a mirrored wall and the last piece in a long chain.

Check the sample from the intended player camera. Apply it only to the selected faces. Avoid duplicate overlays, hidden layers and overlapping surfaces that shimmer. Limit modeled accents to places where they change the silhouette or need a real shadow. Record their instance or triangle cost. Reapplying the finish should update the same material assignments.

If no usable texture is available, deliver an original tile and its repeat specification when the tools allow. Use a working local preview method, label any pending import and report what will display on a fresh machine. Never invent asset IDs or upload a material without authorization.

## Diagnose the view before changing the map

| What the player sees | Check first | Correction to test |
| --- | --- | --- |
| Squares only in shadows | Same camera in sun and shade, highlight clipping | Restore edge contrast on the affected material |
| Squares become rectangles | Face dimensions, UV orientation and cells per axis | Recalculate U and V spans independently |
| A thin row at every boundary | Module lengths and phase at the first shared edge | Carry phase or end at a deliberate trim |
| Shimmer while moving | Coplanar layers, very fine repeats, contrast at distance | Remove duplicate finishes, then compare larger pitch or softer edges |
| Pattern disappears after reopening | Runtime replacements, saved assignments and permissions | Repair the generating source or dependency in the same place |

## Verify the saved result

1. Save and reopen the same editable place or model. Verify the textures load in the intended environment. Compare positions, sizes, pivots, collision, usable space and interactions against the baseline. Check relevant transitions, copies and upgrade states, including an excluded surface where available.
2. Capture matching before and after frames with the same camera transform, field of view, viewport, lighting and exposure. Include a close crop with several repeats, a seam if present and the gameplay view at target size. For mobile traversal, include a phone-sized moving view. Check the brightest and darkest expected lighting. Keep recording frames clean and identify scale, view direction and measured interval in annotations or a keyed shot list.
3. Review at target size. Look for clipped edge squares, phase jumps, flat areas in sunlight, blown highlights and distracting distant repetition. Count instances and texture layers before and after. Separate measured device performance from simulated screen framing.
4. Return the saved location, matched screenshots and any permitted material files. Include a table of surface names, face dimensions, method, tile span, pitch, alignment treatment and exceptions. Distinguish supplied, proposed, estimated and measured values. List unresolved asset permissions and any checks still needed in Studio.

Use one row per distinct surface treatment. Record numeric offsets in the face's local orientation. For a fixed native treatment, label unavailable controls as fixed.

| ID, state and face | Size U × V | Material and source | Cells per tile | Span U × V | Pitch | Origin and offsets | Reason or exception |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Object, level if relevant, face] | [studs] | [editable assignment] | [counts] | [studs] | [studs, evidence] | [axes and studs] | [check at target view] |
