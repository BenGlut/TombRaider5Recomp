#!/bin/bash
# level.sh: level.py find on the developer build, its card set aside first (never deleted). Figures in logs/level.txt, pictures in logs/level/.
source "$(dirname "$0")/env.sh"
[ -d saves-test ] && mv saves-test "logs/saves-before-$(date +%Y%m%d-%H%M%S)"
tools/run/run.sh build-release tools/run/level.py find > logs/level.txt 2>&1; rc=$?
cp logs/game.log logs/level-game.log; rm -rf logs/level; cp -R logs/shots logs/level
grep -v -E '^ *$|look|^psxrecomp|^\[' logs/level.txt | cut -c1-600 | tail -30
exit $rc
