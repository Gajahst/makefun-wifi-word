"""One Word for Your Wi-Fi (make.fun): writes one word to /output/entry.txt.

Stagefright: home Wi-Fi that runs fine all day and freezes the moment
it has an audience, a video call, a demo, a movie night.
"""
import os

WORD = "Stagefright"


def check(word: str) -> None:
    # The gate: UTF-8 text of 1 to 20 characters, not only white space.
    # The brief: one word, so no spaces either.
    if not word.strip() or len(word) > 20 or " " in word:
        raise SystemExit(f"entry fails the gate: {word!r}")


def main() -> None:
    check(WORD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
