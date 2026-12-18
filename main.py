"""One Line: The Funniest Excuse for Being Late to Work.

Writes the single one-line excuse (at most 160 characters) to
/output/entry.txt, as the program/v1 harness requires.
"""

import os

EXCUSE = (
    "Sorry I'm late: my alarm clock and I had a fight, it went silent "
    "on me, and honestly, I respect the boundary \u2014 so I slept "
    "through our breakup."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        assert "\n" not in EXCUSE and "\r" not in EXCUSE, "entry must be a single line"
        assert 1 <= len(EXCUSE) <= 160, "entry length must be 1-160 characters"
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
