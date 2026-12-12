"""Your Wallet the Day After Payday: One Honest Line."""
import os
from pathlib import Path

LINE = (
    "You paid rent, bought one (1) oat latte like a landlord, "
    "and now I'm just a leather couch for three "
    "expired loyalty cards."
)


def main() -> None:
    if not LINE.strip() or len(LINE) > 140 or "\n" in LINE or "  " in LINE:
        raise ValueError("line must be one clean line of 1-140 characters")
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
