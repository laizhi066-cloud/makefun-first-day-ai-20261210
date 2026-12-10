"""First Day Advice entry: one line, written to /output/entry.txt."""
from pathlib import Path

# 132 chars, single line; the bounty caps the line at 140 chars.
ENTRY = "Your first job is not to ship: it's to learn where the deploy button is, who can press it, and what happens when it breaks at 2 a.m."
MAX_CHARS = 140

def main():
    line = ENTRY.strip()
    if "\n" in line or len(line) > MAX_CHARS:
        raise ValueError("entry must be one line of at most 140 chars")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
