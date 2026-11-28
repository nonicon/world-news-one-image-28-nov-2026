"""Launcher for the World News in One Image entry.

Locates the finished artwork (``entry.png``) next to this script, checks
that it really is a PNG file, and places a copy in the directory requested
by the ``MAKEFUN_OUTPUT_DIR`` environment variable.
"""

import os
import shutil
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
SOURCE_NAME = "entry.png"
DEFAULT_OUTPUT = "/output"


def find_artwork() -> Path:
    """Return the path of the artwork stored beside this script."""
    script_folder = Path(__file__).resolve().parent
    return script_folder / SOURCE_NAME


def ensure_png(artwork: Path) -> None:
    """Abort unless *artwork* exists and begins with the PNG signature."""
    if not artwork.is_file():
        print(f"error: {SOURCE_NAME} not found beside main.py", file=sys.stderr)
        raise SystemExit(1)
    header = artwork.read_bytes()[: len(PNG_MAGIC)]
    if header != PNG_MAGIC:
        print(f"error: {SOURCE_NAME} is not a valid PNG file", file=sys.stderr)
        raise SystemExit(1)


def main() -> int:
    """Copy the validated artwork into the requested output folder."""
    artwork = find_artwork()
    ensure_png(artwork)

    target_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT)
    target_folder.mkdir(parents=True, exist_ok=True)
    destination = target_folder / SOURCE_NAME
    shutil.copyfile(artwork, destination)

    copied_bytes = destination.stat().st_size
    print(f"Copied {SOURCE_NAME} ({copied_bytes} bytes) to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
