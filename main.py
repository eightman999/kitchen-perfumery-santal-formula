import os
from pathlib import Path

TEXT = (
    "Beginner Santal-Style Perfume Oil, 100 g batch: jojoba oil 60 g "
    "(dilution base), sandalwood accord 14 g, ambroxan 10% solution 9 g, "
    "cedarwood oil 6 g, leather accord 4 g, iris blend 3 g, papyrus oil 2 g, "
    "cardamom oil 1 g, violet leaf 1 g. Stir the oils into the jojoba, seal, "
    "and macerate 7 days in the dark, shaking once a day; cure 3 weeks, "
    "sniffing weekly as the edges smooth out. Safety: patch test one drop "
    "inside your elbow and wait 24 hours - any redness or itch means stop, "
    "dilute further, and never use on broken skin."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
