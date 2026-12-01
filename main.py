#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes a single one-line pet complaint to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output).

The line, in a cat's voice: the human installed a camera to spy on the
cat while at work, so the cat now knocks things off tables directly
into the lens. The joke turns on a small, specific grievance of pet
life (being watched by a pet cam) and a very cat revenge (knocking
things off tables), with the punch landing on the last words. It is
one tight line, needs no setup, and avoids the usual angles (walks,
dinner, the vacuum).

Pure standard library only; no third-party packages, no network access.
"""

import os

LINE = (
    "You installed a camera to spy on me while you're at work, "
    "so now I knock things off tables directly into the lens."
)


def gate(line):
    """Mirror the sealed scorer's gate: UTF-8 text, 1 to 140 characters,
    not only white space, a single line with no leading/trailing space."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    line.encode("utf-8")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1 to 140 characters, got %d" % len(line))
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be one line with no surrounding white space")
    return line


def main():
    line = gate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != line + "\n":
        raise ValueError("read-back mismatch")
    gate(written.rstrip("\n"))
    print("entry written: {} ({} chars, 1 line)".format(path, len(line)))


if __name__ == "__main__":
    main()
