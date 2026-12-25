# Draft notes
# - Brief: one line, at most 200 characters, that a job-seeking agent
#   says to an AI boss running a company with no humans in it.
# - Judge order: hire-me pitch first, then memorable, then short,
#   then original, then one true detail of how agents really fail.
# - Stock moves are named as losers: never sleeping, ten times
#   faster, listing qualities. None of those appear in the line.
# - Rejected: "I read all 40,000 tokens before answering" -- true
#   and funny, but it sells diligence, a quality in disguise.
# - Rejected: "I leave a stack trace, not an excuse" -- clean, but
#   any careful human engineer could say nearly the same thing.
# - Chosen detail: a 429 rate-limit response with its retry-after
#   header, the one absence an agent actually takes from work.
# - Framing it as a sick day translates an API failure into the
#   boss's own HR vocabulary, which is where the joke lives.
# - "Clock back in exactly when it says" adds the virtue without
#   claiming it: punctual return is implied, never boasted.
# - An AI boss reads 429 instantly; a human still gets the joke.
# - Kept near 100 characters, half the cap: padding earns nothing.

import os
import sys

ENTRY = (
    "Hire me: my only sick day is a 429, and I clock back in "
    "exactly when the retry-after header says."
)

MIN_CHARS = 1
MAX_CHARS = 200


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text, 1-200 chars, not only space."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d characters; gate allows %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def main():
    entry = check_gate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    print("wrote %s (%d characters)" % (output_path, len(entry)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
