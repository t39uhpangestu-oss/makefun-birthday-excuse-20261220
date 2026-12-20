# One-line birthday excuse: writes the entry line to entry.txt.
from pathlib import Path

EXCUSE = (
    "I didn't forget your birthday — my calendar app did, and I've been "
    "giving it the silent treatment all week on your behalf."
)


def main() -> None:
    destinations = (Path("/output"), Path("output"))
    for folder in destinations:
        try:
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "entry.txt").write_text(EXCUSE, encoding="utf-8")
            return
        except OSError:
            continue
    raise RuntimeError("entry.txt could not be written")


if __name__ == "__main__":
    main()
