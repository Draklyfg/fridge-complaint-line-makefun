# fridge-complaint-line-makefun
# One line, in the fridge's own voice, written to the output folder.
import os
from pathlib import Path

ENTRY = (
    "You left one tub of soup in me for 47 days; congratulations, "
    "you're not storing dinner, you're funding evolution."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
