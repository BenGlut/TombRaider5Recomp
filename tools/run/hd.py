#!/usr/bin/env python3
"""hd.py: New Game into Rome with the HD mod on; at the title, in the first street, after a walk, in the inventory, in the pause: a picture and the
engine's counters of the draws (queries, matched, ready, applied). The counts per scene go to logs/hd-scenes.json. Needs a pack in place: hd.sh
does it. After hd.py of TombRaider4Recomp."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steps import *
import rome

last = {}; scenes = {}
def count(name, keep=None):
    h = call('hd_textures'); got = {k: h.get(k, 0) for k in ('draw_queries', 'matched_draws', 'ready_draws', 'applied_draws')}
    new = {k: got[k] - last.get(k, 0) for k in got}; last.update(got); q = max(new['draw_queries'], 1)
    say('HD %-6s pictures %d | since the last count: %d draws, matched %.1f %%, ready %.1f %%, applied %.1f %%' % (
        name, h.get('replacement_count', 0), new['draw_queries'], 100 * new['matched_draws'] / q, 100 * new['ready_draws'] / q, 100 * new['applied_draws'] / q))
    if keep: scenes[keep] = [new['applied_draws'], new['draw_queries']]
    shot('hd-' + name)
def standing(name, keep=None): count(name + '-pre'); frames(600); count(name, keep)                        # the same view each time

call('turbo', enabled=0)
if os.environ.get('HD_DUMP'): say('dump', call('hd_textures', dump=1).get('dump'))       # before the level's textures are sent
frames(200); rome.title(); count('title', 'title menu')
press('CROSS', hold=8, after=30); call('turbo', enabled=1)
for _ in range(8): frames(500); press('CROSS', hold=8, after=0)              # skips the film and the opening scenes
frames(900); call('turbo', enabled=0); frames(100); count('loading', 'New Game, the film and the loading screen')
standing('start', 'first street, standing at the start')
for keys, n in (('UP', 120), ('LEFT', 40), ('UP', 120), ('RIGHT', 80), ('UP', 120)): put(1, keys); frames(n); put(1); frames(20)
count('walked', 'first street, walking'); standing('before', 'before the inventory')
press('SELECT', hold=8, after=30); frames(300); count('opening'); standing('inventory', 'inventory'); press('TRIANGLE', hold=8, after=30); frames(300); standing('after-inventory', 'after the inventory, the same view')
press('START', hold=8, after=30); frames(300); count('pausing'); standing('pause', 'pause screen'); press('START', hold=8, after=30); frames(300); standing('after-pause', 'after the pause, the same view')
def state(op):
    r = call('savestate', op=op, slot=3)
    if not r.get('ok'): fail(f'savestate {op}: {r}')
    frames(300); got = call('savestate_status')
    if not got.get('last_ok'): fail(f'savestate {op} was refused: {got}')
state('save'); put(1, 'UP'); frames(120); put(1); frames(60)          # HD must be there again after a loaded state, and after a second load
for name in ('loaded-state', 'loaded-state-again'):
    state('load'); standing(name, name)
    if not scenes[name][0]: fail(f'no HD draw after the {name}')
    put(1, 'UP'); frames(120); put(1); frames(60)
h = call('hd_textures'); say('HD engine', {k: v for k, v in h.items() if k not in ('id', 'ok', 'root') and isinstance(v, int) and v})
if os.environ.get('HD_DUMP'): call('hd_textures', dump=0); frames(300)
rome.speed(); count('after')
json.dump(scenes, open(f'{W}/logs/hd-scenes.json', 'w'), indent=1)
report()
print('ROUTE OK')
