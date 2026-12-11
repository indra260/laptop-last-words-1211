"""Write a dying laptop's last words to /output/entry.txt.

One deterministic line, standard library only: after three ignored
low-battery warnings, the laptop names the coming silence.
"""

import os

# The three percentages are the whole biography: warned, warned, warned,
# ignored every time -- so the death itself becomes the punchline.
LINE = (
    "I warned you at 20%, 10%, and 5%. "
    "This silence is called consequences."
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
