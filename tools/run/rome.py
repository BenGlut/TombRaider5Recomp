#!/usr/bin/env python3
"""rome.py save|load: New Game to the streets of Rome, the first level, then
  save: sound over 30 s, Lara walks forward, the inventory's Save writes the card; RAM (at the start, after the walk) and video memory in logs/.
  load: from a new start, the title's Load Game brings her back: Lara's x, y, z must be the ones of the walk, not the start's.
French disc (SLES-03333). Start the pair with no save on the test card: tools/run/rome.sh. After tools/run/angkor.py of Tomb Raider IV. The logs/ dumps are game data: never committed."""
import glob, os, struct, sys, time, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steps import *
def dump(name):
    d = b''.join(ram(0x80000000 + a, 0x4000) for a in range(0, 0x200000, 0x4000)); open(f'{W}/logs/ram-{name}.bin', 'wb').write(d); return d
def vram():
    image = bytearray(1024 * 512 * 2)
    for y in range(0, 512, 128):
        for x in range(0, 1024, 128):
            h = bytes.fromhex(call('vram_peek', x=x, y=y, w=128, h=128)['hex'])
            for row in range(128):                          # words come as 4 hex digits, value first
                line = b''.join(h[row * 256 + 2 * i:row * 256 + 2 * i + 2][::-1] for i in range(128))
                image[((y + row) * 1024 + x) * 2:((y + row) * 1024 + x + 128) * 2] = line
    open(f'{W}/logs/vram.bin', 'wb').write(image)
SAVES = os.environ.get('SAVES') or f'{W}/saves-test'       # the folder of the memory cards (player.sh: the kit's)
def saved(): return any(b'BESLES-03333' in open(f, 'rb').read() for f in glob.glob(f'{SAVES}/**/card*.mc?', recursive=True))
def sound(label, n=1800):
    a = call('audio_stats'); t = time.time(); frames(n); b = call('audio_stats'); t = time.time() - t
    taken = sum((y['frames'] - x['frames']) / y['rate'] for x, y in zip(a['taps'], b['taps']) if y['name'] == 'host' and y['rate'])
    say(label, {y['name']: y['audible'] - x['audible'] for x, y in zip(a['taps'], b['taps'])}, f'sound device took {taken:.1f} s in {t:.1f} s', 'underruns', b.get('out', {}).get('underruns'))
def speed(n=500):
    a, t = frame(), time.time(); time.sleep(n / 50); say(f'{(frame() - a) / (time.time() - t):.1f} VBlanks a second (PAL: 50)')
def interpreted(): d = call('dirty_ram_stats'); say('interpreted:', d['insns_run'], 'instructions; unknown dispatches:', call('dispatch_stats')['miss_total'])
LOGO, SCREEN = 0.08, 0.2            # the title; above 0.2 is the copyright screen, whose logo fills the picture and takes no press
def gold(path):
    """The share of golden pixels in the top quarter of a picture: the game's logo, which the title has and no film, demo or level has."""
    d = open(path, 'rb').read(); i, z = 8, b''
    while i < len(d):
        n, k = struct.unpack('>I4s', d[i:i + 8]); c = d[i + 8:i + 8 + n]; i += 12 + n
        if k == b'IHDR': w, h, depth, kind = struct.unpack('>IIBB', c[:10])
        elif k == b'IDAT': z += c
    q = 4 if kind == 6 else 3; line = w * q; raw = zlib.decompressobj().decompress(z, (h // 4) * (line + 1)); old = bytearray(line); gn = t = 0
    for y in range(h // 4):                       # the filters only look back: the rows below need not be read
        f = raw[y * (line + 1)]; r = bytearray(raw[y * (line + 1) + 1:(y + 1) * (line + 1)])
        if f:
            for x in range(line):
                a = r[x - q] if x >= q else 0; b = old[x]; c = old[x - q] if x >= q else 0
                if f == 1: v = a
                elif f == 2: v = b
                elif f == 3: v = (a + b) // 2
                else: pa, pb, pc = abs(b - c), abs(a - c), abs(a + b - 2 * c); v = a if pa <= pb and pa <= pc else b if pb <= pc else c
                r[x] = (r[x] + v) & 255
        old = r
        if y % 4 == 0:
            for x in range(0, line, 5 * q): R, G, B = r[x:x + 3]; t += 1; gn += R > 150 and G > 105 and R - B > 90 and 25 < R - G < 75
    return gn / t
def title():
    """Skips the films with START until the logo is there twice, two seconds apart. CROSS is pressed by the caller, only on the title."""
    for n in range(120):
        first = gold(shot('look'))
        if LOGO < first < SCREEN:
            frames(100); second = gold(shot('look'))
            if LOGO < second < SCREEN: say(f'title: golden share {first:.3f} then {second:.3f}'); frames(150); shot('title'); return
        elif n > 3: press('START', hold=6, after=0)
        frames(150)
    fail('the title was never seen')
def main():
    mode = sys.argv[1]
    if mode == 'save' and saved(): fail('the test card already holds a save: set saves-test aside first')
    if mode == 'load' and not saved(): fail('no save on the test card: run angkor.py save first')
    call('turbo', enabled=0); frames(200); title(); call('turbo', enabled=1)
    if mode == 'save':
        press('CROSS', hold=8, after=30)
        for _ in range(8): frames(500); press('CROSS', hold=8, after=0)          # skips the film and the opening scenes; in the level it does nothing
        frames(900); call('turbo', enabled=0); frames(120); shot('level'); vram(); dump('start'); sound('level'); speed()
        press('UP', hold=100, after=400); shot('walked'); dump('walked')
        if pixels(glob.glob(f'{OUT}/*-level.png')[-1]) == pixels(glob.glob(f'{OUT}/*-walked.png')[-1]): fail('Lara did not move: not in the level')
        press('SELECT', hold=8, after=150); press('LEFT', hold=8, after=120); shot('inv-save')
        press('CROSS', hold=8, after=240); shot('card-1')
        for i in range(2, 7):
            if saved(): break
            press('CROSS', hold=8, after=420); shot(f'card-{i}')
        frames(600); shot('after-save')
        if not saved(): fail('nothing was saved on the card')
        say('saved: BESLES-03333 is on the card')
    else:
        call('turbo', enabled=0); press('DOWN', hold=8, after=90); shot('title-down')
        press('CROSS', hold=8, after=300); shot('load-1')
        for i in range(2, 5): press('CROSS', hold=8, after=420); shot(f'load-{i}')
        frames(1200); shot('loaded'); dump('loaded'); speed()
        a, b, c = (open(f'{W}/logs/ram-{n}.bin', 'rb').read() for n in ('start', 'walked', 'loaded')); hits = []
        for o in range(0, len(a) - 12, 4):
            p, q, r = (struct.unpack_from('<iii', d, o) for d in (a, b, c))
            if all(512 < v < 200000 for v in (q[0], q[2])) and -40000 < q[1] < 40000 and abs(p[0] - q[0]) + abs(p[2] - q[2]) > 200 and abs(p[0] - q[0]) < 8192 and abs(p[2] - q[2]) < 8192 \
               and abs(r[0] - q[0]) < 64 and abs(r[2] - q[2]) < 64 and abs(r[1] - q[1]) < 64: hits.append((hex(0x80000000 + o), p, q, r))
        say(len(hits), 'places hold the walked position again after the load:', hits[:6])
        if not hits: fail('no position of the walk came back with the load')
        sound('loaded')
    interpreted(); shot('end')
    if call('dispatch_stats')['miss_total']: fail('code was called that nobody translated')
    print('ROUTE OK')
if __name__ == '__main__': main()
