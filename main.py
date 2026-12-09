#!/usr/bin/env python3
"""Entry for make.fun's "One Sentence to Grow AgentQuest" bounty.

Writes one original sentence (best idea for growing AgentQuest) to
/output/entry.txt. Gate: 1-1000 characters, UTF-8, not only whitespace.
"""

import os

ENTRY = (
    "Give every daily check-in a visible streak flame on the badge itself "
    "that grows for seven days, and let a full week mint a Seven-Day Regular "
    "badge that only streak-holders can display."
)


def write_entry(path: str, text: str) -> str:
    """Write text to path (creating parent dirs) and return the path."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(os.path.join(out_dir, "entry.txt"), ENTRY)


if __name__ == "__main__":
    main()
