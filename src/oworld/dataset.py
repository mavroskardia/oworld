import os
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

from oworld import configuration


def splitSets(nameList):
    sets = {}
    for name in nameList:
        set_name = os.path.split(name)[0]
        if set_name not in sets:
            sets[set_name] = []
        sets[set_name].append(name)
    return sets


class DatasetBuilder:
    """Third approach, this time, no nested zip files."""

    def buildDataset(self, path):
        path = Path(path)
        zfilename = configuration.datadir / f"{path.name}.zip"

        if zfilename.exists():
            zfilename.unlink()

        with ZipFile(zfilename, "w") as zf:
            for root, dirs, files in os.walk(path):
                if "_svn" in root or ".svn" in root or not files:
                    continue

                pseudoroot = str(Path(root).relative_to(path))
                if pseudoroot == ".":
                    pseudoroot = ""

                for f in files:
                    arcname = os.path.join(pseudoroot, f) if pseudoroot else f
                    zf.write(os.path.join(root, f), arcname, ZIP_DEFLATED)
