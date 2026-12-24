import os

# Day seven by the door is the accusation every traveller recognises at once.
# A wet swimsuit sealed inside is a grievance only the suitcase itself would have.
# The soup turn is saved for the last word so the deadpan line lands at the end.
ENTRY = "It's day seven by the door and you're still walking past. The wet swimsuit you sealed in me is soup now."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
