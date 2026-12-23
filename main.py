"""One-line entry: the washing machine pleads asylum for the missing sock."""
import os
from pathlib import Path

EXCUSE = (
    "In my defense, at 1,200 RPM your sock achieved sentience, claimed "
    "asylum in my lint filter, and I am now legally bound not to reveal "
    "its whereabouts."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
