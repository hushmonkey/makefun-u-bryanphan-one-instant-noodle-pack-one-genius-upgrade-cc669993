# ponytail: one fixed line, stdlib only; no config, no deps
# Entry: one sentence, <=180 chars, written to /output/entry.txt by main().
from pathlib import Path

ENTRY = "Drop a knob of salted butter in while it simmers and swirl until glossy, turning thin packet broth into silk-smooth, restaurant-rich soup that coats every springy strand."

def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, len(text)
    assert text
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(text, encoding="utf-8")

if __name__ == "__main__":
    main()
