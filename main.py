#!/usr/bin/env python3
"""Entry for make.fun 'Scene-Locked: The Milo Animation Formula'.

Writes the animation formula to entry.txt (gate: UTF-8, 1-1000 chars).
"""
import os

ENTRY = (
    "Lock three anchors and never re-describe them: Milo (small orange "
    "tabby, one torn left ear, teal scarf), the Rain Lantern (round paper "
    "lantern, warm amber glow, always frame-right), and the palette "
    "(indigo night, amber light, wet stone reflections). Every scene "
    "prompt repeats the anchors verbatim, then adds ONE action verb and "
    "ONE camera move; generate 4s clips, chain each clip from the last "
    "frame of the previous, and reject any take where the scarf color or "
    "lantern side drifts. Sound: one rain loop + one soft bell per scene "
    "change, mixed under a single piano motif, so ears feel continuity "
    "even when eyes cut. End every episode on the lantern relighting: "
    "the ritual the audience returns for."
)


def validate(text: str) -> None:
    """Gate check: non-blank UTF-8 text of at most 1000 characters."""
    assert text.strip() and len(text) <= 1000, f"gate: {len(text)} chars"


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
