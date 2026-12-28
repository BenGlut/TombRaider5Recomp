# Tomb Raider Chronicles (Europe (PAL)): notes

"Read" means read in the code or on the disc; nothing here was seen in a running game yet, unless it says so.

## Disc

- 1 track, no CD audio.
- Track 1: 651,974,400 bytes, MD5 45d4d313a27802bfe2e5868ffbe17f23, SHA-1 887ff14496262e738a9a109b28a80f72690f2b4d, CRC-32 1191ac00.
- Serial SLES-03333, volume SLES-03333. Program SLES_033.33: load 0x00010000, entry 0x000766B4, size 0x94000.

## Code

To be studied: other code files (`tools/study/scan_code.py`), overlays and their load addresses, frame step, pads.

- Overlays known ahead go in `aot/overlays.json` (psxrecomp docs/AOT_SHARDING.md); the build takes it when it is there.
- When one loads below 0x000A4000, the end of the program, `[runtime] overlay_region_floor` in `game.toml` has to be lowered to its address.

## Commands

Heavy jobs go one at a time through `tools/heavy_lock.sh`. Debug port 4480. The disc is read from `ISO/`, which git ignores.
Start one only if the one before ended with 0.

```bash
tools/heavy_lock.sh tombraider5-gen tools/run/generate.sh
tools/heavy_lock.sh tombraider5-build tools/run/build.sh
tools/heavy_lock.sh tombraider5-first tools/run/run.sh build-release tools/run/first_run.py
```
