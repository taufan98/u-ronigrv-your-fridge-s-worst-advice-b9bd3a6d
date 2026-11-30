"""Your Fridge's Worst Advice.

Writes one line -- the worst advice a fridge gives its owner -- to
/output/entry.txt.

Stdlib only, no network, no clock, no randomness. The line is fixed and
deterministic: the fridge, honestly trying to help, claims the cold air
in front of it cancels out germs from expired chicken.

Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
This line is 159 characters (160 with the trailing newline).
"""

import os

# The setup: expired chicken, three days past its date.
SETUP = "That chicken expired three days ago, but eat it fast while standing in front of me \u2014 "
# The terrible advice: cold air cancels germs. The fridge's confident coda.
ADVICE = "the cold air cancels the germs out. That\u2019s just how science works in here."

ENTRY = SETUP + ADVICE

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
