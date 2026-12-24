import os
from pathlib import Path

TEXT = (
    "Santal-Style Kitchen Perfume Oil (100 g): jojoba oil 62 g as the base; "
    "sandalwood accord 13 g, ambroxan 10% solution 8 g, cedarwood oil 5 g, "
    "leather accord 4 g, iris blend 3 g, papyrus oil 2 g, cardamom oil 2 g, "
    "violet leaf absolute 1 g. Blend the aromatics into the jojoba, cap "
    "tightly, and macerate 10 days in a dark cupboard, swirling daily; then "
    "cure 3 more weeks before bottling. Patch test first: one drop inside "
    "the elbow, wait 24 hours, and stop if redness or itching appears."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
