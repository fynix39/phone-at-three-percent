"""Your Phone at 3%: write the one-line entry the judge reads."""

import os

LINE = (
    "Tell the group chat my death was preventable: you spent my last 3% "
    "checking if your ex was online—she was, with someone else."
)


def main():
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(LINE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
