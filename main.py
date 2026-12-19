"""Performance Reviews: a cat resigns, formally."""
import os

TEXT = (
    "I resign: after six years of unpaid emotional support, you "
    "still call my 3 a.m. performance reviews 'zoomies.'"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT.strip() + "\n")


if __name__ == "__main__":
    main()
