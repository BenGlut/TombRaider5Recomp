#!/bin/bash
# kit_hd.sh look <set up kit folder>             pictures of the launcher's Mods page (logs/kit-hd/), to find the HD switch
# kit_hd.sh on <set up kit folder> "x,y x,y"      clicks there (the mod, then its switch), PLAY (the launcher makes the pack), then tools/run/hd.py
# The kit is set up first with player.sh ... setup. Window hidden, silent. Heavy: through the queue. After kit.sh of the Tomb Raider IV port.
source "$(dirname "$0")/env.sh"; MODE="$1"; K="$(cd "$2" && pwd)" || exit 1; L="$W/logs/kit-hd"; mkdir -p "$L" logs/shots
CUE="$(ls "$W"/ISO/*.cue | head -1)"; EXE=Tomb_Raider_Chronicles; PORT=4480
export SDL_AUDIO_DRIVER=dummy SDL_AUDIODRIVER=dummy PSX_VSYNC=0 LNG_TEST_HIDDEN=1 PSX_HIDDEN_WINDOW=1
lsof -nP -iTCP:$PORT -sTCP:LISTEN >/dev/null 2>&1 && { echo "port $PORT is in use"; exit 1; }
R=""; trap '[ -n "$R" ] && kill $R 2>/dev/null' EXIT
launcher() { cd "$K/build-release" && LNG_SCRIPT="$1" exec ./$EXE --disc "$CUE" --memcard-dir "$K/saves-hd" --debug-port $PORT; }
case "$MODE" in
look)
  ( launcher "wait:120;view:mods;wait:120;shot:$L/mods.png;quit" ) > "$L/look.log" 2>&1
  ls -la "$L"; grep "\[dbg\]" "$L/look.log" | tail -5 | cut -c1-200 ;;
on)
  A="$HOME/RecompWorker/_shared/realesrgan-ncnn-vulkan-20220424"; P="$K/build-release/mods/texture-packs/SLES-03333-dualpass"
  S="wait:120;view:mods;wait:60"; n=0; for c in $3; do n=$((n+1)); S="$S;click:$c;wait:60;shot:$L/click$n.png"; done; S="$S;view:dashboard;wait:60;play"
  mkdir -p "$P/tools"; [ -d "$A" ] && cp -R "$A" "$P/tools/"              # the AI program this machine already has: no download
  export PSX_DEBUG_SERVER=1 PSX_X_INPUT_INJECT_FULL=1; T=$(date +%s)
  ( launcher "$S" ) > "$L/on.log" 2>&1 & R=$!
  for _ in $(seq 1800); do lsof -nP -iTCP:$PORT -sTCP:LISTEN >/dev/null 2>&1 && break; kill -0 $R 2>/dev/null || break; sleep 1; done
  echo "pack and start: $(( $(date +%s) - T )) s"; grep "\[dbg\]\|tr5_hdpack" "$L/on.log" | tail -8 | cut -c1-200
  cat "$P/status.txt" 2>/dev/null; echo "$(du -sm "$P" 2>/dev/null | cut -f1) MB, $(ls "$P/replacements" 2>/dev/null | wc -l | tr -d ' ') pictures"; cat "$K/build-release/mods/state.toml" 2>/dev/null
  lsof -nP -iTCP:$PORT -sTCP:LISTEN >/dev/null 2>&1 || { echo "FAILED: the game did not start"; tail -8 "$L/on.log" | cut -c1-200; exit 1; }
  W="$W" "$PY" tools/run/hd.py; rc=$?; cp -p logs/hd-scenes.json "$L/" 2>/dev/null; exit $rc ;;
*) sed -n 2,4p "$0"; exit 2 ;;
esac
