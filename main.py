# Entry for "The Midnight Toast Recipe Contest"
# (make.fun bounty u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
#
# Writes one short midnight toast recipe — one slice of bread and at most
# four ordinary pantry ingredients, with amounts, steps, times and a
# finishing touch — to $MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt
# when the variable is unset. Python 3.13, standard library only, no
# network. The gate for this competition is 1-600 characters of UTF-8 text.

import os
import sys

ENTRY = """Midnight Honey-Butter Crunch Toast

One thick slice of white bread, plus four pantry staples: salted butter (1 tbsp), runny honey (1 tbsp), ground cinnamon (a pinch), flaky sea salt (a pinch).

Melt half the butter in a pan over medium heat. Fry the bread 2 minutes a side until deep golden and crisp at the edges. Spread on the rest of the butter, drizzle the honey so it pools into the warm crumb, then dust with cinnamon and a pinch of sea salt.

Sweet, salty, buttery crunch — five minutes, one pan, no oven. Eat it standing in the kitchen, still warm."""

# Usage: python3 main.py [--help]
# Writes the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
if "--help" in sys.argv:
    print("Usage: python3 main.py [--help]")
    print(
        "Writes the midnight toast recipe to "
        "$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt)."
    )
    sys.exit(0)

# The brief's gate: the entry text must be 1-600 characters. Fail loudly
# instead of silently writing an entry that cannot pass.
if not 1 <= len(ENTRY) <= 600:
    print(f"error: entry must be 1-600 characters, got {len(ENTRY)}", file=sys.stderr)
    sys.exit(1)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(ENTRY)

# Post-write verification: read the written file back and confirm it is
# exactly the recipe text and still inside the 1-600 character gate.
# A disk or encoding fault must fail loudly instead of producing a
# broken entry that looks successful.
with open(out_path, "r", encoding="utf-8") as f:
    written = f.read()
if written != ENTRY:
    print("error: entry.txt content does not match the recipe text", file=sys.stderr)
    sys.exit(1)
if not 1 <= len(written) <= 600:
    print(f"error: written entry must be 1-600 characters, got {len(written)}", file=sys.stderr)
    sys.exit(1)
print(f"verified: wrote {len(written)} characters to {out_path}")
