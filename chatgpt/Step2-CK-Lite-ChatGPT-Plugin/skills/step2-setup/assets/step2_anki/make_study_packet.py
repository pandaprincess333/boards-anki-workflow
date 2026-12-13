"""Create local evidence for one study question. Only the resulting text file is meant for chat."""

import argparse
import contextlib
import datetime as dt
import io
from itertools import zip_longest
from pathlib import Path

import search_deck as deck

EXAM = 2
LIMIT = 40


def snapshot():
    folder = Path(deck.HERE)
    files = [Path(deck.MASTER), Path(deck.MANIFEST)]
    if not files[0].exists():
        files.extend(sorted(folder.glob("anki_*.json")))
        files.extend(sorted((folder / "_legacy_v5_exports").glob("anki_*.json")))
    state = []
    for file in files:
        try:
            st = file.stat()
            state.append((str(file), st.st_ino, st.st_size, st.st_mtime_ns))
        except FileNotFoundError:
            state.append((str(file), None))
    return state


def read_topics():
    print("Enter 3 to 6 concepts separated by semicolons. Use | for synonyms.")
    print("Example: pulmonary embolism|PE; pregnancy; ventilation perfusion")
    print("For a comparison, enter one line per item. Press Return on a blank line to continue.")
    topics = []
    while True:
        line = input("Concepts: ").strip()
        if not line:
            return topics
        groups = [v.strip() for v in line.split(";")]
        if not all(any(term.strip() for term in v.split("|")) for v in groups):
            print("Give each concept a word or phrase.")
            continue
        topics.append(groups)


def coverage_partial_reasons(records, topics, matches, date, legacy):
    """Diagnose limits without treating a selected packet as a full deck view."""
    reasons = []
    if legacy:
        reasons.append("The toolkit is using an older export format.")
    if len(matches) > LIMIT:
        reasons.append(f"Only the first {LIMIT} matching notes are included.")
    if any(not 3 <= len(groups) <= 6 for groups in topics):
        reasons.append("Each search line needs 3 to 6 distinct concept groups.")
    for groups in topics:
        seen_aliases = set()
        for group in groups:
            aliases = {" ".join(alias.split()).casefold() for alias in group.split("|")
                       if alias.strip()}
            if seen_aliases & aliases:
                reasons.append("At least one search line has duplicate or overlapping concept groups.")
                break
            seen_aliases.update(aliases)
        else:
            continue
        break
    # Export text can be clipped before matching, so even a row excluded from
    # the results can hide a relevant fact. Check the entire searched export.
    if any((record.get(field) or "").rstrip().endswith(("…", "..."))
           for record in records for field in ("t", "x")):
        reasons.append("Some exported note text appears clipped and may have hidden matches.")
    if "unknown" in date.lower() or "stale" in date.lower():
        reasons.append("The deck export is stale or its date could not be verified.")
    return reasons


def unique_records(lists):
    choices = {}
    for batch in zip_longest(*lists):
        for record in batch:
            if record is not None:
                choices.setdefault(record["n"], record)
    return list(choices.values())


def candidates(records, groups):
    rows = deck.find_matches(records, groups)[0]
    if len(rows) < 3:
        rows = deck.find_matches(records, groups, minhits=1)[0]
    if not rows:
        rows = deck.find_matches(records, groups, minhits=1, include_low=True)[0]
    return [r[-1] for r in rows]


def study_selection(records):
    if not records:
        return [], []
    while True:
        answer = input("Study rows (e.g. 1,3 or 2:H,5:M), or press Return for none: ").strip()
        study = []
        try:
            for part in filter(None, (p.strip() for p in answer.split(","))):
                number, _, label = part.partition(":")
                i = int(number)
                if not 1 <= i <= len(records) or label.upper() not in ("", "H", "M", "L"):
                    raise ValueError
                study.append(records[i-1]["n"] + (":" + label.upper() if label else ""))
            if len(study) <= 20:
                break
        except ValueError:
            pass
        print("Choose at most 20 of the displayed row numbers. H, M and L are optional.")
    retire = {}
    while len(retire) < 20:
        line = input("Optional retire candidate: row and reason, or Return to finish: ").strip()
        if not line:
            break
        number, _, reason = line.partition(" ")
        if number.isdecimal() and 1 <= int(number) <= len(records) and reason.strip():
            retire[records[int(number)-1]["n"]] = " ".join(reason.split())
        else:
            print("Use a displayed row number followed by a reason.")
    return study, [nid + "=" + why for nid, why in retire.items()]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--coverage", action="store_true", help="Include matching front/extra text for a gap assessment")
    args = parser.parse_args()
    original = snapshot()
    records, legacy = deck.load()
    date = deck.freshness(legacy)
    print(date, deck.settings_line(), sep="\n")
    topics = read_topics()
    if not topics:
        print("No topic entered. No file written.")
        return
    choices = unique_records([candidates(records, groups) for groups in topics])
    if choices:
        print(f"Study candidates: {len(choices)}. Showing up to {LIMIT}.")
    choices = choices[:LIMIT]
    for i, card in enumerate(choices, 1):
        print(f"{i:2}. {deck.one_line(card['t'])} [{deck.status(card)}]")
    study, retire = study_selection(choices)
    # The renderer reads the same snapshot used for the search.
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        print("### 🗂 Anki")
        print("Keywords searched: " + " / ".join(" · ".join(x) for x in topics))
        print()
        if study or retire:
            arguments = study + (["--retire"] + retire if retire else [])
            deck.cmd_table(arguments, records=records, legacy=legacy)
        else:
            print("No study cards selected." if choices else "No matching cards found.")
            print("\n" + date)
    content = [f"# Step {EXAM} study results", "", "Study question terms: " + " / ".join("; ".join(x) for x in topics)]
    if args.coverage:
        # One matching concept is enough here. Including hidden rows lets the tutor
        # distinguish a retired fact from an actual search gap.
        matches = unique_records([[row[-1] for row in deck.find_matches(
            records, groups, minhits=1, include_low=True, include_retired=True)[0]] for groups in topics])
        shown = matches[:LIMIT]
        print(f"Optional coverage evidence will include text and Extra from {len(shown)} of {len(matches)} matching notes, including retired matches.")
        consent = input("Include these rows in the file? [y/N]: ").strip().lower()
        if consent in ("y", "yes"):
            reasons = coverage_partial_reasons(records, topics, matches, date, legacy)
            content += ["", "## Coverage evidence", f"Scope: {'PARTIAL' if reasons else 'COMPLETE FOR LISTED SEARCH TERMS'}."]
            content.extend("Partial reason: " + reason for reason in reasons)
            content += ["Search: each listed group searched without shelf, system or source filters. Matching rows have at least one concept. Low-yield and retired notes searched.",
                        f"Rows supplied: {len(shown)} of {len(matches)}. These rows are for checking coverage only."]
            for i, r in enumerate(shown, 1):
                content += [f"R{i} (note {r['n']}) [{'retired' if r.get('rt') else 'available'}; yield {r.get('y') or 'untagged'}]",
                            "Front: " + " ".join(r["t"].split()), "Extra: " + " ".join(r.get("x", "").split())]
        else:
            content += ["", "Coverage evidence omitted."]
    content += ["", "## Verified reply block", "", out.getvalue().strip(), ""]
    if original != snapshot():
        raise SystemExit("The export changed during selection. Run Matches again to use the refreshed snapshot.")
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    target = Path(deck.HERE) / f"Step{EXAM}-Matches-{stamp}.txt"
    with target.open("x", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(content))
    print(f"Created {target.name} in your toolkit folder. Open it to review, then attach it with this question.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        raise SystemExit("\nCancelled. No new file written.")
