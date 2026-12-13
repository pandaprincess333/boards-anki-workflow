"""Normalize cloze syntax for study output."""
import re

CLOZE = re.compile(r"\{\{\s*c\d+::((?:(?!\{\{\s*c\d+::).)*?)(?:::[^{}]*?)?\}\}", re.I | re.S)


def strip_clozes(s):
    while True:
        new = CLOZE.sub(r"\1", s)
        if new == s:
            break
        s = new
    return re.sub(r"\bc\d+\s*::", "", s, flags=re.I).replace("{{", "").replace("}}", "")


