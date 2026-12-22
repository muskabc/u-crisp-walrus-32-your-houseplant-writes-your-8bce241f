"""Write a one-line houseplant performance review to the output file."""

import os
import stat
from pathlib import Path


ENTRY = (
    "Annual review: exceeds expectations in window placement, meets in "
    "conversation, but two yellow leaves and one nine-day trip without "
    "water put you on a PIP, effective immediately."
)


def output_path() -> Path:
    """Return the scorer output path, falling back locally if needed."""
    primary = Path("/output")
    if primary.is_dir():
        return primary / "entry.txt"
    return Path("./output/entry.txt")


def checked_entry(raw: str) -> str:
    """Return the entry only if it fits the one-line length contract."""
    candidate = raw.strip()
    if candidate.count("\n") or candidate.count("\r"):
        raise ValueError("entry must stay on a single line")
    size = len(candidate)
    if size < 1 or size > 200:
        raise ValueError(f"entry length {size} is outside 1-200 characters")
    return candidate


def write_entry(path: Path) -> None:
    """Write the single-line entry without removing the output directory."""
    text = checked_entry(ENTRY)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    try:
        os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    except OSError:
        pass
    stored = path.read_text(encoding="utf-8").rstrip("\n")
    if stored != text:
        raise OSError("read-back check failed: stored entry differs")


def main() -> None:
    write_entry(output_path())


if __name__ == "__main__":
    main()
