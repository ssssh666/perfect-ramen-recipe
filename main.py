"""Write a one-line recipe for the perfect bowl of ramen."""

import os
from pathlib import Path

ENTRY = (
    "Simmer pork bones, ginger and scallion 4 hours, season with soy, mirin "
    "and sesame oil, add noodles for 90 seconds, top with a 6-minute egg and "
    "chashu, and finish with chili oil bloomed in the bowl."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
