import os

ENTRY = "Sorry I'm late — my GPS rerouted me through a neighborhood so confusing I briefly became a local legend there."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
