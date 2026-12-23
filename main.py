"""One reusable image prompt, plus the one detail it forces.

Line 1 is a paste-ready template: swap [Subject] for a person, animal,
object, room or landscape and the frame still holds -- off-center
composition leaves the foreground free, low side light models any
surface, and muted film color keeps the picture believable without
generic quality words. Line 2 names the single concrete detail the
prompt forces into that foreground: a faded red ticket stub, a small
human trace that belongs in almost any real scene.
"""

import os

PROMPT = (
    "[Subject] off-center, candid 35mm photo, low side light, "
    "muted film color, one faded red ticket stub in foreground"
)
DETAIL = "faded red ticket stub"
BANNED = ("stunning", "beautiful", "realistic", "highly detailed", "8k", "masterpiece")


def main() -> None:
    text = PROMPT + "\n" + DETAIL
    assert len(text) <= 140, len(text)
    assert text.count("\n") == 1
    assert DETAIL in PROMPT
    assert not any(word in text.lower() for word in BANNED)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
