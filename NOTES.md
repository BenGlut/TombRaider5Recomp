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

## First run (2026-12-28, BB8, engine 042dc5e4, `tools/run/first_run.py 240 60`)

- Generated and built at the first try, no special setting. Films, title, New Game (CROSS), opening scene, the first level (Rome) with Lara
  standing; START opens the pause menu. OpenBIOS. 50.7 VBlanks a second (PAL, hidden window: not a published speed figure).
- Unknown dispatches 0. 215 million instructions interpreted in 240 s: the level modules (0x001BC640, 0x001DAE00 to 0x001DE000) until the
  runtime compiler has made them (739 entries, about 30 s of the level); 53 units made.
- One region fails to compile every time: 0x0007F000 (part of the program's own code, functions 0x7FD48 to 0x7FF88, "1 unsupported"). It
  stays interpreted (4.7 million instructions of the 215) and the log then says, wrongly, that nothing is compiled. To be studied.

## Save and load (2026-12-28, BB8, `tools/run/rome.sh`): proven

- Rome, 1800 frames standing: 1,211,537 audible SPU frames, 1,504,130 from the CD (XA), 0 underruns; 49.8 VBlanks a second (hidden window).
- Save: SELECT, LEFT (Sauvegarder), CROSS, first empty slot; `BESLES-03333` is on the card ("Les rues de Rome").
- New start: title, DOWN (Chargement, there once the card holds a save), CROSS: Lara is back at the walked position (x 46592, z 33002 after
  the walk, 30080 at the start). 0 underruns after the load.
- Unknown dispatches 0; 9.2 and 6.0 million instructions interpreted (the compiled modules were kept from the run before).
- The title: the logo fills the copyright screen first, which takes no press; a demo starts when the title is left alone.

## macOS kit, as a new player (2026-12-28, SKYNET, kit from 571a550, `tools/run/player.sh`): passed

- Unzipped into an empty folder, Check tools and Generate & rebuild clicked: built, and the game's window opened by itself in 123 s (187 s on
  BB8). Player build: recorders off. The kit brings its own compiler and Python for the level modules.
- PLAY in the launcher, New Game into Rome, save (`BESLES-03333`), a new start, load: Lara back at the walked position. 49.8 VBlanks a second,
  0 underruns, unknown dispatches 0, at most 253 MB of memory.
- With the volume at 0 the `host` tap counts no audible sample: rule C46 is met with the seconds the device took, which the tools now print.

## 30 minutes from the macOS kit (2026-12-28, SKYNET, `tools/run/player.sh ... play soak`): passed

- 30.3 minutes in the first street of Rome after loading the save: the slowest minute 49.74 VBlanks a second, 0 sound underruns, the real sound
  device took 1.000 of the time (volume 0), unknown dispatches 0, at most 250 MB of memory, 84.6 million instructions interpreted.
- The script's moves keep Lara near the start of that street: it says nothing about the rest of the level.
- Looked at again on 2026-12-29 (rule C98), 29 pictures, one a minute: alive and in the level all along, 0 deaths, but on the same spot from about
  minute 13 to the end. Count about 12 of 30 minutes as play. Sound heard: 1012 s at minute 28 (1800 s of run). The script of that run read
  neither health nor position; `tools/run/soak.py` now does, and counts only the played half minutes (Lara: x at 0x801CBA90, health 30 bytes
  before, French disc, streets of Rome).
- It ran at 4x internal resolution, the kit's default (`internal resolution 4x` in the player's log).

## Film and music (2026-12-28, BB8, `tools/run/film.sh`, then `tools/run/music.py`)

- 30 s from a new game, 1500 pictures at 4x (2048x1024, shown 4:3), one for each VBlank; 49.72 VBlanks a second at 4x before the take,
  unknown dispatches 0. The film itself is not in the repository (`remote/logs/film`, `work/film`). The first picture after a save state is
  loaded is half black at 4x: the film starts at the second.
- Music: `music.wav` (what the XA decoder feeds the sound chip) against every XA channel of the disc. Ambience of the streets: XA17 stream 0;
  the music of the guard dogs: XA2 stream 0. 5 pieces of 4 s out of 7, and the loud passage alone (13.5 to 18.1 s), are the disc's samples:
  correlation 0.999 to 1.000, gain -0.2 to 0.0 dB. The 2 other pieces straddle a change of track.

## End of the first level (2026-12-29, BB8, `tools/run/level.sh`, then `player.sh ... play end`): passed

- The level is not played through. The game's "level done" byte is written: `0x800A3A54` (the current level's number is at `0x800A3B08`),
  French disc only. Found by the places of the program that write "a byte + 1" into a byte close by, then tried one by one.
- Developer build, then the macOS kit (571a550): the loading screen, level 2 (current level 2), walked; 49.8 VBlanks a second, 0 sound
  underruns, the real sound device took all of the time, unknown dispatches 0, at most 226 MB. 350 million instructions interpreted on the
  first visit, while the runtime compiler makes the level's modules.
- The chapter codes published for New Game (L1, L2 or R1 with CROSS) do nothing on this disc: each of them starts Rome.

## Commands

Heavy jobs go one at a time through `tools/heavy_lock.sh`. Debug port 4480. The disc is read from `ISO/`, which git ignores.
Start one only if the one before ended with 0. On the Mac minis (rule C69) generate, build and first run are one job, tag `tr5-build`.

```bash
tools/heavy_lock.sh tombraider5-gen tools/run/generate.sh
tools/heavy_lock.sh tombraider5-build tools/run/build.sh
tools/heavy_lock.sh tombraider5-first tools/run/run.sh build-release tools/run/first_run.py
```

## Level data on the disc (2026-12-29)
- A level file of GAMEWAD.OBJ: the loading picture at 0 (512x240, 16 bits), the code modules from 0x42000, sound, the texture block, the rooms.
- Rooms: a table of 80 bytes a room (the first five words are the sizes of data, doors, sectors, lights and meshes), then the rooms' blocks one after
  the other, then the floor data. Sector: u16 floor-data index, u16, pit room, floor/256, sky room, ceiling/256; index z + x * x_size.
- A finish trigger (action type 7 of a trigger) is in only 6 of the 15 level files; Rome ends by script. No script of ours reaches an exit by play.

## HD textures (0.2.0, started 2026-12-29)
- The texture block is The Last Revelation's (512 KB of video memory, palettes in the last columns, 16-byte face records): its reader works as it is,
  only the block's place differs, found by the empty palette columns at its end (tools/assets/tr5_textures.py). Level file 3 (Rome): 1239 pictures.
- Not covered: the loading pictures and the title (16-bit pictures).
- Proof: `tools/run/hd.sh [level files]` (counts `applied_draws` per scene).
- Chronicles stores three 16-byte records a texture (near, far, one point of flat colour): the point cut the runs and most textures of the title level
  were missed until it was counted in the run (2026-12-29). Of the 264 textures the engine dumped on the route to Rome, 247 were then named.
- Not reachable from the disc: the pause screen's background (a picture of the screen, made while playing). Not found: the French title logo as the
  game sends it (64x57 words): its top lines are in the title's atlas, its subtitle is in no file as such.
- Counted in Rome (BB8, developer build, whole disc: 16882 pictures, 154 s, 445 MB): title 98.5 %, first street 85.6 to 90.4 % of the draws, inventory
  100 %, 49.7 VBlanks a second, 0 underruns. What is left is flat colour (one texel; Lara's bare skin): with those packed too, once, level file 3 gave
  98.8 and 99.2 %. They stay out of the pack: HD changes nothing there.

## HD from the kit, by the launcher (2026-12-29)
- `tools/run/kit_hd.sh on <set up kit folder> "193,586 64,586"` (window 1100x880): Mods, the mod, its switch, PLAY. The pack is made by the
  launcher as soon as the switch is on (it downloads Real-ESRGAN there, 52 MB): 16,882 pictures, 471 MB.
- OpenGL 4x on a Mac mini M4, applied draws: title 98.5 %, New Game/film/loading 90.0 %, first street 90.4 % standing and 87.5 % walking,
  inventory 100 %, pause 61.4 %; 49.7 VBlanks a second, no underrun, no unknown code. 512 MB of pictures are preloaded, the other 2,609 are
  decoded on demand.
- Not in the pack: 65 full-screen 16-bit pictures (GAMEWAD 41..48 legal screens, one loading picture per level file, 42 gallery pictures in
  30..32). Whether the engine draws them from textures was not looked into; if it does not, a texture pack cannot cover them.

## Update from the public 0.1.0, by the player's path (2026-12-29, BB8)
- `tools/run/update.sh <public zip> <new zip> remote/update`, kit of d40f27b: 0.1.0 set up from nothing (124 s), a card save and a save state made
  there; the new kit unzipped over it, the launcher says the folder holds 0.1.0, Generate & rebuild: 165 s, a new program. Card unchanged, the state
  brought its position back (46 places in memory), the card save loads (41 places), volume 80 kept.
- Then five minutes of Rome with the real sound device, HD off: worst minute 49.73 VBlanks a second, 0 underruns, sound taken 1.000.
- The script's click on "Generate & rebuild" is 373,763 when the launcher shows the update notice (766 without it).

## 0.2.0 handed over (2026-12-29)
- Kit built from d40f27b (SHA-256 b29294d680eee09d...). Commits after it: test scripts and these notes only.
- HD switch clicked in the launcher and draws counted at 4x on the kit of f9b21df; between it and d40f27b: the update check in the setup program
  and texts, nothing the running game uses.
- Lara's shadow (rule of Tomb Raider II's black shadow): the same view, HD on and HD off, shows the same soft dark oval. No repair needed.
- Not tested: Windows, Linux, a person playing, HD past the first street of Rome, the update with HD then switched on.
- Dithering: 0.2.0 keeps the engine's default ("on"). The three modes are compared for 0.3.0 (rule C92, ROUTE=tools/run/dither.py tools/run/hd.sh play).

## Dithering (0.2.1, rule C92, 2026-12-29)
- Compared in Rome with HD on at 4x: title, the first street standing and walked, inventory, pause (`ROUTE=tools/run/dither.py tools/run/hd.sh play`).
  "on" shows the console's grid of dots on walls and sky; "off" shows none and no band of colour; "fine" looks like "off". The pause and its copy of
  the picture are right in all three. `[video] dithering = "off"` in game.toml.
- A test pack made with `TR5_HD_TINT` stays in build-release/mods until `tools/run/hd.sh pack` is run again: make the pack before any picture.

## 0.2.1: HD textures after a save state (2026-12-29)
- 0.2.0 (engine 042dc5e4): after a save state is loaded, no HD draw until the game uploads its textures again (next level load or card load).
  Seen by the film script: 0 HD draws over 30 s after a load, with HD on since power on.
- 0.2.1: engine kit-common-next-3 (a5f6143a), which keeps the uploads beside a state (897af1a9, sidecar written by the new build). A state saved
  by 0.2.0 has no sidecar: the disc's textures until the next load. `tools/run/hd.py` now saves a state and loads it twice, and fails with no HD draw.
- Black dots around lights (seen first on Tomb Raider IV): the common tool gave alpha 255 to dots covering a hole in all-see-through pictures. Pass 1
  made twice on the disc, with and without the line: 697 of 16882 pictures differ, the white discs and rings of the light effects among them, with a
  rim of black dots without the line. Line taken, pack version 2.
- Trial with the new engine (bb8, HD on, 4x, `tools/run/hd.sh play`): HD draws applied 90.4 % at the start of the street, 85.6 % after a saved state is
  loaded and 85.6 % after its second load; 49.8 VBlanks a second; unknown 0; 2 sound underruns over the whole route (silent device).

### Proof of 0.2.1: the update over 0.2.0 by the player's path (bb8, 2026-12-29, kit of aab1e2d, `tools/run/update.sh`)
- 0.2.0 public kit set up, HD on. In 0.2.0: 211,275 of 234,981 draws in HD, then 0 of 239,685 after a save state was loaded (the defect).
- New kit unzipped over it: the launcher says the folder holds 0.2.0, Generate & rebuild, version 0.2.1, card unchanged, pack made again (version 2),
  volume 80 kept.
- The 0.2.0 state loads (45 places hold its position): 0 of 241,377 draws in HD, and 0 of 239,685 at its second load.
- The card save loads (42 places): 211,777 of 236,800 draws in HD, 0 underruns, dithering 0. A state saved then, loaded twice: 211,745 of
  236,743 draws in HD both times.
- Five minutes of Rome with the real sound device: worst minute 49.74 VBlanks a second, 0 underruns, sound taken 1.000, unknown 0.
- The pictures the script takes in the game were erased by the film run in the same job: the HD figures are the engine's own counters; the
  pictures kept (logs/update/*.png) show the launcher. Never chain a run.sh job behind a proof whose pictures are still to be read.
- A launcher script holds 64 steps (and 2047 letters); with HD on and no pack, the launcher prepares the pack when it opens and takes PLAY only after.

## 0.3.0: what was counted and what was left (2027-01-02)
- No half size texture copies to add: in the film's scene of the first street, 23,947 textured primitives in 30 samples, every one but the 3,992 of
  a single texel finds a picture of the pack (`tools/run/walls.sh tools/run/hd_miss.py`; the palette hash covers the first entries of the palette,
  as many as the picture uses). The disc's tables name the near and the far records both. Other levels: not counted.
- The loading picture can be replaced: the game sends 512 x 256 words from the head of the level file, with bit 15 set on every dot, and the engine
  takes `screens-texture-replacements/<crc32>-00000000.png`. Seen in HD with a pack of 10 textures. With the whole pack it keeps its original: the
  textures fill the 512 MiB preload, the picture is decoded too late and the turning wheel drawn over it ends the upload. To do in 0.4.0: the
  engine preloads the screen pictures first.

