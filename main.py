import os
from pathlib import Path

ENTRY = "In 2030, a drone will deliver my kale salad in six minutes, and I'll eat the emergency fries over the sink at midnight like a raccoon."

def main() -> None:
    # One wholesome, plausible 2030 line: fast drone delivery, same old midnight habits.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
