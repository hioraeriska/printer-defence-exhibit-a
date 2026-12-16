"""Write the printer's one-line defence to entry.txt."""

import os

ENTRY = (
    "At 4:55 I read page 9 of Daniel's report, blaming March on "
    "'printer delays,' so I jammed five minutes before the deadline. "
    "Exhibit A."
)


def main():
    assert 130 <= len(ENTRY) <= 195
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
