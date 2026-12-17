"""Write the cold-email subject-line formula entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Formula: {recipient's first name} — {similar peer company} "
    "{quantified result}; relevant after {your company's recent trigger}?\n"
    "Example: Maya — Cartloop cut churn 18%; relevant after Fernway's Series A?"
)

MAX_CHARS = 280
MAX_WORDS = 40  # entry must stay strictly under this


def check_entry(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-{MAX_CHARS}")
    if len(text.split()) >= MAX_WORDS:
        raise ValueError(f"entry is {len(text.split())} words, must be under {MAX_WORDS}")
    if "{" in text.split("Example:", 1)[-1]:
        raise ValueError("example still holds an unfilled slot")


def output_path() -> Path:
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        return primary
    except OSError:
        fallback_dir = Path(__file__).resolve().parent / "output"
        fallback_dir.mkdir(parents=True, exist_ok=True)
        return fallback_dir / "entry.txt"


def main() -> None:
    check_entry(ENTRY)
    target = output_path()
    target.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"chars={len(ENTRY)} words={len(ENTRY.split())}")


if __name__ == "__main__":
    main()
