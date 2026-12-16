# Straight Course

**[Download GLB · Map.glb · 21.6 MB](https://github.com/djafar1/Roblox-Asset-Toolkit/releases/download/straight-course-v1/Map.glb)** &nbsp; · &nbsp; **[Open in Roblox Studio · Map.rbxlx · 326 MB](https://github.com/djafar1/Roblox-Asset-Toolkit/releases/download/straight-course-v1/Map.rbxlx)**

[Build notes and prompts](workflow.md) · [Studio screenshots](screenshots/README.md) · [Eleven reference sheets](references/README.md) · [Editable assets and exporter](source/README.md)

![The turquoise and gold bridge in Diamond Heights, looking ahead to Sky Sanctuary](screenshots/after-bridge.jpg)

One spawn deck, one drop and a 1,200-stud route through twelve themed areas. This is the map from the djafar1 tutorial. It includes a course to walk and scenery to edit. The stalls and plots are visual examples.

## Walk the course in Studio

1. Download **Map.rbxlx**, then use **File → Open from File** in Studio. Allow time for the XML and the Roblox-hosted stud image to load.
2. Press **Play**. Follow the arrow across the orange band and walk off the edge. The orchard starts eight studs below the deck. The bridge in Diamond Heights carries scenery overhead. Follow the lane underneath it to Sky Sanctuary.
3. Stop Play to edit. Expand `Workspace → StraightCourse` for `Collision`, `Dressing` and `Markers`. Look under `ServerStorage → Shots` for the reusable cameras.

## Import the GLB

1. Start with an empty place. Choose **Home → Import** and select **Map.glb**. For a local test turn **Upload to Roblox** off.
2. Enable **Add to Workspace**, **Insert Using Scene Position**, **Set Pivot to Scene Origin** and **Anchored**. Leave **Merge Meshes** and **Ignore Vertex Colors** off. Use **Stud** at scale **1** and the default axes.
3. Click **Import** and wait for `Straight Course` in Workspace. Select it and press **F** to frame the model. The first floor spans 40 × 100 studs and the course runs toward negative Z. [Studio importer settings](https://create.roblox.com/docs/studio/importer)

| Editable place | GLB reimported into an empty place |
| --- | --- |
| [![Orchard at spawn with Studio lighting and labels](screenshots/after-spawn.jpg)](screenshots/after-spawn.jpg) | [![Matching view after importing the GLB, showing the checkered walls and blank sign faces](screenshots/imported-glb.jpg)](screenshots/imported-glb.jpg) |

The GLB contains the visible blocks grouped into 128 meshes, with vertex colors and embedded textures for the checks and square relief. Studio imports the meshes as Plastic. Its lighting, Neon glow, glass, wooden surfaces and color response can differ from the original. The signboards travel with the geometry. Their text, SurfaceGuis, camera presets, working spawn, gameplay collision and scripts live in **Map.rbxlx**. Use that file for the walkthrough or to move individual props.

## Follow one camera through the build

| A · Approved layout | C · All areas dressed | Stud Map · Surface finish |
| --- | --- | --- |
| [![White spawn facing the gray course](screenshots/approved-spawn.jpg)](screenshots/approved-spawn.jpg) | [![The smooth orchard and the route into the dunes](screenshots/before-spawn.jpg)](screenshots/before-spawn.jpg) | [![Studded surfaces at the same camera](screenshots/after-spawn.jpg)](screenshots/after-spawn.jpg) |

Between A and C, the creator approved [spawn and the first orchard](screenshots/orchard-player.jpg) while the remaining areas were gray. The [map guide](../../README.md) has the copyable messages for each step. The [build notes](workflow.md) explain the changes to this particular course.
