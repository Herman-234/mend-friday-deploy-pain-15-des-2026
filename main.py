#!/usr/bin/env python3
"""Write the winning one-line Friday-deploy pain line to entry.txt.

Gate: UTF-8 text, 1-140 characters, one line, not only white space.
Output dir: $MAKEFUN_OUTPUT_DIR, else /output, else ./output.
"""
import os
from pathlib import Path

LINE = (
    "Shipped a 'harmless' Friday 4:58 config tweak; by 6:12 it had "
    "redeployed my weekend to a Slack thread 'quick rollback?' with 214 replies."
)

def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir() and os.access("/output", os.W_OK):
        return Path("/output")
    return Path("./output")

def validate(line: str) -> str:
    """Return the line unchanged if it passes the 140-character gate."""
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 140, f"entry is {len(line)} chars, gate is 1-140"
    assert line.strip(), "entry must not be only white space"
    return line

def main() -> None:
    line = validate(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"wrote {out / 'entry.txt'} ({len(line)} chars)")
    print(line)

if __name__ == "__main__":
    main()
