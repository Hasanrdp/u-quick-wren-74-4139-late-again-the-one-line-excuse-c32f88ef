"""Late Again: The One-Line Excuse-Off.

Writes one excuse for arriving late to /output/entry.txt:
exactly one sentence, 49 bytes, no trailing newline.
"""

import os
import sys

# The entry line: one sentence, 49 bytes, UTF-8, no trailing newline.
LINE = "I set three alarms and they unionised against me."

# Pinned expected output, verified by running twice.
EXPECTED_SHA256 = (
    "1369204ee0e1baa7e9698193d2fe78810614ce79706f3c0798d89860f9678f3e"
)
EXPECTED_BYTES = 49


def prepare_output_dir(path):
    """Empty the output directory's contents; never remove the dir itself."""
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target):
            for sub in os.listdir(target):
                os.remove(os.path.join(target, sub))
            os.rmdir(target)
def main():
    """Write the entry line and verify it against the pinned hash."""
    import hashlib

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    prepare_output_dir(out_dir)
    data = LINE.encode("utf-8")
    if not 1 <= len(data) <= 140:
        print(f"entry out of gate range: {len(data)} bytes", file=sys.stderr)
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("entry hash mismatch", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
        fh.write(data)
    print(f"wrote entry.txt: {len(data)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
