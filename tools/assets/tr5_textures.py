"""tr5_textures.py: the textures of Tomb Raider Chronicles (PlayStation, 2000), read from the player's own disc. Python 3, standard library only.
After tr4_textures.py of TombRaider4Recomp (correct a fault there too).

Everything is in GAMEWAD.OBJ: 256 pairs (place, size), then the files. A level file holds a block of 512 KB of raw video memory, 512 words a line, the
area x 512..1023, y 0..511 (palettes of 16 colours in the last columns), which the game sends in two halves of 256 lines. Its place differs from
level to level: it is found by its end, a long run of lines whose palette columns are empty. In the level's data, tables of 16-byte records:
  a face of a room or of a model: (u0 v0, palette) (u1 v1, page) (u2 v2, -) (u3 v3, kind); a triangle's fourth pair is empty,
  a sprite:                       (left top right bottom, four s16) (palette, page) (u0 v0 u1 v1),
with the palette and the page as the graphics processor takes them."""
import collections, os, re, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xxh3 import xxh3

class Disc:
    """the files of a raw disc image (2352 bytes a sector): a .cue or its data track"""
    def __init__(self, path):
        if path.lower().endswith('.cue'):
            with open(path, encoding='utf-8', errors='replace') as f: name = re.search(r'FILE\s+"([^"]+)"', f.read())
            if not name: raise ValueError('no data file in ' + path)
            path = os.path.join(os.path.dirname(os.path.abspath(path)), name[1])
        self.f = open(path, 'rb'); top = self.sector(16)
        if top[1:6] != b'CD001': raise ValueError('not a disc image this tool can read: ' + path)
        self.files = {}; self.walk(struct.unpack_from('<I', top, 158)[0], struct.unpack_from('<I', top, 166)[0], '', 0)
    def sector(self, n):
        self.f.seek(n * 2352); s = self.f.read(2352); o = 24 if s[15:16] == b'\x02' else 16
        return s[o:o + 2048]
    def walk(self, lba, size, folder, depth):
        for n in range((size + 2047) // 2048):
            s = self.sector(lba + n); o = 0
            while o + 33 < len(s) and s[o]:
                length, flags = s[o + 32], s[o + 25]; name = s[o + 33:o + 33 + length]
                if name not in (b'\x00', b'\x01'):
                    at, big = struct.unpack_from('<I', s, o + 2)[0], struct.unpack_from('<I', s, o + 10)[0]
                    path = folder + name.decode('ascii', 'replace').split(';')[0]
                    if flags & 2:
                        if depth < 4: self.walk(at, big, path + '/', depth + 1)
                    else: self.files[path] = at, big
                o += s[o]
    def read(self, path, at=0, size=None):
        lba, whole = self.files[path]; size = whole - at if size is None else size
        first = at // 2048; raw = b''.join(self.sector(lba + first + n) for n in range((at % 2048 + size + 2047) // 2048))
        return raw[at % 2048:at % 2048 + size]

WAD = 'GAMEWAD.OBJ'
BLOCK = 0x80000
HALF = BLOCK // 2

def block_start(data):
    """-> where the texture block starts, or None: it ends where the longest run of lines with empty palette columns (and something beside them) ends"""
    best, run, end = 7, 0, None
    for y in range(len(data) // 1024):
        if data[y * 1024 + 896:y * 1024 + 1024].count(0) == 128 and data[y * 1024:y * 1024 + 896].count(0) < 896: run += 1; continue
        if run > best: best, end = run, y * 1024
        run = 0
    return end - BLOCK if end and end >= BLOCK and end % 2048 == 0 else None

def levels(disc):
    """-> [(number, place, size)] of the files of GAMEWAD.OBJ big enough to be a level"""
    head = struct.unpack('<512I', disc.read(WAD, 0, 2048))
    return [(i, head[2 * i], head[2 * i + 1]) for i in range(1, 256) if head[2 * i + 1] > BLOCK]

def parts(data):
    """-> (the texture block, the rest of the level file)"""
    start = block_start(data)
    if start is None: return None
    return data[start:start + BLOCK], data[:start] + bytes(-BLOCK % 16) + data[start + BLOCK:]

# What no table names: the font (the same in every level file; its palette is the line under the letters) and, beside it, one picture of the
# level with its own palette under it. As (x, y, w, h) in texels of the first half, then the palette's place in the video memory.
FIXED = ((256, 0, 256, 65, 592, 65), (256, 68, 256, 56, 576, 124))

# After the pause screen the game sends one page again on its own, the one at (832, 256) of the video memory: the engine then knows its
# pictures by that page's bytes alone. (half, first texel of the page in the half)
RESENT = (1, 1280)

def pieces(rest):
    """every rectangle the level's tables name: -> (half, x, y, w, h, place of the palette in the block)"""
    for parse, least in ((face, 8), (sprite, 4)):
        for page, clut, (u0, v0, u1, v1) in tables(rest, parse, least):
            x = u0 // 4 * 4; w = (u1 // 4 + 1) * 4 - x; h = v1 + 1 - v0
            if w >= 4 and h >= 2: yield page >> 4 & 1, x + ((page & 15) - 8) * 256, v0, w, h, (clut >> 6) * 1024 + ((clut & 63) * 16 - 512) * 2
    for x, y, w, h, px, py in FIXED: yield 0, x, y, w, h, py * 1024 + (px - 512) * 2

def known(clut, page):
    """a palette in the last columns of the block, a page of 4-bit texels inside it"""
    return clut & 63 >= 60 and clut >> 6 < 512 and page & 15 >= 8 and not page >> 9 and not page >> 7 & 3

def face(d, o):
    clut, = struct.unpack_from('<H', d, o + 2); page, = struct.unpack_from('<H', d, o + 6); kind, = struct.unpack_from('<H', d, o + 14)
    if not known(clut, page) or kind not in (0, 1, 2, 0xffff): return None
    us = d[o], d[o + 4], d[o + 8], d[o + 12]; vs = d[o + 1], d[o + 5], d[o + 9], d[o + 13]
    # Chronicles stores three records a texture: near, far, and one point of flat colour. The point keeps the run going (pieces() drops it: h = 1)
    if len(set(zip(us[:3], vs[:3]))) < 3 and len(set(zip(us[:3], vs[:3]))) != 1: return None
    n = 3 if (us[3], vs[3]) == (0, 0) and min(us[:3]) > 1 else 4      # a triangle's fourth pair is empty
    return page, clut, (min(us[:n]), min(vs[:n]), max(us[:n]), max(vs[:n]))

def sprite(d, o):
    l, t, r, b, clut, page = struct.unpack_from('<hhhhHH', d, o)
    u0, v0, u1, v1 = d[o + 12:o + 16]
    if not known(clut, page) or not (u0 < u1 and v0 < v1): return None
    if (l or t or r or b) and not (l < r and t < b and r - l <= 1024 and b - t <= 1024): return None     # zeros: set by the game later
    return page, clut, (u0, v0, u1, v1)

def tables(d, parse, least):
    """every record of the runs of at least `least` records that parse: the tables have no fixed place"""
    for phase in range(0, 16, 2):
        run = []
        for o in range(phase, len(d) - 15, 16):
            r = parse(d, o)
            if r: run.append(r)
            else:
                if len(run) >= least: yield from run
                run = []
        if len(run) >= least: yield from run

def outer(rects):
    """the rectangles no other one holds. A draw that meets two pictures of the same palette makes the engine put them together again for
    every polygon (11 pictures a second instead of 60); one that lies inside a single picture takes it as it is"""
    kept = []
    for x, y, w, h in sorted(rects, key=lambda r: (-r[2] * r[3], r)):
        if not any(a <= x and b <= y and x + w <= a + c and y + h <= b + e for a, b, c, e in kept): kept.append((x, y, w, h))
    return kept

def textures(disc, progress=lambda done, total: None, only=None, report=None):
    """-> {name under which the engine asks for it: (width, height, see-through, 15-bit colours)}; a colour of 0 is a hole.
    only: the numbers of the level files to read (default: all)"""
    files = [f for f in levels(disc) if only is None or f[0] in only]; named = {}; texels = {}; out = {}
    for i, (number, at, size) in enumerate(files):
        progress(i, len(files)); got = parts(disc.read(WAD, at, size))
        if not got: continue
        block, rest = got; new = 0
        halves = [block[:HALF], block[HALF:]]; hashes = ['%016X' % xxh3(h) for h in halves]
        start = RESENT[1] // 4 * 2; page = b''.join(halves[RESENT[0]][j * 1024 + start:j * 1024 + start + 128] for j in range(256))
        again = '%016X' % xxh3(page)
        for half, x, y, w, h, p in pieces(rest):
            # one upload as the engine knows it (its bytes and its width in words), one palette: the levels may share them
            where = [(hashes[half], 512, x)]
            if half == RESENT[0] and RESENT[1] <= x and x + w <= RESENT[1] + 256: where.append((again, 64, x - RESENT[1]))
            for upload, wide, left in where:
                if upload not in texels: texels[upload] = struct.unpack('<%dH' % (wide * 256), halves[half] if wide == 512 else page)
                rects = named.setdefault((upload, wide, block[p:p + 32]), set())
                new += (left, y, w, h) not in rects; rects.add((left, y, w, h))
        if report: report(number, new)
    for (upload, wide, palette), rects in named.items():
        m = texels[upload]; pal = struct.unpack('<16H', palette)
        for x, y, w, h in outer(rects):
            index = [m[(y + j) * wide + (x + k) // 4] >> ((x + k) % 4 * 4) & 15 for j in range(h) for k in range(w)]
            low, high = min(index), max(index)
            colours = [pal[v] for v in index]      # bit 15 kept: it says see-through, for a see-through face
            if not any(colours): continue
            see = any(c & 0x8000 for c in colours)
            # The engine hashes as many colours as the picture uses, from the palette's start. "STP4": it then takes the picture's
            # alpha as the see-through bit on a see-through face; under "P4" it draws it opaque
            name = 'texupload-%sP4-%s-%016X-%dx256-%d-%d-%dx%d-P%d-%d.png' % (
                'ST' if see else '', upload, xxh3(palette[:2 * (high - low + 1)]), wide, x, y, w, h, low, high)
            out[name] = w, h, see, colours
    return out

if __name__ == '__main__':          # what the disc holds, level by level: tr5_textures.py <disc.cue> [level numbers]
    d = Disc(sys.argv[1])
    t = textures(d, only=[int(a) for a in sys.argv[2:]] or None, report=lambda *a: print('level file %2d %6d new rectangles' % a, flush=True))
    print(len(t), 'textures in all')
