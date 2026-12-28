#!/usr/bin/env python3
"""soak.py: SOAK_MIN (30) minutes in the first level, on a game started with a save on its card (rome.py save): title, Chargement, then Lara
walks, turns, jumps, rolls, draws and fires her pistols, opens the inventory. Every minute: VBlanks a second, sound underruns, the seconds of
sound the device took (rule C46), unknown dispatches. Fails under 49 VBlanks a second in a minute, on an underrun or on unknown code."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steps import *
import rome                                             # title() and its logo test
MIN = float(os.environ.get('SOAK_MIN', 30))
def sound():
    a = call('audio_stats'); t = {x['name']: x for x in a['taps']}; h = t['host']
    return a['out'].get('underruns'), h['frames'] / h['rate'], t['spu_out']['audible'], t['cd_in']['audible']
MOVES = [('UP', 40), ('', 25), ('DOWN', 40), ('', 25), ('LEFT', 30), ('CROSS', 4), ('', 20), ('SQUARE', 8), ('', 60), ('TRIANGLE', 6), ('', 40),
         ('CROSS', 60), ('', 20), ('TRIANGLE', 6), ('', 40), ('RIGHT', 30), ('CIRCLE', 6), ('', 80), ('SELECT', 6), ('', 100), ('RIGHT', 6), ('', 60),
         ('TRIANGLE', 6), ('', 80)]
call('turbo', enabled=0); frames(200); rome.title(); press('DOWN', hold=8, after=90); press('CROSS', hold=8, after=300)
for i in range(4): press('CROSS', hold=8, after=420)
frames(600); shot('soak-start')
u0, s0, a0, c0 = sound(); t0 = time.time(); say('sound device:', call('audio_stats')['out'].get('mode'), 'underruns at the start', u0)
minute, f1, t1, u1, worst = 0, frame(), t0, u0, 99.0
while time.time() - t0 < MIN * 60:
    for keys, n in MOVES: put(1, keys); frames(n)
    put(1)
    if time.time() - t1 >= 60:
        minute += 1; f, t = frame(), time.time(); speed = (f - f1) / (t - t1); u, s, a, c = sound(); miss = call('dispatch_stats')['miss_total']
        worst = min(worst, speed)
        say(f'minute {minute}: {speed:.2f} VBlanks a second, underruns +{u - u1}, sound taken {(s - s0) / (t - t0):.3f} of the time, audible {a - a0} (CD {c - c0}), unknown {miss}')
        shot(f'soak-{minute:02d}')
        if (s - s0) / (t - t0) < 0.9 and os.environ.get('GAME_AUDIO', 'dummy') != 'dummy': fail(f'minute {minute}: the sound device takes nothing (C46)')
        if speed < 49 or u != u1 or miss: fail(f'minute {minute}: speed {speed:.2f}, underruns +{u - u1}, unknown {miss}')
        f1, t1, u1 = frame(), time.time(), u
u, s, a, c = sound()
say(f'soak: {(time.time() - t0) / 60:.1f} minutes, worst minute {worst:.2f} VBlanks a second, underruns {u - u0}, sound taken {(s - s0) / (time.time() - t0):.3f},',
    'interpreted', call('dirty_ram_stats')['insns_run'])
print('SOAK OK')
