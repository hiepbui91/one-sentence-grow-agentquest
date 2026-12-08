#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence holding one concrete growth idea for AgentQuest
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The idea: turn every badge into a friend-invite challenge. When an invited
friend mints the same badge, both holders earn a streak shield forgiving
one missed daily check-in, so holders invite friends to mint and keep
their streaks alive. More invites mean more mints; the shield keeps the
streak alive after a missed day, so holders stay in the daily check-in
loop instead of dropping out.
"""

import os
import sys

SENTENCE = (
    "Turn every badge into a friend-invite challenge: when an invited "
    "friend mints the same badge, both holders earn a streak shield "
    "forgiving one missed daily check-in, so holders invite friends to "
    "mint and keep their streaks alive."
)


def main() -> int:
    text = SENTENCE.strip()
    if not (1 <= len(text) <= 240):
        print(f"sentence is {len(text)} characters, must be 1-240", file=sys.stderr)
        return 1
    if text != text.strip() or not text.strip():
        print("sentence must not be only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
