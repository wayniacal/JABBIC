#!/usr/bin/env python3
"""Self-contained checks for the tools that read a book's notes and records:
checkquotes.py, compile_low.py, records.py and agentstats.py's task labels.

python3 -I tools/test_notes.py
"""

import importlib.util
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
fails = []

CANON = (
    "canon 1\n\nI: The Start\n\n"
    "Marley was dead to begin with, there is no doubt.\n\n"
    "Scrooge signed the register of his burial.\n\n"
    "Old Marley was as dead as a door-nail.\n\n"
    "The firm was known as Scrooge and Marley.\n"
)
PAGED = (
    "{p.1}\nMarley was dead to begin with, there is no doubt.\n"
    "{p.2}\nScrooge signed it on the day.\n"
)


def run(tool, *args):
    r = subprocess.run(
        [sys.executable, "-I", os.path.join(HERE, tool), *args], capture_output=True, text=True
    )
    return r.returncode, r.stdout + r.stderr


def check(name, ok, detail=""):
    if not ok:
        fails.append(name)
        print("FAIL", name, str(detail).strip()[:400])


def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    Path(path).write_text(s, encoding="utf-8")


with tempfile.TemporaryDirectory() as t:
    src, paged = os.path.join(t, "source"), os.path.join(t, "paged")
    write(os.path.join(src, "ch01.txt"), CANON)
    write(os.path.join(paged, "ch01.txt"), PAGED)

    # checkquotes.py: a page cite against canon used to crash (TypeError: pg is None).
    notes = os.path.join(t, "ch01.md")
    write(
        notes,
        '- p.3 CLUNKY — "Scrooge signed the register" — on canon, p.N is a paragraph\n'
        '- ¶2 TONE — "Marley was dead to begin with" — exact\n'
        '- ¶4 SLOW — "Scrooge signed the register" — one off: MOVED\n'
        '- 01.1 ¶2\u2013¶3 [PLOT] "as dead as a door-nail" — outside the range: CHECK\n'
        '- SLOW — "the firm was known as" — cite after the quote (¶5)\n'
        '- p.~9 SLOW — "the firm was known as" — p.~N is never checked\n'
        '- The human: "make it about lateness" — only in the kickoff\n',
    )
    rc, out = run("checkquotes.py", src, notes)
    check("checkquotes canon: no crash", "Traceback" not in out, out)
    check("checkquotes canon: the kickoff quote is missing", rc == 1 and "1 missing" in out, out)
    check(
        "checkquotes canon: ¶ cites checked",
        "MOVED   ch01.md:3  ¶4 -> ¶3" in out
        and "CHECK   ch01.md:4  cites ¶2\u20133 but quote found in ch01 ¶4" in out
        and out.count("MOVED") == 1
        and out.count("CHECK") == 1,
        out,
    )
    kick = os.path.join(t, "KICKOFF.md")
    write(kick, "Cover it three ways: make it about lateness, and keep it short.\n")
    rc, out = run("checkquotes.py", src, notes, "--ref", kick)
    check(
        "checkquotes --ref: a quote of the human found in the kickoff",
        rc == 0 and "0 missing" in out and "1 found only in --ref files" in out,
        out,
    )
    hist = os.path.join(t, "history")
    write(os.path.join(hist, "KICKOFF.as-read.2026-12-02.md"), Path(kick).read_text())
    write(os.path.join(hist, "log.md"), '- "make it about lateness, and keep it long"\n')
    rc, out = run("checkquotes.py", src, notes, "--ref-dir", hist)
    check(
        "checkquotes --ref-dir: every .md in the directory is a reference",
        rc == 0 and "1 found only in --ref files" in out,
        out,
    )
    rc, out = run("checkquotes.py", src, os.path.join(hist, "log.md"), "--ref-dir", hist)
    check("checkquotes --ref-dir: a file is no reference for itself", rc == 1, out)
    rc, out = run("checkquotes.py", src, notes, "--ref-dir", os.path.join(t, "nowhere"))
    check("checkquotes --ref-dir: an empty directory is an error", "no .md files" in out, out)
    rc, out = run("checkquotes.py", src, notes, "--fix", "--ref", kick)
    check(
        "checkquotes --fix: a near ¶ cite is rewritten",
        "- ¶3 SLOW" in Path(notes).read_text(encoding="utf-8"),
        Path(notes).read_text(encoding="utf-8"),
    )
    # Line-final dashes join without a space; the offsets used to drift a character each,
    # and a quote late in a chapter landed in the paragraph before its own.
    dash = os.path.join(t, "dash")
    write(
        os.path.join(dash, "ch01.txt"),
        "canon 1\n\nI\n\n" + "He began to say—\n\n" * 4 + "Stop it now please.\n",
    )
    dnotes = os.path.join(t, "d", "ch01.md")
    write(dnotes, '- ¶6 X — "Stop it now please" — the last paragraph\n')
    rc, out = run("checkquotes.py", dash, dnotes)
    check(
        "checkquotes: no drift after line-final dashes",
        rc == 0 and "MOVED" not in out and "CHECK" not in out,
        out,
    )
    pnotes = os.path.join(t, "p", "ch01.md")
    write(pnotes, '- p.1 X — "Scrooge signed it on" — page 2\n- ¶7 X — "Marley was dead to"\n')
    rc, out = run("checkquotes.py", paged, pnotes)
    check(
        "checkquotes paged: a page cite still checked, a ¶ cite skipped",
        "MOVED   ch01.md:1  p.1 -> p.2" in out and out.count("MOVED") == 1 and "CHECK" not in out,
        out,
    )

    # compile_low.py: the title from book.toml, no trailing blank line, three cite forms.
    book = os.path.join(t, "my-book")
    write(
        os.path.join(book, "work", "notes", "ch01.md"),
        "# Chapter 01 — The start (¶1\u2013¶5)\n\n**Words (approx):** 40\n\n## Beats\n\n"
        "- 01.1 ¶2 [PLOT] Marley is dead.\n\n## Prose & pacing problems\n\n"
        '- p.3 CLUNKY — "Scrooge signed" — page-style cite\n'
        '- p.~4 TONE (dated) — "as dead as a door-nail" — approximate\n'
        '- ¶5 SLOW — "The firm was known" — paragraph cite first\n'
        '- REPETITION — "Old Marley" — paragraph cite last (¶4)\n\n'
        "## Strongest material\n\n- ¶2 — the opening\n",
    )
    rc, out = run("compile_low.py", book)
    check("compile_low: exit 0", rc == 0, out)
    check("compile_low: heading from the directory", out.startswith("# my-book: LOW-level"), out)
    check("compile_low: no trailing blank line", out.endswith("\n") and not out.endswith("\n\n"))
    check(
        "compile_low: types and cites in every form",
        "- **CLUNKY LINE** (1): PR-01.1 (p.3)" in out
        and "- **TONE** (1): PR-01.2 (p.~4)" in out
        and "- **SLOW** (1): PR-01.3 (¶5)" in out
        and "- **REPETITION** (1): PR-01.4 (¶4)" in out
        and "OTHER" not in out,
        out,
    )
    check("compile_low: chapter range", "| 1 | The start | ¶1\u2013¶5 |" in out, out)
    write(os.path.join(book, "book.toml"), 'title = "The Late Boys"\n')
    rc, out = run("compile_low.py", book)
    check("compile_low: heading from book.toml", out.startswith("# The Late Boys: LOW-level"), out)

    # records.py: a reader letter after the round, and IDs with two dashes.
    rev = os.path.join(t, "notes.md")
    write(
        rev,
        "## Findings\n\n"
        "- **FR1a-1 · one**\n  - a\n  - You:\n"
        "- **FR1a-2 · two**\n  - b\n  - You:\n"
        "- **CP-A1-1 · three**\n  - c\n  - You:\n"
        "- **CP-A1-2 · four**\n  - d\n  - You:\n",
    )
    rc, out = run("records.py", "review", rev)
    check(
        "records: FR1a-n and CP-A1-n are items, no false duplicates",
        rc == 0 and "4 records, 0 errors, 0 warnings" in out,
        out,
    )

    # records.py log: a held CR the human answered needs no "You" line; a superseded CR
    # whose successor quotes no one still warns; Confirms: must name a CR that exists.
    def cr(n, status, *fields):
        return f"- **CR-{n:d} · {status}** · FIX · Ch1\n" + "".join(f"  - {f}\n" for f in fields)

    base = ("Change: x", "Why / source: y, 2026-12-02")
    log = os.path.join(t, "log.md")
    write(
        log,
        cr(1, "SUPERSEDED", *base, "Superseded by: CR-2", "By: LLM (delegated)")
        + cr(2, "ACCEPTED", *base, "Supersedes: CR-1", 'You (q.md, 2026-12-02): "(c)"')
        + cr(3, "ACCEPTED", *base, 'You (k.md, 2026-12-01): "go"', "By: LLM (delegated)")
        + cr(4, "ACCEPTED", *base, "Confirms: CR-3", 'You (q.md, 2026-12-02): "(a)"')
        + cr(5, "SUPERSEDED", *base, "Superseded by: CR-6")
        + cr(6, "ACCEPTED", *base, "Supersedes: CR-5", "By: LLM (delegated)"),
    )
    rc, out = run("records.py", "log", log)
    check(
        "records log: a held CR answered by the human passes; an unquoted chain warns",
        rc == 0
        and "no \"You\" line quoting the human: CR-5, CR-6\n" in out
        and "6 records, 0 errors, 1 warnings" in out,
        out,
    )
    write(log, cr(1, "ACCEPTED", *base, "Confirms: CR-9", 'You (q.md, 2026-12-02): "(a)"'))
    rc, out = run("records.py", "log", log)
    check("records log: Confirms a missing CR", rc == 1 and "confirms CR-9" in out, out)

# agentstats.py: task labels from keywords in any book's subagent titles.
spec = importlib.util.spec_from_file_location("agentstats", os.path.join(HERE, "agentstats.py"))
ag = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ag)
for title, want in (
    ("Notes ch01-03", "reading notes on the source"),
    ("Map 06 pacing", "maps and analysis documents"),
    ("Specs Ch1-8", "chapter specs"),
    ("Drafter A ch02-06", "drafting chapters"),
    ("Compile pass act 2", "compile passes"),
    ("Drafter F compile fixes", "applying review fixes"),
    ("Review2 Ch21,23,24", "applying review fixes"),
    ("Cold read 1b", "cold and informed reads"),
    ("Baseline read 0a", "baseline reads of the source"),
    ("Synthesis of round 2", "synthesis"),
    ("Prior art: patch formats", "web research"),
    ("Something else", "other"),
):
    check(f"agentstats: {title!r}", ag.kind(title) == want, ag.kind(title))

print("ALL PASS" if not fails else f"{len(fails):d} FAILED")
sys.exit(1 if fails else 0)
