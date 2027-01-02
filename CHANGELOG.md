# Changelog

Newest first. Versions follow `0.MINOR.PATCH`: MINOR for something new for the player, PATCH for corrections only.

## 0.3.0 (2027-01-02)

- Newer common engine, with its corrections of sound, display and HD textures.
- Windows: the set-up builds in folders with long names (up to 128 characters) and names the first error when a folder cannot be used.
- Linux: a failed download of a build tool no longer leaves the game running slowly.
- The kits no longer carry the test memory cards of the engine.
- Correction of what 0.2.1 said about its 30-minute test: Lara moved for about 12 of those minutes, then stayed on one spot.
- With HD textures, the loading screen keeps its original picture.

## 0.2.1 (2026-12-29)

- **Repaired: with HD textures on, loading a save state showed the disc's textures** until the game loaded its next level. Save states made
  with 0.2.1 bring the HD textures back at once.
- **A save state made with 0.2.0 loads, but shows the disc's textures** (it does not hold what is needed; in the test, 0 of 241,377 draws in
  HD) until the next level or a memory card load. Once the HD textures are back, save the state again.
- HD textures: no more black dots around the lights. The HD pictures are made again, once, when the game is first opened after the update.
- The console's dithering (its grid of dots) is off by default: **Display > Dithering** in the game's menu brings it back.
- Newer common engine, with its other corrections of HD textures.

## 0.2.0 (2026-12-29)

- HD textures, made on your computer from your own disc: turn on **HD Textures (from your disc)** in the launcher's Mods page. Two passes: a
  clean-up that rounds the outlines, then an AI that smooths them.
- A new kit unzipped over an older folder now asks for **Generate & rebuild** and updates the game. Saves, settings and mods stay.

## 0.1.0 (2026-12-28)

First version.

- The game starts, shows its title and plays its first level, the streets of Rome, on macOS, with the sound of the disc and the free
  OpenBIOS: no BIOS file to find.
- A game saved on the memory card loads again after a restart.
- The end of the first level leads to the second one (checked by writing the game's "level done" value: not played through).
- A kit for macOS, Windows and Linux: the game is built on your computer from your own disc (Europe, French, SLES-03333).
