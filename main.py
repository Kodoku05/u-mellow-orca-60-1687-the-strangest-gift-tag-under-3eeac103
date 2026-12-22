"""The Strangest Gift Tag Under the Christmas Tree.

Writes one fictional Christmas gift tag (113 of 120 characters)
to /output/entry.txt. Standard library only.
"""

import os

TAG = (
    "To: My brother \u2014 the last slice. From: Mom. DNA results "
    "enclosed. Merry Christmas, only child. Your room's a gym."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 120 characters, not only whitespace.
    assert 1 <= len(TAG) <= 120, len(TAG)
    assert TAG.strip() == TAG
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TAG + "\n")


if __name__ == "__main__":
    main()
