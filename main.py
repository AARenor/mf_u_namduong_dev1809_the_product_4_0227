"""Write one short product-photo prompt for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "[PRODUCT] on [SURFACE]. Softbox left, 45°. 85mm, f/8, eye level. Example: wool sock on grey felt, same light."


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    dest = Path(output_dir())
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
