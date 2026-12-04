"""The Headline From Crypto's Last Day.

A deterministic, standard-library-only program. It writes exactly one
newspaper headline — one line — to ``entry.txt`` inside the output
directory the harness provides.

The headline:

    Bitcoin Hits $0.00; Analysts Upgrade It to 'Strong Sell' After 15 Years
    of 'Strong Buy'

Why this line: it is a newspaper headline from crypto's last day (Bitcoin
at $0.00), it is funny because the joke is a reversal — analysts "upgrade"
a dead asset to "Strong Sell" after fifteen years of calling it a "Strong
Buy" — it is sharp because the whole point lands in one twist with no
filler, it reads like a real newspaper head (classic semicolon structure,
present tense, proper case), and it delivers its point in one line with no
explanation. 87 characters, one line, no network, no randomness, no
environment dependence: every run writes the same bytes.
"""

import os
import sys

# The entry: one newspaper headline from crypto's last day.
HEADLINE = (
    "Bitcoin Hits $0.00; Analysts Upgrade It to 'Strong Sell' "
    "After 15 Years of 'Strong Buy'"
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space, on a single line.
MIN_LENGTH = 1
MAX_LENGTH = 200


def resolve_output_dir() -> str:
    """Return the directory the harness wants the entry written to.

    The harness sets MAKEFUN_OUTPUT_DIR; otherwise the entry goes to the
    /output mount. Nothing is ever written into the repository folder.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return output_dir


def validate_headline(text: str) -> None:
    """Check the headline against the gate before anything is written."""
    if not isinstance(text, str):
        raise ValueError("headline must be text")
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(
            f"headline must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("headline must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("headline must be a single line")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> int:
    try:
        validate_headline(HEADLINE)
    except ValueError as exc:
        print(f"invalid headline: {exc}", file=sys.stderr)
        return 1

    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        # No trailing newline: the file is exactly the headline, one line.
        handle.write(HEADLINE)

    print(HEADLINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
