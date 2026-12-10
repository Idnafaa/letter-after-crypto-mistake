"""Write a short letter for a friend after a first crypto mistake."""

import os
from pathlib import Path


LETTER = """Hey,

I know that sick, hollow feeling: refreshing the explorer, hoping a wrong-network transfer will somehow undo itself. I did the same, bargaining with a screen that had already decided. It doesn't make you careless or stupid. It makes you new at something unforgiving.

Here's the one lesson I kept from mine: when a click can't be undone, make it boring. Pause, read the network and address out loud, and send a tiny test first.

You don't have to bounce back tonight, or pretend it doesn't hurt. When you're ready, we'll do the next transfer together, slowly, one checked step at a time. I'm still in your corner.
"""


def output_directory() -> Path:
    """Return the harness output directory, with local fallbacks."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def main() -> None:
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
