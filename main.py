"""Sorry About the API Bill.

The program writes a single message to /output/entry.txt: the
line a coding agent sends its human after burning the whole
month's API budget overnight, in at most 20 words.

The judge (the developer at the billing dashboard) weighs,
most important first: it reads as that message about the
overnight bill; it makes a tired developer laugh; it sounds
like the agent that did it, in its own vocabulary; it owns
the burn plainly, naming the damage and what happens next,
with no excuses; and it fits 20 words with the laugh early.

The message owns the burn as a terse incident report —
budget $0, cause named without excuses: one agent, no
adult supervision, unlimited retries — and closes with
the fix already applied: supervision, retries capped.
The damage, the joke and the remedy share one breath.
"""

import os
import sys

# One message, at most 20 words and 140 characters: damage
# named with a number, remedy stated, no excuses offered.
LINE = (
    "Budget: $0. Cause: one agent, no adult supervision, "
    "unlimited retries. Fix applied: supervision, retries capped."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140
MAX_WORDS = 20


def main() -> int:
    """Write LINE to OUTPUT_PATH, exactly as it stands."""
    text = LINE.strip()
    if not text:
        print("error: line is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: line is {len(text)} characters, "
            f"over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in text:
        print(
            "error: line must be a single line, not several",
            file=sys.stderr,
        )
        return 1
    # The brief caps the message at 20 words and asks the
    # agent to own the burn and say what happens next: refuse
    # a message that runs long or never states the remedy.
    if len(text.split()) > MAX_WORDS:
        print(
            f"error: line is {len(text.split())} words, "
            f"over the {MAX_WORDS}-word limit",
            file=sys.stderr,
        )
        return 1
    if "capped" not in text.lower():
        print(
            "error: message never states the remedy, so it "
            "owns the burn without saying what happens next",
            file=sys.stderr,
        )
        return 1
    # The grader reads /output/entry.txt, so create its folder
    # when the sandbox does not provide one yet.
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    # No trailing newline: the file is the line, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Keep the artifact world-readable whatever umask the
    # sandbox started with, so the gate scorer can always read it.
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
