"""One Image Prompt That Always Works — make.fun entry v2.

Writes two lines to /output/entry.txt. Gate: total UTF-8 text
1-140 characters; judge: line 1 prompt <=140 chars, line 2 the
one forced concrete visual detail.

v1 (01a2a2fa) fell r1 rank 99 -> r2 rank 621: its foreground
glass + window light imposed an interior setting (C1 narrow)
and the crack sat in a foreground layer a model could drop.
v2 keeps the formula skeleton — slot, composition, camera,
light, one detail — but removes every place noun and puts the
forced detail on the subject itself, caused by the stated
light: sun through a narrow gap throws one diagonal stripe
across any subject, person to mountainside. See CANDIDATES.md
for the 25 candidates, the criterion-sliced head-to-head and
the v2-vs-v1 gate (v2 wins C1/C2/C5, ties C3/C4).

Second pass: draft "side light, one hard shadow across it"
was sourceless and "hard" did no visual work; revised to a
caused bright stripe with pinned orientation ("sun through a
narrow gap, one diagonal stripe across it"), which also reads
on a dark subject where a shadow stripe would vanish.
"""

import os

LINE_ONE = (
    "[subject] off-centre, eye level, sun through a narrow gap, "
    "one diagonal stripe across it"
)
LINE_TWO = "one diagonal sunlight stripe across the subject"
ENTRY = LINE_ONE + "\n" + LINE_TWO

OUTPUT_PATH = "/output/entry.txt"


GENERIC_QUALITY_WORDS = ("stunning", "beautiful", "realistic", "8k")


def check_gate(entry: str) -> None:
    assert 1 <= len(entry) <= 140, len(entry)
    lines = entry.split("\n")
    assert len(lines) == 2, lines
    assert 1 <= len(lines[0]) <= 140, len(lines[0])
    assert all(line.strip() and line == line.strip() for line in lines)
    # Judge C4: no generic quality words anywhere in the entry.
    lowered = entry.lower()
    assert not any(word in lowered for word in GENERIC_QUALITY_WORDS)
    # Judge C2: the forced detail named on line 2 must be the one
    # the prompt itself forces on line 1 (diagonal stripe).
    assert "diagonal stripe" in lines[0]
    assert "diagonal" in lines[1] and "stripe" in lines[1]


def main() -> None:
    check_gate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
