"""Funniest one-line excuse for hitting snooze.

Writes a single sentence to /output/entry.txt, byte-for-byte identical every run.
"""

from pathlib import Path

LINE = "Five more minutes, and before you argue, I lay awake for forty at 3 a.m., so by my math you still owe me thirty-five."

assert len(LINE) <= 200 and "\n" not in LINE


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
