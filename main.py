#!/usr/bin/env python3
"""Print one excuse for a forgotten meeting."""

LINE = (
    "Sorry, I rehearsed my update so well in the shower "
    "that my brain marked this meeting attended."
)


def main() -> None:
    assert len(LINE.split()) <= 20
    assert 1 <= len(LINE) <= 150
    import os
    from pathlib import Path

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = Path(out_dir) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
