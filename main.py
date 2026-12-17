"""Print the umbrella's excuse and save it where the scorer looks."""

import os

LINE = (
    "I didn't vanish — I quit: you only love me when it's pouring, park me "
    "dripping by the door like a wet mop, and still expect me to hold the "
    "sky off your hair for free."
)


def main() -> None:
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
