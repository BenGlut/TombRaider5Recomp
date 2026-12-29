#!/usr/bin/env python3
"""film.py <folder> warm|hd|original|sound: one start of the game for the site's HD film. From power on the game is paused and only ever advanced picture
by picture, and every input is given at the same picture number: the three starts are the same run. To the streets of Rome by New Game, then SCENE
(the pad's inputs), every VBlank of it (50 a second):
  hd        frames-hd/: HD textures (the mod on from power on), dithering off
  original  frames-original/: the disc's textures (the mod off), the console's dithering
  sound     the same run at a stretch: sound.wav, then take.txt and inputs.txt for the three
A first start, warm, is thrown away: the first run after a build did not end with the same memory as the next ones.
No save state: the take must also work with engines where a loaded state does not bring the HD textures back (0.2.0). Needs the measure build
with the pack in place (a player's build keeps no history of the sound): tools/run/film.sh does it all. Heavy. After hdtake.py of Tomb Raider IV."""
import hashlib, json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steps import *
import rome                                             # gold(): the title's logo
OUT = os.path.abspath(sys.argv[1]); MODE = sys.argv[2]
NEED = 30 * 50; STAND = 600                             # STAND: pictures between the arrival in the street and the first filmed one
SCENE = [('', 60), ('UP', 90), ('UP+SQUARE', 30), ('UP', 80), ('LEFT', 25), ('UP', 90), ('RIGHT', 50), ('UP', 120), ('LEFT', 30), ('UP', 90),
         ('CIRCLE', 6), ('', 60), ('UP', 100), ('UP+SQUARE', 30), ('UP', 90), ('RIGHT', 40), ('UP', 100),
         ('TRIANGLE', 8), ('', 30), ('CROSS', 150), ('', 10), ('CROSS', 150)]           # then the dogs: draw the pistols and fire
SCENE.append(('', NEED - sum(n for _, n in SCENE)))
def step(n):
    while n > 0:
        k = min(n, 250); r = call('step', frames=k, wait=True); n -= k
        if not r.get('ok'): fail(f'step: {r}')
def tap(keys, after, hold=8): put(1, keys); step(hold); put(1); step(after)
def look(name):
    """A picture of the paused game (present_shot writes nothing while it is paused); None while the screen is off or shows 24-bit film."""
    p = f'{OUT}/{name}.png'
    if os.path.exists(p): os.remove(p)
    if not call('screenshot_hires', path=p).get('ok'): return None
    end = time.time() + 10
    while time.time() < end:
        if os.path.exists(p) and open(p, 'rb').read()[-8:-4] == b'IEND': return p
        time.sleep(0.02)
    fail(f'no picture {p}')
def logo():
    p = look('look'); return bool(p) and rome.LOGO < rome.gold(p) < rome.SCREEN
def title():
    """As rome.title(), in the game's own time: START past the films until the logo is there twice, two seconds apart."""
    for n in range(120):
        if logo():
            step(100)
            if logo(): step(150); return
        elif n > 3: tap('START', 0, 6)
        step(150)
    fail('the title was never seen')
def to_the_street():
    r = call('pause')
    if not r.get('ok'): fail(f'{r} (PSX_X_DEBUG_PAUSE=1 is missing)')
    m = 0 if MODE != 'original' else 1
    if call('dithering', mode=m).get('mode') != m: fail('the dithering did not change')
    if frame() > 850: fail(f'paused too late, at picture {frame()}')     # with no pack to load the game is at 220 already when the script connects
    step(900 - frame()); title(); tap('CROSS', 30)
    for _ in range(8): step(500); tap('CROSS', 0)                  # skips the film and the opening scenes; in the level it does nothing
    step(900 + STAND)
    if os.path.exists(f'{OUT}/look.png'): os.remove(f'{OUT}/look.png')
def applied(): return call('hd_textures')['applied_draws']
def samples():
    r = call('audio_wav', path=f'{OUT}/one.wav', tap=0, start=-1, count=1)
    if not r.get('ok'): fail(f'no sound: {r}')
    return r['tap_total']

to_the_street()
first, n0, a = frame(), applied(), samples() if MODE == 'sound' else 0
if MODE not in ('warm', 'sound'): os.makedirs(f'{OUT}/frames-{MODE}', exist_ok=True)
at = 0
for keys, n in SCENE:
    put(1, keys)
    if MODE in ('warm', 'sound'): step(n); continue
    for _ in range(n):
        step(1); p = f'{OUT}/frames-{MODE}/f{at:04d}.png'; at += 1
        if os.path.exists(p): os.remove(p)
        if not call('screenshot_hires', path=p).get('ok'): fail('no picture')
put(1)
if MODE == 'warm': print('FILM OK warm'); sys.exit()
mark = hashlib.sha256(b''.join(ram(0x80000000 + o, 0x4000) for o in range(0, 0x200000, 0x4000))).hexdigest()[:16]
miss = call('dispatch_stats').get('miss_total')
got = dict(first=first, end=frame(), memory=mark, hd_draws=applied() - n0, miss=miss)
json.dump(got, open(f'{OUT}/{MODE}.json', 'w')); say(MODE, got)
if miss != 0: fail('code was called that nobody translated')
if (MODE == 'hd') != bool(got['hd_draws']) and MODE != 'sound': fail(f"HD draws in the {MODE} run: {got['hd_draws']}")
if MODE == 'sound':
    b = samples()
    r = call('audio_wav', path=f'{OUT}/sound.wav', tap=0, start=str(a), count=str(b - a))
    if not r.get('ok'): fail(f'no sound.wav: {r}')
    os.remove(f'{OUT}/one.wav')
    hd, plain = (json.load(open(f'{OUT}/{m}.json')) for m in ('hd', 'original'))
    marks = [hd['memory'], plain['memory'], mark]
    same = 'the same' if len(set(marks)) == 1 else f'NOT the same ({", ".join(marks)})'
    with open(f'{OUT}/inputs.txt', 'w') as f:
        for keys, n in SCENE: f.write(f"{n} {keys or '-'}\n")
    open(f'{OUT}/take.txt', 'w').write(f'''Tomb Raider Chronicles (French disc, SLES-03333), the developer build of this version with the measure tools: the streets of Rome
pictures: hd/ and original/ f0000 to f{NEED - 1:04d}, {NEED} each, one for each VBlank (50 a second), internal resolution {os.environ.get('IR', 'native')}
hd/: HD Textures on (both passes, on since power on), dithering off. original/: the disc's textures, the console's dithering.
HD draws applied: {hd['hd_draws']} in the HD run, {plain['hd_draws']} in the original run.
two starts of the game by the same inputs, no save state; first filmed picture: {hd['first']} and {plain['first']}; the game's memory at the end: {same}.
sound: sound.wav, {b - a} samples at 44100 Hz stereo ({(b - a) / 44100:.1f} s), a third start by the same inputs (HD)
how it was played: by a script, not a person, with the pad (inputs.txt: pictures, buttons)
unknown dispatches: 0
''')
    say('sound', (b - a) / 44100, 's; memory', same)
    if len(set(marks)) != 1 or hd['first'] != plain['first']: fail('the three starts are not the same run')
print('FILM OK', MODE)
