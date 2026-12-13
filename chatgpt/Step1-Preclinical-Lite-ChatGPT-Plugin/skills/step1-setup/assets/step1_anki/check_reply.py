#!/usr/bin/env python3
"""Check a draft against table output captured for the current question."""

import argparse
import re
import sys
from pathlib import Path


CLOZE = re.compile(r"\{\{|\}\}|\bc\d+\s*::", re.IGNORECASE)
# Outside verified blocks, reject explicit note IDs, Anki-sized numbers,
# and NID table headers/rows. Short unlabelled references (including years)
# are ordinary study content, not note IDs.
NOTE_MATERIAL = re.compile(
    r"\bnid\s*:\s*\x60?\d+"
    r"|\b(?:Anki[ \t]+)?note[ \t]+(?:IDs?|numbers?|identifiers?)\s*(?:[:=#]\s*)?\x60?\d+"
    r"|(?<!\w)\d{13}(?!\w)"
    r"|^[ \t]*\|[ \t]*(?:NID|(?:Anki[ \t]+)?note[ \t]+ID|\d{6,})[ \t]*\|",
    re.I | re.M,
)
PACKET_HEADER = re.compile(r"^#[ \t]+Step[ \t]+[12][ \t]+study[ \t]+results[ \t]*$", re.I | re.M)
PACKET_SECTION = re.compile(
    r"^##[ \t]+(?:Verified[ \t]+reply[ \t]+block|Coverage[ \t]+evidence)[ \t]*$",
    re.I | re.M,
)
VERIFIED_HEADING = re.compile(r"^## Verified reply block[ \t]*$", re.M)
ANKI_HEADING = "### 🗂 Anki"


def evidence_block(evidence):
    """Return the raw study block, never the packet's separate coverage evidence."""
    evidence = evidence.strip("\r\n")
    if not evidence.strip():
        raise ValueError("A table evidence file was empty.")
    if not (PACKET_HEADER.search(evidence) or PACKET_SECTION.search(evidence)):
        return evidence

    marks = list(VERIFIED_HEADING.finditer(evidence))
    if not PACKET_HEADER.match(evidence) or len(marks) != 1:
        raise ValueError("A Matches packet must contain one verified reply block.")
    block = evidence[marks[0].end():].strip("\r\n")
    heading, _, body = block.partition("\n")
    if (heading != ANKI_HEADING or not body.strip()
            or PACKET_SECTION.search(block) or PACKET_HEADER.search(block)):
        raise ValueError("A Matches packet has an invalid or empty verified reply block.")
    return block


def verify(draft, tables):
    if CLOZE.search(draft):
        return "Remove the cloze markup from the draft."
    # Consume blocks verbatim, in question order. Require whole lines so an
    # altered first/last line does not pass as an exact copy of a short block.
    rest = draft
    for table in tables:
        try:
            block = evidence_block(table)
        except ValueError as exc:
            return str(exc)
        match = re.search(r"(?m)^" + re.escape(block) + r"$", rest)
        if match is None:
            return "Paste the current verified reply block exactly as generated."
        before, rest = rest[:match.start()], rest[match.end():]
        if NOTE_MATERIAL.search(before):
            return "Remove the extra note IDs or Anki rows before the verified block."
    if NOTE_MATERIAL.search(rest):
        return "There are note IDs or Anki rows without matching table output."
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--draft", type=Path, help="UTF-8 draft file (default: stdin)")
    parser.add_argument("--table", type=Path, action="append", default=[],
                        help="Exact table output or topic packet. Repeat once per question.")
    args = parser.parse_args()
    draft = args.draft.read_text(encoding="utf-8-sig") if args.draft else sys.stdin.read()
    tables = [p.read_text(encoding="utf-8-sig") for p in args.table]
    error = verify(draft, tables)
    if error:
        parser.exit(1, error + "\n")
    print("OK")


if __name__ == "__main__":
    main()
