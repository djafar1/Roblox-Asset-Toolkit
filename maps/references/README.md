# Reference images for your map

The [public gallery](../style-references/README.md) contains numbered objects, concept sheets and image prompts. Keep your own project pictures here in the local reference folders.

Download the toolkit or clone it. Drop pictures in the folders below on **your computer**. A written description also works. Use only the folders you need. If the agent cannot read your local folder, attach the pictures with the matching short input.

| Folder | Best view to provide | What the builder can learn |
| --- | --- | --- |
| [01-layout](01-layout/) | Overhead, sketch or plan with a marked distance | Travel order, branches, proportions and calibrated distances |
| [02-player](02-player/) | Spawn and the next decision from the intended player camera | First landmark, visible exits, space occupied by players and the camera |
| [03-height](03-height/) | Side view, ideally with a measured height | Elevation, steps, bridges and headroom |
| [04-studs](04-studs/) | A close view of a floor meeting a wall, plus sun and shade | Cell count, orientation, bevel contrast and seam treatment |
| [05-assets](05-assets/) | A prop from the front and side with its base visible | Silhouette, support point, material breaks and variants |
| [06-review](06-review/) | Matching views from the latest build | Same-camera comparison and specific corrections |

**Keep the uncropped view** next to any detail crop. Use the same short ID across views of one area. Mark the ends of a known distance on one plane. In a perspective shot, include extra points on that plane if you know their positions. A number guessed from an image belongs in the estimate column.

## Give the agent the context

Paste just the relevant lines with [Map Builder](../prompts/01-map-builder-input.md) or [Stud Map](../prompts/02-stud-map-input.md). If you prefer, save the filled lines in a local `notes.md` here. Write one line per image.

```text
REFERENCE FOLDER: maps/references/
FILE | role | feature to study | dimensions and endpoints, if known | source and permitted use
[relative path] | [layout / player / height / studs / asset / review] | [keep or change] | [stud distance or unknown] | [own / inspiration only / approved to edit]
```

For a quick start, one view and a sentence are enough. For exact scale, name which **edges** you measured. For a seam, identify the two faces and how many stud centers you can count across a known span. For a rebuild, include the approved source revision, the original shot position and what must stay fixed.

## Keep your images local

Git ignores new pictures and notes in this folder by default. A Git ignore rule does not protect uploads made in a browser or copies shared in a ZIP. Keep your original images, game captures and purchased assets in your own workspace. Treat third-party game screenshots as visual studies unless permission covers more. Share a clean copy of the prompts when teaching this workflow.

The `voxel/` prompts use their own attachment instructions. You can point them at one approved image in [05-assets](05-assets/) after agreeing on the prop footprint with Map Builder.
