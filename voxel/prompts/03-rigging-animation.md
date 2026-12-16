# 03 — Full-body rigging and animation

## How to use

Attach this file to your message. Copy the text from `03-rigging-animation-input.md`, edit the values in your message and send it. Keep this production file as supplied. Attach the completed model or identify its accessible path. A packed Blender scene or GLB is a practical starting point.

Read the user's message as the active input. Equivalent plain-language inputs are valid; the companion input file is optional. Treat unfilled bracketed text as a placeholder, never as an asset name or design. INTENDED USE defaults to Auto: infer suitable rigging and actions from the model and the instructions below.

## Instructions for the agent

Use Blender in background mode with the bundled Python API, armature and animation tools, and glTF or FBX exporter. Save a working copy. Preserve the approved geometry, palette, textures, UVs, ornaments, body proportions, silhouette, scale and useful pivots. Carry any approved mapped finish and outline with the same surfaces they follow. If a rest defect blocks motion, identify the defect and make the smallest necessary repair in the working copy. Record the repair. If the model or required tooling is unavailable, state exactly what is needed.

### Map the full body or mechanism

- Inspect front, profile, top and three-quarter views. Record the input’s frame and placement pivot. Carry forward **−Y forward and +Z up** when already authored that way. For a differently oriented asset, record the original frame and any one-time conversion applied consistently to model, rig and exports. Compare the bind pose against the input at matching scale.
- Inventory the independently moving structures and their real parents, hinges, joint centers, motion axes and limits. Fit the root, pelvis, torso, body segments, each neck and head, and each jaw. Trace every arm, foreleg, hindleg and extra leg through its bends to feet, paws, hooves, claws or useful digits. Account for segmented tails, wing chains, fins, antennae, tentacles, pincers and articulated accessories wherever the design supports them. Keep intentional left/right differences. Treat decorative parts as rigidly carried by the relevant parent.
- Fit shoulders and hips inside the supporting masses. Give limbs that share a torso distinct roots and preserve the visible silhouette and volume at each bend. For continuous forms, decide where blending is useful. For mechanical assets, fit physical pivots, such as a lid hinge on the hinge line or an axle through the hub. For scenery with no moving function, return a static assessment with the verified pivot and support.

### Bind and key a clean, exportable rig

- Reuse a sound existing hierarchy and stable names. For a new Roblox-compatible skeleton, place the non-deforming root at the model origin and weight its deforming descendants. Align bone roll and local axes so flexion and twist take place in anatomical planes. Give each independent head, limb, and appendage its own parent chain. Pack the editable rig with its textures.
- Rigidly weight hard pieces to their real carriers. Blend adjacent influences across soft joints only inside the anatomical transition, and match weights at coincident seam vertices split for normals or UVs. Normalize skinned weights, use at most four influences per vertex for Roblox, and check influence leakage across nearby limbs and body sections. Bind eyes and upper teeth to the head and lower teeth to the mandible. Bind crests, armour and attachments to the surfaces that carry them. Use the same deformation for a separate contour as for its underlying surface, and check it at every extreme. [Roblox general model specifications](https://create.roblox.com/docs/art/modeling/specifications)
- Use control constraints or inverse kinematics while authoring when useful. Bake the evaluated motion to the exportable bones or rigid-node hierarchy and test that result without relying on authoring controls. For a keyed chain, position parent before child in a consistent coordinate space. Maintain link lengths and stable bend axes. Follow joints through the bend rather than allowing scale or uncontrolled twist to mimic flexibility.

### Choose actions and believable movement

Name the actions the asset needs and set each action’s duration, loop flag and authored frame range. For an ordinary enemy creature, plan **Idle**, a suitable **Locomotion** clip and an **Attack**. Adapt the set to role. Add a faster gait, turn, hover, land or another state when it serves the intended use. Animate rotors, levers or hinged props around their actual pivot with deliberate travel and clearance.

| Subject | What should drive the motion |
| --- | --- |
| Grounded quadruped | Give fore and hind chains distinct timing and weight transfer. Use a deliberate footfall order and each foot’s plant and swing intervals. A dog trot pairs diagonal legs. A gallop can require a gathered phase and suspension. |
| Spider or scorpion | Phase all walking legs from their actual roots, with enough supporting contacts for the body. Key pincers, antennae or a segmented tail for their function and inspect the far limbs. |
| Whale or other swimmer | Drive the real propulsion surfaces through their stroke plane. A whale drives the tail flukes up and down and uses its flippers for trim and steering. |
| Snake or segmented body | Carry variation down the chain with phase delay, deliberate ground support and a controlled leading head. Check that the underside stays clear when the full body bends. |
| Dragon or flying creature | Start wing drive at the shoulder, follow through elbow and tip, and coordinate torso pitch, neck, jaw, tail and limb posture. Check wing roots and membranes in recovery and at extremes. |
| Multiple heads | Give each neck its own reach and gaze limits. Coordinate tracking and attack timing through a shared base while leaving each head independently movable. |

Keep idle motion subtle and purposeful. Give an attack anticipation, commitment, contact or release, follow-through and recovery. Shift the body and other limbs with the action so the force reads even without effects. Record the exact event frames or seconds and the intended moving socket or attachment for gameplay and VFX.

For game-controlled locomotion, default to **in-place**. Fit stride, phase offsets and speed to the proportions and support pattern. During stance, the sole should remain planted in world space as the controller advances. Keep body weight over the support pattern and use suspension only where the gait calls for it. Record distance and direction per cycle and derive speed from distance divided by duration. When the clip owns translation, measure the motion as exported and apply that displacement once. Close repeatable loops in both pose and motion direction.

#### Optional contact recipe for a planted ground cycle

Use this example for ground limbs with two rigid links and an explicit ankle target. `phase` is normalized clip time, `offset` is the individual limb’s cycle offset, `travel` is the positive distance along Blender −Y per cycle and `stance` is that limb’s grounded fraction. Add the returned offsets to the authored neutral target, with the correct ground and sole thickness. Positive local Y moves the foot back through stance. The swing’s endpoint velocity matches stance, and lift begins and ends at zero height and vertical velocity. Fit a stable armature-space bend pole per limb. Shorten an unreachable stride or correct the pivot, instead of stretching the limb. Use walking targets only for an applicable support pattern.

```python
import math

import bpy
from mathutils import Vector


def planted_cycle(phase, offset, travel, stance, lift):
    """Local Y and Z offsets for an in-place limb, facing Blender -Y."""
    if travel <= 0 or not 0 < stance < 1 or lift < 0:
        raise ValueError("Use positive travel, 0 < stance < 1, and nonnegative lift")
    phase = (phase + offset) % 1.0
    half_stride = travel * stance / 2
    if phase <= stance:
        return -half_stride + travel * phase, 0.0
    swing = (phase - stance) / (1 - stance)
    smoothstep = swing * swing * (3 - 2 * swing)
    tangent = travel * (1 - stance) * swing * (1 - swing) * (1 - 2 * swing)
    return (half_stride * (1 - 2 * smoothstep) + tangent,
            lift * math.sin(math.pi * swing) ** 2)


def solve_knee(hip, ankle, bend_pole, upper, lower):
    """Return the joint in armature space for a rigid two-link chain."""
    if upper <= 0 or lower <= 0:
        raise ValueError("Both links need positive length")
    hip, ankle, bend_pole = Vector(hip), Vector(ankle), Vector(bend_pole)
    delta = ankle - hip
    length = delta.length
    if not abs(upper - lower) < length < upper + lower:
        raise ValueError("Target is unreachable without stretching")
    axis = delta / length
    toward_pole = bend_pole - hip
    bend = toward_pole - axis * toward_pole.dot(axis)
    if bend.length < 1e-7:
        raise ValueError("Choose a stable pole away from the limb axis")
    along = (upper * upper - lower * lower + length * length) / (2 * length)
    height = math.sqrt(max(0.0, upper * upper - along * along))
    return hip + axis * along + bend.normalized() * height


def sample_sole(obj, vertex_ids, frame, controller_delta=(0, 0, 0)):
    """Return (lowest Z, sample centroid) of a known support patch."""
    ids = tuple(vertex_ids)
    if not ids:
        raise ValueError("Supply the vertex indices of the actual support patch")
    whole = math.floor(frame)
    bpy.context.scene.frame_set(whole, subframe=frame - whole)
    evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    mesh = evaluated.to_mesh()
    try:
        if any(index < 0 or index >= len(mesh.vertices) for index in ids):
            raise ValueError("Support indices do not match this evaluated mesh")
        offset = Vector(controller_delta)
        points = [evaluated.matrix_world @ mesh.vertices[i].co + offset for i in ids]
        return min(point.z for point in points), sum(points, Vector((0, 0, 0))) / len(points)
    finally:
        evaluated.to_mesh_clear()
```

For a constant-speed in-place test at unwrapped normalized clip time `t`, sample the exported sole with `controller_delta=(0, -travel * t, 0)`. That offsets the programmed rearward motion during stance. Use the actual controller path if speed or direction changes. Use zero additional displacement when the evaluated export already contains world travel. Identify support vertices on the reimported geometry because export can reorder indices. The centroid measures drift for a fixed patch, such as a fully planted sole. Use the specific toe or heel patch for a rolling contact.

### Inspect the exported motion

1. Export the finished asset and reimport it in a fresh Blender scene. Compare neutral dimensions, pivots, material bindings, action names and times, skinned mesh attachments and hierarchy against the editable source. Confirm separately exported clips use the same rig and bind pose.
2. Inspect every action in motion and at extremes. Observe actual weighted parts, alternate support, spine and tail motion, membrane clearance, jaws, optics and accessories. Capture useful side and three-quarter views, with a rear or close-up where needed. Measure planted sole height and world drift at frames and subframes within stance. Review their magnitude relative to foot size and intended camera, and distinguish full-sole stance from a deliberate toe or heel roll. Compare rigid pieces in their carrier’s local frame. Look for joint gaps, clipping, material or outline separation, uncontrolled stretching and foot penetration. Check repeat cycles across the wrap and compare pose and motion direction.
3. Correct the observed source issue, then re-export and inspect affected clips and views again. If continuous preview is unavailable, use sequential renders or representative samples and report the limit. Support measurements, file reimport, native Play and visual judgment are distinct checks.

### Deliver and stop

- Provide the packed editable rig `.blend`, an animated GLB or appropriate rigid-node export, and separate named baked clip files where required for Roblox import. Supply reproducible rig and animation scripts with required inputs and exact Blender commands. Keep originals in the handoff.
- Provide motion previews and a concise report with hierarchy, pivots, meaningful movable parts, axes and scale, clip durations, loop flags, travel or intended speed, events and attachment names, and the results you actually observed.
- Provide manual Studio steps. Import the model with Upload to Roblox disabled for local review. Inspect its scale, materials and hierarchy. Use Custom for a custom rig when appropriate. Enable Keep Zero Influence Bones if those bones carry required sockets or hierarchy. Import one baked action per file when the Studio workflow calls for it, such as importing each compatible FBX on the matching rig using the Animation Editor. For runtime playback use the matching rig’s `Animator` and authorized animation IDs. A non-humanoid rig can use an `AnimationController` containing an `Animator`. Recreate any required timing markers in the target workflow and verify their times. Confirm playback, loop settings, transitions and real movement speed in Play. [Studio importer](https://create.roblox.com/docs/studio/importer) · [Custom character animation import](https://create.roblox.com/docs/resources/beyond-the-dark/custom-characters) · [Using animations](https://create.roblox.com/docs/animation/using)

Use Blender and local export checks by default. For an explicit Studio request, inspect the connected Roblox Studio MCP tools and use their supported operations in an isolated test area. If MCP cannot perform the operation, give manual steps and report the pending check. Computer Use, GUI automation and simulated input are prohibited. Leave publication to a separately authorized step.
