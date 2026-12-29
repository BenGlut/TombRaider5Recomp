#!/usr/bin/env python3
"""update.py before|after: the save state across an update (tools/run/update.sh). Connects to the running game.
  before: (after rome.py save, the inventory still open) close it, save a state in slot 1, then walk; keeps the RAM at both places in logs/upd-*.bin.
  after:  (from the title) load the state of slot 1: Lara must stand where she stood when it was saved.
The logs/ dumps are game data: never committed."""
import os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steps import *
import rome                                             # title()

def dump(name):
    d = b''.join(ram(0x80000000 + a, 0x4000) for a in range(0, 0x200000, 0x4000)); open(f'{W}/logs/upd-{name}.bin', 'wb').write(d); return d
def state(op):
    r = call('savestate', op=op, slot=1)
    if not r.get('ok'): fail(f'savestate {op}: {r}')
    frames(300); s = call('savestate_status'); say('state', op, s)
    if not s.get('last_ok'): fail(f'savestate {op} was refused: {s}')

call('turbo', enabled=0)
if sys.argv[1] == 'before':
    press('TRIANGLE', hold=8, after=300)                                     # the card save leaves the inventory open
    state('save'); dump('saved'); shot('state-saved')
    press('UP', hold=100, after=400); dump('walked'); shot('state-walked-away')
else:
    frames(200); rome.title(); state('load'); frames(300); c = dump('loaded'); shot('state-loaded')
    a, b = (open(f'{W}/logs/upd-{n}.bin', 'rb').read() for n in ('saved', 'walked')); hits = 0
    for o in range(0, len(a) - 12, 4):
        p, q, r = (struct.unpack_from('<iii', d, o) for d in (a, b, c))
        if all(512 < v < 200000 for v in (p[0], p[2])) and -40000 < p[1] < 40000 and 200 < abs(p[0] - q[0]) + abs(p[2] - q[2]) < 16000 \
           and abs(r[0] - p[0]) < 64 and abs(r[2] - p[2]) < 64 and abs(r[1] - p[1]) < 64: hits += 1
    say(hits, 'places hold the position of the saved state again')
    if not hits: fail('the saved state did not bring its position back')
print('ROUTE OK')
