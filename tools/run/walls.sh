#!/bin/bash
# walls.sh [script]: what stays original in the film's scene (walls.py): the HD pack, the measure build, then logs/walls with the pictures, walls.json,
# the dumped textures (game artwork: never committed) and the pack's names. Heavy: through the queue.
source "$(dirname "$0")/env.sh"; F=logs/walls; S=build-release/mods/texture-packs/SLES-03333-dualpass; B=build-measure; P=$B/mods/texture-packs/SLES-03333-dualpass
[ -n "$KEEP" ] || tools/run/hd.sh pack || exit 1          # KEEP=1: the pack in place
tools/run/build.sh measure > logs/walls-build.txt 2>&1 || { tail -20 logs/walls-build.txt; exit 1; }
rm -rf "$P"; mkdir -p "$B/mods/texture-packs"; cp -R "$S" "$B/mods/texture-packs/"; rm -rf $F; mkdir -p $F; cp logs/hdnames.txt $F/
printf 'format_version = 2\n\n[[package]]\nid = "tr5.hd-textures"\nversion = "1.0.0"\n\n[[feature]]\npackage_id = "tr5.hd-textures"\nid = "hd-textures"\nenabled = true\n' > "$B/mods/state.toml"
rm -f saves-test/card*.mcd
IR=4x PSX_X_DEBUG_PAUSE=1 tools/run/run.sh $B "${1:-tools/run/walls.py}" "$W/$F"; rc=$?
rm -f "$B/mods/state.toml"
[ -d "$P/dumps" ] && { ls "$P/dumps" | wc -l; mv "$P/dumps" $F/dumps; }
exit $rc
