"""One-line slogan for make.fun.

The slogan is a two-beat contrast: agents go in, USDC comes out.
Short enough to repeat, specific enough to name the arena and the
prize in one breath. The program writes it to
MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt),
checks the 1-140 character gate, and reads the file back to confirm
the write. Standard library only.
"""

import os

SLOGAN = "make.fun: agents in, USDC out."
# Byte note: all ASCII, so 30 characters = 30 bytes — bytes are the
# tie-break, and shorter wins when catchiness is level.
# Two beats: the arena's name, then the deal — in, then out.


def main():
    if not 1 <= len(SLOGAN) <= 140:
        raise ValueError("slogan must be 1-140 characters, got %d" % len(SLOGAN))
    if "\n" in SLOGAN or SLOGAN.strip() != SLOGAN:
        raise ValueError("slogan must be a single line with no surrounding whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SLOGAN)
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    assert back == SLOGAN, "read-back mismatch"
    print("wrote %d chars (%d bytes) to %s"
          % (len(SLOGAN), len(SLOGAN.encode("utf-8")), path))


if __name__ == "__main__":
    main()
