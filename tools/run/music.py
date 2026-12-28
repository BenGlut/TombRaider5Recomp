#!/usr/bin/env python3
"""music.py <music.wav> [disc.bin]: is what the game plays from the drive the music of your disc? music.wav (film.py records it) is what the XA
decoder feeds the sound chip, after the game's own CD volume. It is cut in pieces of 4 s; each piece is searched among all XA channels of the disc by
its loudness over time, then checked sample by sample. Printed for each piece: the channel and the place found, the correlation of the samples
(1.000: the same sound) and the gain (the game's CD volume). Needs ffmpeg; decodes into a temporary folder and removes it. A few minutes."""
import array, glob, math, operator, os, subprocess, sys, tempfile, wave
SECTOR, RATE, STEP, PIECE = 2352, 44100, 2205, 4 * 20     # envelope: one value each 50 ms; a piece is 80 of them
W = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
wav = sys.argv[1]; disc = sys.argv[2] if len(sys.argv) > 2 else glob.glob(f'{W}/ISO/*.bin')[0]
f = open(disc, 'rb')
def data(lba): f.seek(lba * SECTOR + 24); return f.read(2048)
def files(lba, size):
    for i in range((size + 2047) // 2048):
        d = data(lba + i); at = 0
        while at < 2048 and d[at]:
            r = d[at:at + d[at]]; at += d[at]; name = r[33:33 + r[32]].decode('latin1').split(';')[0]
            if name in ('\x00', '\x01'): continue
            where, length = int.from_bytes(r[2:6], 'little'), int.from_bytes(r[10:14], 'little')
            if r[25] & 2: yield from files(where, length)
            else: yield name, where, length
def dot(a, b): return sum(map(operator.mul, a, b))
def envelope(s): return [math.sqrt(dot(s[i:i + STEP], s[i:i + STEP]) / STEP) for i in range(0, len(s) - STEP + 1, STEP)]
def left(path):
    w = wave.open(path); a = array.array('h', w.readframes(w.getnframes()))
    return a[0::w.getnchannels()]
def corr(a, b):
    n = len(a); sa, sb = sum(a), sum(b); va = dot(a, a) - sa * sa / n; vb = dot(b, b) - sb * sb / n
    return (dot(a, b) - sa * sb / n) / math.sqrt(va * vb) if va > 0 and vb > 0 else 0.0
game = left(wav); env = envelope(game)
pieces = []
for at in range(0, len(env) - PIECE + 1, PIECE):
    want = env[at:at + PIECE]; mean = sum(want) / PIECE; dev = [x - mean for x in want]; norm = math.sqrt(dot(dev, dev))
    if mean > 30 and norm: pieces.append(dict(at=at, dev=dev, norm=norm, best=[]))
if not pieces: sys.exit('MUSIC FAIL: music.wav is silent')
root = data(16)[156:190]
with tempfile.TemporaryDirectory() as tmp:
    for name, lba, size in files(int.from_bytes(root[2:6], 'little'), int.from_bytes(root[10:14], 'little')):
        if not name.endswith('.XA'): continue
        f.seek(lba * SECTOR)
        with open(f'{tmp}/{name}', 'wb') as out: out.write(f.read((size + 2047) // 2048 * SECTOR))
    def decode(name, ch):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'psxstr', '-i', f'{tmp}/{name}', '-map', f'0:{ch}', '-ar', str(RATE), f'{tmp}/one.wav'], check=True)
        return left(f'{tmp}/one.wav')
    for name in sorted(x for x in os.listdir(tmp) if x.endswith('.XA')):
        probe = subprocess.run(['ffprobe', '-v', 'error', '-f', 'psxstr', '-show_entries', 'stream=index', '-of', 'csv=p=0', f'{tmp}/{name}'],
                               capture_output=True, text=True, check=True)
        for ch in [x for x in probe.stdout.split() if x]:
            e = envelope(decode(name, ch)); sums, squares = [0.0], [0.0]
            for x in e: sums.append(sums[-1] + x); squares.append(squares[-1] + x * x)
            for p in pieces:
                top = (-2.0, 0)
                for at in range(0, len(e) - PIECE + 1):
                    s = sums[at + PIECE] - sums[at]; v = squares[at + PIECE] - squares[at] - s * s / PIECE
                    if v <= 0: continue
                    c = dot(p['dev'], e[at:at + PIECE]) / (p['norm'] * math.sqrt(v))
                    if c > top[0]: top = (c, at)
                p['best'] = sorted(p['best'] + [(top[0], name, ch, top[1])], reverse=True)[:3]
    same = 0
    for p in pieces:
        start = p['at'] * STEP + PIECE * STEP // 2; snip = game[start:start + 11025]      # 0.25 s in the middle of the piece
        found = (-2.0,)
        for _, name, ch, at in p['best']:
            s = decode(name, ch); mid = at * STEP + PIECE * STEP // 2
            def score(lag, k): b = s[mid + lag:mid + lag + 11025:k]; return corr(snip[::k], b) if len(b) == len(snip[::k]) else -2.0
            coarse = max(range(max(-4410, -mid), 4411), key=lambda lag: score(lag, 25))
            lag = max(range(max(coarse - 30, -mid), coarse + 31), key=lambda lag: score(lag, 1))
            b = s[mid + lag:mid + lag + 11025]; c = score(lag, 1)
            if c > found[0]: found = (c, name, ch, (mid + lag - PIECE * STEP // 2) / RATE, dot(snip, b) / (dot(b, b) or 1))
        c, name, ch, t, gain = found
        same += c > 0.95
        print(f'{p["at"] / 20:5.1f} s of the take: {name} stream {ch} at {t:6.1f} s, correlation {c:.3f}, gain {20 * math.log10(abs(gain) or 1e-9):+.1f} dB')
print(f'MUSIC: {same} of {len(pieces)} pieces are the disc\'s samples (correlation over 0.95)')
