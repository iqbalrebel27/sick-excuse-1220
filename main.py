#!/usr/bin/env python3
"""One-line sick excuse entry for make.fun.

Writes exactly one line (<=160 characters) to entry.txt in every
writable output location. Standard library only, deterministic,
never crashes on unwritable paths.
"""

import os

FALLBACK_ENTRY = (
    "sorry, can't come in \u2014 flu since 5:03; my roommate Marco "
    "counted 47 sneezes, opened a betting pool, and Chen in 3B put "
    "$20 on 60 by noon."
)


def _targets():
    paths = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        paths.append(os.path.join(out_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join("output", "entry.txt"))
    paths.append("entry.txt")
    return paths


def main():
    # Gate: exactly one line, at most 160 characters (137 as shipped).
    line = " ".join(FALLBACK_ENTRY.strip().split())[:160]
    assert "\n" not in line and len(line) == 137 and len(line) <= 160
    for path in _targets():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(line + "\n")
        except Exception:
            continue
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
