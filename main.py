#!/usr/bin/env python3
"""A toast recipe: one slice of bread and no more than four ordinary pantry ingredients, 1 to 600 characters.

The program writes exactly that text and nothing else to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

TEXT = "Midnight Honey-Butter Toast\n\nOne thick slice of white bread, a knob of salted butter, a spoonful of honey, a pinch of cinnamon, flaky salt.\n\nToast the bread until the edges go golden and the middle stays soft. Butter it while it's hot so it melts into every hole. Drizzle the honey in slow ribbons, dust with cinnamon, finish with flaky salt.\n\nEat it standing in the dark kitchen while the butter is still running — the salt makes the honey taste like it means it."


def main():
    assert 1 <= len(TEXT) <= 600, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
