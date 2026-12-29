#!/usr/bin/env python3
"""walls.py <folder>: the film's HD run again (film.py, same inputs, same pictures), and at PICKS what the engine drew there: the draws that asked
for a replacement and those that got one (two pictures, the game draws every other one), a screenshot, and every texture dumped by then (the
pack's names are read beside them: tools/assets/unnamed.py). For the surfaces that stay original. walls.sh does it all. Heavy."""
import json, os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.argv = [sys.argv[0], sys.argv[1], 'hd']
exec(open(f'{here}/film.py', encoding='utf-8').read().split('\nto_the_street()\nfirst,')[0])
PICKS = (400, 800, 900, 1499)                           # pictures of the take: a street seen from far, then walls seen from very near
def diag(): r = call('hd_textures'); return r['draw_queries'], r['ready_draws'], r['dumped_textures']
to_the_street()
at, got, skip = 0, {}, 0
for keys, n in SCENE:
    put(1, keys)
    for _ in range(n):
        if skip: skip -= 1
        elif at in PICKS:
            call('hd_textures', dump=1); a = diag(); step(2); b = diag(); call('hd_textures', dump=0)
            p = look(f'f{at:04d}'); got[at] = dict(asked=b[0] - a[0], got=b[1] - a[1], dumped=b[2] - a[2], picture=bool(p)); say(at, got[at]); skip = 1
        else: step(1)
        at += 1
put(1)
json.dump(got, open(f'{OUT}/walls.json', 'w'), indent=1)
print('WALLS OK')
