# 02 · Finish a Roblox map with raised square studs

## How to use

Attach this file, paste [the short input](02-stud-map-input.md) and supply the approved editable map. A [Map Builder](01-map-builder.md) checkpoint works, as does a separate local place or model. Include a dimension sheet and reference crops when available. `Auto` lets the agent choose and explain a setting. This stage treats **3D world surfaces**. It leaves screen UI and character artwork alone.

The short input is optional. You can point `STUD REFERENCES` to [04-studs](../references/04-studs/) in a local checkout, attach close-ups directly, or describe the finish. Add only the controls you need.

```text
TARGET SURFACES: [Floor, wall, roof, trim and prop faces]
COLOR AND RELIEF: [Keep current colors or give a palette and edge treatment]
EXCEPTIONS: [Signs, gameplay cues, smooth trim and meshes already finished]
CAMERA AND DEVICE: [View, distance, speed and target screen size]
LOCAL OUTPUT TARGET: [New folder for this finish]
```

## Instructions for the agent

Accept equivalent plain-language requests. Treat blank fields and unfilled brackets as unspecified. Use the attached or latest approved editable map identified by the user. When only screenshots are available, give a proposed surface plan and request the editable map for application. For an analysis request stop at the plan. For a build, actually apply the finish, reopen it and report what you verified.

## Preserve the approved map

Use the user's current instructions. Work in a fresh local copy. Record the original revision, reference roles and material permissions. Inspect any imported scripts and dependencies before Play. Save baseline views before changing anything. Keep transforms, pivots, collision, routes, gameplay markers and existing art intact.

Pick a representative strip containing a broad floor, a shared seam, an outside corner and a large prop. Record the width and height of each face along its **local surface axes**. Reserve smooth areas for readable labels, action cues and deliberate trim. Use an owned or permitted texture, an existing approved material or a built-in Studio surface that passes the target views.

Inventory each existing finish first. Check for texture objects, native face surfaces, material variants and baked mesh textures. Inspect the active assignments in Play if the world is generated at runtime. Identify the source that recreates them on load. Make persistent changes to the editable copy at that source. Record its previous values for a reversible pass. Keep this inventory with the saved map.

## Choose pitch from a real view

**Pitch** is the center-to-center distance between adjacent squares, in world studs. **Footprint** is the width of one raised top. **Relief** is how strongly the edge catches light. A Roblox texture tile can contain many squares.

- Use supplied values first. If only a photo or screenshot is available, measure across several intervals on a known plane. Divide the calibrated distance from the first center to the last by the number of intervals. Six centers span five gaps. Record uncertainty for oblique views. Without a verified scale, use the image to judge density and mark your size as proposed.
- With `Auto`, compare a fine, medium and coarse sample in the same framing. Choose one that reads in motion without overpowering route markers or flickering in the distance. Use a common pitch across connected surfaces. Document intentional changes on props.
- For a tile containing `nU × nV` evenly spaced squares, set its physical span to `nU × pitch` by `nV × pitch`. For example, a 4 × 4 tile at 1.5 studs between centers spans 6 × 6 studs. A 24-stud face shows four full tiles and sixteen cells along that axis. Verify the actual pattern before entering a value.

If there is no reference pitch, choose a representative visible span and divide it by the desired number of cells. Try that pitch and options roughly 20% finer and coarser. Keep the camera, lighting and cell art unchanged. Count center intervals again on a known flat span. Save the selected pitch, measured result, viewing distance and why the other samples were weaker.

A non-square image may still contain square studs. A tile with four columns and six rows at pitch 1.25 needs spans of 5 and 7.5 studs respectively. Keep the spans attached to the image axes as the part rotates. Verify how those axes meet the neighboring face.

### Shape the square

When making a new motif, start with the square occupying roughly two thirds of the cell width. Let a narrow bevel catch light along the top and one side. Use a softer opposite edge and a gap to the next square. For a 2D overlay use a restrained highlight and shadow over the base color. Keep the background transparent. For a material with normals, check the sign of the relief under a moving light. An inverted bevel can look like a hole. Inspect the full tile repeated three times in each direction for a visible border.

Use the bright floor to set contrast. A saturated channel can clip away the highlight. Leave headroom in the material color, then check whether the opposite edge still defines the square in full sun. Check shade separately. Preserve the approved palette and lighting unless the user requests changes. Keep the cell spacing fixed when tuning contrast. Use [voxel 05](../../voxel/prompts/05-stud-textures.md) for a detailed mesh that needs a UV finish, and coordinate its pitch at the final imported scale.

## Build one continuous surface

Prefer a tiled texture or shared material over individual modeled squares on large areas. Keep the underlying palette. Use a mostly flat raised top, small bevels, a soft highlight and an opposite rim of shade. A printed grid should have a visible cue for which side rises. Test it on the brightest floor and in shade before spreading it across the world.

| Method | Authoring and verification |
| --- | --- |
| Roblox Texture | Set the intended face and the full tile spans with `StudsPerTileU` and `StudsPerTileV`. Use `OffsetStudsU` and `OffsetStudsV` to align neighboring rows. Check both axes at each change of orientation. See [Roblox Texture](https://create.roblox.com/docs/reference/engine/classes/Texture). |
| Built-in surface | Confirm the selected face renders as expected in the saved place and at the intended graphics settings. Measure the visible repeat. If fixed spacing cannot meet the brief, use an approved tile or record the limitation. |
| Mesh or material | Check scale after import on flat and sloped samples, including a diagonal. Keep color and relief maps registered. Check for stretching where a UV chart turns or ends. Record the material dependency and asset access. |

Choose a shared seam origin. Measure from it along each face's U and V directions. Match the first complete row across adjacent pieces by carrying the pattern through the joint. On a rotated or reversed face, check a marked corner and the next row by eye. A shared numerical offset can still mirror a pattern. Keep spacing square. Let an edge band absorb a leftover strip rather than stretching one module or moving collision.

For an aligned row of modules calculate the phase from the **signed distance** to the common origin, modulo the tile span. A 10-stud module with a 6-stud tile leaves the next module starting 4 studs into the tile. The third 10-stud module starts 2 studs into the tile. Mark one cell in a temporary test copy to check the actual offset direction, then remove the mark. On a 90-degree floor-to-wall join, carry the row spacing along the common edge. Orient the other axis up the wall. Align at least two consecutive centers across each join. Recheck a mirrored wall and the last piece in a long chain.

Check the sample at player height. Apply it only to the selected faces. Avoid duplicate overlays, hidden layers and overlapping surfaces that shimmer. Limit modeled accents to places where they change the silhouette or need a real shadow. Record their instance or triangle cost. Reapplying the finish should update the same material assignments.

If no usable texture is available, deliver an original tile and its repeat specification when the tools allow. Use a working local preview method, label any pending import and report what will display on a fresh machine. Never invent asset IDs or upload a material without authorization.

## Diagnose the view before changing the map

| What the player sees | Check first | Correction to test |
| --- | --- | --- |
| Squares only in shadows | Same camera in sun and shade, highlight clipping | Restore edge contrast on the affected material |
| Squares become rectangles | Face dimensions, UV orientation and cells per axis | Recalculate U and V spans independently |
| A thin row at every boundary | Module lengths and phase at the first shared edge | Carry phase or end at a deliberate trim |
| Shimmer while moving | Coplanar layers, very fine repeats, contrast at distance | Remove duplicate finishes, then compare larger pitch or softer edges |
| Pattern disappears after reopening | Runtime replacements, saved assignments and permissions | Repair the generating source or dependency in the working copy |

## Verify the saved result

1. Reopen the output. Verify the textures load in the intended environment. Compare positions, sizes, pivots, collision and minimum usable width against the baseline. Walk across the finished seams and transitions.
2. Capture matching before and after frames with the same camera transform, field of view, viewport, lighting and exposure. Include a close crop with several repeats, an adjoining seam and a phone-sized running view. Check direct light and shade separately. Keep recording frames clean and identify the scale, view direction and measured interval in annotations or a keyed shot list.
3. Review at target size. Look for clipped edge squares, phase jumps, flat areas in sunlight, blown highlights and distracting distant repetition. Count instances and texture layers before and after. Separate measured device performance from simulated screen framing.
4. Deliver an editable local copy and any permitted material files. Include a table of surface names, face dimensions, method, tile span, pitch, alignment treatment and exceptions. Distinguish supplied, proposed, estimated and measured values. List unresolved asset permissions and any checks still needed in Studio.

Use one row per distinct surface treatment. Record numeric offsets in the face's local orientation. For a fixed native treatment, label unavailable controls as fixed.

| Surface and face | Size U × V | Material and source | Cells per tile | Span U × V | Pitch | Origin and offsets | Reason or exception |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Group and face] | [studs] | [editable assignment] | [counts] | [studs] | [studs, evidence] | [axes and studs] | [check at target view] |
