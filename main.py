"""The Hole Behind the Tree Knocked.

A gift tag addressed to the landlord, from the one tenant
nobody put on the lease: the hole behind the Christmas tree,
which has lately grown a door of its own.
"""

import os

TAG = (
    "To: My landlord. From: The hole behind the Christmas tree. "
    "It has grown a door, and something knocked."
)


def main() -> None:
    # Gate: exactly one gift tag, 1-120 characters, UTF-8, nothing else.
    assert TAG.strip(), "gift tag must not be only whitespace"
    assert 1 <= len(TAG) <= 120, f"tag length {len(TAG)} outside 1-120"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TAG)
    print(TAG)
    print(f"({len(TAG)} characters)")


if __name__ == "__main__":
    main()
