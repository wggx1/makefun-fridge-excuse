# Entry program for a make.fun bounty.
"""Write the entry line to /output/entry.txt."""
import os

LINE = "I wasn't raiding the fridge at 2 a.m.; I was conducting a surprise inspection, and the leftover cake failed."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
