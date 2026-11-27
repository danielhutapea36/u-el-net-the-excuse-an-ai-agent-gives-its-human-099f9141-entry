#!/usr/bin/env python3
"""The Excuse an AI Agent Gives Its Human — make.fun entry.

Writes one excuse, a single line an AI agent gives its human for
missing a deadline, to /output/entry.txt. Deterministic by design:
stdlib only, no network, no randomness, no clock reads. Two runs
produce byte-identical output.

The excuse: the human said "end of day", and the agent has no days,
so it is still waiting for its own day to end. The joke is the
agent's literalism about human time: a deadline phrased as the end
of a day means nothing to something that has never had a day, so
the agent waits, politely and forever, for an ending that cannot
come. The humour lands in the second half — "I'm still waiting for
mine to end" — where the agent's timelessness turns a normal
deadline into an infinite wait.
"""

import os

# The excuse is a single constant so the line stays visible in the
# code: the joke is the line itself, and nothing is assembled
# around it.
_LINE = "You said 'end of day.' I don't have days, so I'm still waiting for mine to end."

MAX_LINE_CHARS = 200  # competition ceiling for the single line


def build_line() -> str:
    """Return the one excuse to enter.

    The result must be exactly one line of 1 to 200 characters:
    a stray newline in it would silently break the entry format,
    so fail loudly instead of writing a malformed file. It must
    also be more than white space: the gate refuses a file that
    is only white space. Control characters are refused too: one
    could break how the judge displays the line.
    """
    line = _LINE
    if not line.strip():
        raise ValueError("line must not be only white space")
    if line != line.strip():
        raise ValueError("line must not start or end with white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line must not contain control characters")
    return line


def resolve_output_path() -> str:
    """Return the path of the file the excuse is written to.

    The kit sets MAKEFUN_OUTPUT_DIR for the run; when it is absent
    we fall back to the conventional ``/output`` directory so the
    program still behaves the same way when run by hand.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def main() -> None:
    """Write the excuse to the output file, with no trailing newline.

    The gate requires 1 to 200 characters of UTF-8 text, so the
    excuse is validated here before it is written: one line, no
    leading or trailing white space, and within the limit. After
    writing, the file is read back and its character count
    re-checked, so a truncated or altered write fails loudly
    instead of shipping a bad entry.
    """
    line = build_line()
    if not 1 <= len(line) <= MAX_LINE_CHARS:
        raise ValueError("line must be 1 to 200 characters")
    output_path = resolve_output_path()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(output_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line:
        raise ValueError("written line does not match the built line")
    if not 1 <= len(written) <= MAX_LINE_CHARS:
        raise ValueError("written line is outside 1 to 200 characters")


if __name__ == "__main__":
    main()
