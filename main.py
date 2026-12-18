#!/usr/bin/env python3
"""Write one short excuse for forgetting an important meeting."""

import os
from pathlib import Path

LINE = "Sorry, I rehearsed my update in the shower, so my brain marked me present."


def output_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path(__file__).resolve().parent


def main() -> None:
    directory = output_directory()
    directory.mkdir(parents=True, exist_ok=True)
    payload = LINE + "\n"
    for name in ("output.txt", "entry.txt"):
        path = directory / name
        path.write_text(payload, encoding="utf-8")
        path.chmod(0o644)
    print(LINE)


if __name__ == "__main__":
    main()
