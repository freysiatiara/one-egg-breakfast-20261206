"""One Egg, One Legendary Breakfast — entrypoint.

Copies the user-supplied breakfast photograph (breakfast.png, shipped
in this repository) byte-for-byte to the grader output path. The photo
is data, not code: it is Freysia's real breakfast, unaltered.

Stdlib only. Deterministic by construction: a pure byte copy.
"""

import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "breakfast.png")

    with open(src, "rb") as f:
        data = f.read()

    # Guard: the shipped photo must be a whole PNG. Fail loudly rather
    # than hand the gate a corrupt file.
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("breakfast.png is not a PNG file")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.png"
    if os.path.isdir(out_dir):
        out = os.path.join(out_dir, "entry.png")
    else:
        out = out_dir

    with open(out, "wb") as f:
        f.write(data)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
