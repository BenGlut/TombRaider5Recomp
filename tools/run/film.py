#!/usr/bin/env python3
"""film.py <folder>: 30 seconds in the streets of Rome, from a new game: every VBlank of the game (50 a second) as frames/f0000.png and up, the
game's sound (sound.wav), the disc's XA alone (music.wav), take.txt. The inputs are SCENE below: a save state is taken, the scene is played picture by picture, the state is loaded
again and the scene is played at a stretch for the sound. Needs the measure build (a player's build keeps no history of the sound):
IR=4x PSX_X_DEBUG_PAUSE=1 tools/run/run.sh build-measure tools/run/film.py <folder>. Heavy. After the film.py of the Tomb Raider IV port."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steps import *
import rome                                             # title() and its logo test
OUT = os.path.abspath(sys.argv[1]); os.makedirs(f'{OUT}/frames', exist_ok=True)
NEED = 30 * 50
SCENE = [('', 60), ('UP', 90), ('UP+SQUARE', 30), ('UP', 80), ('LEFT', 25), ('UP', 90), ('RIGHT', 50), ('UP', 120), ('LEFT', 30), ('UP', 90),
         ('CIRCLE', 6), ('', 60), ('UP', 100), ('UP+SQUARE', 30), ('UP', 90), ('RIGHT', 40), ('UP', 100),
         ('TRIANGLE', 8), ('', 30), ('CROSS', 150), ('', 10), ('CROSS', 150)]           # then the dogs: draw the pistols and fire
SCENE.append(('', NEED - sum(n for _, n in SCENE)))
def step(n):
    while n > 0:
        k = min(n, 250); r = call('step', frames=k, wait=True); n -= k
        if not r.get('ok'): fail(f'step: {r}')
def state(op):
    r = call('savestate', op=op, slot=4)
    if not r.get('ok'): fail(f'savestate {op}: {r}')
    for _ in range(100):
        step(2); s = call('savestate_status')              # a state is written or read at a VBlank
        if not s.get('pending'):
            if not s.get('last_ok'): fail(f'savestate {op}: {s}')
            return
    fail(f'savestate {op} never done')
def totals():
    return [call('audio_wav', path=f'{OUT}/one.wav', tap=t, start=-1, count=1)['tap_total'] for t in (0, 1)]
def play(pictures):
    """The scene from its save state; returns, for the game's output (tap 0) and the disc's XA (tap 1), the samples at its first and after its last picture."""
    state('load'); a = totals()
    at = 0
    for keys, n in SCENE:
        put(1, keys)
        if not pictures: step(n); continue
        for _ in range(n):
            step(1); p = f'{OUT}/frames/f{at:04d}.png'; at += 1
            if os.path.exists(p): os.remove(p)
            if not call('screenshot_hires', path=p).get('ok'): fail('no picture')
    put(1)
    return a, totals()
call('turbo', enabled=0); frames(200); rome.title(); call('turbo', enabled=1)
press('CROSS', hold=8, after=30)
for _ in range(8): frames(500); press('CROSS', hold=8, after=0)          # as in rome.py: skips the film and the opening scenes
frames(900); call('turbo', enabled=0); frames(250)
f, t = frame(), time.time(); time.sleep(20); speed = (frame() - f) / (time.time() - t); say(f'{speed:.2f} VBlanks a second at {os.environ.get("IR", "native")}')
r = call('pause')
if not r.get('ok'): fail(f'{r} (PSX_X_DEBUG_PAUSE=1 is missing)')
state('save')
play(False)                                  # the first load of a run of the program does not replay the same (seen on Spyro)
play(True)
a, b = play(False)
for tap, name in ((0, 'sound.wav'), (1, 'music.wav')):     # music.wav: what the disc drive feeds in, to compare with the disc's XA
    r = call('audio_wav', path=f'{OUT}/{name}', tap=tap, start=str(a[tap]), count=str(b[tap] - a[tap]))
    if not r.get('ok'): fail(f'no {name}: {r}')
os.remove(f'{OUT}/one.wav')
miss = call('dispatch_stats').get('miss_total')
open(f'{OUT}/take.txt', 'w').write(f'''Tomb Raider Chronicles (French disc, SLES-03333), the developer build of this version with the measure tools: the streets of Rome
pictures: frames/f0000 to f{NEED - 1:04d}, {NEED}, one for each VBlank (50 a second), internal resolution {os.environ.get('IR', 'native')}
sound: sound.wav, {b[0] - a[0]} samples at 44100 Hz stereo ({(b[0] - a[0]) / 44100:.1f} s), the same inputs played again from the same save state
how it was played: by a script, not a person, with the pad
speed before the take: {speed:.2f} VBlanks a second (PAL: 50)
unknown dispatches: {miss}
''')
if miss != 0: fail('code was called that nobody translated')
print('FILM OK', NEED, 'pictures', f'{(b[0] - a[0]) / 44100:.1f} s of sound')
