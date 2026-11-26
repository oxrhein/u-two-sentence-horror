"""Two-Sentence Horror entry.

Writes exactly two sentences (279 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Stdlib only. Never writes into the
repository folder (the grader mounts it read-only).
"""

import os
from pathlib import Path

STORY = (
    "The hospice nurse said my father would pass before dawn, so I stayed "
    "up holding his hand and counting his breaths. At sunrise I realized "
    "the hand I had been holding for six hours was cold and still \u2014 "
    "and the breathing I had been counting was coming from the empty bed "
    "beside him."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    data = STORY.encode("utf-8")
    target = out_dir / "entry.txt"
    target.write_bytes(data)
    # Byte-exact read-back: fail hard if what landed on disk is not the story.
    if target.read_bytes() != data:
        raise SystemExit("entry.txt read-back mismatch")


if __name__ == "__main__":
    main()
