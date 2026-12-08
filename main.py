"""This program writes one sentence meant to make a stranger smile to entry.txt for a make.fun contest entry."""

import os
import pathlib

MAX_CHARS = 280
ENTRY_TEXT = "Somewhere a toddler just successfully put their shoes on the right feet by accident and is taking a victory lap."

def main():
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS
    assert ENTRY_TEXT.strip() != ""

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = pathlib.Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    file_path = out_path / "entry.txt"
    file_path.write_bytes(ENTRY_TEXT.encode("utf-8"))
    file_path.chmod(0o644)
    print(len(ENTRY_TEXT))

if __name__ == "__main__":
    main()
