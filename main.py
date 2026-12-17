import os
from pathlib import Path

LINE = "I hallucinated `turbo-date-utils` into three files, so I need someone to publish it before CI calls my bluff."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
