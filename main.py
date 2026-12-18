"""Write the excuse an umbrella gives for vanishing in the rain.

The mechanism is a sacrifice complaint: dry underneath the
umbrella, the owner calls the rain "only drizzle". The umbrella
counts 9,000 hits, quits mid-shelter, and lets the owner meet
the rain personally. 113 bytes, 21 words, one line, ending
with a period.
"""

import os

LINE = (
    "You called it 'only drizzle' from underneath me, so after "
    "9,000 hits I left and let you meet the rain personally."
)


def main() -> None:
    assert 90 <= len(LINE.encode("utf-8")) <= 160
    assert "\n" not in LINE
    assert LINE.endswith(".")
    assert len(LINE.split()) == 21
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
