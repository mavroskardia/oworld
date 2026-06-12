#
# All general Overworld configuration should go in this file.
#

from pathlib import Path


def _find_project_root() -> Path:
    candidates = [Path(__file__).resolve().parent, Path.cwd(), *Path.cwd().parents]
    seen = set()
    for path in candidates:
        path = path.resolve()
        if path in seen:
            continue
        seen.add(path)
        if (path / "data").is_dir() and (path / "pyproject.toml").exists():
            return path
    raise FileNotFoundError(
        "Could not find project data directory. Run oworld from the repository root."
    )


ROOT = _find_project_root()

screen_resolution = (1024, 768)

datadir = ROOT / "data"
mapdir = datadir / "maps"
spritesetdir = datadir / "spritesets"
tilesetdir = datadir / "tilesets"
scriptdir = datadir / "scripts"
dialogdir = datadir / "dialogs"
itemdir = datadir / "items"
fontdir = datadir / "fonts"
regfont = fontdir / "Vera.ttf"
monofont = fontdir / "VeraMono.ttf"

spritesets = datadir / "spritesets.zip"
tilesets = datadir / "tilesets.zip"
scripts = datadir / "scripts.zip"
dialogs = datadir / "dialogs.zip"
items = datadir / "items.zip"

default_grid_width = 32
default_grid_height = 32
default_width_in_tiles = 100
default_height_in_tiles = 100
default_tile_width = 32
default_tile_height = 32

default_tileset = "default"
default_actor_spriteset = "chryso"
default_itemset = "default"
default_scriptset = "default"
default_dialogset = "default"
