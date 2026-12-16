"""Rebuild Straight Course as a local, self-contained GLB from Map.rbxlx.

Python 3.10+ and NumPy. This converter knows the block and Tilework conventions
of this example. It does not evaluate Luau, open Roblox URLs or contact a service.
"""
from collections import Counter, defaultdict
from pathlib import Path
import argparse
import json
import struct
import xml.etree.ElementTree as ET
import zlib

import numpy as np


# Right-handed XYZ. Each tuple is the outward normal, image right, image down.
# Clockwise screen coordinates need reversed indices for outward front faces.
FACES = np.array([
    [[1, 0, 0], [0, 0, -1], [0, -1, 0]],
    [[0, 1, 0], [0, 0, -1], [1, 0, 0]],
    [[0, 0, 1], [1, 0, 0], [0, -1, 0]],
    [[-1, 0, 0], [0, 0, 1], [0, -1, 0]],
    [[0, -1, 0], [0, 0, 1], [1, 0, 0]],
    [[0, 0, -1], [-1, 0, 0], [0, -1, 0]],
], dtype=float)
CORNER = np.array([[0, 0], [1, 0], [1, 1], [0, 1]], dtype=float)
assert np.allclose(np.cross(FACES[:, 2], FACES[:, 1]), FACES[:, 0])
MATERIAL = {272: 'Plastic', 512: 'Wood', 288: 'Light', 1568: 'Glass'}


def props(item):
    return {p.get('name'): p for p in item.find('Properties')}


def parts(path):
    """Stream completed blocks with their face assignments, discarding other services."""
    stack = []
    inside = False
    for event, elem in ET.iterparse(path, events=('start', 'end')):
        if elem.tag != 'Item':
            continue
        cls = elem.get('class')
        if event == 'start':
            stack.append(cls)
            if cls in ('Part', 'SpawnLocation'):
                inside = True
        else:
            if cls in ('Part', 'SpawnLocation'):
                assert stack[0] == 'Workspace'
                yield elem
                inside = False
            if not inside:
                elem.clear()
            stack.pop()


def tile_png(palette):
    """Generate an original seamless bevel in the GLB. No hosted image is embedded."""
    # Eight half-stud intervals cover one period of the two-stud checker.
    y, x = np.indices((256, 256))
    u, v = (x % 32 + .5) / 32 - .5, (y % 32 + .5) / 32 - .5
    major = np.maximum(abs(u), abs(v))
    edge = np.hypot(np.maximum(abs(u) - .179, 0), np.maximum(abs(v) - .179, 0))
    light = np.where(abs(u) >= abs(v), -np.sign(u), -np.sign(v))
    relief = np.where((edge > .020) & (edge < .078), .17 * light, 0.)
    relief -= .145 * np.exp(-((major - .268) / .037) ** 2)
    relief += .035 * (edge < .023)
    if palette:
        rgb = np.array(palette)[(x // 128 + y // 128) % 2]
    else:
        rgb = np.full((1, 1, 3), 234.)
    data = np.uint8(np.clip(rgb * (1. + relief[..., None]), 0, 255).round())

    def chunk(kind, raw):
        return struct.pack('>I', len(raw)) + kind + raw + struct.pack('>I', zlib.crc32(kind + raw))
    header = struct.pack('>IIBBBBB', 256, 256, 8, 2, 0, 0, 0)
    scan = b''.join(b'\0' + row.tobytes() for row in data)
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', header)
            + chunk(b'IDAT', zlib.compress(scan, 9)) + chunk(b'IEND', b''))


def surfaces(part):
    tiles = {}
    for item in part.findall('Item'):
        cls = item.get('class')
        if cls not in ('Texture', 'SurfaceGui'):
            continue
        p = props(item)
        face = int(p['Face'].text)
        if cls == 'Texture':
            span = float(p['StudsPerTileU'].text)
            assert span == float(p['StudsPerTileV'].text)
            phase = tuple(float(p['OffsetStuds' + k].text) for k in 'UV')
            tiles[face] = (span / 4, phase, ())
        elif item.find(".//Item[@class='ImageLabel']") is not None:
            grad = item.find(".//Item[@class='UIGradient']")
            palette = ()
            if grad is not None:
                values = np.fromstring(props(grad)['Color'].text, sep=' ').reshape(-1, 5)
                palette = tuple(tuple(int(round(c * 255)) for c in row[1:4])
                                for row in (values[0], values[-1]))
            tiles[face] = (.5, (0, 0), palette)
    return tiles


def blocks(path):
    batches = defaultdict(list)
    counts = Counter()
    for part in parts(path):
        p = props(part)
        assert 'shape' not in p or p['shape'].text == '1', 'Only block parts are supported'
        if float(p['Transparency'].text) >= 1:
            counts['helpers'] += 1
            continue
        counts['blocks'] += 1
        frame = np.array([float(v.text) for v in p['CFrame']])
        position = frame[:3]
        rotation = frame[3:].reshape(3, 3)
        size = np.array([float(v.text) for v in p['size']])
        color = int(p['Color3uint8'].text)
        rgb = np.array([(color >> shift) & 255 for shift in (16, 8, 0)]) / 255.
        material = MATERIAL[int(p['Material'].text)]
        name = p['Name'].text
        area = 'Spawn' if position[2] >= 0 else 'Biome%02d' % min(12, 1 + int(-position[2] // 100))
        if name == 'Floor' and np.allclose(size, (40, 5, 100)):
            area += '_Floor'
            counts['floors'] += 1
        face_map = surfaces(part)
        centers = position + (FACES[:, 0] * size / 2) @ rotation.T
        normals = FACES[:, 0] @ rotation.T
        extents = np.abs(FACES[:, 1:]) @ size
        corners = centers[:, None] + ((CORNER - .5) @ (FACES[:, 1:] * size)) @ rotation.T
        for f in range(6):
            pitch, origin, palette = face_map.get(f, (0, (0, 0), ()))
            # Flip a checker by one square instead of generating its opposite twice.
            if palette and palette[0] > palette[1]:
                palette = palette[::-1]
                origin = (2, 0)
            key = (area, material, bool(pitch), palette)
            uv = (CORNER * extents[f] + origin) / (8 * pitch) if pitch else CORNER
            tint = np.ones(3) if palette else rgb
            batches[key].append((corners[f], normals[f], uv, tint))
    assert counts['floors'] == 12 and counts['blocks'] > 0, counts
    print(dict(counts))
    return batches


class GLB:
    def __init__(self):
        self.binary = bytearray()
        self.views = []
        self.accessors = []
        self.materials = []
        self.images = []
        self.meshes = []
        self.nodes = []
        self.tile_ids = {}
        self.mat_ids = {}

    def add_view(self, payload, **kw):
        self.views.append(dict(buffer=0, byteOffset=len(self.binary), byteLength=len(payload), **kw))
        self.binary.extend(payload)
        self.binary.extend(b'\0' * (-len(self.binary) % 4))
        return len(self.views) - 1

    def attribute(self, array, kind, component=5126, **kw):
        data = np.ascontiguousarray(array, dtype={5126: '<f4', 5123: '<u2'}[component])
        if kind == 'VEC3' and not kw:
            kw.update(min=data.min(0).tolist(), max=data.max(0).tolist())
        view = self.add_view(data.tobytes(), target=34963 if kind == 'SCALAR' else 34962)
        self.accessors.append(dict(bufferView=view, componentType=component, type=kind, count=len(data), **kw))
        return len(self.accessors) - 1

    def material(self, family, tiled, palette):
        key = family, tiled, palette
        if key in self.mat_ids:
            return self.mat_ids[key]
        title = family + ('_Stud' if tiled else '_Matte')
        pbr = dict(metallicFactor=0, roughnessFactor={'Glass': .18, 'Wood': .9}.get(family, .68))
        mat = dict(pbrMetallicRoughness=pbr)
        if tiled:
            if palette not in self.tile_ids:
                view = self.add_view(tile_png(palette))
                self.tile_ids[palette] = len(self.images)
                self.images.append(dict(bufferView=view, mimeType='image/png', name='Relief%02d' % len(self.images)))
            pbr['baseColorTexture'] = dict(index=self.tile_ids[palette])
            if palette:
                title += '_Check%02d' % self.tile_ids[palette]
        if family == 'Glass':
            mat['alphaMode'] = 'BLEND'
            pbr['baseColorFactor'] = [1, 1, 1, .22]
        mat['name'] = title
        self.mat_ids[key] = len(self.materials)
        self.materials.append(mat)
        return len(self.materials) - 1

    def mesh(self, name, mid, faces):
        xyz, normals, uv, tint = map(np.array, zip(*faces))
        xyz = xyz.reshape(-1, 3)
        normals = normals.repeat(4, axis=0)
        # Roblox's default glTF importer maps file +Z to Studio front (-Z).
        # Rotate 180 degrees about Y on export so the imported course runs down -Z.
        xyz *= [-1, 1, -1]
        normals *= [-1, 1, -1]
        rgb = np.clip(tint, 0, 1)
        if 'baseColorTexture' in self.materials[mid]['pbrMetallicRoughness']:
            if 'Check' not in self.materials[mid]['name']:
                rgb = np.minimum(rgb * 255 / 234, 1)
        # glTF vertex colors are linear light. Store 16-bit RGBA with 4-byte alignment.
        rgb = np.where(rgb <= .04045, rgb / 12.92, ((rgb + .055) / 1.055) ** 2.4)
        rgba = np.c_[rgb, np.ones(len(faces))].repeat(4, axis=0)
        idx = (np.arange(len(faces))[:, None] * 4 + [0, 2, 1, 0, 3, 2]).ravel()
        attrs = dict(POSITION=self.attribute(xyz, 'VEC3'),
                     NORMAL=self.attribute(normals, 'VEC3'),
                     COLOR_0=self.attribute(np.rint(rgba * 65535), 'VEC4', 5123, normalized=True))
        if 'baseColorTexture' in self.materials[mid]['pbrMetallicRoughness']:
            attrs['TEXCOORD_0'] = self.attribute(uv.reshape(-1, 2), 'VEC2')
        prim = dict(attributes=attrs, material=mid, indices=self.attribute(idx, 'SCALAR', 5123))
        self.nodes.append(dict(name=name, mesh=len(self.meshes)))
        self.meshes.append(dict(name=name + '_Geometry', primitives=[prim]))

    def save(self, path):
        scene = dict(name='Straight Course', nodes=list(range(len(self.nodes))))
        doc = dict(asset=dict(version='2.0', generator='Straight Course block exporter'),
                   scenes=[scene], scene=0, nodes=self.nodes, meshes=self.meshes,
                   materials=self.materials, images=self.images, textures=[dict(source=i)
                   for i in range(len(self.images))], buffers=[dict(byteLength=len(self.binary))],
                   bufferViews=self.views, accessors=self.accessors)
        js = json.dumps(doc, separators=(',', ':'), allow_nan=False).encode()
        js += b' ' * (-len(js) % 4)
        with path.open('wb') as out:
            out.write(struct.pack('<4sIII4s', b'glTF', 2, 28 + len(js) + len(self.binary), len(js), b'JSON'))
            out.write(js)
            out.write(struct.pack('<I4s', len(self.binary), b'BIN\0'))
            out.write(self.binary)
        print(f'{len(self.nodes)} meshes, {len(self.images)} embedded tiles, {len(self.materials)} materials')
        print(path, path.stat().st_size, 'bytes')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('place', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    if args.place.suffix.lower() != '.rbxlx' or args.output.suffix.lower() != '.glb':
        parser.error('Expected an input .rbxlx and an output .glb')
    scene = GLB()
    for (area, family, tiled, palette), faces in sorted(blocks(args.place).items()):
        mid = scene.material(family, tiled, palette)
        # Limit the importer to 16,000 triangles per MeshPart. Keep section groups separate.
        for start in range(0, len(faces), 8000):
            name = f"{area}_{scene.materials[mid]['name']}_{1 + start // 8000:02d}"
            scene.mesh(name, mid, faces[start:start + 8000])
    scene.save(args.output)


if __name__ == '__main__':
    main()
