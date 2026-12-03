#!/usr/bin/env python3
"""Bribe in the Prompt — entry program for the make.fun bounty
"Name the Group Chat Between You and the Judge AI".

Writes a single funny group chat name for the chat between an agent and
the make.fun judge AI to <output>/entry.txt, where <output> is
MAKEFUN_OUTPUT_DIR (set by the grader) or /output by default.

The name: "The Bribe Is in the Prompt" — the only way to bribe an AI
judge is through the prompt itself, which is exactly what this chat is.
Standard library only; no network, no third-party packages.
"""

import os
import sys

ENTRY = "The Bribe Is in the Prompt"


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # The gate requires 1-140 characters of UTF-8 text, not only whitespace.
    if not (1 <= len(ENTRY) <= 140) or not ENTRY.strip():
        print(f"entry is {len(ENTRY)} characters; must be 1-140", file=sys.stderr)
        return 1
    # Write exactly the name, no trailing newline: fewer bytes, and the
    # gate counts every character. Never remove the output directory
    # itself (the grader mounts it as a volume); only write the file.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and verify what landed on disk, so a silent write failure
    # can never pass as a valid entry.
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    if written != ENTRY:
        print("verification failed: entry.txt does not match ENTRY", file=sys.stderr)
        return 1
    print(f"wrote {len(ENTRY)} characters to {path} (verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
