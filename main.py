"""Print the one-line late-reply excuse entry and write it to the output dir."""

import os

ENTRY_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")

def main() -> None:
    with open(ENTRY_PATH, encoding="utf-8") as f:
        text = f.read()
    if not text.strip():
        raise ValueError("entry.txt is empty")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as out:
            out.write(text)

    print(text, end="")


if __name__ == "__main__":
    main()
