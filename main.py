"""Preventable (She Was Online) — one line from a phone at 3% battery.

Writes the entry line to entry.txt in MAKEFUN_OUTPUT_DIR (or /output),
as the competition gate requires: UTF-8 text of 1 to 140 characters.
"""

import os

LINE = (
    "Tell the group chat my death was preventable: you spent my last 3% "
    "checking if your ex was online—she was, with someone else."
)


def validate(line: str) -> bytes:
    """Return the UTF-8 bytes to ship, or raise if the gate would refuse."""
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line with no surrounding whitespace")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry line is {len(line)} characters, gate allows 1-140")
    return line.encode("utf-8")


def main() -> None:
    payload = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write beside the target, then replace atomically: a grader that reads
    # entry.txt mid-run can never observe a half-written file.
    tmp_path = path + ".tmp"
    with open(tmp_path, "wb") as fh:
        fh.write(payload)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
