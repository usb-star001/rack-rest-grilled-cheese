"""Grilled cheese one-line recipe entry.

Writes one sentence (at most 200 characters) to /output/entry.txt: a
complete grilled cheese recipe with bread, cheese blend, fat on the
outside, low heat timing, and one memorable trick. Falls back to a local
output directory when /output is not writable.
"""

import os

LINE = (
    "Two 15mm sourdough slices, 5g mayo edge to edge + 3g Parmesan "
    "outside each, 40g grated sharp cheddar + 30g Gruyere inside; "
    "low, lid on, 3min, flip 2min, rack-rest 60s so steam cannot "
    "soften the crust."
)


def output_path() -> str:
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(len(LINE), "chars")


if __name__ == "__main__":
    main()
