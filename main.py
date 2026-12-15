#!/usr/bin/env python3
"""Entry for make.fun bounty: One Line: The Funniest Reason You Are
Running Late Today.

Writes one line to /output/entry.txt (or the path given as argv[1]).
Standard library only, deterministic. Gate: UTF-8, 1-200 characters.

Draft 1 was loose: it explained the challenge, the first round and
the rematch in full, so the punch arrived diluted. The judge brief
rewards, in order, a genuinely funny late excuse, an unexpected
turn, a quotable line, a vivid specific scene and tight wording,
and explicitly not the usual traffic, oversleeping or broken alarm.
So the scene is kept to one small picture -- a baby in footie
pajamas, a staring contest, a bus -- and the lateness is caused by
the narrator's own pride: staying for the rematch. Revision cut
"challenged me", "this morning" and "first round" entirely; "beat
me" carries the loss, and the sentence now ends on the punch word
"rematch" instead of trailing off after it.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late: a baby in footie pajamas beat me in a staring "
    "contest on the bus, and I stayed for the rematch."
)


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
