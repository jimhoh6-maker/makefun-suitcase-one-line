"""Write one line spoken by a suitcase right after the trip."""

from pathlib import Path

LINE = "I left home as luggage and came back as a souvenir shop with wheels and secrets."


def _write_entry(output_dir: Path) -> None:
    """Create ``output_dir`` if needed and write the entry file there."""
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


def main() -> None:
    """Write the entry line to /output/entry.txt, with a local fallback."""
    # Sanity-check the entry before writing: exactly one line, 1-160 chars.
    if "\n" in LINE or not 1 <= len(LINE) <= 160:
        raise ValueError("entry must be a single line of 1-160 characters")
    try:
        _write_entry(Path("/output"))
    except OSError:
        # /output is unavailable or not writable; fall back to ./output.
        _write_entry(Path.cwd() / "output")


if __name__ == "__main__":
    main()
