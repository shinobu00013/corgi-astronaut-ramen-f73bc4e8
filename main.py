"""Corgi astronaut slurping ramen in zero gravity.

Writes the finished 1024x1024 picture to /output/entry.png.
The artwork (corgi_ramen.png) was created for this entry: a cheerful
corgi in a tiny spacesuit floats by a round window over Earth while
escaped ramen noodles orbit it like a satellite ring and one loose
chopstick drifts away. Standard library only.
"""

import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "corgi_ramen.png"
    if not source.exists():
        source = Path.cwd() / "corgi_ramen.png"

    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path.cwd() / "output"
        out_dir.mkdir(parents=True, exist_ok=True)

    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
