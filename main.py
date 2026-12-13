"""Funniest one-line note on a bathroom mirror entry."""
import os

ENTRY = "Morning, love — coffee's made, your keys are in the blue bowl, and yes, you still look like the person I bragged about yesterday."


def main():
    # Final entry: one warm, specific mirror note.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print("/output/entry.txt")


if __name__ == "__main__":
    main()
