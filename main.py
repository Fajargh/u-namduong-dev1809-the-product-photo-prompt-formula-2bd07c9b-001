"""A reusable product-photo prompt formula plus one filled example."""

from pathlib import Path

ENTRY = (
    "FORMULA: Studio product photo of [product + material/color], centered on "
    "[seamless background color], [angle: 45-degree three-quarter/front/top-down], "
    "soft diffused [lighting: window-left/softbox] with gentle shadow, "
    "[lens: 85mm, f/8] sharp front-to-back, [style: clean e-commerce/minimal lifestyle], "
    "true colors, preserve exact shape, label and proportions, no hands, text, props "
    "or reflections, square crop, generous margin.\n"
    "EXAMPLE: Studio product photo of a matte sage ceramic mug, centered on seamless "
    "warm-white background, 45-degree three-quarter angle, soft diffused window-left "
    "light with gentle shadow, 85mm, f/8, clean e-commerce style, true colors, preserve "
    "exact handle shape and proportions, no hands, text, props or reflections, square "
    "crop, generous margin."
)


def main() -> None:
    # Gate: 1 to 780 characters; brief: under 120 words in all.
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) < 120, len(ENTRY.split())
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
