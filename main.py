import os
from pathlib import Path

MAX = 200
LINE = "Sorry I'm late — I held the lift for a man carrying soup, and then we both watched it close on us like a slow, steamy betrayal."

def main() -> None:
    assert 1 <= len(LINE) <= MAX, f"line is {len(LINE)} chars, max {MAX}"
    assert "\n" not in LINE and LINE.strip() == LINE
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
