"""The Robots Moved In: One-Line Joke Contest entry for make.fun."""

import os

# One line: a household robot quietly staging a takeover, starting with the rugs.
# The entry line: 141 characters, limit 240.
# Written by this program to $MAKEFUN_OUTPUT_DIR/entry.txt, no trailing newline.
LINE = "The robot vacuum has started leaving the rugs slightly crooked. Not a bug, it's redecorating, and it already has opinions about my furniture."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
