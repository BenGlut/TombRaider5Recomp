#!/bin/bash
# hd.sh pack [level file numbers]: makes the HD pack (those level files only, or the whole disc without one). Kind "hd" in the pool.
# hd.sh play: turns the mod on and plays into Rome with hd.py, on the pack in place. Kind "play". HD_DUMP=1: the engine also writes every texture it
# draws, to logs/hddumps/ (game artwork: never committed). NOHD=1: the same route without the mod, for the speed.
source "$(dirname "$0")/env.sh"; A="$HOME/RecompWorker/_shared/realesrgan-ncnn-vulkan-20220424"
P=build-release/mods/texture-packs/SLES-03333-dualpass; M=$1; shift
case "$M" in
pack)
  rm -rf "$P"; mkdir -p "$P"; S=$SECONDS
  TR5_HD_LEVELS="$*" /usr/bin/time -l "$PY" tools/assets/tr5_hdpack.py ISO/*.cue --out "$P" --ai "$A" > logs/hdpack.txt 2>&1 || { tail -20 logs/hdpack.txt; exit 1; }
  grep -E "maximum resident" logs/hdpack.txt; echo "pack: $((SECONDS - S)) s, $(du -sm "$P" | cut -f1) MB, $(ls "$P/replacements" | wc -l | tr -d ' ') pictures"
  grep -E "HD pictures|pass 2|left out" logs/hdpack.txt | tail -4
  ls "$P/replacements" > logs/hdnames.txt ;;
play)
  [ -d "$P/replacements" ] || { echo "no pack: hd.sh pack first"; exit 1; }
  rm -rf "$P/dumps" logs/hddumps
  printf 'format_version = 2\n\n[[package]]\nid = "tr5.hd-textures"\nversion = "1.0.0"\n\n[[feature]]\npackage_id = "tr5.hd-textures"\nid = "hd-textures"\nenabled = true\n' > build-release/mods/state.toml
  [ -n "$NOHD" ] && rm -f build-release/mods/state.toml
  rm -f saves-test/card*.mcd; IR="${IR:-4x}" tools/run/run.sh build-release "${ROUTE:-tools/run/hd.py}"; rc=$?
  rm -f build-release/mods/state.toml
  [ -d "$P/dumps" ] && { ls "$P/dumps" > logs/hddumps.txt; mv "$P/dumps" logs/hddumps; }
  exit $rc ;;
*) sed -n 2,4p "$0"; exit 2 ;;
esac
