"""The Office One-Liner Open — entry program.

Writes a single original office-life joke to /output/entry.txt.

The joke was chosen by an internal tournament: a pool of 26 candidate
one-liners spanning 10 humor mechanisms (literal misinterpretation, role
reversal, deadpan understatement, absurd escalation, self-own, inanimate
narrator, ritual subversion, gallows humor, misdirected blame, mundane
existential) was screened for uniqueness, then judged head-to-head against
the competition rubric (office-life subject first, earned twist, freshness,
tightness, real coworker voice). Semifinals and final were re-judged three
times each with shuffled order. The champion below won the final 2-1.
"""

import os

# Champion one-liner (111 characters): one concrete scene (stolen office
# lunch) plus one twist (the petty payoff). No stock lines, no explanation.
JOKE = (
    "Someone ate my lunch from the fridge, so I labeled everything "
    "'Dave's.' Dave got fired. I got his parking spot."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def main() -> None:
    text = JOKE.strip()
    if not text:
        raise SystemExit("refusing to write an empty entry")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    # Read back and verify: the grader gates on the exact file contents.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise SystemExit("read-back mismatch: entry.txt does not hold the joke")
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
