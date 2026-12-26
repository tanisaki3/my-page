#!/usr/bin/env python3
"""Append a dated, one-line memo to the project root's memo.md."""

import sys
from datetime import date
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 2:
        print('使い方: python3 tools/memo.py "一行の文"', file=sys.stderr)
        return 2

    sentence = sys.argv[1]
    if not sentence.strip() or "\n" in sentence or "\r" in sentence:
        print("文は空でない一行で指定してください。", file=sys.stderr)
        return 2

    memo_path = Path(__file__).resolve().parent.parent / "memo.md"
    prefix = ""
    if memo_path.exists() and memo_path.stat().st_size:
        with memo_path.open("rb") as memo_file:
            memo_file.seek(-1, 2)
            if memo_file.read(1) not in (b"\n", b"\r"):
                prefix = "\n"

    entry = f"{date.today().isoformat()} {sentence}\n"
    with memo_path.open("a", encoding="utf-8", newline="") as memo_file:
        memo_file.write(prefix + entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
