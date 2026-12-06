"""Build reproducible per-robot release archives from committed Git objects."""

import argparse
import gzip
import hashlib
import io
from pathlib import Path
import subprocess
import tarfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("output", type=Path)
output = parser.parse_args().output.resolve()
output.mkdir(parents=True, exist_ok=True)
repo = Path(__file__).resolve().parent
for robot in sorted((repo / "unitree").iterdir()):
    if not robot.is_dir():
        continue
    archive = output / f"{robot.name.lower()}.tar.gz"
    files = subprocess.check_output(["git", "ls-tree", "-r", "HEAD", "--", f"unitree/{robot.name}"], cwd=repo)
    with archive.open("wb") as raw, gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as zipped:
        with tarfile.open(mode="w|", fileobj=zipped) as tar:
            for entry in files.decode().splitlines():
                meta, name = entry.split("\t")
                data = subprocess.check_output(["git", "cat-file", "blob", meta.split()[2]], cwd=repo)
                member = tarfile.TarInfo(str(Path(name).relative_to(robot.relative_to(repo))))
                member.size = len(data)
                tar.addfile(member, io.BytesIO(data))
    print(hashlib.sha256(archive.read_bytes()).hexdigest(), archive.name)
