Tomb Raider Chronicles (Europe, French, SLES-03333) as a native program, built on your computer from your own disc.

**New in 0.3.0**

- **A newer common engine**, with its corrections of sound, display and HD textures.
- **Windows**: the set-up now builds in folders with long names (up to 128 characters), and names the first error when a folder cannot be
  used.
- **Linux**: a failed download of a build tool no longer leaves the game running slowly.
- The kits no longer carry the test memory cards of the engine.
- A correction: of the 30-minute run published with 0.2.1, Lara moved for about 12 minutes, then stayed on one spot.
- With HD textures, **the loading screen keeps its original picture**. The HD pictures are not made again.
- **Updating**: unzip this kit over your folder, open the game and click **Generate & rebuild**. Saves, settings and mods stay.

**Repaired in 0.2.1**

- **With HD textures on, loading a save state showed the disc's textures** until the game loaded its next level (0.2.0). Save states made
  with 0.2.1 bring the HD textures back at once.
- **A save state made with 0.2.0 loads, but shows the disc's textures** (it does not hold what is needed; in the test, 0 of 241,377 draws in
  HD) until the next level or a memory card load. Once the HD textures are back, save the state again.
- HD textures: **no more black dots around the lights**. The HD pictures are made again, once, when the game is first opened after the update
  (a few minutes).
- The console's dithering (its grid of dots) is now off by default: **Display > Dithering** in the game's menu brings it back.

**New in 0.2.0**

- **HD textures**, made on your computer from your own disc: turn on **HD Textures (from your disc)** in the launcher's Mods page, then
  Play. About 500 MB, a few minutes, once (the first time it also downloads the Real-ESRGAN program, about 50 MB). Films, the loading and
  legal screens, the bonus gallery and surfaces of one flat colour stay as on the disc.

**Still an early version**: a script played it on macOS, no person yet. The first level was walked in its first street; its end was forced by
writing the game's own "level done" value, not played through; the second level then loads and is walked. The levels after it are not tested.

**You need your own disc**, as a `.cue` file with its `.bin` file. **No BIOS file is needed**: the free OpenBIOS is in the kit. No game
code, picture, sound or BIOS of Sony is in it.

1. Download the kit of your system and unzip it. `README.md` lists the build tools to install first (Windows: none).
2. Open **Tomb_Raider_Chronicles**, choose your `.cue`, click **Generate & rebuild**, then play.

| Tested | macOS (Apple Silicon) | Windows | Linux |
|---|---|---|---|
| Kit set up from a disc | yes | yes | yes |
| The game starts | yes | yes | yes |
| HD textures, seen in the title menu and the first street of Rome | yes | not tested | not tested |
| Update from 0.2.1: card save, settings and save states kept | yes | not tested | not tested |
| Save, quit, load | yes | not tested | not tested |

Unofficial fan project, not connected to the owners of Tomb Raider. Keep the built game for yourself.
