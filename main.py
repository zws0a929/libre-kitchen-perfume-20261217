"""Kitchen Perfumery: an inspired-by Libre recipe.

Writes one short DIY perfume recipe (under 800 characters) to
/output/entry.txt: every ingredient in grams for one small
bottle, simple mixing and maceration steps, and one patch-test
safety note.  It is an original interpretation of Libre's
public notes, not the proprietary formula.
"""

import os

TITLE = "Libre-inspired kitchen perfume, one 30 g bottle"

# Top: lavender, mandarin, blackcurrant, petitgrain.
# Heart: lavender, orange blossom, jasmine.
# Base: musk, vanilla, cedar, ambergris (synthetic accord).
INGREDIENTS = [
    "perfumer's alcohol 24.0 g",
    "lavender oil 1.2 g",
    "mandarin oil 0.6 g",
    "blackcurrant bud absolute 10% 0.4 g",
    "petitgrain oil 0.5 g",
    "orange blossom absolute 10% 0.8 g",
    "jasmine absolute 10% 0.6 g",
    "white musk oil 0.9 g",
    "vanilla absolute 10% 0.5 g",
    "cedarwood oil 0.3 g",
    "ambergris accord (synthetic) 0.2 g",
]

STEPS = [
    "Weigh all into a clean glass bottle on a 0.01 g scale, oils "
    "first, alcohol last; cap, shake 30 seconds.",
    "Macerate 14 days in a dark cupboard, shaking briefly daily; "
    "lavender softens as the vanilla-musk base rounds out.",
    "Rest 2 days, decant into a 30 ml spray bottle, leaving "
    "sediment behind.",
]

SAFETY = (
    "Safety: patch-test one spray on the inner elbow, wait 24 "
    "hours before wearing, and stop if it itches or reddens."
)


def build_entry():
    """Assemble title, gram list, steps and the safety note."""
    lines = [TITLE, "", "Ingredients (grams):"]
    lines.extend("- " + item for item in INGREDIENTS)
    lines.append("")
    lines.append("Steps:")
    lines.extend(
        "%d. %s" % (number, step)
        for number, step in enumerate(STEPS, start=1)
    )
    lines.append("")
    lines.append(SAFETY)
    return "\n".join(lines) + "\n"


def main():
    text = build_entry()
    assert 1 <= len(text) <= 800, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
