# Standard library imports
import configparser
import json
import os
import shutil
import subprocess
import time
from pathlib import Path

# Third party imports
import pytest


def test_cli(tmp_path):
    newdir = tmp_path / "cli"
    newdir.mkdir()
    os.chdir(Path(__file__).parent)
    shutil.copytree(".", newdir, dirs_exist_ok=True)
    os.chdir(newdir)
    subprocess.run(["pyslice"], input="\ny\n", text=True, check=True)
    time.sleep(60)
    dirs = sorted([str(i.as_posix()) for i in sorted(Path("output").rglob("*"))])
    dirs = [i for i in dirs if "pyslice.log" not in i]
    with open("refdirs.json", encoding="utf8") as fpjson:
        refdirs = sorted(json.load(fpjson))
    refdirs = [i for i in refdirs if "pyslice.log" not in i]
    assert dirs == refdirs


@pytest.mark.parametrize(
    ("kind", "increment"),
    [("arithmetic", 1), ("arithmetic", -1), ("arithmetic", 0), ("geometric", 1)],
)
def test_equal_bounds_generate_one_dataset(tmp_path, kind, increment):
    config = configparser.ConfigParser()
    config.read(Path(__file__).with_name("pyslice.ini"))
    del config["flow"], config["phosphorus"]
    config["water_level"].update(
        type=kind, start="5", stop="5", increment=str(increment)
    )
    # Number the datasets so repeated values cannot overwrite one another.
    config["flags"].update(flat_dirs="yes", keep_log="no")
    with (tmp_path / "pyslice.ini").open("w") as stream:
        config.write(stream)

    template = tmp_path / "input_template"
    template.mkdir()
    (template / "level.txt").write_text("$$water_level$$")

    # Bound the run in case the iterator keeps stepping away from the stop value.
    subprocess.run(["pyslice", "y"], cwd=tmp_path, check=True, timeout=10)

    levels = (tmp_path / "output").glob("*/level.txt")
    assert [path.read_text() for path in levels] == ["5"]
