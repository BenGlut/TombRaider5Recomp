#!/usr/bin/env python3
"""hd_miss.py <folder>: which textured primitives of the film's scene find no picture of the pack, and why. The scene of film.py (same inputs),
measure build: every SAMPLE pictures the primitives of the renderer's GP0 ring are read, their pages and palettes from video memory, and each is
looked up in the pack's names (<folder>/hdnames.txt). A miss inside the quarter (128.., 128..) of a page is also looked up at twice its place:
the half size copy of a far surface, as Tomb Raider II stores them. tools/run/walls.sh tools/run/hd_miss.py does it all. Heavy."""
import collections, json, os, re, struct, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.argv = [sys.argv[0], sys.argv[1], 'hd']
exec(open(f'{here}/film.py', encoding='utf-8').read().split('\nto_the_street()\nfirst,')[0])
sys.path.insert(0, f'{here}/../assets')
from xxh3 import xxh3
SAMPLE = 50
names = collections.defaultdict(list)                 # upload hash -> (palette hash, x, y, w, h, first, last)
for line in open(f'{OUT}/hdnames.txt'):
    m = re.match(r'texupload-(?:ST)?P4-([0-9A-F]{16})-([0-9A-F]{16})-\d+x256-(\d+)-(\d+)-(\d+)x(\d+)-P(\d+)-(\d+)', line)
    if m: names[m[1]].append((m[2], *map(int, m.groups()[2:])))

def peek(x, y, w, h):
    out = []
    for at in range(y, y + h, 128):
        for left in range(x, x + w, 64):
            r = call('vram_peek', x=left, y=at, w=min(64, x + w - left), h=min(128, y + h - at)); row = r['hex']
            out.append((left - x, at - y, min(64, x + w - left), [int(row[i:i + 4], 16) for i in range(0, len(row), 4)]))
    words = [0] * (w * h)
    for left, at, wide, part in out:
        for j in range(len(part) // wide): words[(at + j) * w + left:(at + j) * w + left + wide] = part[j * wide:(j + 1) * wide]
    return words

def primitives(n):
    """-> (u first, u last, v first, v last, texture page word, palette word) of every textured primitive of a VBlank"""
    page = 0
    for e in call('gpu_frame_dump', frame=n, count=65536).get('entries', []):
        op = int(e['op'], 16); w = [int(x, 16) for x in e['w']]
        if op == 0xE1 and w: page = w[0] & 0x1FF
        elif 0x20 <= op < 0x40 and op & 4:
            step_, count = (3 if op & 16 else 2), (4 if op & 8 else 3)
            uv = [w[2 + i * step_] for i in range(count) if 2 + i * step_ < len(w)]
            if len(uv) < count: continue
            page = uv[1] >> 16 & 0x1FF
            us, vs = [x & 255 for x in uv], [x >> 8 & 255 for x in uv]
            yield min(us), max(us), min(vs), max(vs), page, uv[0] >> 16
        elif 0x60 <= op < 0x80 and op & 4:
            size = op >> 3 & 3; u, v, clut = w[2] & 255, w[2] >> 8 & 255, w[2] >> 16
            wh = {1: (1, 1), 2: (8, 8), 3: (16, 16)}.get(size) or (w[3] & 0xFFFF, w[3] >> 16)
            yield u, min(255, u + wh[0] - 1), v, min(255, v + wh[1] - 1), page, clut

hashes, cluts = {}, {}
def found(upload, x0, x1, y0, y1, pal):
    for ph, x, y, w, h, first, last in names.get(upload, ()):
        if x <= x1 and x0 < x + w and y <= y1 and y0 < y + h and '%016X' % xxh3(struct.pack('<%dH' % (last + 1 - first), *pal[:last + 1 - first])) == ph:
            return True
    return False

def why(p):
    u0, u1, v0, v1, page, clut = p
    if page >> 7 & 3: return 'not 4 bit', None
    px, py, cx, cy = (page & 15) * 64, (page >> 4 & 1) * 256, (clut & 63) * 16, clut >> 6 & 511
    if (cx, cy) not in cluts: cluts[cx, cy] = peek(cx, cy, 16, 1)
    pal = cluts[cx, cy]
    if u0 == u1 or v0 == v1: return 'single texel', None
    if px < 512: return 'page outside the level block', None
    if py not in hashes: hashes[py] = '%016X' % xxh3(struct.pack('<131072H', *peek(512, py, 512, 256)))
    upload, left = hashes[py], ((page & 15) - 8) * 256
    if upload not in names and (px, py) == (832, 256):                       # the page the game sends again on its own
        if 'page' not in hashes: hashes['page'] = '%016X' % xxh3(struct.pack('<16384H', *peek(px, py, 64, 256)))
        upload, left = hashes['page'], 0
    if upload not in names: return 'upload not in the pack', None
    if found(upload, left + u0, left + u1, v0, v1, pal): return 'picture', None
    if u0 >= 128 and v0 >= 128 and found(upload, left + 2 * (u0 - 128), left + 2 * (u1 - 128) + 1, 2 * (v0 - 128), 2 * (v1 - 128) + 1, pal):
        return 'half size copy', (upload, page, clut, p[:4])
    return 'no picture', (upload, page, clut, p[:4])

to_the_street()
count = collections.Counter(); missing = collections.Counter(); at = 0
for keys, n in SCENE:
    put(1, keys)
    for _ in range(n):
        step(1); at += 1
        if at % SAMPLE == 0:
            hashes.clear(); cluts.clear()
            for f in (frame() - 2, frame() - 1):                              # the game draws every other picture
                for p in primitives(f):
                    kind, key = why(p); count[kind] += 1
                    if key: missing[kind, key] += 1
put(1)
total = sum(count.values())
say(f'textured primitives {total} in {at // SAMPLE} samples')
for k, n in count.most_common(): say(f'count {k}: {n} ({100 * n / max(1, total):.1f} %)')
for (kind, (upload, page, clut, box)), n in missing.most_common(25):
    say(f'miss {n:4d} {kind:15s} upload {upload[:6]} page {page & 31:2d} palette {clut & 63},{clut >> 6} u{box[0]}-{box[1]} v{box[2]}-{box[3]}')
json.dump(dict(count=count, missing=[[k, list(v[:3]) + list(v[3]), n] for (k, v), n in missing.most_common()]), open(f'{OUT}/miss.json', 'w'))
print('MISS OK')
