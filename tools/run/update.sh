#!/bin/bash
# update.sh <public version's kit.zip> <new kit.zip> <new folder>     rules C53, C78 and C83, by the player's path. After update.sh of the
# Tomb Raider IV port.
#  1. the public kit set up from nothing (player.sh); a game saved on the card, a save state, the volume set to 80;
#  2. the new kit unzipped over it, the root program opened, "Generate & rebuild";
#  3. PLAY from the root program: the save state, then the card save, then the volume; five minutes of Rome with the real sound device.
# Window hidden, volume 0 for the five minutes. Heavy: through shared/pool.py. The new folder goes under remote/.
source "$(dirname "$0")/env.sh"; OLD="$1"; NEW="$(cd "$(dirname "$2")" && pwd)/$(basename "$2")"; K="$3"
[ -e "$K" ] && { echo "$K exists"; exit 2; }
CUE="$(ls "$W"/ISO/*.cue | head -1)"; EXE=Tomb_Raider_Chronicles; L="$W/logs/update"; mkdir -p "$L" logs/shots
listening() { lsof -nP -iTCP:4480 -sTCP:LISTEN >/dev/null 2>&1; }
R=""; stop() { [ -n "$K" ] && for p in $(lsof -t "$K/build-release/$EXE" 2>/dev/null); do kill "$p"; done; [ -n "$R" ] && { kill $R 2>/dev/null; wait $R 2>/dev/null; }; R=""; local n=0; while listening && [ $n -lt 60 ]; do sleep 1; n=$((n + 1)); done; }
trap stop EXIT
open_game() {                       # open_game <name>: the root program of the folder, PLAY in its launcher. PLAY is pressed again every 30 s (a launcher script holds 64 steps):
  local S="wait:90;shot:$L/$1.png" i  # with HD on and no pack yet, the launcher first prepares the pack and only then takes PLAY
  for i in $(seq 28); do S="$S;click:969,820;wait:1800"; done; S="$S;shot:$L/$1-late.png;wait:54000"
  listening && { echo "port 4480 is in use"; exit 1; }
  ( cd "$K" && PSX_INTERNAL_RESOLUTION=4x PSX_VSYNC=0 PSX_HIDDEN_WINDOW=1 PSX_DEBUG_SERVER=1 PSX_X_INPUT_INJECT_FULL=1 LNG_TEST_HIDDEN=1 LNG_SCRIPT="$S" \
      SDL_AUDIO_DRIVER="${AUDIO:-dummy}" SDL_AUDIODRIVER="${AUDIO:-dummy}" exec ./$EXE --debug-port 4480 --disc "$CUE" ) > "$L/$1.log" 2>&1 & R=$!
  for _ in $(seq 2400); do listening && return 0; kill -0 $R 2>/dev/null || break; sleep 0.5; done
  echo "FAILED: $1: the game did not start"; grep -v audiodiag "$L/$1.log" | tail -8 | cut -c1-250; exit 1
}
route() { local name="$1"; shift; SAVES="$K" "$PY" "$@" > "$L/route-$name.log" 2>&1; local c=$?; grep -E "VBlanks|FAILED|OK|saved|state|places|underruns|unknown|soak:|HD |dithering" "$L/route-$name.log" | grep -v look | cut -c1-200 | tail -16; [ $c = 0 ] || exit $c; }
volume() {                          # volume <n> <settings.toml>
  "$PY" - "$2" "$1" <<'P'
import os, re, sys
p = sys.argv[1]; s = open(p).read() if os.path.exists(p) else ''
if not re.search(r'(?m)^\[audio\]', s): s += '\n[audio]\n'
body = re.search(r'(?ms)^\[audio\]\n(.*?)(?=^\[|\Z)', s); kept = ''.join(l for l in body[1].splitlines(True) if not l.startswith('volume'))
open(p, 'w').write(s[:body.start(1)] + 'volume = %s\n' % sys.argv[2] + kept + s[body.end(1):])
P
}
exe() { shasum -a 256 "$K/build-release/$EXE" | cut -c1-16; }

echo "== 1. the public version, set up from nothing"
tools/run/player.sh "$OLD" "$K" setup || exit 1
K="$(cd "$K" && pwd)"
printf 'format_version = 2\n\n[[package]]\nid = "tr5.hd-textures"\nversion = "1.0.0"\n\n[[feature]]\npackage_id = "tr5.hd-textures"\nid = "hd-textures"\nenabled = true\n' > "$K/build-release/mods/state.toml"    # HD on, as the launcher's Mods page writes it
open_game old; route save tools/run/rome.py save; route state-before tools/run/update.py before; stop
volume 80 "$K/build-release/settings.toml"
OLDEXE=$(exe); echo "version $(cat "$K/build-release/psx_game_version.txt"), program $OLDEXE, volume 80 set"
( cd "$K" && find saves build-release/saves -type f 2>/dev/null | sort | tee "$L/saves-old.txt" ); CARD="$(cd "$K" && grep -m1 'card1\.mc' "$L/saves-old.txt")"; SUM=$(md5 -q "$K/$CARD")

echo "== 2. the new kit unzipped over it, Generate & rebuild"
unzip -oq "$NEW" -d "$K" || exit 1; echo "VERSION $(cat "$K/VERSION")"; T=$(date +%s)
( cd "$K" && PSX_VSYNC=0 SDL_AUDIO_DRIVER=dummy SDL_AUDIODRIVER=dummy LNG_TEST_HIDDEN=1 PSX_HIDDEN_WINDOW=1 \
    LNG_SCRIPT="wait:120;shot:$L/over-1.png;click:373,763;wait:600;shot:$L/over-2.png;wait:54000" exec ./$EXE --disc "$CUE" ) > "$L/over.log" 2>&1 & R=$!
for i in $(seq 480); do sleep 5; grep -q "game config .*build-release" "$L/over.log" && break; kill -0 $R 2>/dev/null || break; done
grep -q "game config .*build-release" "$L/over.log" || { echo "FAILED: the updated game did not open (see $L/over-*.png)"; grep -v audiodiag "$L/over.log" | tail -8 | cut -c1-250; exit 1; }
grep -m1 "codegen_setup:" "$L/over.log" | cut -c1-200
PACK="$K/build-release/mods/texture-packs/SLES-03333-dualpass/made.txt"; V="version=$(sed -n 's/^VERSION = \([0-9]*\).*/\1/p' "$W/tools/assets/tr5_hdpack.py")"
for i in $(seq 180); do grep -q "$V " "$PACK" 2>/dev/null && break; sleep 5; done; sleep 10; stop      # the launcher of the new kit makes the pack again
echo "HD pack after the update: $(grep -m1 version= "$PACK" 2>/dev/null)"
NOWEXE=$(exe); echo "rebuilt in $(( $(date +%s) - T )) s: version $(cat "$K/build-release/psx_game_version.txt"), program $NOWEXE (old one $OLDEXE)"
[ "$NOWEXE" != "$OLDEXE" ] && [ "$(cat "$K/build-release/psx_game_version.txt")" = "$(cat "$K/VERSION")" ] || { echo "FAILED: still the old game"; exit 1; }

echo "== 3. PLAY: the save state, the card, the volume, five minutes"
[ "$(md5 -q "$K/$CARD")" = "$SUM" ] && echo "card unchanged by the update" || { echo "FAILED: the card changed"; exit 1; }
open_game state; route state-after tools/run/update.py after; stop
open_game card; route load tools/run/rome.py load; route state-new tools/run/update.py new; stop
grep -m1 '^volume' "$K/build-release/settings.toml"; grep -q '^volume = 80' "$K/build-release/settings.toml" || { echo "FAILED: the volume was lost"; exit 1; }
volume 0 "$K/build-release/settings.toml"
AUDIO=coreaudio open_game soak; GAME_AUDIO=coreaudio SOAK_MIN=5 route soak tools/run/soak.py; stop
echo "UPDATE TEST DONE"
