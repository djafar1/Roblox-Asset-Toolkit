# 05 · Add raised square stud textures

Attach this prompt and identify the approved model, or use the latest approved model available in the task. The optional `STUD DESCRIPTION` defaults to Auto. The model is sufficient input.

## Finish the full visible exterior

Work on a separate Blender copy. Use texture shading only and add exactly **zero triangles**. Keep proportions, pivots, original material identity and artwork, paint UVs, weights, rig, actions, attachments, and VFX. Save the original and keep its paint data available in the finished Blender copy. Exclude any outline hulls from the stud assignment.

Aim for small, closely spaced, raised square studs whose color follows the surface beneath them. In each repeating cell, form a flat background, short bevels, slightly softened corners, and a flat raised top. Start with a footprint of 64% of the cell, bevel width of 7.7%, and peak height of about 5.5%. A directional highlight and opposite edge shadow should read at a glance, with a mostly flat top and space between neighbors. A patterned grid by itself fails the relief check.

Coat the face (including cheeks and muzzle), torso and back, all limbs, hands and feet, tails and wings, fur, armor and crowns, clothing, and large accessories as applicable. Cover front, side, rear and visible underside. Use narrow exceptions for pupils, emissive eye surfaces, mouth interiors, tiny features that cannot hold a repeat, and user-requested exclusions. A material change or a separate object still gets studs. Name any exempt surfaces and verify the face and every major region in the reimport.

## Size the repeats on the asset

Measure the main body in scaled rest coordinates. Leave long tails, spikes, wings and stands out of the initial body measurement. For Auto, start at about **1/20 of the geometric mean of the usable body dimensions**. Use the two face spans for a very flat asset. Try about 15% smaller and 15% larger on representative torso, face, and limb areas with the same camera. Aim for many small studs across the torso, several across a substantial cheek or limb, and a clear bevel at the intended gameplay framing. With gameplay resolution unknown, frame the model at roughly 40–50% of the viewport width and inspect the repeat in those pixels. A broad visible cell around 4–8 screen pixels is a useful starting check.

Use one physical pitch wherever practical. Adjust the whole pitch for sizing problems and the relief or side shading for contrast problems. Scale down on a specific meaningful narrow component only if several visible repeats fit and the transition can end at a real seam. Map in the rig's rest pose with actual object scale. Share orientation across broad neighbors. Split at hard edges and measure strongly curved charts for stretch or overlap. If a projected chart folds, cut it finer or unwrap and match its physical scale. Change chart phase locally when a severe half-stud row disrupts a focal trim.

## Reusable Blender recipe

Use the following three files with Blender's bundled Python and NumPy. They generate the tile, create physical charts, and bake ordinary Principled materials into a padded primary atlas. Use the art pass above to set the pitch. The tile needs no texture reference. The generated normal stores normalized RGB **tangent-space +Y (OpenGL)** from the slope of a positive raised height field. Store the separate height and color multiplier for inspection. The multiplier adds a small material-relative plateau and bevel cue in linear light.

### Save as `stud_tiles.py`

~~~python
"""Build one repeating raised-square relief tile with Blender's bundled NumPy."""
from pathlib import Path
import struct
import zlib

import numpy as np


def write_rgb(path, image):
    """Image rows are in increasing UV +V order. PNG rows run top to bottom."""
    pixels = np.rint(np.clip(image, 0, 1) * 255).astype(np.uint8)
    if pixels.ndim == 2:
        pixels = np.repeat(pixels[..., None], 3, axis=2)
    height, width = pixels.shape[:2]

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

    header = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    rows = b"".join(b"\0" + row.tobytes() for row in pixels[::-1])
    Path(path).write_bytes(bytes.fromhex("89504e470d0a1a0a") + chunk(b"IHDR", header)
                           + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b""))


def stud_tiles(folder, size=128, footprint=.64, bevel=.077, radius=.043, relief=.055):
    """Lengths are fractions of one cell. Relief is positive and baked into the RGB normal."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    u, v = np.meshgrid((np.arange(size) + .5) / size, (np.arange(size) + .5) / size)
    x = abs(u - .5) - (footprint / 2 - radius)
    y = abs(v - .5) - (footprint / 2 - radius)
    distance = np.hypot(np.maximum(x, 0), np.maximum(y, 0)) + np.minimum(np.maximum(x, y), 0) - radius
    ramp = np.clip(-distance / bevel, 0, 1)
    height = ramp * ramp * (3 - 2 * ramp)
    du = (np.roll(height, -1, 1) - np.roll(height, 1, 1)) * (size / 2)
    dv = (np.roll(height, -1, 0) - np.roll(height, 1, 0)) * (size / 2)
    normal = np.stack((-relief * du, -relief * dv, np.ones_like(height)), axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    shoulder = 4 * height * (1 - height)
    edge = .60 * normal[..., 0] + .80 * normal[..., 1]
    multiplier = 1 + .080 * height - .125 * shoulder + .105 * edge
    write_rgb(folder / "StudHeight.png", height)
    write_rgb(folder / "StudNormal.png", .5 + .5 * normal)
    # Store a recoverable linear multiplier without clipping values above 1.
    write_rgb(folder / "StudMultiplier.png", multiplier / 1.2)
~~~

### Save as `stud_uv.py`

The projection uses world-scaled rest coordinates and a right-handed tangent frame. The atlas pack uses only uniform scaling and translation for each chart. This retains the tangent frame of the repeated pattern. Set one UV scale for the entire surface set.

~~~python
"""Project physical stud coordinates and pack charts without turning their tangents."""
from math import ceil, cos, radians
from mathutils import Vector

STUD_UV = "Stud coordinates"
ATLAS_UV = "Stud atlas"


def project_charts(objects, pitch, angle=32):
    """Use true rest matrices. Returns chart bounds in periods, with per-corner UVs."""
    if pitch <= 0:
        raise ValueError("Stud pitch must be a positive physical length")
    charts = []
    cosine = cos(radians(angle))
    for obj in objects:
        mesh = obj.data
        if mesh.users != 1 or STUD_UV in mesh.uv_layers or ATLAS_UV in mesh.uv_layers:
            raise ValueError("Use single-user meshes on a clean working copy")
        layer = mesh.uv_layers.new(name=STUD_UV, do_init=False)
        atlas = mesh.uv_layers.new(name=ATLAS_UV, do_init=False)
        points = [obj.matrix_world @ v.co for v in mesh.vertices]
        normal_matrix = obj.matrix_world.to_3x3().inverted().transposed()
        faces = list(mesh.polygons)
        normals = [(normal_matrix @ p.normal).normalized() for p in faces]
        by_edge = {}
        for face in faces:
            for edge in face.edge_keys:
                by_edge.setdefault(edge, []).append(face.index)
        pending = set(range(len(faces)))
        for seed in sorted(pending, key=lambda i: (-faces[i].area, i)):
            if seed not in pending:
                continue
            n = normals[seed]
            axis = Vector((1,0,0)) if abs(n.x) < .82 else Vector((0,1,0))
            u = (axis - n * axis.dot(n)).normalized()
            v = n.cross(u)
            pending.remove(seed)
            chart, visit = [], [seed]
            while visit:
                face = faces[visit.pop()]
                for i in face.loop_indices:
                    p = points[mesh.loops[i].vertex_index]
                    x, y = p.dot(u)/pitch, p.dot(v)/pitch
                    layer.uv[i].vector = (x, y)
                    chart.append((i, x, y))
                for edge in face.edge_keys:
                    neighbors = by_edge[edge]
                    if len(neighbors) != 2:
                        continue
                    for other in neighbors:
                        if other in pending and normals[other].dot(n) >= cosine:
                            pending.remove(other)
                            visit.append(other)
            low_x = min(x for _, x, _ in chart)
            low_y = min(y for _, _, y in chart)
            width = max(x for _, x, _ in chart) - low_x
            height = max(y for _, _, y in chart) - low_y
            charts.append((width, height, atlas, [(i, x-low_x, y-low_y) for i, x, y in chart]))
    return charts


def pack_charts(charts, size=2048, padding=8, max_density=48):
    """Pack all charts at one common pixels-per-period density."""
    ordered = sorted(charts, key=lambda c: (-c[1], -c[0]))
    for density in range(max_density, 7, -1):
        rows, placements = [], []
        used_height = 0
        for width, height, atlas, coords in ordered:
            w = max(1, ceil(width*density)) + 2*padding
            h = max(1, ceil(height*density)) + 2*padding
            row = min((r for r in rows if h <= r[1] and r[2] + w <= size),
                      key=lambda r: (r[1]-h, size-r[2]-w), default=None)
            if row is None:
                if w > size or used_height + h > size:
                    break
                row = [used_height, h, 0]
                rows.append(row)
                used_height += h
            placements.append((atlas, coords, row[2]+padding, row[0]+padding))
            row[2] += w
        else:
            for atlas, coords, x, y in placements:
                for i, u, v in coords:
                    atlas.uv[i].vector = ((x+u*density)/size, (y+v*density)/size)
            return density
    raise ValueError("Atlas cannot fit the charts. Increase size or split into sets by mesh.")
~~~

### Save as `stud_bake.py`

Use real Principled inputs and the original paint UV. The helper composites albedo in linear light, retains the source roughness and metalness, copies alpha into the Color PNG where required, and bakes linked emissive color. It transfers the stud normal into the final atlas tangent frame and combines existing Principled normals in a common shading frame before a tangent bake. For a material with custom layered shaders, generated or object-space sampling, or other specialty inputs, evaluate those source channels from the original surface and rebake them explicitly on the final UV. Keep their original data in the editable copy.

~~~python
"""Bake ordinary opaque Principled materials to one color/normal/PBR atlas."""
from pathlib import Path

import bpy
import numpy as np
from stud_uv import ATLAS_UV, STUD_UV


def image_texture(tree, image, uv, extension="EXTEND"):
    coords = tree.nodes.new("ShaderNodeUVMap")
    coords.uv_map = uv
    tex = tree.nodes.new("ShaderNodeTexImage")
    tex.image = image
    tex.extension = extension
    tree.links.new(coords.outputs["UV"], tex.inputs["Vector"])
    return tex


def copy_input(tree, original, target):
    if original.is_linked:
        tree.links.new(original.links[0].from_socket, target)
    else:
        value = original.default_value
        target.default_value = (value, value, value, 1) if isinstance(value, (float, int)) else value


def authored_materials(objects, tile_color, tile_normal, exempt):
    working = {}
    for obj in objects:
        layers = obj.data.uv_layers
        paint = next((uv.name for uv in layers if uv.active_render and uv.name not in (ATLAS_UV, STUD_UV)), None)
        for slot in obj.material_slots:
            old = slot.material
            if old is None or not old.use_nodes:
                raise ValueError(f"Supply an opaque Principled material for {obj.name} before using this helper")
            key = (old, paint)
            if key not in working:
                old.use_fake_user = True
                mat = old.copy()
                mat.name = old.name + " | finish"
                tree = mat.node_tree
                surface = next(n for n in tree.nodes if n.type == "OUTPUT_MATERIAL" and n.is_active_output)
                shader = surface.inputs["Surface"].links[0].from_node
                if shader.type != "BSDF_PRINCIPLED":
                    raise ValueError(f"Bake the supported channels of {old.name} explicitly")
                if paint:
                    saved_uv = tree.nodes.new("ShaderNodeUVMap")
                    saved_uv.uv_map = paint
                    for node in list(tree.nodes):
                        if node.type == "TEX_IMAGE" and not node.inputs["Vector"].is_linked:
                            tree.links.new(saved_uv.outputs["UV"], node.inputs["Vector"])
                        if node.type == "TEX_COORD":
                            for link in list(node.outputs["UV"].links):
                                tree.links.new(saved_uv.outputs["UV"], link.to_socket)
                        if node.type == "UVMAP" and not node.uv_map and not node.from_instancer:
                            node.uv_map = paint
                        if node.type == "NORMAL_MAP" and not node.uv_map:
                            node.uv_map = paint
                normal = None
                if not exempt(old):
                    multiply = tree.nodes.new("ShaderNodeMixRGB")
                    multiply.blend_type = "MULTIPLY"
                    multiply.inputs[0].default_value = 1
                    copy_input(tree, shader.inputs["Base Color"], multiply.inputs[1])
                    power = tree.nodes.new("ShaderNodeMath")
                    power.operation = "MULTIPLY"
                    power.inputs[1].default_value = 1.2
                    tree.links.new(image_texture(tree, tile_color, STUD_UV, "REPEAT").outputs["Color"], power.inputs[0])
                    tree.links.new(power.outputs[0], multiply.inputs[2])
                    tree.links.new(multiply.outputs[0], shader.inputs["Base Color"])
                    normal = image_texture(tree, tile_normal, STUD_UV, "REPEAT").outputs["Color"]
                working[key] = (mat, surface, shader, normal)
            slot.material = working[key][0]
    return list(working.values())


def bake_proxy(objects):
    """Join only unposed bake copies. The real geometry and its skin remain editable."""
    bpy.ops.object.select_all(action="DESELECT")
    copies = []
    for source in objects:
        clone = bpy.data.objects.new("Stud bake copy", source.data.copy())
        bpy.context.scene.collection.objects.link(clone)
        clone.matrix_world = source.matrix_world
        for dest, slot in zip(clone.material_slots, source.material_slots):
            dest.material = slot.material
        clone.select_set(True)
        copies.append(clone)
    bpy.context.view_layer.objects.active = copies[0]
    copy_meshes = [o.data for o in copies]
    if len(copies) > 1:
        bpy.ops.object.join()
    for mesh in copy_meshes[1:]:
        if mesh.users == 0:
            bpy.data.meshes.remove(mesh)
    return copies[0]


def bake_maps(proxy, materials, folder, size, margin):
    """Bake emission values to the exact final UV. Normal colors are data at strength 1."""
    bpy.ops.object.select_all(action="DESELECT")
    proxy.select_set(True)
    bpy.context.view_layer.objects.active = proxy
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 1

    def persist(image, filename):
        image.filepath_raw = str(folder / filename)
        image.file_format = "PNG"
        image.save()
        image.pack()
        return image

    def bake(channel, filename, is_color=False, tangent=False):
        print("Baking " + filename, flush=True)
        image = bpy.data.images.new(filename, size, size, alpha=False)
        image.colorspace_settings.name = "sRGB" if is_color else "Non-Color"
        temporary = []
        for mat, output, shader, stud_normal in materials:
            tree = mat.node_tree
            target = tree.nodes.new("ShaderNodeTexImage")
            target.image = image
            tree.nodes.active = target
            emission = None
            if not tangent:
                emission = tree.nodes.new("ShaderNodeEmission")
                if channel == "Normal":
                    if stud_normal is None:
                        emission.inputs["Color"].default_value = (.5, .5, 1, 1)
                    else:
                        tree.links.new(stud_normal, emission.inputs["Color"])
                else:
                    copy_input(tree, shader.inputs[channel], emission.inputs["Color"])
                tree.links.new(emission.outputs[0], output.inputs["Surface"])
            temporary.append((tree, target, emission, shader, output))
        try:
            bpy.ops.object.bake(type="NORMAL" if tangent else "EMIT", uv_layer=ATLAS_UV,
                                normal_space="TANGENT", normal_r="POS_X", normal_g="POS_Y",
                                normal_b="POS_Z", margin=margin, margin_type="EXTEND", use_clear=True)
        finally:
            for tree, target, emission, shader, output in temporary:
                if emission is not None:
                    tree.links.new(shader.outputs[0], output.inputs["Surface"])
                    tree.nodes.remove(emission)
                tree.nodes.remove(target)
        return persist(image, filename)

    color = bake("Base Color", "FinishColor.png", True)
    needs_alpha = {mat for mat, _, bsdf, _ in materials
                   if bsdf.inputs["Alpha"].is_linked or bsdf.inputs["Alpha"].default_value < .999}
    if needs_alpha:
        alpha = bake("Alpha", "FinishOpacity.png")
        with_alpha = bpy.data.images.new("FinishColorAlpha", size, size, alpha=True)
        with_alpha.colorspace_settings.name = "sRGB"
        pixels = np.empty(size*size*4, dtype=np.float32)
        coverage = np.empty_like(pixels)
        color.pixels.foreach_get(pixels)
        alpha.pixels.foreach_get(coverage)
        pixels[3::4] = coverage[::4]
        with_alpha.pixels.foreach_set(pixels)
        color = persist(with_alpha, "FinishColor.png")

    original_normal = any(shader.inputs["Normal"].is_linked for _, _, shader, _ in materials)
    if original_normal:
        for mat, _, shader, stud_normal in materials:
            if stud_normal is None:
                continue
            tree = mat.node_tree
            relief = tree.nodes.new("ShaderNodeNormalMap")
            relief.uv_map = STUD_UV
            tree.links.new(stud_normal, relief.inputs["Color"])
            socket = shader.inputs["Normal"]
            result = relief.outputs["Normal"]
            if socket.is_linked:
                # Combine perturbations in a common shading frame, then normalize.
                old = socket.links[0].from_socket
                difference = tree.nodes.new("ShaderNodeVectorMath")
                difference.operation = "SUBTRACT"
                tree.links.new(result, difference.inputs[0])
                tree.links.new(tree.nodes.new("ShaderNodeNewGeometry").outputs["Normal"], difference.inputs[1])
                combined = tree.nodes.new("ShaderNodeVectorMath")
                combined.operation = "ADD"
                tree.links.new(old, combined.inputs[0])
                tree.links.new(difference.outputs["Vector"], combined.inputs[1])
                unit = tree.nodes.new("ShaderNodeVectorMath")
                unit.operation = "NORMALIZE"
                tree.links.new(combined.outputs["Vector"], unit.inputs[0])
                result = unit.outputs["Vector"]
            tree.links.new(result, socket)
    normal = bake("Normal", "FinishNormal.png", tangent=original_normal)
    rough = bake("Roughness", "FinishRoughness.png")
    metal = bake("Metallic", "FinishMetalness.png")
    emission = (bake("Emission Color", "FinishEmission.png", True)
                if any(shader.inputs["Emission Color"].is_linked for _, _, shader, _ in materials)
                else None)
    packed = bpy.data.images.new("FinishRM.png", size, size, alpha=False)
    packed.colorspace_settings.name = "Non-Color"
    combined = np.ones((size*size, 4), dtype=np.float32)
    channel = np.empty(combined.size, dtype=np.float32)
    for index, image in ((1, rough), (2, metal)):
        image.pixels.foreach_get(channel)
        combined[:, index] = channel[::4]
    packed.pixels.foreach_set(combined.ravel())
    persist(packed, "FinishRM.png")
    for mat, _, shader, _ in materials:
        tree = mat.node_tree
        color_tex = image_texture(tree, color, ATLAS_UV)
        tree.links.new(color_tex.outputs["Color"], shader.inputs["Base Color"])
        if mat in needs_alpha:
            tree.links.new(color_tex.outputs["Alpha"], shader.inputs["Alpha"])
        if emission is not None and shader.inputs["Emission Color"].is_linked:
            tree.links.new(image_texture(tree, emission, ATLAS_UV).outputs["Color"], shader.inputs["Emission Color"])
        basis = tree.nodes.new("ShaderNodeNormalMap")
        basis.uv_map = ATLAS_UV
        tree.links.new(image_texture(tree, normal, ATLAS_UV).outputs["Color"], basis.inputs["Color"])
        tree.links.new(basis.outputs["Normal"], shader.inputs["Normal"])
        split = tree.nodes.new("ShaderNodeSeparateColor")
        tree.links.new(image_texture(tree, packed, ATLAS_UV).outputs["Color"], split.inputs[0])
        tree.links.new(split.outputs["Green"], shader.inputs["Roughness"])
        tree.links.new(split.outputs["Blue"], shader.inputs["Metallic"])
    return color, normal, rough, metal
~~~

## Apply, export and inspect

1. Select the actual subject meshes in rest pose, with single-user edit data and their original render UV still active. Call `stud_tiles(folder)`. Load `StudMultiplier.png` and `StudNormal.png` as Non-Color. Call `project_charts(meshes, pitch)`, then `pack_charts(charts, size=...)`. Choose a practical square atlas with at least 16 texels per repeat as a starting target. Increase resolution within the destination's limits or split the atlas by existing mesh/material sets when padding or surface area uses the available texels. Keep the same world pitch across sets. [Roblox texture specifications](https://create.roblox.com/docs/art/modeling/texture-specifications)
2. Call `authored_materials(meshes, multiplier_image, normal_image, exempt)` with a predicate that matches only your documented clean material slots. For a smaller omission within one material, use a local mask or isolate those polygons on a duplicate material and keep their paint UV. For UV-driven channels call `bake_proxy(meshes)` to join **temporary** rest copies, then `bake_maps(proxy, materials, folder, size, margin=7)` with 8 or more padding pixels. Dispose of the bake copies. For object-dependent channels bake with the original mapping intact. Keep sRGB on Color, Non-Color on normals and scalar maps, and normal strength 1 for the baked amplitude.
3. Save a packed editable copy with the original paint UV and the new layers. In the export copy, make the padded atlas the primary UV (`TEXCOORD_0`) for those meshes. Keep required original UVs in the editable file. Export actual image maps and tangents with the original skin and clips. For GLB verify the material binds the normal image to the primary UV, and keep the separate scalar PNGs for SurfaceAppearance. Write a portable, rerunnable build script with the chosen pitch, extent, and atlas settings.
4. Reimport the **actual export** in a clean Blender scene. Review an enlarged stud, a seamless repeated tile, and the normal map. Then render front, side, rear, face and body close-ups, and the expected gameplay view. Use matched before/after lighting, plus an additional glancing or differently directed light. Confirm the relief rises, the paint stays recognizable, and coverage follows the whole asset. If the apparent bevel is flat or reversed, inspect tangent sign, texel density and lighting. If a chart or material is missing, correct it and re-export. For animation check representative poses for sliding, texture breaks and retained attachments.
5. Deliver the packed Blender variant, export, PNGs, build sources, and review images. Report actual affected regions, any narrow exclusions, measured pitch, final map resolution, and the before/after base triangle count. Report additional UV or material vertex splits separately. When studs and the native outline are requested together, validate this finish first. Then apply Roblox Highlight to the final imported model via the Studio MCP workflow in the outline stage and review them together.

For Roblox, connect the actual Color, Normal, Roughness, and Metalness PNGs to the matching SurfaceAppearance channels where import requires manual assignment. Report what you verified locally and what needs native inspection. Studio work requires an explicit request and uses Roblox Studio MCP exclusively. Computer Use and GUI automation are outside this workflow. [Roblox PBR textures](https://create.roblox.com/docs/art/modeling/surface-appearance) · [Roblox SurfaceAppearance](https://create.roblox.com/docs/reference/engine/classes/SurfaceAppearance)
