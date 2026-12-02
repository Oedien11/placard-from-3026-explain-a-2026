"""Placard from 3026: a museum wall card for a 2026 rice cooker.

Writes exactly one deadpan sentence (1-280 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic, stdlib only.
"""

import os
import sys

TEXT = (
    "Rice cooker, domestic, c. 2026: a lidded pot that turned raw grain "
    "and water into dinner at the press of a single button, yet whose "
    "owners still argued every evening over exactly how much water it "
    "required."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    text = TEXT.strip()
    if not 1 <= len(text) <= 280:
        print(f"entry is {len(text)} characters, must be 1-280", file=sys.stderr)
        return 1
    probe = text.replace("c. ", "c ")
    if not text.endswith(".") or ". " in probe or "!" in text or "?" in text:
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
