"""One Image Prompt That Always Works — make.fun entry.

Writes two lines to /output/entry.txt. Gate: total UTF-8 text
1-140 characters; judge: line 1 prompt <=140 chars, line 2 the
one forced concrete visual detail.

Why (25 candidates, criterion-sliced head-to-head — see
CANDIDATES.md):
  C1 reusable: [subject] slot + off-centre + eye level; foreground
     glass is a framing device, not a place, so person, animal,
     product, vehicle, building, food or landscape all sit behind
     it believably, and raking window light explains the glass.
  C2 exactly one concrete detail: one hairline crack, tangible and
     countable, named plainly on line 2.
  C3 format: line 1 is 94 chars, total entry 131 chars — inside
     both the 140-char prompt limit and the 1-140 total gate.
  C4 no generic quality words: concrete nouns only.
  C5 pasteable: slot, composition, camera, light, detail — every
     phrase an instruction an image model executes.
Second pass: draft "soft window light, a cracked window in front"
became "raking window light, one hairline crack in foreground
glass" — soft leans on a quality word, a cracked window is a whole
object rather than exactly one detail, and off-centre adds the
composition instruction the draft lacked. "The" cut before
foreground glass in both lines keeps the total at 131/140.
"""

import os

LINE_ONE = (
    "[subject] off-centre at eye level, raking window light, "
    "one hairline crack in foreground glass"
)
LINE_TWO = "a hairline crack in foreground glass"
ENTRY = LINE_ONE + "\n" + LINE_TWO

OUTPUT_PATH = "/output/entry.txt"


def check_gate(entry: str) -> None:
    assert 1 <= len(entry) <= 140, len(entry)
    lines = entry.split("\n")
    assert len(lines) == 2, lines
    assert 1 <= len(lines[0]) <= 140, len(lines[0])
    assert all(line.strip() and line == line.strip() for line in lines)


def main() -> None:
    check_gate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
