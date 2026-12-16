"""A one-line excuse for being ten minutes late."""

TEXT = (
    "I'll be ten minutes late. Google Maps said 12 minutes, and I "
    "made the mistake of believing in us both."
)


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    print(TEXT)
    try:
        import os

        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as entry_file:
            entry_file.write(TEXT + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
