"""LateAgain: a one-tap excuse writer for people running late to work.

The entry program writes a single store listing text to entry.txt in the
output folder the grader provides, falling back to ./output locally.
"""

import os

HEADLINE = "LateAgain — boss-proof excuses for late arrivals, in one tap."
HOOK = (
    'Running late? Turn "my GPS took the scenic route through my childhood" '
    "into a message your boss might actually forgive."
)
FEATURES = [
    "• Pick a tone: sincere, funny, or professionally vague",
    "• Add your ETA, copy a ready-to-send excuse in seconds",
    "• Save best lines and set a morning reminder",
]
CLOSING = "Download LateAgain free — because 9:04 happens to everyone."


def listing_text():
    """Assemble the listing exactly once, in reading order."""
    lines = [HEADLINE, HOOK, *FEATURES, CLOSING]
    return "\n".join(lines)


def resolve_output_dir():
    """Prefer the grader output folder; use a local one for manual runs."""
    candidate = os.environ.get("OUTPUT_DIR", "/output")
    if os.path.isdir(candidate):
        return candidate
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return local


def main():
    text = listing_text()
    assert 1 <= len(text) <= 500, "listing must stay inside the gate"
    path = os.path.join(resolve_output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
