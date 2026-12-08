"""Write one growth sentence for AgentQuest to /output/entry.txt.

The idea: turn each daily check-in into a giftable badge. A friend who
checks in within 24 hours mints the gifted badge, and that same claim
mints the sender's matching badge too. Sending becomes a reason to
return daily, and every successful claim creates two badge mints
instead of one, tying badge growth directly to the check-in loop.
"""

import os
from pathlib import Path

SENTENCE = (
    "Turn each check-in into a giftable badge: a friend mints it by "
    "checking in within 24 hours, which mints your matching badge too, "
    "so users return daily to send and every claim creates two mints."
)


def main() -> None:
    text = SENTENCE.strip()
    # Gate guard: one line, 1-240 UTF-8 characters, not only whitespace.
    assert text and "\n" not in text and "\r" not in text
    assert 1 <= len(text) <= 240
    assert len(text.encode("utf-8")) <= 240

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
