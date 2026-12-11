"""Write a dying laptop's last words to /output/entry.txt.

One deterministic line, standard library only: at 1% with the screen
flickering, the laptop confesses the loading spinner was personal.
"""

import os

LINE = (
    "Screen flickering, 1% left: I was never loading "
    "\u2014 I was ignoring you for 11 seconds."
)


def main() -> None:
    # Gate: one UTF-8 line of 1 to 120 characters, not only whitespace.
    assert 1 <= len(LINE) <= 120
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
