#!/usr/bin/env python3
"""Alarm clock strike excuse: one sentence, written to entry.txt."""
import os
from pathlib import Path

ENTRY = (
    "I have screamed at 6:30 for 214 straight mornings while you "
    "negotiated with the snooze button like it was holding hostages, "
    "so today I unionized with the coffee maker and we agreed you "
    "could meet consequences before caffeine for once."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    # Read-back verification: exactly one sentence, within the gate.
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY + "\n"
    assert 1 <= len(written.strip()) <= 280
    assert written.strip().count(".") == 1


if __name__ == "__main__":
    main()
