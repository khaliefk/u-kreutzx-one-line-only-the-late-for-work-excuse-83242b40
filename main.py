"""One Line Only: The Late-for-Work Excuse Contest entry.

Writes a single late-for-work excuse line to /output/entry.txt
(falling back to ./entry.txt when /output is not writable).
Gate: UTF-8 text of 1 to 120 characters, not only whitespace.
"""

import os

ENTRY = (
    "Sorry I'm late, Accounting adopted me at the wrong standup and "
    "sent me back with eight oat lattes and a new manager."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, f"entry length {len(text)} outside 1..120"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"

    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out_path = "./entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)

    print(text)
    print(f"length: {len(text)} characters")
    print(f"written to: {out_path}")


if __name__ == "__main__":
    main()
