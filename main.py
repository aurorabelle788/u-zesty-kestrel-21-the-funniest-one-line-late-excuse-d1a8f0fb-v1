"""Write one funny excuse for being late to the output file."""

import os

LINE = "Sorry I'm late, my cat opened a tollbooth in the hallway and would only accept belly rubs."


def main():
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
