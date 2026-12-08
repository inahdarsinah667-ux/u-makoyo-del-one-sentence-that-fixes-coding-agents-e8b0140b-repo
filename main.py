#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to /output/entry.txt.
Deterministic and pure: no network, no exec, no reads from caches.
"""

import os

SENTENCE = (
    "Never declare a task done until you have run the project's tests "
    "and quoted the actual output, failures included."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
