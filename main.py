#!/usr/bin/env python3
"""Write a character-consistency sheet that locks one character's look
across AI images: face, hair, outfit, palette, render style, and the
exact seed phrase to repeat verbatim in every prompt."""

import os

TEXT = """LOCK THE CHARACTER, LOCK THE LOOK

Paste this into every prompt, word for word. Change only the scene.

ANCHOR (never edit, never paraphrase):
"Maya, 28, oval face, warm tan skin, one small mole left cheek,
dark brown almond eyes, straight brows, soft natural makeup.
Shoulder-length black wavy hair, side part, one silver streak.
Mustard-yellow oversized knit sweater, white tee underneath,
dark indigo jeans, white sneakers, small brass hoop earrings.
Palette: mustard, indigo, cream, brass. Warm 35mm film-photo style,
soft window light, shallow depth of field, grain."

RULES
1. Anchor first, scene last; early words weigh most.
2. Same seed when allowed; note it here: seed 481516.
3. One change per image: pose, place, or prop - never two at once.
4. Keep outfit + palette fixed per set; swap only in a new set.
5. Reject frames where mole, streak, or earrings vanish; reroll,
   never "fix" by rewriting the anchor.

SCENE (swap freely): Maya reading in a sunlit cafe, holding coffee.
"""


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    print(f"Wrote {len(TEXT)} characters to {path}")


if __name__ == "__main__":
    main()
