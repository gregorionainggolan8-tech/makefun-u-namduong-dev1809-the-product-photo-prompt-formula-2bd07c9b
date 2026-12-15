#!/usr/bin/env python3
"""Write the product-photo prompt formula entry to /output/entry.txt."""
import os

ENTRY = (
    "FORMULA (swap only product+color/material): Photorealistic studio e-commerce "
    "photo of [product+color/material], centered, filling 80% of square frame; "
    "angle: [eye-level, slight 3/4 turn]; lens: [85mm, f/8, sharp front-to-back]; "
    "lighting: [softbox upper-left, white fill card right, soft shadow]; "
    "background: [seamless matte warm-white sweep]; "
    "style: [clean premium catalog, true color, no props, text, or hands].\n"
    "EXAMPLE: Photorealistic studio e-commerce photo of a matte sage ceramic mug, "
    "handle to the right, centered, filling 80% of square frame; eye-level, slight "
    "3/4 turn; 85mm, f/8, sharp front-to-back; softbox upper-left, white fill card "
    "right, soft shadow; seamless matte warm-white sweep; clean premium catalog, "
    "true color, no props, text, or hands."
)


def main() -> None:
    text = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
