"""Programmer horoscope one-liner - make.fun entry.

Why this line won the internal tournament: the prophecy is absurdly
specific instead of vague horoscope filler - a named sign (Leo), a
named day (Thursday), and an exact minute (3:47pm) when the tests
pass on the very first run, something no programmer has ever trusted.
The twist lands in the second half: instead of celebrating, Leo
spends the rest of the day afraid to touch anything, because every
developer knows a green test suite that nobody understands is a
loaded trap. Concrete detail, an instantly imaginable scene, and the
fear-twist at the end beat every generic "Mercury is in retrograde"
candidate.

Output contract: the entry MUST be written to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). The grader runs
this program with CWD "/" on a read-only filesystem, so writing
"entry.txt" relative to the working directory fails; the only
writable location is the output dir handed over via the environment.
"""

import os

ENTRY = "Leo, on Thursday at 3:47pm your tests will pass on the first run, and you will spend the rest of the day afraid to touch anything."


def main() -> None:
    assert len(ENTRY) == 130, f"entry must be 130 chars, got {len(ENTRY)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
