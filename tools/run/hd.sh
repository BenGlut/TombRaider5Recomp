#!/bin/bash
# hd.sh [level file numbers]: makes the HD pack (those level files only, or the whole disc without one), turns the mod on, plays into Rome with
# hd.py. The pack is game artwork: it stays in build-release/, which is not committed. NOHD=1: the same route without the mod, for the speed.
source "$(dirname "$0")/env.sh"; A="$HOME/RecompWorker/_shared/realesrgan-ncnn-vulkan-20220424"
P=build-release/mods/texture-packs/SLES-03333-dualpass; rm -rf "$P"; mkdir -p "$P" logs
S=$SECONDS
TR5_HD_LEVELS="$*" /usr/bin/time -l "$PY" tools/assets/tr5_hdpack.py ISO/*.cue --out "$P" --ai "$A" > logs/hdpack.txt 2>&1 || { tail -20 logs/hdpack.txt; exit 1; }
grep -E "maximum resident" logs/hdpack.txt; echo "pack: $((SECONDS - S)) s, $(du -sm "$P" | cut -f1) MB, $(ls "$P/replacements" | wc -l | tr -d ' ') pictures"; grep -E "HD pictures|pass 2|left out" logs/hdpack.txt | tail -4
printf 'format_version = 2\n\n[[package]]\nid = "tr5.hd-textures"\nversion = "1.0.0"\n\n[[feature]]\npackage_id = "tr5.hd-textures"\nid = "hd-textures"\nenabled = true\n' > build-release/mods/state.toml
[ -n "$NOHD" ] && rm -f build-release/mods/state.toml
rm -f saves-test/card*.mcd; tools/run/run.sh build-release tools/run/hd.py; rc=$?
rm -f build-release/mods/state.toml
exit $rc
