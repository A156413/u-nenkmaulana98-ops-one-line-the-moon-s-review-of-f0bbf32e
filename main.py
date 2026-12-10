"""One Line: The Moon's Review of Earth — entry program.

The entry (written to entry.txt, no trailing newline):

    Four billion years pulling your tides, then your lights blinked on
    and you finally stared back—to blame me for your moods. Two stars.

Why this line, against the judge brief (most important first):
1. It is unmistakably the Moon reviewing Earth, in review form: it ends
   with a star rating ("Two stars.") after four billion years of service.
2. Concrete Moon-specific observations, three of them: the tides it pulls,
   Earth's lights blinking on, and the one species that finally stared back.
3. The sting: after all that, humanity's response is to blame the Moon
   for its moods — ingratitude as the review's verdict.
4. Quotable in one breath; the turn ("to blame me for your moods") lands
   right before the rating.
5. Original angle: not generic space poetry, but a service-industry
   complaint from the oldest employee in the sky.

Gate: 1-140 UTF-8 characters, single line, no trailing newline.
"""

import os

ENTRY = (
    "Four billion years pulling your tides, then your lights blinked on "
    "and you finally stared back—to blame me for your moods. Two stars."
)


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)  # no trailing newline
    os.chmod(out_path, 0o644)
    # Self-verify what landed on disk.
    with open(out_path, "rb") as f:
        raw = f.read()
    decoded = raw.decode("utf-8")
    assert decoded == text, "written entry does not match ENTRY"
    assert not raw.endswith(b"\n"), "entry.txt must have no trailing newline"
    assert 1 <= len(decoded) <= 140, f"gate: 1-140 chars, got {len(decoded)}"
    print(f"wrote {out_path}: {len(decoded)} chars, {len(raw)} bytes")


if __name__ == "__main__":
    main()
