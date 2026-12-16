# 04 · Create cinematic Roblox-native VFX

Attach this prompt with the approved model and any available animations, or identify the approved files already in the task. Copy the short input or use ordinary language. Deliver the effect itself, its source assets and a replayable demo.

## 1. Assign references and read the model

The **approved model and animations** determine the creature, proportions, materials, rig and motion. **Effect references** determine the appearance of named VFX. A model sheet is model context. Use only a relevant image or portion of an image for each effect.

| Input | Default | How to use it |
| --- | --- | --- |
| `VFX_INTENSITY` | Medium | Low, Medium, High or Extreme. A per-effect level in the description overrides this value. |
| `VFX_DESCRIPTION` | Auto | Name the effects you want and describe any changes to their references, such as a teal aura or a slower fade. |
| `VFX_REFERENCES` | None | Give each effect image a filename or attachment number, name the effect, and say what to take from it. Use as many as you need. |
| `STUDIO_PREVIEW` | Off | Local package and local checks. Use MCP to request native testing through an existing Roblox Studio MCP connection. |

One image, several images, a contact sheet, or a video can guide an effect. The toolkit sets no reference limit. Assign panels or timestamps when useful. Several references can inform one effect when their roles are clear. For example, “Image 1 = aura, use the tall lilac silhouette. Image 2 = aura, use the sparse sparks. Image 3 = attack, use the curved impact fan.” Follow explicit written changes first, then the assigned visual features, then Auto for unspecified details. Resolve obvious roles from the request. Treat None, Auto, and unfilled examples as defaults. Ask one focused question only if an essential ambiguity blocks meaningful work.

Measure the actual model, intended camera distance and facing. Inspect the real animation and its moving carriers. Preserve the approved geometry, scale, materials, studs, outlines, pivots, attachments, rig, clips and gameplay. Work in a separate VFX revision. Replace earlier effects only when requested, within that revision.

## 2. Give each effect a recognizable shape and a full beat

In the generated build notes, write a short **effect sheet**, one row per requested effect. Include its assigned reference or Auto choice, visible features to preserve, dominant shape and palette, focal point and negative space, and width × height × depth relative to the actual model. Record the player camera, main layer and supporting layers, moving anchor, direction, cue and ending. A still establishes the look. Describe any motion you infer and get attack synchronization from the actual clip or game cue. Implement directly from the sheet.

With Auto and no images, make a specific choice and proceed. Fit an aura to the creature's silhouette or growth, gather a weapon's charge along its real path, or release an asymmetric shape on the direction of a real strike. A tall flame envelope, low cloud and orbital ribbon have different proportions and motion. Develop only the effects requested or appropriate to the asset's use.

**Build the main shape first and inspect it with the accents off.** It should read at the player camera and keep the creature and its motion legible. Judge how much of the screen and body it actually covers. For a requested full-body aura, a few points or a belt-level ring leave the design incomplete. For a large strike, the frame after the flash still needs a substantial, directional body. Use a readable value hierarchy: darker broad backing where useful, a colored body with depth, and narrow bright edges or one hot focal point. Give each secondary layer a specific job, such as carrying the strike outward, showing a grounded hit or conveying weight as debris falls.

| Level | Art direction |
| --- | --- |
| Low | Compact coverage, controlled emission and a clean finish. Preserve the chosen shape. |
| Medium | A clear primary body, complementary motion and a readable transition or hit. |
| High | More reach or coverage, greater depth and a stronger payoff. Give an attack a distinct commitment, release and aftermath when its motion supports them. |
| Extreme | Stage a dramatic, evolving silhouette at gameplay distance. A body aura can surround the full intended figure and breathe through depth. A heavy attack can develop a broad moving crest, directional contact and a resolving aftermath. Keep the peak targeted and the body readable as it cools. |

Scale footprint, development, contrast and payoff before adding particle count or brightness. Preserve the requested motif at every level. A High aura can coexist with Low eyes and an Extreme attack. Keep quality and device cost separate from art direction. Trim secondary overdraw and debris before cutting the main shape in a reduced-cost preset.

## 3. Build the primary form in native layers

- **Body aura.** For a body-hugging veil, distribute overlapping soft masks across measured head, torso, limbs and other broad silhouettes as appropriate. Save each point in the appropriate rest carrier's local frame, then reposition it from that carrier's pose each frame. With a camera-facing plume, use a depth-tested `BillboardGui` (`AlwaysOnTop = false`) and an occluded anchor. Subtract the unit direction from that point toward the camera times a small, scaled depth offset. Keep widths and heights tied to each region. Use a wider tinted haze and tighter lighter core with shared placement and gentle staggered breathing. Check that the veil reaches the intended upper and lower silhouette, leaves the face and ink readable, and has volume from a second angle. A freely orbiting camera may need additional depth layers, oriented geometry or real particles. Use sparse drifting motes and local light spill after the mass reads. Use small fitted eye cores and soft halos on the actual eye carriers. Treat a localized charge as a separate shape that gathers toward its real release socket.
- **Swing and release.** Follow the precise moving edge during commitment. For a shaped slash or fold, sketch an asymmetric hook or crest with several stations, a fuller lead and tapered ends. Fit a continuous native Beam per broad backing, inner colored body and narrow hot ridge. Share the stations and lifecycle, with a slight rim offset and a lower or shorter wake as needed. Set each layer's width, color and opacity separately. For real parallax, combine curved layers with an oriented mesh, fragments or a second depth plane. Use a short two-socket Trail for actual carrier motion. For a projectile or beam, distinguish the moving head, wake and release, then end the head at the real contact while its detached wake drains.
- **Contact and aftermath.** Freeze the release and contact frames in world space. For a grounded strike, align the outward arc, pressure front or dust fan to the strike direction projected onto the contact plane. Where it fits the requested motif, build two uneven crests or stagger a directional pressure front after the first pulse. Keep the broad shape through the peak with controlled expansion, then thin, cool or fragment it. Ground sampled debris can arc under gravity and fade or sink. On a miss, keep the valid air response. Give any flash a short, local beat and keep the sustained effect readable after it.

Check the preserved finish under the intended lighting before judging effect colors. Keep a depth-tested aura around approved black ink. If an overlay such as a bright `Highlight` covers that ink, disable the overlay in the VFX revision and check the underlying model. Treat import and material problems separately from VFX. Keep camera effects optional and locally owned, and leave shared camera and Lighting state under the game's control.

Use the following native helper when a curved Beam fits the design. Create a Beam and two distinct Attachments under one scope-owned BasePart. Set Attachment0 and Attachment1, then call `Shape.fitBeam(beam, p0, q1, q2, p3)` with samples at 0, 1/3, 2/3 and 1 in carrier-local space. Convert world points with the carrier CFrame when needed. Set widths, fade, color and FaceCamera for each layer. Refit only while the shape moves.

~~~luau
-- Both attachments share one BasePart. Supply four samples in its local space.
local Shape = {}
local EPSILON = 1e-6

local function frameWithX(position, tangent, chord)
    local x = if tangent.Magnitude > EPSILON then tangent.Unit
        elseif chord.Magnitude > EPSILON then chord.Unit else Vector3.xAxis
    local up = if math.abs(x:Dot(Vector3.yAxis)) < 0.95 then Vector3.yAxis else Vector3.zAxis
    return CFrame.fromMatrix(position, x, (up - x * up:Dot(x)).Unit)
end

function Shape.fitBeam(beam, p0, q1, q2, p3, segments)
    local a0, a1 = beam.Attachment0, beam.Attachment1
    assert(a0 and a1 and a0 ~= a1 and a0.Parent and a0.Parent == a1.Parent
        and a0.Parent:IsA("BasePart"), "Use two separate attachments on one BasePart")
    -- Q1 and Q2 are samples at 1/3 and 2/3 of the cubic, not its control points.
    local r1 = q1 - (8 * p0 + p3) / 27
    local r2 = q2 - (p0 + 8 * p3) / 27
    local c1, c2 = 3 * r1 - 1.5 * r2, 3 * r2 - 1.5 * r1
    local t0, t1, chord = c1 - p0, p3 - c2, p3 - p0
    -- Beam adds +X * CurveSize0 at the start and subtracts +X * CurveSize1 at the end.
    a0.CFrame, a1.CFrame = frameWithX(p0, t0, chord), frameWithX(p3, t1, chord)
    beam.CurveSize0, beam.CurveSize1 = t0.Magnitude, t1.Magnitude
    beam.Segments = math.max(1, math.floor(segments or 12),
        #beam.Color.Keypoints - 1, #beam.Transparency.Keypoints - 1)
end

return Shape
~~~

## 4. Produce and align the art assets

Create original transparent masks, flipbooks or meshes where they determine the look. Use the assigned reference for shape, spacing, values and motion cues. Rasterize the needed effect only. Keep tintable RGB white or neutral with genuine alpha and a transparent border. Inspect alpha and edges on dark and light. Build a silhouette first, then derive the tight core, edge or glow from that same shape. Set a shared pivot, orientation, random seed, age and flipbook phase for layers that should line up. Let their colors and opacity curves differ. Use flipbooks for genuine moving forms with stable frame bounds. A still screenshot is a study, never a backdrop or a texture source for an entire scene.

Use normal alpha blending for dark separation and limited additive blending for light. A particle's glow contributes no surface lighting on its own. Use short, local lights for spill. Check particle orientation, Beam or Trail texture direction and the current supported flipbook layout. For a burst use `Enabled = false`, `Rate = 0`, and `:Emit(count)` at the cue. Give shed particles world-space behavior and keep their emitter alive until they finish.

The following stdlib Python starter makes an editable, irregular soft plume mask. Run `python make_aura_mask.py AuraVeil.png`. Adapt its opacity profile to the assigned design. A flame tongue or cloud may need a different outline. Use this only where it suits the effect.

~~~python
"""Usage: python make_aura_mask.py ./aura.png"""
import argparse
import math
import struct
import zlib
from pathlib import Path


def feather(distance, width):
    t = min(1.0, max(0.0, -distance / width))
    return t * t * (3.0 - 2.0 * t)


def opacity(x, y):
    angle = math.atan2(0.93 * y, x)
    lobes = 1 + 0.085 * math.sin(5 * angle + 1.1) + 0.027 * math.sin(13 * angle - 2)
    outer = feather(math.hypot(x, 0.93 * y) * lobes - 0.91, 0.53)
    inner = feather(math.hypot((x - 0.03) / 0.61, (y + 0.05) / 0.66) - 1, 0.76)
    curl = 0.82 + 0.13 * math.sin(14 * x - 9 * y + 2 * math.sin(6 * y))
    border = feather(max(abs(x), abs(y)) - 0.94, 0.14)
    return min(1, (0.64 * outer * curl + 0.47 * inner) * border)


def chunk(kind, payload):
    return (struct.pack(">I", len(payload)) + kind + payload
            + struct.pack(">I", zlib.crc32(kind + payload)))


def write_mask(path, size=128, samples=4):
    side = size * samples
    coordinates = [2 * (index + 0.5) / side - 1 for index in range(side)]
    rows = []
    for y in range(size):
        row = bytearray(b"\0")  # PNG per-row filter byte
        for x in range(size):
            alpha = sum(opacity(u, v)
                        for v in coordinates[y*samples:(y+1)*samples]
                        for u in coordinates[x*samples:(x+1)*samples])
            row.extend((255, 255, 255, round(255 * alpha / (samples * samples))))
        rows.append(row)
    assert not any(rows[0][4::4] + rows[-1][4::4])
    assert not any(row[4] or row[-1] for row in rows)
    header = struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0)
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
                     + chunk(b"IDAT", zlib.compress(b"".join(rows))) + chunk(b"IEND", b""))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("png", type=Path)
    args = parser.parse_args()
    write_mask(args.png)
~~~

Deliver the actual PNGs or mesh files and the source used to make them. List the slot, local file and assignment needed for each unresolved asset. Use a supplied, accessible Roblox content ID only for the correct texture. A locally embedded `EditableImage` is optional and needs its full decoder, ownership and permission handling if used. Build the available fallback to retain the main shape, direction and timing, for example translucent depth-tested geometry for a veil or untextured curved Beams for a strike. Label its visual limitations. A missing or unloaded mask leaves the custom look pending even if an ID string is present.

## 5. Bind the real cue and own the effects

Resolve exact live carrier paths and types before building an activation. Wait for required descendants outside the update loop and report a missing or ambiguous binding. Sample posed transforms through `Bone.TransformedWorldCFrame` or an actual attachment or part. Use original gameplay events or real `AnimationTrack:GetMarkerReachedSignal()` markers, with subscriptions set up before playback. A keyframe name alone supplies no event. If a marker is absent, use a documented clip-relative demo cue and explain what to bind for production.

Use only beats that fit the effect. A fast hit can start with a 0.03–0.15 s flash, a 0.15–0.4 s streak, a substantial body that develops over 0.35–1.2 s and a lower-contrast drain. These are tuning windows. Drive attached wind-up and commitment from clip time. Queue the real release cue once and read the live posed socket on that update before firing. Freeze its world frame and start a separate effect-age clock for the detached response. When a marker fires just before the clip stops, process the pending release before deciding whether an unfired attack should cancel. Use supplied contact data or a filtered raycast for cosmetic ground alignment, excluding the model and its effect root. Handle Terrain and misses explicitly. Preserve the server's existing gameplay authority.

Give persistent aura and eyes their own scope and each attack a separate scope. Replay replaces the old attack unless the design calls for a bounded overlap. Attack cancel clears its world leftovers straight away while presence continues. Natural completion stops emission and lets its last delayed layers, particles and Trail finish before disposal. Clear Trail history on immediate cancel, replacement and teleports. Close all owned resources on source removal, model replacement or controller teardown. Parent detached visuals outside the gameplay rig and keep them noncolliding, nontouching and nonquerying. Anchor only independent visual carriers when their motion needs it.

Reuse this `EffectScope` helper unchanged. It handles ownership and posed-frame lookup. Supply the concrete art, binding, controller and demo around it. Initialize generated instances inside `scope:run(...)`. Keep frame and scope callbacks synchronous. Register temporary instances under its root or with `own` before parenting them elsewhere. Use one ordered frame update for dependent transforms.

~~~luau
-- Original djafar1 helper: one disposable client scope per effect activation.
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local Scope = {}
Scope.__index = Scope

function Scope.worldFrame(anchor, offset)
    if typeof(anchor) ~= "Instance" or not anchor:IsDescendantOf(workspace) then return nil end
    local frame, node = offset or CFrame.identity, anchor
    while node and node:IsA("Attachment") do
        if node:IsA("Bone") then return node.TransformedWorldCFrame * frame end
        frame, node = node.CFrame * frame, node.Parent
    end
    if node and node:IsA("BasePart") then return node.CFrame * frame end
    return nil
end

local function owns(self, object)
    if typeof(object) ~= "Instance" then return false end
    if object == self.root or object:IsDescendantOf(self.root) then return true end
    for owner in pairs(self.owned) do
        if object == owner or object:IsDescendantOf(owner) then return true end
    end
    return false
end

function Scope.new(asset)
    assert(RunService:IsClient(), "Run cosmetic effects on the client")
    assert(typeof(asset) == "Instance" and asset:IsDescendantOf(workspace), "Supply the live source asset")
    local self = setmetatable({closed = false, asset = asset,
        connections = {}, tasks = {}, tweens = {}, owned = {}}, Scope)
    self.root = Instance.new("Folder")
    self.root.Name, self.root.Parent = "djafar1_VFX", workspace
    self:on(asset.Destroying, function() self:close() end)
    self:on(asset.AncestryChanged, function()
        if not asset:IsDescendantOf(workspace) then self:close() end
    end)
    return self
end

-- Callbacks must not yield. Schedule later beats with after(), never task.wait().
function Scope:run(callback, ...)
    if self.closed then return false end
    local ok, message = pcall(callback, ...)
    if not ok then
        self:close()
        warn("VFX callback failed: " .. tostring(message))
    end
    return ok
end

-- Register a NEW, still unparented instance before placing it outside root.
function Scope:own(object)
    assert(not self.closed, "This activation is closed")
    assert(typeof(object) == "Instance" and object.Parent == nil, "Own a newly created, unparented instance")
    assert(object ~= self.asset and not self.asset:IsDescendantOf(object), "Never own the source asset")
    self.owned[object] = true
    return object
end

function Scope:on(signal, callback)
    assert(not self.closed, "This activation is closed")
    local connection = signal:Connect(function(...) self:run(callback, ...) end)
    self.connections[connection] = true
    return connection
end

function Scope:after(seconds, callback)
    assert(not self.closed, "This activation is closed")
    assert(type(seconds) == "number" and seconds >= 0 and seconds < math.huge, "Use a finite nonnegative delay")
    local thread
    thread = task.delay(seconds, function()
        self.tasks[thread] = nil -- close() must not cancel its currently running task.
        self:run(callback)
    end)
    self.tasks[thread] = true
    return thread
end

function Scope:tween(target, info, goals, onCompleted)
    assert(not self.closed, "This activation is closed")
    assert(owns(self, target), "Tween only instances created for this scope")
    local tween = TweenService:Create(target, info, goals)
    self.tweens[tween] = true
    local connection
    connection = self:on(tween.Completed, function(state)
        self.tweens[tween], self.connections[connection] = nil, nil
        connection:Disconnect()
        tween:Destroy()
        if state == Enum.PlaybackState.Completed and onCompleted then onCompleted() end
    end)
    tween:Play()
    return tween
end

-- Immediate cancellation. Normal completion should first let the visible tail drain.
function Scope:close()
    if self.closed then return end
    self.closed = true -- Invalidate callbacks before cancellation can fire signals.
    for connection in pairs(self.connections) do pcall(connection.Disconnect, connection) end
    for thread in pairs(self.tasks) do pcall(task.cancel, thread) end
    for tween in pairs(self.tweens) do
        pcall(tween.Cancel, tween)
        pcall(tween.Destroy, tween)
    end
    for object in pairs(self.owned) do pcall(object.Destroy, object) end
    pcall(self.root.Destroy, self.root)
    self.connections, self.tasks, self.tweens, self.owned = {}, {}, {}, {}
end

return Scope
~~~

## 6. Review and deliver

- **Off.** Deliver the runnable package and inspect code, masks and available local geometry or UVs. Leave Studio closed. Blender is useful for authoring static art assets. Describe Roblox appearance, anchors, timing and cleanup as pending until verified natively.
- **MCP.** Use an existing Roblox Studio MCP connection and its supported local test capabilities. Keep the same renderer in the demo and the integration. If a capability is missing, finish the local package and identify the exact pending check. Use no Computer Use, GUI automation or automatic publishing in either mode.

During native review, compare the assigned visual features at approximately the intended framing and relative scale. Inspect steady-state presence and the relevant attack anticipation, release/contact, peak and decay. Check a second useful angle for freely viewed effects and run one full normal-speed cycle. Judge main shape, coverage, palette, negative space, direction, anchoring and motion. Fix the largest actual mismatch and recheck it. Exercise replay, cancel and drain on the shipped integration or demo where possible. Include a no-ground or missing-asset check when that fallback is part of the design. Record static/local checks, native execution and visual playback as separate evidence.

Deliver complete editable Luau, its asset files and generation sources, a short effect sheet, and one concise `SETUP.md`. Name the actual script locations and carrier paths, how cues are driven, where pending assets belong, and how to replay and remove the effect. Include only the checks actually run and the remaining steps for this asset.

[Roblox Beam](https://create.roblox.com/docs/reference/engine/classes/Beam) · [BillboardGui](https://create.roblox.com/docs/reference/engine/classes/BillboardGui) · [Animation events](https://create.roblox.com/docs/animation/events) · [ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter)
