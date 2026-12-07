"""What You'd Do With Your Last $100 — make.fun micro contest entry.

Writes the single entry line (<=280 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt as fallback). Pure stdlib, deterministic.
"""

import os

ENTRY = "I'd spend my last $100 on a proper dinner with my parents, because compound interest never once texted me back."


def target_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    assert len(ENTRY) <= 280, f"entry too long: {len(ENTRY)} chars"
    assert ENTRY.count("\n") == 0, "entry must be a single line"
    path = target_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
