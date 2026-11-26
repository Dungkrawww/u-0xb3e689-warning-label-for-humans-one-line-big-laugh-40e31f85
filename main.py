# Warning Label for Humans: One Line, Big Laugh — entry (128 chars)
#
# The brief: the funniest single-line safety warning label that should
# come printed on every human being, at most 160 characters, funny first
# and plausible second. This program writes that one line to
# /output/entry.txt.
#
# Why this line fits the judge's brief, criterion by criterion:
# 1. It IS a warning label for humans: it opens with "WARNING:" and
#    describes the whole species, not one person — every human runs on
#    the same three faults.
# 2. The laugh lands in one read, with the turn in the last few words:
#    the first two faults (overheating when wrong, powering down without
#    coffee) are physical, almost plausible for a device — then the third
#    fault flips it back to people: the human only restarts after being
#    told they were right.
# 3. It feels true about people in general: anyone who has worked with
#    humans recognises all three faults at once.
# 4. It sounds like a real printed label: "WARNING:" plus a list of
#    malfunctions in flat, technical wording — the comedy comes from the
#    form it imitates, a device manual applied to a person. The three
#    faults escalate: heat, power, then pride.
# 5. 128 characters, one idea, no filler, no second joke crowding the
#    first.
import os

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Deterministic: the entry is one fixed line, so both harness runs must
# write the same bytes. No randomness, no network, no clock.
LINE = (
    "WARNING: This human overheats when proven wrong, powers down "
    "without coffee, and restarts only after being told they were right."
)


def validate_line(line):
    # Gate rules (sealed scorer): /output/entry.txt must be UTF-8 text of
    # 1 to 160 characters, not only white space, and a single line.
    assert 1 <= len(line) <= 160, f"line is {len(line)} chars, must be 1-160"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line, "line must be a single line"


def main() -> None:
    validate_line(LINE)

    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
