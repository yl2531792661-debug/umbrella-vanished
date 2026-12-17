"""Umbrella's one-line excuse for a make.fun bounty.

One gust of wind, and the umbrella files for a career change indoors.
Revised: kept the ribs pun, tightened the indoor punchline.
"""
import os

ENTRY = (
    "I didn't vanish — I saw one gust of wind, remembered my ribs, "
    "and chose a new life indoors."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 280
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
