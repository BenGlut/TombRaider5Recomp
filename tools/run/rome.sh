#!/bin/bash
# rome.sh: the streets of Rome with sound, a walk, a save, a new start, the save loaded. Figures in logs/rome-*.txt, pictures in logs/rome-*/.
# The test card is set aside first, never deleted.
source "$(dirname "$0")/env.sh"
[ -d saves-test ] && mv saves-test "logs/saves-before-$(date +%Y%m%d-%H%M%S)"
for m in save load; do
  tools/run/run.sh build-release tools/run/rome.py $m > logs/rome-$m.txt 2>&1; rc=$?
  cp logs/game.log logs/rome-$m-game.log; rm -rf logs/rome-$m; cp -R logs/shots logs/rome-$m
  grep -v -E '^ *$|look|^psxrecomp|^\[' logs/rome-$m.txt | cut -c1-600 | tail -20
  [ $rc = 0 ] || exit $rc
done
