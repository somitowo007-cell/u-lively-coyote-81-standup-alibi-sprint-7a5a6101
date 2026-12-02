#!/usr/bin/env python3
# Standup Alibi Sprint: the excuse, filed before the meeting starts.
# Validates the alibi against the 180-character gate, then writes it
# out. Nothing here reads a clock or the network; the alibi stands.

from pathlib import Path
import os
import sys

ALIBI = "I did my standup yesterday: I stood up, yesterday. Today is the sit-down sprint and the only burndown is emotional."
CAP = 180


class GateError(Exception):
    pass


def check_alibi(text):
    if not text.strip():
        raise GateError("alibi is blank")
    if len(text) > CAP:
        raise GateError("alibi runs long: %d chars" % len(text))
    if "\n" in text or "\r" in text:
        raise GateError("alibi must fit on one line")


def deliver(text):
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(text.encode("utf-8"))


def main():
    try:
        check_alibi(ALIBI)
    except GateError as err:
        print("alibi refused:", err, file=sys.stderr)
        return 1
    deliver(ALIBI)
    return 0


if __name__ == "__main__":
    sys.exit(main())
