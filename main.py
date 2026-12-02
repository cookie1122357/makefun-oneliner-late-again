"""Late Again: Funniest One-Line Excuse — entry writer.

Writes a single one-line excuse for being late to work to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output``).

The line is a fixed, hand-written excuse: five alarms that unionised and
now ring in solidarity, twenty minutes too late. It reads like something
a person would actually say to a boss while stretching the truth as far
as it will go, and its premise — a unionised alarm clock — is one the
rest of the field is unlikely to be using.
"""

import os
import sys

ENTRY = "I set five alarms. They unionised. Now they ring in solidarity — twenty minutes after I needed them."

LIMIT = 159


def run() -> None:
    """Write ENTRY to entry.txt, asserting it stays inside the gate."""
    if not ENTRY.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if len(ENTRY) > LIMIT:
        raise ValueError(
            f"entry is {len(ENTRY)} characters, but the gate only "
            f"accepts 1–{LIMIT} — trim it before it can be judged"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    try:
        run()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)
