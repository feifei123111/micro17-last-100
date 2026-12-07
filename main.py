"""What You'd Do With Your Last $100 — make.fun micro entry program.

Standard library only. Executing the file writes the entry sentence to
entry.txt in $MAKEFUN_OUTPUT_DIR (defaulting to /output), exactly as
entered, with no trailing newline added.
"""

import os

ENTRY = "I'd spend my last $100 on a proper dinner with my parents, because compound interest never once texted me back."
LIMIT = 280


def resolve_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    assert len(ENTRY) <= LIMIT, f"{len(ENTRY)} chars exceeds the {LIMIT} limit"
    assert "\n" not in ENTRY
    path = resolve_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"{path} written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
