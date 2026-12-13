"""Writes the one-line entry for the AI Coworker One-Liner Sprint.

The line (114 of 120 characters) trades the saturated notetaker and
hallucination angles for a fresher office ritual: water-cooler gossip,
bureaucratised into action items with owners.
"""

import os

LINE = (
    "My AI coworker doesn't gossip at the water cooler — it turns "
    "everyone's secrets into action items, owners and all."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
