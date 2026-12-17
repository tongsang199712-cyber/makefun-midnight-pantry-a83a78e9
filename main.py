"""Midnight Pantry Rescue recipe card: writes /output/entry.txt.

Gate: UTF-8 text, 1..1000 characters, not only whitespace.
Card target: 600-950 characters, multi-line, with ingredients,
exact ratios, a step-by-step method and one pro tip.
"""
import os
import sys

CARD = """MIDNIGHT PANTRY RESCUE: TUNA, PEA & CHILLI PASTA
Serves 1. 12 minutes, one pan.

YOU NEED (cupboard/freezer staples)
- 100 g spaghetti; 1 L water + 1 tsp salt
- 2 tbsp (30 ml) olive oil; 2 garlic cloves, sliced
- 1/2 tsp chilli flakes, plus a pinch
- 1 tin tuna in oil, 145 g (100 g drained)
- 80 g frozen peas (1/2 cup); 120 ml pasta water, saved
- Pepper, 10 grinds; lemon or 1 tsp vinegar

METHOD
1. Boil salted water; cook pasta 1 minute under packet time (8 min).
2. At minute 6, warm oil in a wide pan, medium heat. Sizzle garlic and chilli 60 seconds, pale gold.
3. Save 120 ml pasta water, drain, add pasta and peas to the pan. Toss 60 seconds.
4. Flake in tuna with its oil, add half the pasta water, toss 30 seconds until glossy; more water by the spoon if dry.
5. Off heat: pepper, lemon or vinegar, last pinch of chilli.

PRO TIP
Pasta water is the sauce: its starch glues oil and tuna into a glossy coat. Scoop it out before draining.
"""


def output_dir():
    d = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(d, exist_ok=True)
        probe = os.path.join(d, ".probe")
        with open(probe, "w") as f:
            f.write("x")
        os.remove(probe)
        return d
    except OSError:
        return os.getcwd()


def main():
    text = CARD
    assert 600 <= len(text) <= 950, f"card length {len(text)} outside 600-950"
    assert len(text) <= 1000
    assert text.strip()
    for needle in ("YOU NEED", "METHOD", "PRO TIP"):
        assert needle in text, f"missing section {needle}"
    out = os.path.join(output_dir(), "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out} ({len(text)} chars)")


if __name__ == "__main__":
    sys.exit(main())
