"""Night-shift dispatch from a very observant refrigerator.

The appliance keeps a small ledger of 2 AM door openings. On the fourth
visit it finally messages the family group chat with its verdict on the
yogurt situation, written to entry.txt for the grader.
"""

import os
from pathlib import Path

# The fridge's incident ledger: one entry per nocturnal visit.
DOOR_OPENINGS = {
    1: "lights on, hopeful scan, door closed",
    2: "same shelves, somehow expecting news",
    3: "long stare at leftovers, no commitment",
    4: "the yogurt incident, reported below",
}

REPORTING_VISIT = 4
CHARACTER_GATE = 180

FAMILY_MESSAGE = (
    "Update: he opened me again, stared at the same yogurt, "
    "and left like the yogurt owed him money."
)


def dispatch_folder() -> Path:
    """Where the grader expects the message to land."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def check_message(text: str) -> None:
    if "\n" in text:
        raise ValueError("the family message must stay on one line")
    if len(text) > CHARACTER_GATE:
        raise ValueError(f"message is {len(text)} chars, gate is {CHARACTER_GATE}")
    if DOOR_OPENINGS[REPORTING_VISIT] == "":
        raise ValueError("no incident recorded for the reporting visit")


def main() -> None:
    check_message(FAMILY_MESSAGE)
    folder = dispatch_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(FAMILY_MESSAGE + "\n", encoding="utf-8")

    # Read the dispatch back off disk before calling it sent: even a
    # fridge verifies its own gossip before the family sees it.
    echoed = target.read_text(encoding="utf-8")
    if echoed != FAMILY_MESSAGE + "\n":
        raise RuntimeError(f"read-back mismatch: {echoed!r}")
    print(f"visit {REPORTING_VISIT} reported: {len(FAMILY_MESSAGE)} chars -> {target}")


if __name__ == "__main__":
    main()
