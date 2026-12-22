"""Your Houseplant Writes Your Performance Review - make.fun entry.

Writes exactly one line, the annual performance review a houseplant
would file about its human, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""
import os

LINE = (
    "Annual review: exceeds expectations in acquisition, fails retention "
    "\u2014 11-day absences, guilt-soakings, exile behind the TV, dropped "
    "leaf logged as 'voluntary turnover.' Deny succulent headcount."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    text.encode("utf-8")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
