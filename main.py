"""Entry for make.fun news-image-20261205.

The brief says "the simplest program copies an image the repository holds".
This does exactly that: no network, no randomness, no clock. Two runs write
the same bytes because the source file is byte-identical every time.

Writes /output/entry.png (0644) and, if asked, also next to this file.
"""
from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def _umask() -> None:
    # make.fun collects /output as another user than the one the program runs
    # as, so every output must be readable by every user.
    os.umask(0o022)


def copy_to(dest_dir: Path) -> Path:
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    shutil.copyfile(SOURCE, dest)
    os.chmod(dest, 0o644)
    os.chmod(dest_dir, 0o755)
    return dest


def main(argv: list[str]) -> int:
    _umask()
    if not SOURCE.is_file():
        print("missing entry.png beside main.py", file=sys.stderr)
        return 1
    out_dir = Path(argv[1]) if len(argv) > 1 else Path("/output")
    dest = copy_to(out_dir)
    print(f"wrote {dest} ({dest.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
