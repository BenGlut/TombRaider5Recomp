<p align="center"><img src="docs/logo.svg" width="480" alt="Tomb Raider Chronicles Recompiled"></p>

<h1 align="center">Tomb Raider Chronicles Recompiled</h1>

<p align="center">
  <b>The last Tomb Raider of the PlayStation, running as a native program on your computer.</b><br>
  Built from <i>your own</i> disc, at the speed of the console, with no BIOS to find.
</p>

<p align="center">
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/games/tomb-raider-5/"><img src="docs/readme/site.svg" width="460" alt="Visit the game page: videos, features and install guide"></a>
</p>

<p align="center">
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/games/tomb-raider-5/install/macos/"><img src="docs/readme/macos.svg" height="44" alt="Install on macOS"></a>
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/games/tomb-raider-5/install/windows/"><img src="docs/readme/windows.svg" height="44" alt="Install on Windows"></a>
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/games/tomb-raider-5/install/linux/"><img src="docs/readme/linux.svg" height="44" alt="Install on Linux"></a>
  <a href="https://discord.gg/Ad9BwSzctP"><img src="docs/readme/discord.svg" height="44" alt="Join the Discord"></a>
</p>

<p align="center">
  <a href="https://github.com/BenGlut/TombRaider5Recomp/releases/latest"><img src="https://img.shields.io/github/v/release/BenGlut/TombRaider5Recomp?label=version&color=c2503c" alt="Latest version"></a>
  <a href="https://github.com/BenGlut/TombRaider5Recomp/releases"><img src="https://img.shields.io/github/downloads/BenGlut/TombRaider5Recomp/total?color=555" alt="Downloads"></a>
</p>

<p align="center">
  <img src="docs/readme/hero.webp" alt="Lara Croft runs through the streets of Rome at night, then draws her pistols on the guard dogs" width="880">
</p>

<p align="center"><sub>Recorded from this port, played by a script, at four times the resolution of the console, 25 of its 50 pictures a second.</sub></p>

<div align="center">

| <img src="docs/readme/start.svg" width="36" height="36" alt=""> | <img src="docs/readme/resolution.svg" width="36" height="36" alt=""> | <img src="docs/readme/speed.svg" width="36" height="36" alt=""> | <img src="docs/readme/played.svg" width="36" height="36" alt=""> |
|:---:|:---:|:---:|:---:|
| **No BIOS to find** | **High resolution** | **Original speed** | **Sound from your disc** |

</div>

<p align="center">
  The guide in your language:
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/games/tomb-raider-5/">English</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/fr/games/tomb-raider-5/">Français</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/de/games/tomb-raider-5/">Deutsch</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/es/games/tomb-raider-5/">Español</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/it/games/tomb-raider-5/">Italiano</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/pt/games/tomb-raider-5/">Português</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/pl/games/tomb-raider-5/">Polski</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/ru/games/tomb-raider-5/">Русский</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/zh/games/tomb-raider-5/">中文</a> ·
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/ja/games/tomb-raider-5/">日本語</a>
</p>

> [!IMPORTANT]
> **You need your own copy of the game.** This project contains no game code or data
> from the disc. The game is built on your computer from your disc image.

**Languages in the game:** 🇫🇷 French (the disc is the French one, *Sur les traces de Lara Croft*)

## What works

| Area | State |
|---|---|
| <img src="docs/readme/i-played.svg" width="24" height="24" alt=""> **Levels** | The first level, the streets of Rome, starts and is walked. Its end was reached by writing the game's own "level done" value in memory, not by playing through: the next level then loads and is walked. The 30-minute test stayed at the start of the first street; the levels after the second are not tested yet |
| <img src="docs/readme/i-speed.svg" width="24" height="24" alt=""> **Speed** | Full speed of the French console through 30 minutes on an Apple Silicon Mac mini, at the kit's four times the console's resolution (49.7 of 50 steps a second in the slowest minute). Count about 12 of those minutes as play: Lara then stayed on one spot until the end |
| <img src="docs/readme/i-start.svg" width="24" height="24" alt=""> **Sound** | Music and effects of the disc, with no gap in those 30 minutes. The music of the first level, recorded while playing, is the disc's, at the same level |
| <img src="docs/readme/i-adds.svg" width="24" height="24" alt=""> **Memory card** | A game saved in the first level, then loaded after a restart |
| <img src="docs/readme/i-disc.svg" width="24" height="24" alt=""> **BIOS** | None to find: the free OpenBIOS is built in |
| <img src="docs/readme/i-adds.svg" width="24" height="24" alt=""> **HD textures** | Optional, made on your computer from your own disc. Seen on macOS in the title menu and the first street of Rome, at full speed |

On Linux: installed from the kit on a fresh Ubuntu 24.04 (x86-64) with the packages below; the game starts. Speed, sound and a
graphics card were not tested there.

On a Windows 11 PC (Core i5-6500, Intel HD Graphics 530) a script built the 0.2.0 kit and played the first street of Rome, without the HD
textures (speed and sound were not measured there).

This is an **early version**. A script played it on macOS (Apple Silicon); no person has played it yet, and a real controller is not
tested. Tell us how far you get: [open an issue](https://github.com/BenGlut/TombRaider5Recomp/issues) with your system and the place
in the game.

## Screenshots

| <img src="docs/screenshots/title.jpg" alt="The title menu in French: new game, load"> | <img src="docs/screenshots/arch.jpg" alt="Lara jumps under an arch in the streets of Rome"> | <img src="docs/screenshots/street.jpg" alt="A night street with a fountain"> |
|:---:|:---:|:---:|
| <img src="docs/screenshots/dogs.jpg" alt="Lara draws her pistols on a guard dog"> | <img src="docs/screenshots/inventory.jpg" alt="The inventory, on the save item"> | <img src="docs/screenshots/load.jpg" alt="The saved game in the streets of Rome, ready to load"> |

Taken from this port, played by a script. The pictures in the level are at four times the resolution of the console, the menus at the console's.

## Play in four steps

### 1. Download the game for your system

| <img src="https://img.shields.io/badge/-macOS-000000?style=flat-square&logo=apple&logoColor=white" alt="macOS"> | <img src="https://img.shields.io/badge/-Windows-0078D6?style=flat-square&logo=windows&logoColor=white" alt="Windows"> | <img src="https://img.shields.io/badge/-Linux-FCC624?style=flat-square&logo=linux&logoColor=black" alt="Linux"> |
|:---:|:---:|:---:|
| Apple Silicon (M1 or newer) | Windows 10 / 11, 64-bit | x64 |
| `…-macos-arm64.zip` | `…-windows-x64.zip` | `…-linux-x64.zip` |
| Installed and played by a script | Built automatically, not yet played | Starts on Ubuntu 24.04, not yet played |

All three are on the **[latest release page](https://github.com/BenGlut/TombRaider5Recomp/releases/latest)**. Unzip yours into a folder
of its own, for example `Documents/TombRaiderChronicles`.

### 2. Have your disc image ready

You need the **European French disc, SLES-03333**, as a `.cue` file with its `.bin` file. To make an image from your own disc, use
[redumper](https://github.com/superg/redumper) with a CD drive.

### 3. Install the build tools (once)

The game is compiled on your computer, so it needs a C compiler and a few tools.

| System | What to do |
|---|---|
| **macOS** | Open **Terminal** and run the two lines below. The first one opens an Apple installer: click *Install*. The second needs [Homebrew](https://brew.sh). |
| **Windows** | Nothing: the kit fetches its own tools. |
| **Linux** | A compiler, CMake, Ninja, Python 3.11 or newer and some libraries: the Ubuntu 24.04 command below installs them. On another system, install the same packages under the names they have there. |

```bash
xcode-select --install
```

```bash
brew install cmake ninja python
```

**Ubuntu 24.04:**

```bash
sudo apt install build-essential cmake ninja-build pkg-config python3 zlib1g-dev \
  libgl1-mesa-dev libopengl0 libx11-dev libxext-dev libxrandr-dev libxcursor-dev \
  libxfixes-dev libxi-dev libxss-dev libxtst-dev libxkbcommon-dev libwayland-dev \
  wayland-protocols libdecor-0-dev libasound2-dev libpulse-dev libudev-dev
```

### 4. Start the game and let it build itself

1. In the folder you unzipped, open **`Tomb_Raider_Chronicles`** (`Tomb_Raider_Chronicles.exe` on Windows).
2. If the window asks for the build tools first, click **Check tools**.
3. Click **Browse Disc** and choose your `.cue` file. Leave the BIOS as it is.
4. Click **Generate & rebuild…** and wait: about 3 minutes on a recent Apple Silicon Mac, longer on an older computer.
5. The launcher opens by itself. Click **Confirm BIOS and Disc**, then **▶ PLAY**.

Your saves are the memory card files in the folder you unzipped: in **`saves`**, or in **`build-release/saves`** if you changed
settings in the setup window. The game asks for two free blocks on the card. Keep a copy of your saves before you change version.

> [!TIP]
> **macOS says the app "cannot be opened" or "is damaged"?** The download is not signed by Apple. In Terminal, run this once
> on the folder you unzipped (adjust the path), then open the game again:
> ```bash
> xattr -dr com.apple.quarantine ~/Documents/TombRaiderChronicles
> ```

### HD textures (optional)

In the launcher, open **Mods**, turn on **HD Textures (from your disc)**, then press **▶ PLAY**. The pack is made from your disc, once
(about 500 MB, a few minutes on a recent Apple Silicon Mac; the first time it also downloads the Real-ESRGAN program, about 50 MB). It
needs OpenGL, and a graphics card with Vulkan or Metal for the AI pass. Films, the loading and legal screens, the bonus gallery and
surfaces of one flat colour stay as on the disc. Tried on macOS only.

**Updating from an older version:** unzip the new kit over your folder, open the game and click **Generate & rebuild**. Saves, settings and
mods stay.

## Controls

The buttons of the original pad, on the keyboard:

| Pad | Key |
|:---:|:---:|
| D-pad | Arrow keys |
| Cross, Circle | `X`, `S` |
| Square, Triangle | `Z`, `A` |
| L1, R1 | `Q`, `W` |
| L2, R2 | `E`, `R` |
| Start, Select | `Enter`, right `Shift` |

What each button does is set in the game's own options. Every key can be changed in the launcher's **Controller** page.

## Troubleshooting

<details>
<summary><b>The build does not accept my disc</b></summary>

Only the French disc, SLES-03333, is supported. Choose the `.cue` file, not the `.bin`, and keep both in the same folder.
</details>

<details>
<summary><b>"No module named 'tomllib'", or the setup stops at once</b></summary>

Python is too old: it must be 3.11 or newer, and the one that comes with macOS is not. Install a newer one with
`brew install python`, then open the game from a new Terminal window. `python3 --version` shows which one is used.
</details>

<details>
<summary><b>"Native build tools are missing" although they are installed</b></summary>

The game does not see them from where it was opened. Open a Terminal window, drag **`Tomb_Raider_Chronicles`** into it and press
Enter.
</details>

<details>
<summary><b>Still stuck?</b></summary>

[Open an issue](https://github.com/BenGlut/TombRaider5Recomp/issues) with your system, the step where it stops and the last lines
shown in the terminal.
</details>

## Build from source

The kit is the simple way to play. To work on the project, with the tools of step 3:

```bash
git clone --recursive https://github.com/BenGlut/TombRaider5Recomp
```

```bash
cd TombRaider5Recomp
```

```bash
python3 psxrecomp/psxrecomp_cli.py generate --config game.toml --project-root . --disc "path/to/your disc.cue"
```

```bash
python3 psxrecomp/psxrecomp_cli.py rebuild --config game.toml --project-root . --build-dir build-release --exe-basename Tomb_Raider_Chronicles
```

## Framework

The game's MIPS code is translated to C by [psxrecomp](https://github.com/RetroPortingToolKit/psxrecomp), then compiled for your
computer. The launcher is [recomp-ui](https://github.com/RetroPortingToolKit/recomp-ui). [NOTES.md](NOTES.md) says what is known about
the disc, its code and its sound.

## Another port of the same game

[tomb-raider-chronicles-recomp](https://github.com/alexbeavs-ps1-ports/tomb-raider-chronicles-recomp) by Alexbeav was there first, and
is made with psxrecomp too. Nothing was copied from it. The difference today: that one is for the American disc and asks for a BIOS file
of the console; this one is for the French disc and starts with the free OpenBIOS.

## Credits

- **[psxrecomp and recomp-ui](https://github.com/RetroPortingToolKit)**: the recompiler, the runtime and the launcher.
- **[OpenBIOS](https://github.com/grumpycoders/pcsx-redux/tree/main/src/mips/openbios)** of the PCSX-Redux project (MIT): the free PlayStation BIOS.
- **[TOMB5](https://github.com/TOMB5/TOMB5)** (MIT): the community's decompilation of this game. None of its code is in this project.

## License

[PolyForm Noncommercial 1.0.0](LICENSE) for this project's own work. The submodules keep their own licenses.

## Legal

This is an unofficial fan project, not affiliated with or endorsed by the owners of Tomb Raider. Names belong to their owners.
No game data is distributed here: use a disc you own, and keep the built game for yourself.

<!-- retcomm-readme-raid -->
---

<p align="center">
  <sub><b>R.A.I.D. — Retro AI Development</b> · a Discord for AI-assisted retro reverse-engineering, decomp &amp; recomp</sub>
</p>

<p align="center">
  <a href="https://discord.gg/Ad9BwSzctP"><img src=".github/raid-discord.png" alt="Join the Retro AI Development (R.A.I.D.) Discord" width="200"></a>
</p>
<!-- /retcomm-readme-raid -->
