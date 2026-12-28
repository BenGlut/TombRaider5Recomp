#!/bin/bash
# film.sh: the measure build (it records sound), then film.py at 4 times the console's resolution into logs/film, pictures as JPEG. Heavy.
source "$(dirname "$0")/env.sh"
[ -x build-measure/Tomb_Raider_Chronicles ] || tools/run/build.sh measure > logs/film-build.txt 2>&1 || { tail -20 logs/film-build.txt; exit 1; }
rm -rf logs/film; IR=4x PSX_X_DEBUG_PAUSE=1 tools/run/run.sh build-measure tools/run/film.py "$W/logs/film" || exit 1
mkdir -p logs/film/jpg
for f in logs/film/frames/*.png; do sips -s format jpeg -s formatOptions 92 "$f" --out "logs/film/jpg/$(basename "${f%.png}").jpg" >/dev/null || exit 1; done
sips -g pixelWidth -g pixelHeight logs/film/frames/f0000.png | tail -2
rm -rf logs/film/frames; du -sh logs/film
