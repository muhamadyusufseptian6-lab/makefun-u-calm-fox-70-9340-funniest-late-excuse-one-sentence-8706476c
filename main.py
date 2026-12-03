#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes one single-sentence excuse for arriving late to a meeting to
/output/entry.txt (or $OUTPUT_DIR/entry.txt). Stdlib only, deterministic.

The line is built as three beats with the twist in the last words:
dog eats the meeting link (stock excuse turned inside out) -> chase to
the park -> the dog pitches the Q3 roadmap to three very attentive ducks.
Concrete detail (Q3 roadmap, three ducks) and a natural spoken rhythm;
no traffic, alarm or oversleeping.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late \u2014 my dog ate the meeting link, so I chased him "
    "to the park, where he just pitched our Q3 roadmap to three very "
    "attentive ducks."
)


def main() -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1-199 characters.
    if not 1 <= len(ENTRY) <= 199:
        raise SystemExit(f"entry length {len(ENTRY)} outside 1-199")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
