import os

# Fixed entry text, revised for a sharper punchline.

ENTRY = "Sorry, my bus stopped for a duck family with better traffic discipline than the rest of us."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
