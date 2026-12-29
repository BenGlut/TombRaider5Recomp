#!/bin/bash
# film.sh: the site's HD film (film.py): the HD pack made from the disc, the measure build (it records sound), then the take in logs/film at 4 times
# the console's resolution: hd/ and original/ as 1440x1080 JPEG, four stills of each, sound.wav, take.txt, inputs.txt. Heavy: through the queue.
source "$(dirname "$0")/env.sh"; F=logs/film; S=build-release/mods/texture-packs/SLES-03333-dualpass; B=build-measure
tools/run/hd.sh pack || exit 1
tools/run/build.sh measure > logs/film-build.txt 2>&1 || { tail -20 logs/film-build.txt; exit 1; }
rm -rf "$B/mods/texture-packs/SLES-03333-dualpass"; mkdir -p "$B/mods/texture-packs"; cp -R "$S" "$B/mods/texture-packs/"
printf 'format_version = 2\n\n[[package]]\nid = "tr5.hd-textures"\nversion = "1.0.0"\n\n[[feature]]\npackage_id = "tr5.hd-textures"\nid = "hd-textures"\nenabled = true\n' > "$B/mods/state.toml"
rm -rf $F; mkdir -p $F; trap 'rm -rf "$F/frames-hd" "$F/frames-original"' EXIT;     # gigabytes of raw pictures are never brought back
 cp "$B/mods/state.toml" $F/state.toml
take() {
  rm -f saves-test/card*.mcd; rm -f "$B/mods/state.toml"; [ $1 = original ] || cp $F/state.toml "$B/mods/state.toml"
  IR=4x PSX_X_DEBUG_PAUSE=1 tools/run/run.sh $B tools/run/film.py "$W/$F" $1 || { rm -f "$B/mods/state.toml"; exit 1; }
}
for m in warm hd original; do take $m; done
# the HD start once more if it did not end as the original one did: something still settled in the first runs
"$PY" -c 'import json, sys; a, b = (json.load(open(f"{sys.argv[1]}/{m}.json"))["memory"] for m in ("hd", "original")); sys.exit(a != b)' $F || { echo "hd: not the same run, again"; take hd; }
take sound
rm -f "$B/mods/state.toml" $F/state.toml
mkdir -p $F/hd $F/original $F/stills
for side in hd original; do
  sips -s format jpeg -s formatOptions 92 -z 1080 1440 $F/frames-$side/*.png --out $F/$side >/dev/null || exit 1
  for n in 0100 0420 0800 1200; do sips -s format png -z 1080 1440 $F/frames-$side/f$n.png --out $F/stills/$side-f$n.png >/dev/null || exit 1; done
done
sips -g pixelWidth -g pixelHeight $F/frames-hd/f0000.png | tail -2
echo "pictures: hd $(ls $F/hd | wc -l | tr -d ' '), original $(ls $F/original | wc -l | tr -d ' ')"
rm -rf $F/frames-hd $F/frames-original; du -sh $F
