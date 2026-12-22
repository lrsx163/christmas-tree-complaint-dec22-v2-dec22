"""Write the Christmas tree's one-line complaint to /output/entry.txt.

Gate: UTF-8 text of 1 to 200 characters, not only white space.
The entry below is 149 characters, written with no trailing newline.
"""

import os

ENTRY = (
    "Nobody refilled my water bowl since Tuesday, yet I'm holding your "
    "crooked star, 400 blinking lights and 87 glass ornaments "
    "— and I'm the fire hazard?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
