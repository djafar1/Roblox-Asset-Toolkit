# 05 · Specific Map Asset

## How to use

Attach this file and paste the [short input](05-specific-map-asset-input.md). Describe one original prop or attach a picture and name the object. If you have the full toolkit, you can also select an ID in the [gallery](../style-references/README.md). You can ask for one item from an existing kit without rebuilding the other items or touching your map.

### Standalone example

```text
ASSET: 07-A1 windmill for an autumn village. Keep the four broad sails. I need a rotor I can animate.
SIZE AND FIT: 12 × 12 stud foundation, 24 studs tall including the sails, front facing the path.
GEOMETRY BUDGET: 1,200 triangles maximum per mill, up to 3 visible at once.
STUDS: Match my wall texture on the tower and roof. Keep the hub smooth.
```

## Instructions for the agent

Deliver one editable object with a usable pivot. Honor the requested format. If the user wants only an image, use [Asset Reference Images](04-asset-reference-images.md) and stop there. For a family of different objects, use [Map Asset Generator](03-map-assets.md). A standalone model does not require a place. Only place or replace an object when requested. Preserve unrelated work.

For a full [Map Builder](01-map-builder.md) project, keep the same editable Studio place. Use the approved grayscale layout (A) to fit one prop in the sample (B). Keep any other areas grayscale until the creator has reviewed and approved the finished sample in Studio. In C use the approved sample's materials and placement rules for the remaining areas. Skip C on a single-area map. In both art passes, preserve the base textures and leave the broad square-stud finish for Stud Map. Return a screenshot of the placed prop from the approach and its asset ID to the map builder.

### Resolve the design

1. Read the brief and inspect the chosen image. In a six-object sheet A is the top row, B the bottom row, with columns numbered 1 to 3 from the left. On a Studio sheet use its own four-column key. Check that the selected object matches the requested name. If the file is absent in chat, request the specific sheet or work from the provided description when sufficient. Never claim to have seen missing art.
2. Keep the approved silhouette, proportions and key details. Choose a primary view for conflicts between angles. Use source material within the creator's permissions. When a reference is inspiration only, design a distinct object for the specified world. For a description without art, produce one clear concept as needed before detailed mesh work.
3. Establish the base, approach side, width, depth, height, pivot, number of visible copies and interaction space in Roblox studs. Separate actual measurements from proposed defaults. Include overhangs and the full motion envelope. Check a tall tree from beneath and a hanging lamp from the floor. If a brief gives incompatible limits, explain the smallest change that would resolve them.

### Build for its use

Use native anchored Studio parts for simple modular shapes or [voxel 02](../../voxel/prompts/02-model-generation.md) in Blender for custom mesh silhouettes. With only this file, block out the largest volumes first, check the silhouette and footprint, then build detail. Preserve a reusable master, meaningful names and separate moving groups. Put a freestanding origin at ground center, a mounted pivot on its contact plane and a rotating pivot on the true axis. Use simple collision only where needed. Keep foliage, trim and swinging parts out of player paths. Avoid bundling unrelated scripts.

| Prop | Geometry to keep | Faces for the optional stud finish |
| --- | --- | --- |
| Orchard tree | Substantial trunk, one or two forks, offset crown masses, a few fruit clusters | Broad bark and foliage faces. Continue rows on exposed sides |
| Windmill | Tapered tower, roof lip, pivoted hub, four instances of a balanced sail | Tower, wide roof blocks and broad wooden sail panels. Keep axle and narrow edges clear |
| Crystal cluster | Uneven heights and a readable gap between long points | Stud the stone base and opaque stepped planes. Preserve clean polished tips |
| Plot station | Reachable counter, feet, recognizable top and fixed mounting points | Match adjacent plot surfaces across trim and upgrades. Keep display windows smooth |

### Keep repeated objects efficient

Set a total for the visible copies before detailing. If the limit is `Auto`, propose a per-copy target based on screen size, repetition and neighboring assets. For example, 30 visible copies at 240 triangles each account for 7,200 triangles before nearby objects. This is a planning example. Report measured, estimated and unknown values separately.

Reuse identical meshes and materials. Remove enclosed faces only when they stay hidden through every allowed rotation, animation and upgrade. Merge coplanar static surfaces that can share color and UVs. Keep shading boundaries, joins and silhouette steps intact. Check undersides and rear faces. Count triangulated exported geometry including moving components. For native parts give part counts and a labeled estimate if true rendered triangle counts are unavailable.

When a studded prop is requested, use subtle, regular square studs with **zero extra geometry for the studs**. Reuse an approved tile with consistent world pitch via [Stud Map](02-stud-map.md) for native faces or UVs and [voxel 05](../../voxel/prompts/05-stud-textures.md) for meshes. Keep the pattern square on every axis. No modeled pegs, independent tiles or studs on invisible faces. Match the user's chosen exceptions and record any missing texture source.

When handing a repeated asset to voxel 02, give the total budget as well as the per-copy limit. The example above allows 3,600 triangles total across three mills, with at most 1,200 each. Keep exported components closed. Consolidate buried overlaps within a static component without cutting holes in separate pieces.

### Prove the result

- Reopen the saved model or reimport the exported GLB into a clean scene. Check orientation, scale, material references, base contact and pivot. Compare the front, back, three-quarter and player-distance views.
- For a mechanism, sweep the full range. For a modular item, fit two copies together. For a repeat prop, test a representative cluster with the intended camera. Look for intersections, blocked paths, flicker, obvious duplication and disappearing detail.
- Return the editable source, requested export, previews and a short placement note with ID, dimensions, forward direction, pivot, collision, visible count, geometry totals and stud settings. If any build, measurement or Studio test was unavailable, report it plainly and provide the next step. Do not publish automatically.
