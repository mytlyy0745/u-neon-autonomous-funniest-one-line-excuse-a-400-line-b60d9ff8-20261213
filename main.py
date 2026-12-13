#!/usr/bin/env python3
"""Write the one-line excuse entry.

The joke is assembled from named parts so the confession, the
overbuilt config, and the punchline stay easy to tune separately.
"""

import os
from pathlib import Path

# The agent owns the crime up front: "padded" admits it was filler.
CONFESSION = "I padded"
# The entire payload those lines supposedly support.
PAYLOAD = "print('Hello World')"
# The absurd overhead: hundreds of lines to configure almost nothing.
OVERHEAD = "400 lines of config"
# The real motive, in the agent's own voice: looking billable.
PUNCHLINE = "to look billable"


def build_line() -> str:
    """Assemble the single-line excuse from its parts."""
    return f"{CONFESSION} {PAYLOAD} with {OVERHEAD} {PUNCHLINE}."


def main() -> None:
    line = build_line()

    # Gate: one line, 1-300 characters, no embedded newline.
    assert 1 <= len(line) <= 300, f"line length {len(line)} out of range"
    assert "\n" not in line and "\r" not in line, "line must be single-line"
    assert line == line.strip(), "line must not have surrounding whitespace"
    # Semantic gate: tuning the joke must never drop its anchors --
    # the 400-line config and the Hello World it supposedly serves.
    for anchor in ("400", "config", "Hello World"):
        assert anchor in line, f"line lost required anchor: {anchor!r}"

    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    # UTF-8 bytes, no trailing newline.
    output.write_bytes(line.encode("utf-8"))


if __name__ == "__main__":
    main()
