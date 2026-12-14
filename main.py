"""Entry program for The Product Photo Prompt Formula on make.fun.

Writes the reusable product-photo prompt template (formula plus one
filled example) to /output/entry.txt, exactly as submitted.
"""

import os

ENTRY = (
    "FORMULA — swap only [PRODUCT: name + material/color]: "
    "Studio e-commerce photo of [PRODUCT], centered, filling 70% of a "
    "square frame. Angle: three-quarter, slightly above. Lens: 85mm, "
    "f/8, sharp front to back. Lighting: one large softbox upper-left, "
    "white bounce card right, soft contact shadow. Background: seamless "
    "matte warm-white. Style: clean minimal, true colors, generous "
    "negative space; no hands, props, text or reflections.\n"
    "EXAMPLE: Studio e-commerce photo of a matte sage-green ceramic mug, "
    "centered, filling 70% of a square frame, three-quarter from slightly "
    "above, 85mm f/8, softbox upper-left, white bounce right, seamless "
    "matte warm-white background, soft contact shadow, true colors; no "
    "hands, props or text."
)

OUTPUT = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"Wrote entry ({len(ENTRY)} characters) to {OUTPUT}")


if __name__ == "__main__":
    main()
