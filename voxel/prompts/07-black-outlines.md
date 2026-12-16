# 07 · Add a native Roblox black outline

Attach this prompt and identify the approved character. Keep `OUTLINE DESCRIPTION: Auto` for automatic grouping and `VIEW: Auto` for the existing gameplay or presentation camera. You can name a specific overlap to prioritize.

**Studio prerequisite.** Use the intended open Roblox Studio session with a working Roblox Studio MCP connection. Inspect the available MCP capabilities and confirm the exact place and target before editing. Use MCP for all Studio execution, inspection and supported import or playback. Exclude Computer Use and GUI automation. Use an existing import when possible. If the approved asset is local, use a supported MCP setup route with existing authorization for any required upload. Keep the work local and unpublished unless the user authorizes publication. If connection, target or import capability is missing, deliver the local setup with the exact native step pending.

## Establish the exterior

Work in an authorized test or working instance. Locate the live creature Model from the request and instance paths. Inspect its real render parts, rig, Animator, attachments, PrimaryPart, parent dependencies, VFX and existing Highlights. Check for effects stored elsewhere that target the creature. Start the comparison with the clean approved render geometry. Exclude an older outline from this working comparison and preserve original assets and other systems' selection or damage effects.

Create one native `Highlight` with the complete character as explicit `Adornee`, transparent fill, opaque black outline, and `Occluded` depth. Use RGB `6, 6, 6` unless the user specified another black. Roblox controls the stroke width. This effect adds zero asset triangles and lives in Studio or the runtime, with the clean GLB as the geometry source. Keep the active count small for rendering cost.

## Separate only overlaps that need a line

1. At the intended screen size, inspect the exterior and name the two masses that merge in a useful pose. A single target draws the outer rim, so an arm crossing the torso can lose its inner edge. Keep the single effect if the important shapes already read.
2. For a crossing that matters, use the fewest coherent, disjoint targets. Keep a full moving chain and attached details together, such as an arm with its hand, cuff and armor. Use a body target for the remaining visible creature geometry. A pair of appendages can share a region when they need separation only from the body. For a leg crossing in profile, separate the actual overlapping legs rather than imposing a standard left/right split.
3. Retarget the primary Highlight to the body and add one per necessary region, with identical settings and **no whole-character effect in separated mode**. Keep membership stable during animation and camera changes. Every visible creature BasePart belongs to one target, with unrelated visual geometry outside the targets where possible.
4. Compare at the same camera, pose, lighting and subject size. Keep the split only when the chosen crossing reads and quiet joins stay continuous. Add another region only for a specific crossing still lost between two parts of the same target.

Use actual Models and independently renderable BaseParts. Bones, face selections, UV islands and lists of references cannot act as a separate render target. Inspect appearance and motion to identify parts whose import names are ambiguous. Occluded depth hides fully covered parts. If a fused mesh or a path-dependent rig cannot safely provide the targets, keep the exterior result and identify the unresolved overlap.

## Apply and remove it safely

Prefer existing render branches. If grouping the working copy is safe, validate membership before changing parents and record original parents and transforms for rollback. Check direct-child lookups, Humanoid or custom rig paths, attachments, welds and animation. Preserve all meshes and skinning, pivots, PrimaryPart, controllers, bindings, clips, materials, studs and existing VFX. Use the exterior setup when grouping would disrupt any of those systems.

Embed this helper as a ModuleScript in the generated setup. Call `exterior(character)`, `separate(character, body, {regionA, regionB})` or `clear(character)` with actual instances. The helper manages effects only. By default it checks all BaseParts with `Transparency < 1` under the character. For separation in a hierarchy with unrelated visible geometry, pass the inspected creature-only list as the fifth argument to `separate`, after the optional color. The listed parts must have disjoint coverage and excluded visible parts must sit outside the chosen render targets. Inspect whole-Model exterior coverage separately when helpers share that hierarchy.

~~~luau
-- ModuleScript. This manages Highlight instances. It never reparents the rig.
local CreatureHighlights = {}
local ownerName = "CreatureHighlightOwner"
local defaultColor = Color3.fromRGB(6, 6, 6)

local function checkCharacter(character)
    assert(typeof(character) == "Instance" and character:IsA("Model"), "Pass the complete creature Model.")
end

local function checkColor(color)
    assert(color == nil or typeof(color) == "Color3", "The outline color must be a Color3.")
    return color or defaultColor
end

local function checkList(list, label)
    assert(type(list) == "table" and #list > 0, "Supply a nonempty array for " .. label)
    local count = 0
    for key in pairs(list) do
        assert(type(key) == "number" and key % 1 == 0 and key >= 1 and key <= #list,
            "Use a dense array for " .. label)
        count += 1
    end
    assert(count == #list, "Use a dense array for " .. label)
end

local function visiblePart(part)
    return typeof(part) == "Instance" and part:IsA("BasePart") and part.Transparency < 1
end

local function ownedEffects(character)
    local found = {}
    for _, object in character:GetDescendants() do
        if object:IsA("Highlight") then
            local owner = object:FindFirstChild(ownerName)
            if owner and owner:IsA("ObjectValue") and owner.Value == character then
                table.insert(found, object)
            end
        end
    end
    return found
end

local function checkTargets(character, body, regions, renderParts)
    checkList(regions, "separation regions")
    local targets = {}
    local function include(target)
        assert(typeof(target) == "Instance" and (target:IsA("Model") or target:IsA("BasePart")),
            "Each target must be a Model or a BasePart.")
        assert(target ~= character and target:IsDescendantOf(character),
            "Each target must be inside the creature: " .. target:GetFullName())
        for other in pairs(targets) do
            assert(other ~= target and not other:IsDescendantOf(target) and not target:IsDescendantOf(other),
                "Overlapping targets: " .. target:GetFullName() .. " and " .. other:GetFullName())
        end
        targets[target] = true
    end
    include(body)
    for _, region in ipairs(regions) do include(region) end

    local intended
    if renderParts ~= nil then
        checkList(renderParts, "visible creature parts")
        intended = {}
        for _, part in ipairs(renderParts) do
            assert(visiblePart(part) and part:IsDescendantOf(character),
                "List only visible creature BaseParts inside the character.")
            assert(not intended[part], "Duplicated visible part: " .. part:GetFullName())
            intended[part] = true
        end
    end

    local covered = {}
    for _, part in character:GetDescendants() do
        if visiblePart(part) then
            local match = targets[part] and part or nil
            local branch = part.Parent
            while not match and branch ~= character do
                if targets[branch] and branch:IsA("Model") then match = branch end
                branch = branch.Parent
            end
            if intended and not intended[part] then
                assert(not match, "Excluded geometry is inside an outline target: " .. part:GetFullName())
            else
                assert(match, "Assign this visible part to a target: " .. part:GetFullName())
                covered[match] = true
            end
        end
    end
    for target in pairs(targets) do
        assert(covered[target], "Target has no visible creature parts: " .. target:GetFullName())
    end
end

local function install(character, mainTarget, regions, color)
    local desired = {[character] = mainTarget}
    for _, region in ipairs(regions) do desired[region] = region end
    local existing = {}
    for _, ink in ownedEffects(character) do
        local parent = ink.Parent
        if desired[parent] and not existing[parent] then
            existing[parent] = ink
        else
            ink:Destroy()
        end
    end
    for parent, target in pairs(desired) do
        local ink = existing[parent]
        if not ink then
            ink = Instance.new("Highlight")
            ink.Name = parent == character and "Silhouette Outline" or "Part separation"
            local owner = Instance.new("ObjectValue")
            owner.Name = ownerName
            owner.Value = character
            owner.Parent = ink
        end
        ink.Adornee = target
        ink.FillTransparency = 1
        ink.OutlineTransparency = 0
        ink.OutlineColor = color
        ink.DepthMode = Enum.HighlightDepthMode.Occluded
        ink.Enabled = true
        ink.Parent = parent
        existing[parent] = ink
    end
    return existing[character]
end

function CreatureHighlights.exterior(character, color)
    checkCharacter(character)
    return install(character, character, {}, checkColor(color))
end

function CreatureHighlights.separate(character, body, regions, color, renderParts)
    checkCharacter(character)
    checkTargets(character, body, regions, renderParts)
    return install(character, body, regions, checkColor(color))
end

function CreatureHighlights.clear(character)
    checkCharacter(character)
    local previous = ownedEffects(character)
    for _, ink in previous do ink:Destroy() end
    return #previous
end

return CreatureHighlights
~~~

## Validate and deliver

Reapply once to check a stable managed count and clear or restore the outline once. Exterior rollback removes the obsolete secondary effects and retargets the primary to the whole character. Apply the chosen setup to the actual spawn after its parts exist, with a single runtime owner. Recheck membership for replacements, equipment or LOD when relevant.

Use the smallest useful set of Studio views. When a split is needed, capture one matched before/after at gameplay size and check the relevant idle, gait or attack pose from the existing motion. Check the important overlap, outline occlusion, quiet joins, original material detail and that the parts still move together. Use Play-client playback through MCP where available. Label held Studio Edit poses, Play-client playback and any pending native checks separately. Report the exact targets, active Highlight count, zero added triangles, where to apply or clear the setup, and any unresolved overlap.

[Roblox Highlight](https://create.roblox.com/docs/reference/engine/classes/Highlight) · [Studio Highlight workflow](https://create.roblox.com/docs/effects/highlighting)
