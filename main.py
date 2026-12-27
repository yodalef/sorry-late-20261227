"""Sorry I'm Late: the one-line excuse contest.

The whole entry is a single sentence, so this script's job is deliberately
small: hold the line in one obvious place, prove it obeys the contest
rules before writing anything, and drop it into entry.txt where the
judging harness expects to find it.

Why this excuse? Because it is not really an excuse about technology.
The phone worked. The message arrived. I read it. The failure was
purely theatrical: I performed acknowledgement at a piece of glass,
felt the warm glow of having responded, and let my brain tick the
task off. Anyone who has nodded at a screen, waved at a voice call,
or said "you too" to a waiter has lived some version of this.
"""

import os
import sys

# The entry itself. One line, no links, no handles, nothing personal.
# The little scene does the work: read it, nod at the phone as if the
# sender were somehow watching through it, then confidently misfile
# that nod as an actual reply for three whole days.
LINE = (
    "Sorry — I read it, nodded at my phone like you could see me, "
    "and somehow filed that under 'replied' for three days."
)

# Contest ceiling, kept as a named constant so the check below reads
# like the rule it enforces rather than a magic number.
MAX_CHARS = 160


def check_line(line: str) -> None:
    """Refuse to emit anything that would break the brief.

    A one-liner contest is unforgiving about format, so we verify the
    three things that matter here: it fits, it is genuinely one line,
    and it is not empty. If any of that fails we stop loudly instead
    of quietly writing a disqualified entry.
    """
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def main() -> int:
    check_line(LINE)

    # The harness tells us where output belongs via OUTPUT_DIR; fall
    # back to /output for the standard container layout. Creating the
    # directory here means a fresh run never fails just because nobody
    # made the folder first.
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

    # A small confirmation on stdout for whoever runs this by hand.
    # The character count is printed because, in a 160-character
    # contest, knowing you are at 115 and not 161 is the whole game.
    print(f"wrote {entry_path} ({len(LINE)}/{MAX_CHARS} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
