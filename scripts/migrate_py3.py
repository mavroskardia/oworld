#!/usr/bin/env python3
"""Mechanical Python 2 -> 3 conversions for oworld sources."""

import re
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src" / "oworld"

IMPORT_MAP = {
    "from actordialog import": "from oworld.actordialog import",
    "from characters import": "from oworld.characters import",
    "from collectors import": "from oworld.collectors import",
    "from dataset import": "from oworld.dataset import",
    "from engine import": "from oworld.engine import",
    "from gui import": "from oworld.gui import",
    "from imageutil import": "from oworld.imageutil import",
    "from items import": "from oworld.items import",
    "from modes import": "from oworld.modes import",
    "from scene import": "from oworld.scene import",
    "from subscreens import": "from oworld.subscreens import",
    "from tiles import": "from oworld.tiles import",
    "from utils import": "from oworld.utils import",
    "import configuration": "from oworld import configuration",
    "import constants": "from oworld import constants",
    "import collectors": "from oworld import collectors",
    "import dataset": "from oworld import dataset",
    "import gui": "from oworld import gui",
    "import imageutil": "from oworld import imageutil",
    "import items": "from oworld import items",
}


def fix_prints(content: str) -> str:
    lines = content.split("\n")
    out = []
    for line in lines:
        stripped = line.lstrip()
        if stripped.startswith("print ") and not stripped.startswith("print("):
            indent = line[: len(line) - len(stripped)]
            rest = stripped[6:]
            if rest.endswith(","):
                out.append(f'{indent}print({rest[:-1].rstrip()}, end=" ")')
            else:
                out.append(f"{indent}print({rest})")
        else:
            out.append(line)
    return "\n".join(out)


def migrate(content: str) -> str:
    content = content.replace("from cStringIO import StringIO", "from io import BytesIO")
    content = content.replace("StringIO(", "BytesIO(")
    content = re.sub(r"\bxrange\b", "range", content)
    content = re.sub(r"except ([^,\n]+), ", r"except \1 as ", content)
    content = re.sub(r"raise ([A-Za-z_][\w]*), (.+)$", r"raise \1(\2)", content, flags=re.MULTILINE)

    content = re.sub(r"try: exec\(script,l,g\)", "try: exec(script, g, l)", content)
    content = re.sub(r"exec\(dialogStr,locals,globals\)", "exec(dialogStr, globals, locals)", content)
    content = re.sub(r"exec\(script,l,g\)", "exec(script, g, l)", content)
    content = re.sub(r"exec co in self\._globals, self\._locals", "exec(co, self._globals, self._locals)", content)

    content = content.replace(
        "def move(self, (dx,dy)):",
        "def move(self, dx_dy):\n        dx, dy = dx_dy",
    )
    content = content.replace(
        "def moveTo(self, (x,y)):",
        "def moveTo(self, xy):\n        x, y = xy",
    )
    content = content.replace(
        "drawList.sort(lambda x,y: x.py-y.py)",
        "drawList.sort(key=lambda x: x.py)",
    )

    for old, new in IMPORT_MAP.items():
        content = content.replace(old, new)

    return fix_prints(content)


def main():
    for path in sorted(SRC.glob("*.py")):
        path.write_text(migrate(path.read_text()))
        print(f"migrated {path.name}")


if __name__ == "__main__":
    main()
