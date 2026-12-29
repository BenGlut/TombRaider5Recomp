#!/bin/bash
# playcopy.sh: tries play/'s .command on a mini before the copy goes to the owner. Takes the game the kit built (remote/player), runs the
# command in a hidden, silent copy under remote/playtest, stops the game it started after 60 s and prints what the command wrote.
cd "$(dirname "$0")/../.." || exit 1; W="$PWD"; S="$W/remote/player/build-release"; T="$W/remote/playtest"
[ -x "$S/Tomb_Raider_Chronicles" ] || { echo "no kit build in remote/player"; exit 1; }
lsof -nP -iTCP:4480 -sTCP:LISTEN >/dev/null 2>&1 && { echo "port 4480 is in use"; exit 1; }
rm -rf "$T"; mkdir -p "$T/play"; ln -s "$W/ISO" "$T/ISO"; cp -p play/record.py play/*.command "$T/play/"
rsync -a --exclude _deps --exclude generated --exclude settings.toml --exclude disc.cfg --exclude rom.cfg --exclude psx_last_run_report.json \
  --exclude 'overlay_captures*' "$S/" "$T/play/game/"
PSX_HIDDEN_WINDOW=1 SDL_AUDIO_DRIVER=dummy SDL_AUDIODRIVER=dummy "$T/play/Jouer a Tomb Raider Chronicles.command" > "$T/command.txt" 2>&1 & C=$!
sleep 60
p="$(lsof -nP -t -iTCP:4480 -sTCP:LISTEN | head -1)"; ok=0
if [ -n "$p" ]; then
  python3 -I -c 'import json,socket; s=socket.create_connection(("127.0.0.1",4480),timeout=10); s.sendall(b"{\"cmd\":\"frame\"}\n"); print("after 60 s:", s.recv(4096).decode().strip())'
  kill "$p"; ok=1
else echo "FAILED: the game is not running after 60 s"; kill $C 2>/dev/null; fi
wait $C; cat "$T/command.txt"; cd "$T/play" || exit 1
ls -la logs saves keep/*; cat logs/record-*.log; grep -c . logs/game-*.log; grep -i -E "error|fail|unknown|openbios" logs/game-*.log | head -8 | cut -c1-200; tail -5 logs/game-*.log | cut -c1-200
[ $ok = 1 ]
