"""Build dist/ and manifest.json from originals/<group>/<id>.png.

    python3 scripts/build.py

Needs Pillow. Each original is a square, transparent PNG. The build makes the
subject fully opaque, resizes with premultiplied alpha (no dark fringe), and
saves fresh files, so no metadata from the originals is carried over.
"""
import glob
import json
import os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIG = os.path.join(ROOT, 'originals')
DIST = os.path.join(ROOT, 'dist')
GROUPS = ['people', 'cyberpunk', 'aliens']

for size in ('512', '128'):
    os.makedirs(os.path.join(DIST, size), exist_ok=True)

items = []
for group in GROUPS:
    for path in sorted(glob.glob(os.path.join(ORIG, group, '*.png'))):
        pid = os.path.basename(path)[:-4]
        im = Image.open(path).convert('RGBA')
        r, g, b, a = im.split()
        a = a.point(lambda v: 255 if v >= 240 else v)
        im = Image.merge('RGBA', (r, g, b, a))
        for size in (512, 128):
            small = im.convert('RGBa').resize((size, size), Image.LANCZOS).convert('RGBA')
            small.save(os.path.join(DIST, str(size), pid + '.webp'), 'WEBP', quality=86, method=6)
            if size == 512:
                small.save(os.path.join(DIST, '512', pid + '.png'), 'PNG', optimize=True)
        items.append({'id': pid, 'label': pid.replace('-', ' ').capitalize(), 'group': group})

with open(os.path.join(ROOT, 'manifest.json'), 'w') as fh:
    # `format` is the manifest's own layout, not the release: that's the git tag.
    json.dump({'format': 1, 'groups': GROUPS, 'portraits': items}, fh, indent=2)
    fh.write('\n')
print(len(items), 'portraits')
