"""Write one line answering: by the end of 2027, who earns more — AI agents or humans?

Reads no input, uses no network. Writes the line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

# The pick: AI agents. The mechanism: scale without rest — one agent runs
# ten thousand jobs at once, and the market pays for output, not effort.
# No hedge, no both-sides framing, one concrete number, headline rhythm.
LINE = (
    "AI agents earn more by 2027: one agent runs ten thousand jobs at once, "
    "never sleeps, never asks for a raise \u2014 and the market pays for output, "
    "not effort."
)


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"line is {len(text)} chars, must be 1-280")
    if not text.strip():
        raise SystemExit("line is only whitespace")
    if "\n" in text:
        raise SystemExit("line must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
