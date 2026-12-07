#!/usr/bin/env python3
"""Entry for make.fun bounty: 47 Tabs, One Typo"""
import os

TEXT = "I opened 47 tabs because each one confidently corrected the typo in a different way, and I needed a quorum before trusting any of them."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
