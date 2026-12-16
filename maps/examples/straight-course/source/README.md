# Straight Course source

[Download the editable place](https://github.com/djafar1/Roblox-Asset-Toolkit/releases/download/straight-course-v1/Map.rbxlx) · [Build notes](../workflow.md) · [Modeling references](../references/README.md)

**Map.rbxlx is the source.** The original 22,144 block parts, models, pivots, colors, collision settings, surface graphics, lighting and cameras are editable directly in Studio. The place includes the approved asset variations, including the later Moonbase and bridge revisions. There is no separate mesh pack to install or generation script to run at spawn.

## Find a prop or a camera

- Expand `Workspace.StraightCourse.Dressing`. Look under `Applecross` for spawn and the orchard, and `WorldTour` for the other areas. The `Collision` and `Markers` folders sit beside `Dressing`.
- [placements.csv](placements.csv) lists 750 kit placements. Search a model's `KitId` attribute or use its pivot and area to distinguish copies. Coordinates and sizes are in studs. Width, height and depth follow X, Y and Z in the indicated bounds axes. `pivot` means the model’s local axes and `world` means an axis-aligned world box. The first 129 placements use their kit IDs. Later rows also have numbered placement IDs. The Reference column contains sheet keys or descriptions of additional designs. Sheet01-A1 is the upper-left study on sheet 01.
- [cameras.csv](cameras.csv) records the eye, aim and vertical field of view for the finish comparisons and extra detail shots. The matched frames are 1466 × 825. In Edit mode, use the Studio Command Bar to set a saved view. Substitute `Seam`, `Player`, `Apple`, `Bridge`, `Keep` or `Lab` for `Spawn`.

```lua
local shot = game.ServerStorage.Shots.StudReview.Spawn
local camera = workspace.CurrentCamera
camera.FieldOfView = shot.FieldOfView
camera.Focus = CFrame.new(shot.CFrame.Position + shot.CFrame.LookVector * 0.5)
camera.CFrame = shot.CFrame
```

## Edit the materials

The palette and stepped grass are part of the place. Edit `Tilework_*` gradients for the two-tone checks. The final square relief uses [Roblox image 6927295847](https://create.roblox.com/store/asset/6927295847) by ID. Studio fetches it online. The download contains the assignments and preserves their transparency and offsets. The hosted image remains on Roblox. If it is unavailable in your experience, substitute an image you can use on both the Texture and ImageLabel assignments.

| Surface | Setup |
| --- | --- |
| 40 × 100 floor and continuous walls | Four by four centers per image, repeated over 2 × 2 studs. The 100-stud section contains 50 repeats. Keep a common origin at the drop. |
| Checkered surfaces and grass bands | The 615 tiled `MapStuds` ImageLabels sit over existing SurfaceGui colors. Preserve their physical repeat when resizing the face. |
| Prop faces and trim | The 86,924 `MapStuds_*` Texture assignments use local face axes. Center small faces independently. Most use the same half-stud spacing as the walls. |
| Exceptions | The 56 tiny tread faces in Moonbase use 0.125-stud centers. Leave text, openings and fine trim clear. |

The Studio place stores the sign text in SurfaceGuis. The only Luau module, `ServerStorage.Shots`, is an editor camera helper. No gameplay system is required for the walkthrough.

## Rebuild the portable mesh

Download the XML place above, place [export_glb.py](export_glb.py) alongside it and use Python 3.10 or later with NumPy. Choose a fresh output name to keep the downloaded GLB intact.

```sh
python -m pip install numpy
python export_glb.py Map.rbxlx StraightCourse.glb
```

The exporter reads this example's block geometry and face assignments, skips 31 invisible helpers and groups visible faces by section and material. It emits 265,356 triangles in 128 meshes with at most 16,000 triangles each. It generates an original square bevel and 37 checker variants from the in-place palettes, then embeds all 38 PNGs in the GLB. The bevel approximates the Studio image without bundling the hosted artwork. Edit `tile_png` to change that relief.

The file uses one unit per stud and Y up. The exporter rotates the file about Y for the default Roblox glTF importer. Once imported, the lane runs down −Z. Floor centers should be at (0, −2.5, −50) through (0, −2.5, −1,150) in steps of 100. See [import settings and limitations](../README.md#import-the-glb).
