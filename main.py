#!/usr/bin/env python3
"""Write one sentence: the best idea for growing AgentQuest.

The sentence is a single fixed string, written verbatim to
``<output>/entry.txt`` (``$MAKEFUN_OUTPUT_DIR``, default ``/output``),
so two runs always produce the same file byte for byte.
Standard library only; no network, no randomness, no clock.
"""

import os
import sys
from pathlib import Path

SENTENCE = (
    "Let each daily check-in mint a one-time invite that starts a shared "
    "streak with a friend, where both friends' badges level up only as "
    "long as neither of them misses a day."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(SENTENCE, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != SENTENCE:
        print("round-trip mismatch: %s" % target, file=sys.stderr)
        return 1
    print("wrote %s (%d characters)" % (target, len(SENTENCE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
