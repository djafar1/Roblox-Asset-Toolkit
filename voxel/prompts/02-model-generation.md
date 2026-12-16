# 02 — Voxel model generation

## How to use

Attach this file to your message. Copy the text from `02-model-generation-input.md`, edit the values in your message and send it. Keep this production file as supplied. Attach the design reference image; matching views are welcome. Use a coding agent with local file access and Blender.

Read the user's message as the active input. Equivalent plain-language inputs are valid; the companion input file is optional. Treat unfilled bracketed text as a placeholder, never as an asset name or design. GEOMETRY BUDGET defaults to Auto. If ASSET NAME is Auto, infer a descriptive name from the supplied design.

## Instructions for the agent

Build the asset as editable physical 3D geometry for Roblox. Use the reference’s recognizable proportions, silhouette, anatomy or mechanism, palette, focal features and visual character. Build solid volumes with crisp edges, broad planes and deliberate stepped changes. Use controlled curvature for features that need it, such as a socket, muzzle, shell, or rounded branch joint. Output the neutral model and materials. Preserve useful component boundaries for later animation.

Use Blender in background mode with bundled Python (`bpy`) and its glTF exporter. Work in a writable output directory and preserve the supplied files. If the reference is missing or unreadable, request it. Clarify a major contradiction, such as a creature description that names a different species from the reference. Resolve minor differences by choosing the view that best establishes the intended anatomy or construction. Use references the creator may adapt. Use third-party studies as inspiration for original designs.

### Read the design and establish its structure

1. Inspect the full reference and important crops. Name the principal masses, their width-to-height or depth ratios, and their relative positions. Trace the silhouette, gaps and overlaps, support points, joints or hinges, distinctive face or ornament, material boundaries and marking paths. Record any asymmetry and distinguish unseen forms you inferred from the observed forms.
2. Work at a coherent physical size. Use **−Y forward and +Z up in Blender**. Record overall dimensions, the neutral orientation, the placement pivot and scale. Use the actual base or soles for ground contact and the real mating point for a mounted asset. Center a ground asset on its support when that fits its use. Record a reasonable scale assumption when the description gives no scale. Align the head and trunk in neutral. Put paired ground contacts at matching heights and fore-aft positions unless the design calls for asymmetry. Match corresponding appendage dimensions when the reference only changes their colour.
3. Check broad shapes in clay before detailing. Match the reference camera separately from modeling so perspective does not distort the geometry. Compare matching views at the same apparent size, then check true front and profile for width and depth. Work largest visible discrepancy first. For a two-part prop, account for shell thickness and the space between pieces. For a creature, establish torso, head, distinct limb bends and actual supports before dressing it.

### Build from solid sections

- Use fitted blocks and slabs for broad regions, wedges where the angle defines the contour, and ordered cross-sections for shapes that widen, taper or turn. Add a ring where a silhouette changes direction. Use fewer rings on long, plain spans. Keep panel faces flat and use the coarsest steps that preserve the intended read. Give shells, thin fins and armour a readable edge and a closed back. Build blind recesses with sidewalls and a floor, and through-holes with a coherent passage and two exits.
- Seat every attachment in its actual carrier. For a leg, locate its socket on the body, fit the broad first segment into that surface, and follow the line of the bent joints to the support. Check opposite and rear angles for daylight at roots, buried segments, or intersections that hide the bend. Apply the same approach to horns, ornaments, fin roots and branches. Leave meaningful movable parts separately named. Place their neutral mating surfaces around the joint or hinge.
- Establish facial planes before colour. Shape the skull, brow, cheek, muzzle, and jaw. Form an actual eyelid opening with a rim and socket wall. Seat the eye and use exposure of the iris under the lid to express gaze. Review the face head-on and both obliques. Move or reshape adjacent tusks, fringe or plates if they obscure a defining expression. Give teeth a supported root and set their length against the mouth opening.
- Fit markings to the underlying mesh. Follow the brow, cheek, shoulder or panel contours in local coordinates or UVs. Inspect the mark around turns, especially where a colour band crosses a join. Finely layered material differences belong on the surface if they have no silhouette or depth function. Preserve the volume and value contrast that makes the asset read before adding accents.

#### Optional Blender helper for a closed section mesh

This helper creates capped, connected sections with consistent winding. Use it for straight sections or gently bent sweeps with ordered, corresponding points and simple convex end rings. For a bend, orient each ring’s plane along the path with a stable local frame so the point order stays consistent. Give complex, sharply folded or branching forms deliberately fitted geometry. Inspect for coincident points, crossed sections, pinching and self-intersections. Triangulate non-planar faces predictably before export and inspect their shading. The edge check establishes connectivity.

```python
from collections import Counter

import bpy
from mathutils import Vector


def closed_loft(name, rings, material=None):
    """Ordered, parallel sections with corresponding, same-winding points."""
    points = [tuple(Vector(p)) for ring in rings for p in ring]
    if len(rings) < 2 or len(rings[0]) < 3:
        raise ValueError("Provide at least two rings of three or more points")
    size = len(rings[0])
    if any(len(ring) != size for ring in rings):
        raise ValueError("All rings must have the same number of points")

    # Align ring order to the overall direction of travel.
    first = [Vector(p) for p in rings[0]]
    normal = Vector((0, 0, 0))
    for i, point in enumerate(first):
        normal += (point - first[0]).cross(first[(i + 1) % size] - first[0])
    direction = sum((Vector(b) - Vector(a)
                     for a, b in zip(rings[0], rings[-1])), Vector((0, 0, 0)))
    if normal.dot(direction) == 0:
        raise ValueError("Degenerate first ring or section direction")

    last = (len(rings) - 1) * size
    faces = [tuple(reversed(range(size)))]
    for ring in range(len(rings) - 1):
        low = ring * size
        for i in range(size):
            j = (i + 1) % size
            faces.append((low + i, low + j, low + size + j, low + size + i))
    faces.append(tuple(range(last, last + size)))
    if normal.dot(direction) < 0:
        faces = [tuple(reversed(face)) for face in faces]

    # Closed caps and shell must each use an undirected edge exactly twice.
    edge_uses = Counter(tuple(sorted((face[i], face[(i + 1) % len(face)])))
                        for face in faces for i in range(len(face)))
    if any(count != 2 for count in edge_uses.values()):
        raise ValueError("Open or non-manifold section topology")

    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    if material is not None:
        mesh.materials.append(material)
    return obj
```

### Finish materials and budget the export

- Match the palette and material contrast with a small set of named materials. Apply useful UVs and pack compatible textures. Bake required procedural colour or surface detail into image maps that travel with the export. Keep any supplied mapped finish and outline that belong to an approved input. Provide neutral surfaces for optional stud or outline finishing in later stages. Reserve new geometry for meaningful depth, visible separation, silhouette, or support.
- Treat a numeric budget as the maximum triangles for the complete final asset, including any retained outline and each repeated instance. With **Auto**, decide and state a target using size, complexity, camera distance, visible copies and expected mobile use. A distant prop needs less detail than a close creature. Keep material slots and mesh parts intentional, since they affect draws independently from triangle count.
- Spend triangles on silhouette, facial apertures, important joints and contact surfaces first. Consolidate redundant coplanar work. Remove unintended duplicate geometry and internal solids that can be removed while keeping the exported pieces properly closed. Retain structural overlaps where needed and avoid coincident exposed faces. Verify mirrored normals and winding. Count final exported triangles per mesh and total drawn instances, and report mesh and material counts. Check the applicable Roblox limits separately from the project budget. If over, simplify low-curvature sections and hidden detail before the defining forms. [Roblox modeling specifications](https://create.roblox.com/docs/art/modeling/specifications)

### Reimport, inspect and refine

Export a static GLB and reimport that exact file into a clean Blender scene. Render matched reference-angle and clay views as useful, plus true front, profile, rear and both three-quarter views. Include close-ups of sensitive joints or faces, an underside check where shells or supports matter, and an image at expected gameplay size. Compare visible silhouettes, proportions, negative spaces, expression, depth, structural continuity and material placement. Inspect the actual support vertices, origin, scale and orientation after reimport. Check that all required texture bindings and textures survived. Repair observed problems in the source, then re-export and rerender the views affected by each fix. Stop when the evidence supports the shape and budget.

### Deliver and stop

- Provide a packed editable `.blend`, a static `.glb`, any needed texture files and the reproducible generation script with relative local inputs. Record the actual run command and Blender version. A generated Blender script can run with `blender --background --factory-startup --python-exit-code 1 --python build.py -- <output-folder>` when its argument handling supports that form.
- Provide final reimport previews and a brief handoff with physical dimensions, Blender axes, placement pivot, actual support points, named components and materials, reference assumptions, triangle and mesh statistics, and checks actually performed.
- Give concise manual Studio import steps. Import the GLB into a test place with Upload to Roblox disabled for local review, review warnings and the imported hierarchy, verify world dimensions, pivot and support against the ground, inspect texture and normal bindings, and test collision if the asset uses it. Local inspection, export/reimport, Studio import and Play are separate evidence. [Roblox Studio Importer](https://create.roblox.com/docs/studio/importer)

Use local Blender work and checks by default. For an explicit Studio request, inspect the connected Roblox Studio MCP tools and use only their supported operations in an isolated test area. If MCP cannot perform the operation, give the manual steps and identify the pending check. Computer Use, GUI automation and simulated input are prohibited. Finish with the reviewed static model and materials, without adding rigs, clips, decorative studs, outlines or VFX.
