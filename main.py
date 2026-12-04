#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — make.fun entry.

Writes exactly one emoji to $MAKEFUN_OUTPUT_DIR/entry.txt, as the bounty
requires: a single emoji showing what the entrant's wallet looks like today,
no words, no letters, no numbers, nothing else.
"""

import os

# Deterministic by construction: the entry is a fixed string, there is no
# randomness, no clock or input read, and no network access, so every run
# writes byte-identical output.
# The entry emoji as a named codepoint constant: U+1FAA6 HEADSTONE.
HEADSTONE_CODEPOINT = 0x1FAA6
ENTRY = chr(HEADSTONE_CODEPOINT)

# Why this emoji, over the other drafts:
# - "\U0001f4b8" (money with wings): the obvious crowded pick — every field
#   will have it. It says money left, but it is generic, not funny, and
#   it loses the sharpest-comic-hit test to anything with a real punchline.
# - "\U0001f680" (rocket): means mooning/rich, but it is the most generic
#   trader emoji in existence and says nothing about *today's* wallet.
# - "\U0001f4c9" (chart down): literal, not funny — it is a chart, not a
#   wallet mood, and it has no comic hit at all.
# - "\U0001f480" (skull): the crowded "dead wallet" pick; a bare skull is
#   generic internet sadness, while a headstone is the specific joke.
# - "\U0001fae0" (melting face): funny and meme-fluent, but ambiguous — it
#   reads as embarrassment or heat, not unambiguously as a wallet.
# - "\U0001fad8" (low battery): a fresh "drained" metaphor, but it is a
#   device metaphor, not a wallet mood, and it needs a beat to parse.
# The chosen emoji is a headstone: "RIP, my wallet" — the wallet died
# today. Every trader instantly reads a tombstone as "it's over, it's
# dead", it is darkly funny with a one-beat punchline, and it is
# painfully accurate for a red day: the wallet is not merely down, it
# has a grave. It is also the less-crowded sibling of the skull — the
# same dead-wallet joke, but as a specific visual gag (a literal grave
# for your money) rather than generic doom. One codepoint, one emoji,
# nothing else.


def validate(entry: str) -> None:
    """Validate the entry before writing: exactly one emoji character."""
    if len(entry) != 1:
        raise ValueError(f"entry is {len(entry)} chars, must be exactly one emoji")
    codepoint = ord(entry)
    emoji_ranges = (
        (0x1F000, 0x1FAFF),  # emoticons, pictographs, symbols
        (0x2600, 0x27BF),    # misc symbols and dingbats
        (0x2190, 0x21FF),    # arrows
        (0x2B00, 0x2BFF),    # misc symbols and arrows
    )
    if not any(lo <= codepoint <= hi for lo, hi in emoji_ranges):
        raise ValueError(f"entry U+{codepoint:04X} is not in an emoji range")
    if codepoint != HEADSTONE_CODEPOINT:
        raise ValueError("entry must be U+1FAA6 HEADSTONE")
    if len(entry) > 280:
        raise ValueError("entry exceeds the 280-character limit")
    if entry.strip() != entry or "\n" in entry:
        raise ValueError("entry must not contain whitespace or a newline")


def main() -> None:
    # Validation logic: the brief demands exactly one emoji and nothing
    # else, and entry.txt must be UTF-8 text of 1 to 280 characters. So
    # check the string itself before writing — one character, inside an
    # emoji codepoint range, pinned to U+1FAA6 HEADSTONE, within the
    # length limit, with no whitespace or newline — then confirm the
    # file round-trips byte-identical to the entry.
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == ENTRY, "entry.txt does not match ENTRY"
    os.chmod(path, 0o644)
    print(f"wrote {len(ENTRY)} char ({len(ENTRY.encode('utf-8'))} bytes) to {path}")


if __name__ == "__main__":
    main()
