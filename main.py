"""Smart fridge judges entry.

One sentence to the family group chat at 2 AM, with the
door-open receipts as evidence and the cake as plaintiff.
"""

import os

LINE = (
    "Family chat, 2 AM: fourth visit tonight — the cake has "
    "filed a restraining order, and I have the door-open "
    "receipts to prove every visit."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
