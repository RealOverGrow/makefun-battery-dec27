# Authored for the battery-at-12-percent entry: the battery quits.
import os

ENTRY = (
    "I warned you at 20% and 15%. You set my brightness to 100% "
    "to stalk your ex, so I quit at 12%."
)


def main():
    # Gate: /output/entry.txt is UTF-8 text of 1 to 140 characters,
    # not only white space. Assert at gate-5 margin, ASCII only.
    assert 1 <= len(ENTRY) <= 135
    assert ENTRY.strip()
    ENTRY.encode("ascii")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
