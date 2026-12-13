"""Bitcoin Next Friday: One Number, One Reason.

Spot checked live on 2026-12-13 at about $47,700. The Dec 18 options
expiry carries max pain at $52,000, roughly 9% above spot, so expiry
positioning is the dated force pulling price upward into Friday. The
call sits below the pin because spot starts too far away for dealer
hedging alone to close the whole gap in five sessions.
"""

import os

ENTRY = (
    "Bitcoin $50,640 next Friday: Dec 18 options max pain at $52,000 "
    "pulls dealer hedging upward into expiry, but spot starts too far "
    "below for a full pin."
)


def verify_written(path: str) -> None:
    """Re-read the artifact and prove it is the one intended line."""
    with open(path, "rb") as handle:
        raw = handle.read()
    text = raw.decode("utf-8")
    assert text == ENTRY
    assert "\n" not in text and "\r" not in text
    assert text.count("$50,640") == 1
    assert 1 <= len(text) <= 160


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    verify_written(path)


if __name__ == "__main__":
    main()
