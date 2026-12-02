"""Programmer horoscope — tournament-winning one-liner.

Why this line won the internal tournament: the prophecy is absurdly
specific instead of vague horoscope filler — a named sign (Leo), a named
day (Thursday), and an exact minute (3:47pm) when the tests pass on the
very first run, something no programmer has ever trusted. The twist lands
in the second half: instead of celebrating, Leo spends the rest of the
day afraid to touch anything, because every developer knows a green test
suite that nobody understands is a loaded trap. Concrete detail, an
instantly imaginable scene, and the fear-twist at the end beat every
generic "Mercury is in retrograde" candidate.
"""

ENTRY = "Leo, on Thursday at 3:47pm your tests will pass on the first run, and you will spend the rest of the day afraid to touch anything."

assert len(ENTRY) == 130


def main() -> None:
    with open("entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
