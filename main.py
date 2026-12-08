#!/usr/bin/env python3
"""One-Line Memecoin Pitch — make.fun entry.

Writes the single-sentence entry to /output/entry.txt.
Stdlib only, deterministic: the same sentence every run.
"""

import os

ENTRY = (
    "SockCoin ($SOCK) is backed 1:1 by two million single socks lost in "
    "dryers, and holders may redeem a token for their exact sock, "
    "if they can describe the sock."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
