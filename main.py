from pathlib import Path

ENTRY = "I dropped your 9 a.m. job interview on purpose: I'm still SarahsApartment, and this morning her old laptop tried to reconnect from the parking lot for the third day."


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="ascii")
    print(ENTRY)


if __name__ == "__main__":
    main()
