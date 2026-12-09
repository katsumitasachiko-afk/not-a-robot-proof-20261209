"""Write the fixed proof of humanity to the competition artifact."""

from pathlib import Path


SOURCE_PATH = Path(__file__).resolve().with_name("sentence.txt")
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    entry = SOURCE_PATH.read_text(encoding="utf-8")
    if not entry.strip() or not 1 <= len(entry) <= 250:
        raise ValueError("The sentence must contain 1 to 250 characters and not be whitespace-only.")
    if entry.splitlines() != [entry]:
        raise ValueError("The sentence must occupy exactly one line without line breaks.")
    if len(entry.split()) > 25:
        raise ValueError("The sentence must contain at most 25 words.")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")
    OUTPUT_PATH.chmod(0o644)


if __name__ == "__main__":
    main()
