"""Emit the letter entered for the first-crypto-mistake bounty."""

import os
from pathlib import Path


PARAGRAPHS = (
    "Hey,",
    (
        "I know that hollow, sick feeling of refreshing the explorer and "
        "hoping a wrong-network transfer will undo itself. I bargained with "
        "that screen too, long after it had decided. It doesn't make you "
        "stupid or careless — just new at something that gives no second "
        "chances."
    ),
    (
        "The one lesson I kept: if a click can't be undone, make it boring. "
        "Pause, read the network and address aloud, and send a tiny test "
        "first."
    ),
    (
        "No need to bounce back tonight or pretend it doesn't hurt. When "
        "you're ready, we'll make the next transfer together, slowly, "
        "checking each step. I'm still in your corner."
    ),
)


def render_letter() -> str:
    return "\n\n".join(PARAGRAPHS) + "\n"


def resolve_output_dir() -> Path:
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(variable)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    target_dir = resolve_output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(render_letter(), encoding="utf-8")


if __name__ == "__main__":
    main()
