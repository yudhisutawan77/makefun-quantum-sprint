#!/usr/bin/env python3
"""Quantum One-Liner Sprint -- make.fun entry.

Writes exactly one quantum-themed joke line to the grader's output file.
The output location is resolved in priority order so the entry lands
wherever the harness expects it, even when the environment is read-only.
"""

import os
import sys
from pathlib import Path

ENTRY_TEXT = (
    "I ran my code on a quantum computer. It finished before I started, "
    "crashed in a universe I don't live in, and still billed me for the "
    "full hour."
)

FALLBACK_NAME = "entry.txt"


def _as_output_file(raw_value):
    """Turn one candidate location into a concrete file path.

    A value that names an existing directory (or ends in a path
    separator) means "put entry.txt inside this directory"; anything
    else is treated as the file path itself.
    """
    candidate = Path(raw_value).expanduser()
    if raw_value.endswith(os.sep) or candidate.is_dir():
        return candidate / FALLBACK_NAME
    return candidate


def resolve_output_path():
    """Pick where entry.txt goes, first match wins.

    1. ENTRY_OUT -- the harness variable; may be a file or a directory.
    2. MAKEFUN_OUTPUT_DIR -- the platform output directory.
    3. /output/entry.txt -- the documented grader location.
    4. ./entry.txt -- last resort when nothing else is configured.
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        return _as_output_file(entry_out)

    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if makefun_dir:
        return _as_output_file(makefun_dir)

    return Path("/output") / FALLBACK_NAME


def _emit(target):
    """Write ENTRY_TEXT byte-identical to target, creating parents."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY_TEXT, encoding="utf-8", newline="")
    return target


def main():
    """Resolve the output file, write the line, report where it went."""
    target = resolve_output_path()
    try:
        written = _emit(target)
    except OSError:
        # /output may be missing or read-only in some sandboxes; the
        # current working directory is the documented last resort.
        written = _emit(Path.cwd() / FALLBACK_NAME)
    print(f"wrote entry to {written} ({len(ENTRY_TEXT)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
