import os

LINE = (
    "You have survived 100% of your worst days so far. "
    "Also: toothpaste, chin, left side. Now go be undeniable."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
