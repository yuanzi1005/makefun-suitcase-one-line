"""One line from the suitcase right after the trip."""

import os

ENTRY = (
    "You packed for a beach, bought rocks shaped like souvenirs, sat on me "
    "to close me, then left me by the door for a week. I live here now."
)
# Still unopened, still judging from the hallway.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
