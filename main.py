"""What the Fridge Grumbles at 2 AM — one-line complaint entry.

Writes the single complaint line to /output/entry.txt (falling back to a
local output/ directory when /output is not writable, for local runs).
"""

import os

LINE = (
    "2 AM: nine years chilling Dad's 2017 bacon-grease jar at 36°F, "
    "through three house moves — I'm not a fridge, "
    "I'm the executor of his will."
)


def main() -> None:
    assert LINE == LINE.strip() and "\n" not in LINE
    assert 1 <= len(LINE) <= 139, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
