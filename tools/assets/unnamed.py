#!/usr/bin/env python3
"""unnamed.py <folder of dumped textures> <file of the pack's names> [out]: the dumped textures the pack has no picture for, sorted by the reason
the names give, as the engine matches them: same upload, a rectangle of the pack over the dumped one, same palette. Lists them in [out]."""
import collections, os, re, sys
RX = re.compile(r'texupload-S?T?P\w*?-([0-9A-F]+)-([0-9A-F]+)-(\d+)x(\d+)-(\d+)-(\d+)-(\d+)x(\d+)-P(\d+)-(\d+)\.png')
def entry(n):
    m = RX.match(n)
    if not m: return None
    g = m.groups(); return dict(up=g[0], pal=g[1], x=int(g[4]), y=int(g[5]), w=int(g[6]), h=int(g[7]))
pack = collections.defaultdict(list)
for line in open(sys.argv[2]):
    e = entry(line.strip())
    if e: pack[e['up']].append(e)
why = collections.defaultdict(list)
for n in sorted(os.listdir(sys.argv[1])):
    d = entry(n)
    if not d: why['another kind of name'].append(n); continue
    over = [e for e in pack.get(d['up'], []) if e['x'] < d['x'] + d['w'] and d['x'] < e['x'] + e['w'] and e['y'] < d['y'] + d['h'] and d['y'] < e['y'] + e['h']]
    if d['up'] not in pack: why['upload not in the pack'].append(n)
    elif not over: why['no rectangle of the pack there'].append(n)
    elif not any(e['pal'] == d['pal'] for e in over): why['rectangle in the pack, palette hash differs'].append(n)
    else:
        area = sum(max(0, min(d['x'] + d['w'], e['x'] + e['w']) - max(d['x'], e['x'])) * max(0, min(d['y'] + d['h'], e['y'] + e['h']) - max(d['y'], e['y']))
                   for e in over if e['pal'] == d['pal'])
        why['named' if area >= d['w'] * d['h'] else 'named in part'].append(n)
for k, v in sorted(why.items(), key=lambda i: -len(i[1])): print(len(v), k)
if len(sys.argv) > 3:
    open(sys.argv[3], 'w').write(''.join(f'{k}\t{n}\n' for k, v in why.items() if k != 'named' for n in v))
