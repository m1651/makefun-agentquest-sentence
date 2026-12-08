#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single-sentence growth idea to /output/entry.txt.
Standard library only; no network, no dependencies.
"""

import os
import sys

SENTENCE = (
    "Let each daily check-in visibly level up the holder's badge, and at a "
    "7-day streak unlock a free badge mint for a friend, so every check-in "
    "grows both the streak and the number of badge holders."
)

MAX_CHARS = 240


def output_path():
    """Resolve the output path: env override, else /output/entry.txt."""
    env_path = os.environ.get("ENTRY_OUTPUT")
    if env_path:
        return env_path
    return "/output/entry.txt"


def main():
    sentence = SENTENCE.strip()
    chars = len(sentence)
    if not sentence:
        print("error: sentence is empty", file=sys.stderr)
        return 1
    if chars > MAX_CHARS:
        print(f"error: sentence is {chars} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    if sentence.count(".") != 1 or not sentence.endswith("."):
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1

    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(sentence + "\n")
    print(f"wrote {chars} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
