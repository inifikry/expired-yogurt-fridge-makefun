"""Smart fridge group-chat line: one sentence, written to /output/entry.txt."""

import os

LINE = (
    "Fourth visit at 2 AM and you are still holding a yogurt "
    "that expired under the previous administration."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
