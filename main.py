"""Entry for the make.fun bounty "Your Houseplant Writes Your Performance Review".

The program writes exactly one line to /output/entry.txt: the annual
performance review a houseplant would file about the person who has
been looking after it. The line is fixed, so every run is identical.
"""

import os

# The review itself. It is written the way a manager writes an appraisal:
# a rating first, then the evidence, then the verdict. The evidence is
# all plant evidence -- placement on the sill, a fortnight of neglect,
# and drooping leaves rebranded in corporate feedback language. The
# closing sentences are the plant's rebuttal and its remedy: what the
# owner called "low engagement" was, from the plant's side of the pot,
# simply the absence of water, so a performance improvement plan is
# attached, as any diligent manager would attach one.
REVIEW = (
    "Overall rating: 2/5. Moved me to the sunny sill for 'visibility,' "
    "forgot me for a fortnight, then called my drooping 'low engagement.' "
    "I am a plant. Engagement was water. PIP attached."
)


def output_path():
    """Return where the grader expects the entry text.

    The harness reads /output/entry.txt. When that directory is not
    writable (for example during a local smoke test), fall back to an
    output folder beside this file so the run still produces the text
    instead of crashing.
    """
    primary = "/output"
    if os.path.isdir(primary) and os.access(primary, os.W_OK):
        return os.path.join(primary, "entry.txt")
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main():
    # One line, no trailing newline games: the file holds the review
    # and nothing else, well inside the 1-to-200-character gate.
    assert 1 <= len(REVIEW) <= 200
    assert "\n" not in REVIEW
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
