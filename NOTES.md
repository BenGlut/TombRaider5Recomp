# Tomb Raider Chronicles (Europe (PAL)): notes

"Read" means read in the code or on the disc; nothing here was seen in a running game yet, unless it says so.

## Disc

- 1 track, no CD audio.
- Track 1: 651,974,400 bytes, MD5 45d4d313a27802bfe2e5868ffbe17f23, SHA-1 887ff14496262e738a9a109b28a80f72690f2b4d, CRC-32 1191ac00.
- Serial SLES-03333, volume SLES-03333. Program SLES_033.33: load 0x00010000, entry 0x000766B4, size 0x94000.

## Code (read on the disc, 2026-12-28)

- The program (0x10000, KUSEG) names `\GAMEWAD.OBJ;1`, `\XA%d.XA;1`, `\FMV%d.STR;1` and `SCRIPT.DAT`. 32 files on the disc: program, SYSTEM.CNF, GAMEWAD.OBJ, SCRIPT.DAT, FRENCH.DAT, 17 XA, 8 FMV (FMV0 to FMV7).
- `GAMEWAD.OBJ` (55,355,392 bytes) starts with (offset, size) pairs; entries 2 to 16 are the 15 level blocks (2.0 to 2.9 MB).
- More code is in every level block, as on The Last Revelation, at other places: a head module at offset 0x42000 of the block (image 0x9EF4, relocs 0x520) and a code wad in its last 0x6901C bytes. Same records and reloc kinds. 59 distinct modules, 282,122 bytes of images, one copy for all 15 blocks, all reloc lists well formed.
- Tool: `python3 -I <notes>/shared/study/tr4_modules.py work/disc/GAMEWAD.OBJ [ignored folder]`.
- To find in the running game: where the modules are loaded and whether the addresses repeat (decides between compiling ahead and the runtime compiler).
- Still to be studied: frame step, pads.

## Saves and text (read on the disc)

- `FRENCH.DAT` is text XOR 0xA5. Save name `BESLES-03333`; the game asks for two free card blocks.
- `SCRIPT.DAT` is plain text with the level names (`DATA\TITLE`, `DATA\ANDREA1` ...).

## Music (read on the disc, not heard yet)

- No CD audio track. XA1.XA to XA17.XA: 8 channels each, 37.8 kHz stereo.

## Commands

Heavy jobs go one at a time through `tools/heavy_lock.sh`. Debug port 4480. The disc is read from `ISO/`, which git ignores.
Start one only if the one before ended with 0. On the Mac minis (rule C69) generate, build and first run are one job, tag `tr5-build`.

```bash
tools/heavy_lock.sh tombraider5-gen tools/run/generate.sh
tools/heavy_lock.sh tombraider5-build tools/run/build.sh
tools/heavy_lock.sh tombraider5-first tools/run/run.sh build-release tools/run/first_run.py
```
