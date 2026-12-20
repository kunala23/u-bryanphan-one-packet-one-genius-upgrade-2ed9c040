"""Write the single-sentence entry for the make.fun bounty."""

import os

ENTRY = (
    "Stir in a heaped spoonful of chili crisp, letting its fragrant, smoky "
    "oil gloss every springy noodle while crunchy fried garlic, sesame, "
    "and tingling heat wake up the broth."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
