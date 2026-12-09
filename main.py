"""Write the one-sentence proof of humanity to /output/entry.txt."""

import os

ENTRY = (
    "I'm human: my junk drawer holds three dead batteries, one mystery "
    "key, and a charger for a phone I buried in 2019."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
