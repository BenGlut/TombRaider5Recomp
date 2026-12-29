#!/usr/bin/env python3
"""level.py find | end: the end of the first level. The level is NOT played through: the game's own "level done" byte is written, the one the finish
trigger of a level sets, and the game does the rest (its loading screen, the next level).
  find: New Game into Rome, then each PAIR below is read (current level 1, "done" 0) and tried. The pairs are the places where the disc's program
        writes "a byte + 1" into another byte close by, as the finish trigger does.
  end:  New Game into Rome, the byte written, the loading screen, level 2, a walk in it, the figures.
French disc (SLES-03333). Needs a test card with no save (the title then offers New Game first)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steps import *
import rome
CURRENT, DONE = 0x800A3B08, 0x800A3A54          # French disc, SLES-03333: what `find` found on 2026-12-29
PAIRS = [(CURRENT, DONE), (0x800A2E10, 0x800A2E11), (0x800A2A4E, 0x800A2A4D), (0x800A523B, 0x800A524C), (0x800A5219, 0x800A5237), (0x800A56A8, 0x800A56A9)]
def state(op, slot):
    r = call('savestate', op=op, slot=slot)
    if not r.get('ok'): fail(f'savestate {op}: {r}')
    for _ in range(200):
        frames(2); s = call('savestate_status')
        if not s.get('pending'):
            if not s.get('last_ok'): fail(f'savestate {op}: {s}')
            return
    fail(f'savestate {op} never done')
def dump(): return b''.join(ram(0x80000000 + a, 0x4000) for a in range(0, 0x200000, 0x4000))
def begin():
    """From the title: New Game, then 900 frames in the level."""
    press('CROSS', hold=8, after=30)
    for _ in range(8): frames(500); press('CROSS', hold=8, after=0)              # skips the film and the opening scenes
    frames(900)
def done_to_next(current, done, look=False):
    """Writes the byte, goes on with CROSS; true when the current level's number becomes 2."""
    call('write_ram', addr=hex(done), val='0x2'); frames(150)
    if u8(done) == 2 and u8(current) != 2: return False                          # nobody took it
    if look: shot('between')
    for i in range(12):
        if u8(current) == 2: return True
        press('CROSS', hold=8, after=0); frames(300)
    return u8(current) == 2
def start():
    call('turbo', enabled=0); frames(200); rome.title(); call('turbo', enabled=1)
def walk_level_two():
    frames(1200); shot('level-2'); a = pixels(shot('look'))
    for keys, n in (('UP', 120), ('LEFT', 40), ('UP', 120), ('RIGHT', 80), ('UP', 120)): put(1, keys); frames(n); put(1); frames(20)
    shot('level-2-walked'); call('turbo', enabled=0); rome.sound('level 2'); rome.speed()
    if same(a, pixels(shot('look')), 0.02): fail('the picture did not change: not in a level')
mode = sys.argv[1]
if mode == 'find':
    start(); title = {a: u8(a) for p in PAIRS for a in p}; begin(); shot('l1'); state('save', 4)
    for p, q in PAIRS:
        now = (u8(p), u8(q)); say(f'{p:#x} {q:#x}: at the title {title[p]} {title[q]}, in Rome {now[0]} {now[1]}')
    for p, q in PAIRS:
        if (u8(p), u8(q)) != (1, 0): continue
        if done_to_next(p, q):
            say(f'FOUND: current level {p:#x}, level done {q:#x}')
            state('load', 4); frames(20)
            if not done_to_next(p, q, look=True): fail('the same byte did not do it twice')
            walk_level_two(); rome.interpreted(); report(); print('LEVEL OK'); sys.exit(0)
        shot('tried'); state('load', 4); frames(20)
    fail('none of the pairs ends the level')
else:
    start(); begin(); shot('level-1'); call('turbo', enabled=0); rome.sound('level 1'); call('turbo', enabled=1)
    if u8(CURRENT) != 1: fail(f'the current level is {u8(CURRENT)}, not 1')
    if not done_to_next(CURRENT, DONE, look=True): fail('level 2 never came')
    say('level 2 reached'); walk_level_two(); rome.interpreted(); report(); print('LEVEL OK')
