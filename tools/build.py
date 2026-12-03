"""Build the unified "Alla ricerca della ricetta rubata" from the four original packages.

The four Ferrero/Ubisoft promo games (2001-2002) share one engine (JR_FERRERO.exe) and one
data set; each package only adds its own world map (GData/Maps/WeltN.*). This script:

1. extracts every package found in the project root (ACE self-extractors and InstallShield 6
   cabinets), without running any original installer;
2. takes the newest engine build and data (the package with the highest world number among
   the v2 builds) as the base;
3. copies the world maps of all the other packages next to it;
4. adds cnc-ddraw (DirectDraw wrapper) configured for borderless, aspect-correct fullscreen.

Usage: python tools/build.py   (output: dist/Alla ricerca della ricetta rubata)
"""
import io
import re
import shutil
import sys
import urllib.request
import zipfile
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
sys.path[:0] = [str(TOOLS), str(TOOLS / "third_party" / "acefile")]

import acefile  # noqa: E402  (vendored, pure Python)
from is6extract import extract as is6_extract  # noqa: E402

EXTRACT_DIR = ROOT / "build" / "extract"
OUT_DIR = ROOT / "dist" / "Alla ricerca della ricetta rubata"
RELEASE_ZIP = ROOT / "dist" / "RicettaRubata-Revived.zip"
SKIP_DIRS = {"build", "dist", "tools", "work"}
CNC_DDRAW_URL = "https://github.com/FunkyFr3sh/cnc-ddraw/releases/download/v7.1.0.0/cnc-ddraw.zip"
CNC_DDRAW_SETTINGS = {"windowed": "true", "fullscreen": "true", "maintas": "true", "renderer": "auto"}
# Strings only present in the v2 engine build (Fabbrica/Valle), which knows every world variant.
V2_MARKER = b"GData\\Maps\\Welt4t.w01"


def find_packages():
    for path in sorted(ROOT.rglob("*")):
        if SKIP_DIRS & set(path.relative_to(ROOT).parts):
            continue
        if path.name.upper() == "DATA1.HDR":
            yield "is6", path.parent
        elif path.suffix.lower() == ".exe" and b"**ACE**" in path.read_bytes()[:1 << 20]:
            yield "ace", path


def extract_all():
    shutil.rmtree(EXTRACT_DIR, ignore_errors=True)
    games = []
    for kind, src in find_packages():
        dst = EXTRACT_DIR / f"pkg{len(games) + 1}"
        if kind == "ace":
            dst.mkdir(parents=True)
            with acefile.open(str(src)) as archive:
                archive.extractall(path=str(dst))
        else:
            is6_extract(src, dst)
        worlds = {int(m.group(1)) for f in (dst / "GData" / "Maps").iterdir()
                  if (m := re.match(r"welt(\d)", f.name, re.I))}
        v2 = V2_MARKER in (dst / "JR_FERRERO.exe").read_bytes()
        print(f"{src.relative_to(ROOT)} -> worlds {sorted(worlds)}, engine {'v2' if v2 else 'v1'}")
        games.append({"dir": dst, "worlds": worlds, "v2": v2})
    return games


def install_cnc_ddraw(out):
    with urllib.request.urlopen(CNC_DDRAW_URL) as resp:
        archive = zipfile.ZipFile(io.BytesIO(resp.read()))
    for name in archive.namelist():
        if name.endswith("/") or name.endswith("shader-package.zip"):
            continue
        target = out / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(archive.read(name))
    ini = out / "ddraw.ini"
    lines, section = [], None
    for line in ini.read_text(encoding="utf-8").splitlines():
        if line.startswith("["):
            section = line.strip()
        key = line.split("=", 1)[0]
        if section == "[ddraw]" and key in CNC_DDRAW_SETTINGS:
            line = f"{key}={CNC_DDRAW_SETTINGS[key]}"
        lines.append(line)
    ini.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    games = extract_all()
    base = max((g for g in games if g["v2"]), key=lambda g: max(g["worlds"]))
    shutil.rmtree(OUT_DIR, ignore_errors=True)
    OUT_DIR.mkdir(parents=True)
    for name in ("JR_FERRERO.exe", "default.pal", "GData"):
        src = base["dir"] / name
        (shutil.copytree if src.is_dir() else shutil.copy2)(src, OUT_DIR / name)

    maps = OUT_DIR / "GData" / "Maps"
    for game in games:
        for f in (game["dir"] / "GData" / "Maps").iterdir():
            shutil.copy2(f, maps / f.name)

    save = OUT_DIR / "GData" / "Save"
    save.mkdir(exist_ok=True)
    for game in games:  # default options/highscores ship only in some packages
        for f in (game["dir"] / "GData" / "Save").glob("*"):
            if not (save / f.name).exists():
                shutil.copy2(f, save / f.name)

    for log in (OUT_DIR / "GData" / "Log").glob("*"):
        log.unlink()

    install_cnc_ddraw(OUT_DIR)
    shutil.copy2(TOOLS / "third_party" / "cnc-ddraw" / "LICENSE", OUT_DIR / "cnc-ddraw LICENSE.txt")
    shutil.copy2(TOOLS / "README.txt", OUT_DIR / "README.txt")
    worlds = sorted(set().union(*(g["worlds"] for g in games)))
    print(f"Built {OUT_DIR.relative_to(ROOT)} with worlds {worlds}")

    archive = shutil.make_archive(str(RELEASE_ZIP.with_suffix("")), "zip", OUT_DIR.parent, OUT_DIR.name)
    print(f"Release archive: {Path(archive).relative_to(ROOT)}")


if __name__ == "__main__":
    main()
