#!/usr/bin/env python3
"""soak.py: SOAK_MIN (30) minutes in the first level, on a game started with a save on its card (rome.py save): title, Chargement, a state
saved in slot 3, then Lara walks, turns, jumps, rolls, draws and fires her pistols and opens the inventory, on another heading at every round.
Only real play is counted: every half minute her health and position are read. Dead, not moving at all, or at the same place three times:
the state is loaded again and that half minute is not counted. Also each half minute: VBlanks a second, sound underruns, unknown
dispatches. Fails under 49 VBlanks a second, on an underrun outside a state load or on unknown code. A picture every two minutes and at
each half minute not counted: look at them before a figure is written. Last line: played X of Y minutes, N deaths, sound heard Z s."""
import os, random, struct, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steps import *
import rome                                             # title() and its logo test
MIN = float(os.environ.get('SOAK_MIN', 30))
LARA = 0x801CBA90       # x, y, z (int32), her health (int16) 30 bytes before. French disc, streets of Rome: found in saved memory dumps
MOVES = [('UP', 40), ('', 25), ('DOWN', 40), ('', 25), ('LEFT', 30), ('CROSS', 4), ('', 20), ('SQUARE', 8), ('', 60), ('TRIANGLE', 6), ('', 40),
         ('CROSS', 60), ('', 20), ('TRIANGLE', 6), ('', 40), ('RIGHT', 30), ('CIRCLE', 6), ('', 80), ('SELECT', 6), ('', 100), ('RIGHT', 6), ('', 60),
         ('TRIANGLE', 6), ('', 80)]
rng = random.Random(1)

def lara():
    d = ram(LARA - 30, 42); return struct.unpack_from('<h', d)[0], struct.unpack_from('<iii', d, 30)
def alive(hp): return 0 < hp <= 1000
def far(p, q): return max(abs(p[0] - q[0]), abs(p[2] - q[2]))
def sound():
    a = call('audio_stats'); t = {x['name']: x for x in a['taps']}; h = t['host']
    return a['out'].get('underruns'), h['frames'] / h['rate'], t['spu_out']['audible'] / t['spu_out']['rate']
def state(op):
    r = call('savestate', op=op, slot=3)
    if not r.get('ok'): fail(f'savestate {op}: {r}')
    frames(200); s = call('savestate_status')
    if not s.get('last_ok'): fail(f'savestate {op} was refused: {s}')
def half_minute():
    """Rounds of moves for 30 s or until she dies; what was read of her after each move."""
    seen, t0 = [lara()], time.time()
    while time.time() - t0 < 30:
        turn = [(rng.choice(('LEFT', 'RIGHT')), rng.randrange(5, 45)), ('UP', rng.randrange(40, 150))]
        for keys, n in turn + MOVES:
            put(1, keys); frames(n); seen.append(lara())
            if not alive(seen[-1][0]): put(1); return steady(seen)
    put(1)
    for _ in range(2): frames(20); seen.append(lara())
    return steady(seen)
def steady(seen):
    """Without the lone reads far from both neighbours: with no button pressed the address holds, for an instant, a place 1332 units off."""
    return [s for i, s in enumerate(seen) if not (0 < i < len(seen) - 1 and far(s[1], seen[i - 1][1]) > 1024
                                                  and far(seen[i - 1][1], seen[i + 1][1]) < 512)]

call('turbo', enabled=0); frames(200); rome.title(); press('DOWN', hold=8, after=90); press('CROSS', hold=8, after=300)
for i in range(4): press('CROSS', hold=8, after=420)
frames(600); shot('soak-start')
hp, pos = lara()
if not alive(hp) or not all(512 < v < 200000 for v in (pos[0], pos[2])): fail(f'Lara is not where the script reads her: health {hp}, position {pos}')
state('save'); say('sound device:', call('audio_stats')['out'].get('mode'), 'health', hp, 'position', pos)
ran = played = heard = 0.0; deaths = loads = load_underruns = n = shown = 0; worst = 99.0; ends = []
while ran < MIN * 60:
    n += 1; f0, t0 = frame(), time.time(); u0, s0, a0 = sound()
    seen = half_minute()
    f1, t1 = frame(), time.time(); u1, s1, a1 = sound(); dt = t1 - t0; ran += dt
    speed = (f1 - f0) / dt; miss = call('dispatch_stats')['miss_total']; dead = not alive(seen[-1][0])
    reach = max(far(seen[0][1], p) for _, p in seen); ends.append(sorted(p for _, p in seen[-3:])[len(seen[-3:]) // 2])
    why = 'dead' if dead else 'did not move' if reach < 512 else \
          'same place three times' if len(ends) >= 3 and all(far(ends[-1], p) < 256 for p in ends[-3:]) else ''
    say(f'half minute {n}: {dt:.0f} s, {speed:.2f} VBlanks a second, underruns +{u1 - u0}, health {seen[-1][0]}, position {ends[-1]},',
        f'went {reach}, unknown {miss}', f'NOT COUNTED ({why})' if why else '')
    if (s1 - s0) / dt < 0.9 and os.environ.get('GAME_AUDIO', 'dummy') != 'dummy': fail(f'half minute {n}: the sound device takes nothing (C46)')
    if not dead: worst = min(worst, speed)
    if (not dead and speed < 49) or u1 != u0 or miss: fail(f'half minute {n}: speed {speed:.2f}, underruns +{u1 - u0}, unknown {miss}')
    if ran // 120 > shown: shown = int(ran // 120); shot(f'soak-{shown * 2:02d}min')
    if why:
        shot(f'soak-lost-{n:02d}'); deaths += dead; loads += 1; u = sound()[0]; state('load'); frames(100); load_underruns += sound()[0] - u; ends = []
    else: played += dt; heard += a1 - a0
say(f'soak: worst half minute {worst:.2f} VBlanks a second, {loads} states loaded (underruns while loading: {load_underruns}), interpreted',
    call('dirty_ram_stats')['insns_run'])
say(f'played {played / 60:.1f} of {ran / 60:.1f} minutes, {deaths} deaths, sound heard {heard:.0f} s')
print('SOAK OK')
