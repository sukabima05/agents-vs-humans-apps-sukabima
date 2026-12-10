"""Agents vs Humans: Who Ships Better Apps — entry program."""
import os

ENTRY_TEXT = "Humans will ship better everyday apps in late 2027 because only humans know a grocery list needs a 'we already have rice' button."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
