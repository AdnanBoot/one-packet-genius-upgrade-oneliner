"""One Packet, One Genius Upgrade — make.fun entry.

Writes a single mouth-watering sentence (<=180 characters) naming the
one best upgrade that turns a packet of instant noodles into a
restaurant-grade bowl.
"""

import os

SENTENCE = (
    "Drop an egg into the simmering broth, swirl in chili crisp and lime, "
    "then crown the noodles with jammy yolk, spring onions and crackling "
    "garlic for a silky, restaurant-worthy bowl."
)


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 180, f"sentence is {len(text)} chars"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
