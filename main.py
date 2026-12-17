# Forty-seven unread messages died for this sentence.
import os

TEXT = (
    "You're both right, which is why this is taking forever — "
    "screenshot this, sleep on it, and whoever still cares tomorrow wins by default."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
