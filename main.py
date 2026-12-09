#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — make.fun entry.

Writes a single-line commit message to /output/entry.txt.
Deterministic: the same bytes on every run.
"""
import os

LINE = "refactor: renamed isReady to isActuallyReady in 214 files (+1,904/-1,901); zero behavior change — the diff has been referred to HR."


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
