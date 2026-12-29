#!/usr/bin/env python3
"""dither.py: rule C92, the three dithering modes, HD on (ROUTE=tools/run/dither.py tools/run/hd.sh play). The way of hd.py; each scene is
photographed with dithering off (0), on (1: the console's own grid) and fine (2). The pause shows a copy of the game's picture, so it is opened
once in each mode. Pictures logs/shots/*-d<mode>-<scene>.png (game artwork: never committed)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steps import *
import rome

def mode(m):
    r = call('dithering', mode=m)
    if r.get('mode') != m: fail(f'dithering {m}: {r}')
def three(scene):
    for m in (0, 1, 2): mode(m); frames(10); shot(f'd{m}-{scene}')

call('turbo', enabled=0); frames(200); rome.title(); three('title')
press('CROSS', hold=8, after=30); call('turbo', enabled=1)
for _ in range(8): frames(500); press('CROSS', hold=8, after=0)              # skips the film and the opening scenes
frames(900); call('turbo', enabled=0); frames(700); three('start')
for keys, n in (('UP', 120), ('LEFT', 40), ('UP', 120), ('RIGHT', 80), ('UP', 120)): put(1, keys); frames(n); put(1); frames(20)
frames(300); three('walked')
press('SELECT', hold=8, after=30); frames(600); three('inventory'); press('TRIANGLE', hold=8, after=30); frames(300)
for m in (0, 1, 2):
    mode(m); frames(100); press('START', hold=8, after=30); frames(600); shot(f'd{m}-pause'); press('START', hold=8, after=30); frames(300)
report()
print('ROUTE OK')
