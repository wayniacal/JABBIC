#!/usr/bin/env python3
"""Check decision logs and review files against the JABBIC 0.3 record schema. Reads only.

  python3 -I tools/records.py log    08-decision-log.md [--strict]   # change requests
  python3 -I tools/records.py review 11-pass/review3.md              # review items

Change request (one top-level bullet, then nested fields):

  - **CR-12 · ACCEPTED** · VERB · targets
    - Change: ...                       required
    - Why / source: ...                 required (legacy "Why:", "Source:", "Decided:" accepted)
    - You (where, date): "..."          required unless PROPOSED or OPEN: the human's words;
                                        may repeat, one per place quoted
    - Supersedes: CR-n (in part: what)  optional; CR-n must say "Superseded by: CR-12"
    - Superseded by: CR-n               optional
    - Confirms: CR-n                    optional; a human answer that confirms a delegated CR
    - Consequences: ...                 optional (what breaks: X impacts)
    - By: LLM | human | reader          optional; default: LLM proposed, human decided

Status: PROPOSED, OPEN, ACCEPTED, REJECTED, SUPERSEDED, DEPRECATED, optionally
followed by a note in parentheses. A SUPERSEDED entry with no "You" line passes
when every CR that supersedes it has one: a held (OPEN) CR the human answered.

Review item: a bullet whose bold head starts with an ID (FR-3, FR1a-2, PA-12,
CP-A1-1, M-1, Q1, B3, 2.4, ...); a letter after the round number (FR1a, FR1b)
keeps two readers of one round apart. A head written "ID · title" is always an
item and needs exactly one "You:" line; any other bold ID counts only if it has
one. IDs are unique within a section (Q1 may recur per chapter). Optional
"Status: applied | stet | superseded | open".

Exit 1 on errors; warnings don't fail. --strict also lists entries with no date,
and every legacy entry by name.
"""

import re
import sys
from pathlib import Path

STATUS = {"PROPOSED", "OPEN", "ACCEPTED", "REJECTED", "SUPERSEDED", "DEPRECATED"}
ITEM_STATUS = {"applied", "stet", "superseded", "open"}


def entries(text, head):
    """Split into (line number, head match, body lines) for each bullet matching head.
    A matching bullet indented deeper than the current one belongs to its body."""
    out, cur, depth = [], None, 0
    for i, line in enumerate(text.split("\n"), 1):
        m = re.match(head, line)
        ind = len(line) - len(line.lstrip())
        if m and (cur is None or ind <= depth):
            cur, depth = (i, m, []), ind
            out.append(cur)
        elif cur and (line.startswith("  ") or not line.strip()):
            cur[2].append(line)
        elif cur and line.strip():
            cur = None
    return out


def lint_log(text, strict=False):
    errs, warns, noyou, nodate = [], [], [], []
    es = entries(text, r"^- \*\*CR-(\d+) · ([A-Z]+)([^*]*)\*\*(.*)$")
    seen = {}
    bodies = {int(x[1].group(1)): "\n".join(x[2]) for x in es}

    def has_you(b):
        return re.search(r"^  - You\b", b, re.M)

    for line, m, body in es:
        n, status = int(m.group(1)), m.group(2)
        b = "\n".join(body)
        where = f"line {line:d} CR-{n:d}"
        if n in seen:
            errs.append(f"{where}: duplicate ID (first at line {seen[n]:d})")
        seen[n] = line
        if status not in STATUS:
            errs.append(f"{where}: unknown status {status}")
        if not re.search(r"^  - Change\b[^:\n]*:", b, re.M):
            errs.append(f'{where}: no "Change:"')
        if not re.search(r"^  - (Why / source|Why|Source|Decided)\b[^:\n]*:", b, re.M):
            errs.append(f'{where}: no "Why / source:"')
        later = [
            int(t)
            for k in re.findall(r"^  - Superseded by: (.*)$", b, re.M)
            for t in re.findall(r"CR-(\d+)", k)
        ]
        # a held CR the human answered: their words are in the CR that supersedes it
        answered = status == "SUPERSEDED" and later
        answered = answered and all(has_you(bodies.get(t, "")) for t in later)
        if status not in ("PROPOSED", "OPEN") and not has_you(b) and not answered:
            noyou.append(n)
        if not re.search(r"\d{4}-\d{2}-\d{2}", b):
            nodate.append(n)
        for k in re.findall(r"^  - Supersedes: (.*)$", b, re.M):
            for t in map(int, re.findall(r"CR-(\d+)", k)):
                tb = next(("\n".join(x[2]) for x in es if int(x[1].group(1)) == t), None)
                if tb is None:
                    errs.append(f"{where}: supersedes CR-{t:d}, which does not exist")
                elif not re.search(rf"^  - Superseded by: .*\bCR-{n:d}\b", tb, re.M):
                    warns.append(
                        f'{where}: supersedes CR-{t:d}, which lacks "Superseded by: CR-{n:d}"'
                    )
        for k in re.findall(r"^  - Confirms: (.*)$", b, re.M):
            for t in map(int, re.findall(r"CR-(\d+)", k)):
                if t not in bodies:
                    errs.append(f"{where}: confirms CR-{t:d}, which does not exist")
        if status == "SUPERSEDED" and not re.search(r"^  - Superseded by: CR-\d+", b, re.M):
            errs.append(f'{where}: SUPERSEDED with no "Superseded by:"')
        if re.search(r"\b(supersed|amends)\w*\b", b, re.I) and not re.search(
            r"^  - (Supersedes|Superseded by):", b, re.M
        ):
            warns.append(
                f'{where}: mentions superseding or amending in prose; add a "Supersedes:" field'
            )
    if noyou:
        warns.append(
            '{:d} decided entries have no "You" line quoting the human{}'.format(
                len(noyou),
                ": " + ", ".join(f"CR-{x:d}" for x in noyou)
                if strict or len(noyou) <= 5
                else " (legacy before the 0.3 schema; --strict lists them)",
            )
        )
    if nodate and strict:
        warns.append(
            "{:d} entries have no date: {}".format(
                len(nodate), ", ".join(f"CR-{x:d}" for x in nodate)
            )
        )
    ids = sorted(seen)
    gaps = [i for i in range(1, ids[-1] + 1) if i not in seen] if ids else []
    if gaps:
        warns.append("ID gaps: {}".format(", ".join(f"CR-{g:d}" for g in gaps)))
    return len(es), errs, warns


def lint_review(text):
    errs, warns = [], []
    es = entries(
        text,
        r"^\s*- "
        r"\*\*((?:[A-Z]+[0-9]*[a-z]?-)?[0-9]+(?:\.[0-9]+)*[A-Z]?|[A-Z]+(?:-[A-Z0-9]+)+|Q[0-9]+)\b"
        r"([^*]*)\*\*",
    )
    heads = [(i, s) for i, s in enumerate(text.split("\n"), 1) if s.startswith("#")]
    seen, items = {}, 0
    for line, m, body in es:
        iid = m.group(1)
        b = "\n".join(body)
        yous = re.findall(r"^\s*- You:", b, re.M)
        if not m.group(2).lstrip().startswith("·") and not yous:
            continue  # a bold reference, not an item
        items += 1
        sec = max((i for i, _ in heads if i < line), default=0)
        key = (sec, iid)
        if key in seen:
            warns.append(
                f"line {line:d} {iid}: ID used twice in one section (first at line {seen[key]:d})"
            )
        seen.setdefault(key, line)
        if len(yous) != 1:
            errs.append(f'line {line:d} {iid}: {len(yous):d} "You:" lines (want 1)')
        for s in re.findall(r"^\s*- Status: (\w+)", b, re.M):
            if s not in ITEM_STATUS:
                errs.append(f"line {line:d} {iid}: unknown status {s}")
    return items, errs, warns


def main():
    args = [a for a in sys.argv[1:] if a != "--strict"]
    if len(args) != 2 or args[0] not in ("log", "review"):
        sys.exit(__doc__)
    text = Path(args[1]).read_text(encoding="utf-8")
    if args[0] == "log":
        n, errs, warns = lint_log(text, "--strict" in sys.argv)
    else:
        n, errs, warns = lint_review(text)
    for e in errs:
        print("ERROR", e)
    for w in warns:
        print("WARN ", w)
    print(f"{args[1]}: {n:d} records, {len(errs):d} errors, {len(warns):d} warnings")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
