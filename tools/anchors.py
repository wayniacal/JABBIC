#!/usr/bin/env python3
"""Anchor lengths in a book's edit scripts, and a rewrite to the shortest (JABBIC 0.6).

  python3 -I tools/anchors.py report  BOOK                          # per chapter and total
  python3 -I tools/anchors.py rewrite BOOK [--chapter NN] [--dry-run]

An anchor is the source text an operation quotes to find its place: the
argument of cut, keep-from, keep-to and split, and the left side of a swap.
The rule (DESIGN.md Q2): each is the shortest one unique in its paragraph, of
at least 3 words (or the whole span if shorter) and at most 8, with the range
form ("from" .. "to") for a longer span. rewrite applies it to
BOOK/10-draft/chNN.edits in place, with each operation's paragraph as
applyedits has it just before that operation:

  keep-from "A"           the shortest prefix of A that finds the same start
  keep-to "A", split "A"  the shortest suffix of A that finds the same end
  cut "A" .. "B"          A as for keep-from, B as for keep-to
  cut "A", swap "A" => N  over 8 words only: "start" .. "end", each end as above

Uniqueness is applyedits' own matching (curly quotes, no-break spaces). Every
rewritten operation must give the same paragraph as the old one, and every
rewritten chapter must rebuild its chNN.md byte for byte. A chapter that
doesn't is rolled back and retried one rewrite at a time, keeping the ones
that hold. Comments, spacing and every other line are kept as they are.
"""

import glob
import importlib.util
import os
import re
import sys
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("applyedits", os.path.join(HERE, "applyedits.py"))
ae = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ae)

MIN, MAX = 3, 8


def scripts(book, chapter=None):
    pat = f"ch{int(chapter):02d}.edits" if chapter else "ch[0-9][0-9].edits"
    return sorted(glob.glob(os.path.join(book, "10-draft", pat)))


def read_lines(path):
    with open(path, encoding="utf-8", newline="") as f:
        return f.read().split("\n")


def op_anchors(lines):
    """(line number, anchor) for every anchor in a script."""
    out = []
    for n, raw in enumerate(lines, 1):
        line = ae.strip_comment(raw.strip())
        if line and line.split()[0] in ae.EDITS:
            out += [(n, a) for a in ae.parse(line, n)[1]]
    return out


def report(book):
    print(
        "{!s:<6} {!s:>8} {!s:>6} {!s:>7} {!s:>8}".format(
            "ch", "anchors", "words", "over-8", "longest"
        )
    )
    tot = [0, 0, 0, 0]
    for ed in scripts(book):
        w = [len(a.split()) for _, a in op_anchors(read_lines(ed))]
        row = [len(w), sum(w), sum(1 for x in w if x > MAX), max(w, default=0)]
        print("{:<6} {:8d} {:6d} {:7d} {:8d}".format(os.path.basename(ed)[2:4], *row))
        tot = [tot[0] + row[0], tot[1] + row[1], tot[2] + row[2], max(tot[3], row[3])]
    print("{:<6} {:8d} {:6d} {:7d} {:8d}".format("total", *tot))


def prefix(cur, a, s):
    """The shortest prefix of a, of MIN to MAX whole words, that matches cur
    once, at s. a itself if nothing shorter does and a is MAX words or fewer;
    None if a is longer."""
    w = list(re.finditer(r"\S+", a))
    for k in range(MIN, min(MAX, len(w) - 1) + 1):
        c = a[: w[k - 1].end()]
        h = ae.matches(cur, c)
        if len(h) == 1 and h[0][0] == s:
            return c
    return a if len(w) <= MAX else None


def suffix(cur, a, e):
    """As prefix, for the shortest suffix of a that matches cur once, ending at e."""
    w = list(re.finditer(r"\S+", a))
    for k in range(MIN, min(MAX, len(w) - 1) + 1):
        c = a[w[-k].start() :]
        h = ae.matches(cur, c)
        if len(h) == 1 and h[0][1] == e:
            return c
    return a if len(w) <= MAX else None


def quote(s):
    return '"{}"'.format(s.replace('"', '\\"'))


def shorten(raw, cur, n):
    """One operation line, rewritten for paragraph cur: (new line or None, problem or None)."""
    body = ae.strip_comment(raw)
    line = body.strip()
    word, a, _ = ae.parse(line, n)
    s, e = ae.span(cur, a[0], a[1], n) if len(a) == 2 else ae.find(cur, a[0], n)
    if word == "keep-from":
        new = [prefix(cur, a[0], s)]
    elif word in ("keep-to", "split"):
        new = [suffix(cur, a[0], e)]
    elif len(a) == 2:
        new = [prefix(cur, a[0], s), suffix(cur, a[1], e)]
    elif len(a[0].split()) > MAX:
        new = [prefix(cur, a[0], s), suffix(cur, a[0], e)]
        if None in new:
            return None, "no unique {:d}-{:d} word {} for a range".format(
                MIN, MAX, "end" if new[0] else "start"
            )
    else:
        return None, None
    why = f"no unique {MIN:d}-{MAX:d} word anchor" if None in new else None
    new = [x if x is not None else a[i] for i, x in enumerate(new)]
    if any("\\" in x for x in new):
        return None, "a backslash in the anchor"
    if new == a:
        return None, why
    q = list(ae.QUOTED.finditer(body))
    args = quote(new[0]) + (" .. " + quote(new[1]) if len(new) == 2 else "")
    nb = body[: q[0].start()] + args + body[q[len(a) - 1].end() :]
    try:
        same = ae.edit(cur, nb.strip(), n) == ae.edit(cur, line, n)
    except SystemExit:
        same = False
    if not same:
        return None, "the shorter form edits the paragraph differently"
    return nb + raw[len(body) :], why


def build(lines, src, before=None):
    """The chapter's built bytes, or None if the script fails."""
    try:
        return ae.render(*ae.apply(lines, src, before)).encode("utf-8")
    except SystemExit:
        return None


def rewrite(book, chapter=None, dry=False):
    src = os.path.join(book, "work", "source")
    total, problems = 0, []
    for ed in scripts(book, chapter):
        ch = os.path.basename(ed)[:4]
        md = ed[: -len(".edits")] + ".md"
        lines = read_lines(ed)
        trace = {}
        got = build(lines, src, lambda n, cur, trace=trace: trace.setdefault(n, cur))
        want = Path(md).read_bytes() if os.path.exists(md) else None
        if got is None or got != want:
            problems.append(
                f"{ch}: the script does not rebuild {os.path.basename(md)} as it is; skipped"
            )
            continue
        todo = {}
        for n, cur in sorted(trace.items()):
            new, why = shorten(lines[n - 1], cur, n)
            if new:
                todo[n] = new
            if why:
                problems.append(f"{ch} line {n:d}: {lines[n - 1].split()[0]}: {why}")
        out = list(lines)
        for n, new in todo.items():
            out[n - 1] = new
        if build(out, src) != want:
            # Roll back, then take the rewrites one at a time, keeping each that holds.
            out = list(lines)
            for n, new in sorted(todo.items()):
                trial = list(out)
                trial[n - 1] = new
                if build(trial, src) == want:
                    out = trial
                else:
                    problems.append(
                        f"{ch} line {n:d}: the chapter rebuilds differently with it; kept as it was"
                    )
        done = sum(1 for x, y in zip(lines, out, strict=False) if x != y)
        total += done
        print(f"{ch}: {done:d} operations rewritten")
        if done and not dry:
            with open(ed, "w", encoding="utf-8", newline="") as f:
                f.write("\n".join(out))
    print(
        "{:d} operations rewritten{}; {:d} problems:".format(
            total, " (dry run, nothing written)" if dry else "", len(problems)
        )
    )
    for p in problems:
        print("  " + p)


def main():
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "report":
        report(a[1])
    elif len(a) >= 2 and a[0] == "rewrite":
        ch = a[a.index("--chapter") + 1] if "--chapter" in a else None
        rewrite(a[1], ch, "--dry-run" in a)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
