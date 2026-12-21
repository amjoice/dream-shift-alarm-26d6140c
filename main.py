"""Write one excuse for sleeping through an alarm to the output file."""

import os
from pathlib import Path

EXCUSE = (
    "It rang in my dream, so I got up, showered, commuted, worked a full "
    "shift, then woke at 9:40 in pajamas\u2014already tired from work."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
