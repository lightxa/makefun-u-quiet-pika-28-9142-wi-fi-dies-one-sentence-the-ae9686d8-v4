"""Wi-Fi dies, one sentence: the funny backup plan.

Candidates considered:
1. Talking to houseplants until the lights return, gentle.
2. Reading cereal boxes like novels, familiar.
3. Reading router lights like tea leaves until the fridge hum
   becomes an entire personality.

Judge reasoning: the third plan turns waiting into a ritual and
then into an identity. One sentence, no links or names, and the
last phrase is the part people repeat.
"""

import os
from pathlib import Path


LINE = (
    "My backup plan is rereading the router lights like tea leaves "
    "until I accept the fridge hum is now my entire personality."
)


def build_entry() -> str:
    """Return the final single line entry."""
    text = LINE.strip()
    assert text
    assert "\n" not in text
    assert len(text) <= 160
    assert "tea leaves" in text
    return text


def output_dir() -> Path:
    """Resolve where the entry file should be written."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(raw)
    path.mkdir(parents=True, exist_ok=True)
    return path


def main() -> None:
    entry = build_entry()
    target = output_dir() / "entry.txt"
    target.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
