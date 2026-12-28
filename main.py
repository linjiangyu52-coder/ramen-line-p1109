#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Bowl of Ramen.

Writes one sentence (1 to 200 characters) to /output/entry.txt for
the make.fun judge. The bowl is a clear clam shio ramen, deliberately
the opposite of a heavy tonkotsu or miso bowl: the broth is built by
opening clams in kombu-sake water, the seasoning is a measured spoon
of white soy, the thin noodles get a timed 60 seconds, and the trick
is frozen lemon shaved over the top, melting as you eat so the bowl
brightens instead of fading.
"""

import os

# The recipe, in the order a cook works: broth, seasoning, noodles,
# toppings, trick. Joined, they must stay a single sentence.
PARTS = [
    "Open 12 clams in 450ml kombu-sake water; strain",
    "season with 1 tbsp white soy",
    "boil thin ramen 60s",
    "top with clams, wakame and scallion oil",
    "and shave frozen lemon over so it brightens as it melts.",
]

LINE = ", ".join(PARTS)

# Every element the brief asks for, checked before anything is written.
REQUIRED = {
    "broth built": "clams in 450ml kombu-sake water",
    "seasoning measured": "1 tbsp white soy",
    "noodles timed": "thin ramen 60s",
    "toppings named": "wakame and scallion oil",
    "one trick": "shave frozen lemon",
}


def check(line):
    assert 1 <= len(line) <= 200, f"length {len(line)} outside 1-200"
    assert "\n" not in line, "must be one line"
    assert line == line.strip(), "no leading or trailing space"
    assert line.endswith("."), "one sentence, ending in a full stop"
    assert line.count(".") == 1, "exactly one sentence"
    for element, needle in REQUIRED.items():
        assert needle in line, f"missing {element}: {needle!r}"
    return len(line.split())


def main():
    words = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE)} characters ({words} words) to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
