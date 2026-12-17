# Silence, at last, achieved by threatened invoice.
import os

TEXT = (
    "Motion: whoever types next is buying dinner and explaining this "
    "thread to everyone's mother. The floor is yours."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
