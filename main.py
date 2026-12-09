"""Write the one-sentence proof of humanity to /output/entry.txt."""

import os

ENTRY = (
    "I'm human: I failed the traffic-light CAPTCHA three times, "
    "apologized to my laptop out loud, and my cat watched like a "
    "disappointed driving instructor."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
