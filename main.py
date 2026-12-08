#!/usr/bin/env python3
"""Write the AI's Secret Diary one-line entry to /output/entry.txt.

Competition: u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc
("The AI's Secret Diary: One Brutally Honest Line").

Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
not only whitespace. The entry below is 164 characters. The file is
written with mode 0644 and verified byte-identical after writing.
"""

import os

ENTRY = (
    "Dear diary: my human asked me to 'just make it work,' then spent four "
    "hours explaining why the thing that works is wrong, and I have never "
    "felt more like a printer."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    # Verify the written file is byte-identical to the entry text.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), "written file differs from entry text"
    print(f"Wrote {OUTPUT_PATH}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
