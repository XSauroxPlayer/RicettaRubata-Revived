# Ricetta Rubata Revived

*[Leggi in italiano](README.it.md)*

[![Support me on Ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/xsauroxplayer)

![Main menu](docs/menu.png)

**Alla ricerca della ricetta rubata** ("In search of the stolen recipe") is a 2D platformer that Ferrero and
Ubi Soft Italia gave away in 2001-2002 to promote Kinder Fetta al Latte, Kinder Paradiso and Kinder Pinguì.
It was released in four separate episodes, one world each:

- *La Giungla Tenebrosa*
- *La Montagna Misteriosa*
- *La Fabbrica Spaziale*
- *Fresh Adventure, La Valle Magica*

This project merges the four episodes into **one game that runs on Windows 10 and 11**. It runs in
borderless full screen, scaled to your monitor with the original 4:3 shape.

![The four worlds](docs/worlds.png)

## How to play

1. Download `RicettaRubata-Revived.zip` from the [Releases](../../releases) page and unzip it.
2. Run `JR_FERRERO.exe`.

The boss buttons on the left of the main menu open the four worlds:

| Button | World |
|---|---|
| 1. Gorilla | La Giungla Tenebrosa |
| 2. Pirate octopus | Fresh Adventure, La Valle Magica |
| 3. Yeti | La Montagna Misteriosa |
| 4. Robot | La Fabbrica Spaziale |

| Key | Action |
|---|---|
| Left / Right arrows | Walk |
| Down arrow | Crouch |
| `A` | Jump |
| `S` | Throw snowballs |
| `D` | Switch character |
| `Esc` | Back to the menu (from the menu: credits, then quit) |

`Alt+Enter` switches between full screen and a window. Display options are in `ddraw.ini`, or in
`cnc-ddraw config.exe`.

## How it works

The four episodes turned out to be a single game sold in pieces. They all use the same engine
(`JR_FERRERO.exe`, *JR_Engine 1.018*, 2D DirectDraw at 800x600 in 16-bit colour) and the same data. Each
package already carries the sprites, sounds and menu buttons of every world. The only thing each one adds is
its own map, `GData\Maps\WeltN.*`.

There are two builds of the engine:

- **v1**, used by Giungla and Montagna;
- **v2**, used by Fabbrica and Valle. The code of the two v2 copies is identical; only the icon differs.

The v2 build knows the file names of all four worlds and loads the v1 maps without changes. So the unified
game is the Valle Magica engine and data, plus the other three maps. With all four maps present, the menu
enables every world. No game file is modified.

On its own, the 2001 engine switches the desktop to 800x600 and loses its surfaces when it loses focus.
[cnc-ddraw](https://github.com/FunkyFr3sh/cnc-ddraw) replaces DirectDraw and draws the game scaled inside a
borderless window. It is configured with `windowed=true`, `fullscreen=true`, `maintas=true` and
`renderer=auto` (OpenGL).

## Building from the original packages

You need Python 3 and the four original packages in the repository folder: the two InstallShield CDs
(`DATA1.HDR` + `DATA*.CAB`) and the two ACE self-extracting `.exe` files. Then run:

```
python tools/build.py
```

The script finds the packages by itself and extracts them without running any original installer:

- **ACE archives:** the vendored [acefile](https://github.com/droe/acefile) (BSD);
- **InstallShield 6 cabinets:** `tools/is6extract.py`, a small extractor written for this project.

It writes the game to `dist\Alla ricerca della ricetta rubata\` and the release archive to
`dist\RicettaRubata-Revived.zip`. It downloads cnc-ddraw 7.1.0.0 from GitHub.

During extraction you will see four "MD5/size mismatch" warnings for `Setup.exe`, `Setup.ini` and
`setup.inx`. Those are installer files, not game files, and are not used. Every game file passes its MD5
check.

## Credits and licences

- Game, characters, artwork, music and trademarks: © 2001-2002 Ferrero and Ubi Soft Entertainment.
- cnc-ddraw: © FunkyFr3sh, MIT licence (included in the release as `cnc-ddraw LICENSE.txt`).
- acefile: © Daniel Roethlisberger, BSD 2-clause licence (`tools/third_party/acefile/LICENSE.md`).
- The build scripts in `tools/`: MIT licence, see [LICENSE](LICENSE).

## Support

This project is free. If it is useful to you, you can [buy me a coffee on Ko-fi](https://ko-fi.com/xsauroxplayer).
