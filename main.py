"""A fridge light files its 3 a.m. witness statement."""

from pathlib import Path

WITNESS = "the fridge light"
LEFTOVER = "Dad's last pork dumpling"
ALIBI = "quality control"
SCAPEGOAT = "the dog"


def testimony() -> str:
    return (
        f"I'm just {WITNESS}, but I saw you eat {LEFTOVER} at 3 a.m. "
        f"'for {ALIBI}' — and somehow {SCAPEGOAT} will apologize at breakfast."
    )


if __name__ == "__main__":
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(testimony() + "\n", encoding="utf-8")
