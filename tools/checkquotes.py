"""Verify every quotation in markdown notes against the source, and fix page or paragraph cites.

Usage: python3 -I checkquotes.py SOURCE_DIR NOTES_OR_DOC.md [...] [--fix] [--ref FILE ...]
                                  [--ref-dir DIR ...]

For each line holding a "double-quoted" string of 3+ words:
  - looks for it in the source (the chapter named by the file/line first, then all),
    then in each --ref file (a kickoff, a built draft, a reader's notes) and in
    every .md file directly inside each --ref-dir (work/history/, say);
  - reports MISSING if it is in none of them (whitespace-normalised);
  - if the line cites exactly one place and the quote sits elsewhere, reports MOVED
    (close by, same chapter) or CHECK, and with --fix rewrites a MOVED cite.
Cites: p.N (or p.N~, about) is a printed page, read from the source's {p.N}
markers. ¶N is paragraph N as `applyedits.py SRC --list N` numbers it, and
¶N-¶M (or ¶N-M, with a hyphen or an en dash) a range, which passes if the quote
is inside it. Canon from ingest.py has no pages, so there p.N is read as ¶N too;
p.~N is never checked.
Lines citing several places are only checked for the quote. Quotes found only in
a --ref file have no cite to check.
Prints a summary; exit status 1 if any quote is MISSING.
"""

import glob
import os
import re
import sys
from pathlib import Path

argv, refs = sys.argv[1:], []
for flag in ("--ref", "--ref-dir"):
    while flag in argv:
        i = argv.index(flag)
        if i + 1 >= len(argv):
            sys.exit(__doc__)
        if flag == "--ref":
            refs.append(argv[i + 1])
        else:
            found = sorted(glob.glob(os.path.join(glob.escape(argv[i + 1]), "*.md")))
            if not found:
                sys.exit(f"--ref-dir {argv[i + 1]}: no .md files there")
            refs += found
        del argv[i : i + 2]
args = [a for a in argv if not a.startswith("--")]
fix = "--fix" in argv
if len(args) < 2:
    sys.exit(__doc__)
srcdir, docs = args[0], args[1:]
# a file never vouches for its own quotes, though --ref-dir may hold it
refs = [r for r in refs if os.path.realpath(r) not in {os.path.realpath(d) for d in docs}]


def norm(s):
    s = s.replace("­", "")
    s = re.sub(r"[\u2018\u2019]", "'", s)
    s = re.sub(r"[“”]", '"', s)
    s = s.replace("…", "...").replace(" ...", "...")
    s = re.sub(r"\s+", " ", s)
    return re.sub(r" ?— ?", "—", s).strip()


def load(path, canon_ok):
    """(joined lowercase text, [(offset, page, paragraph)]) for one file."""
    flat, marks, page, para, pos = [], [], None, 0, 0
    with open(path, encoding="utf-8") as fh:
        lines = fh.readlines()
    canon = canon_ok and bool(lines) and lines[0].rstrip("\n") == "canon 1"
    for line in lines[1:] if canon else lines:
        m = re.match(r"\{p\.(\d+)", line)
        if m:
            page = int(m.group(1))
            continue
        t = norm(line)
        if not t:
            continue
        para += 1
        # no space after a line-final dash: a page break may have split the sentence there
        sep = "" if not flat or flat[-1].endswith("—") else " "
        flat.append(sep + t)
        pos += len(sep)
        marks.append((pos, page, para if canon else None))
        pos += len(t)
    return "".join(flat).lower(), marks


chapters = {}
# Chapters are keyed by number; part title pages and epigraphs (part-*.txt) are
# keys 96-98; back matter (zz-afterwords.txt) is key 99; --ref files are keyed by path.
PARTS = {"part-one": 96, "part-two": 97, "part-three": 98}
for f in sorted(
    glob.glob(os.path.join(srcdir, "ch*.txt"))
    + glob.glob(os.path.join(srcdir, "part-*.txt"))
    + glob.glob(os.path.join(srcdir, "zz-*.txt"))
):
    mm = re.search(r"ch(\d+)", os.path.basename(f))
    key = int(mm.group(1)) if mm else PARTS.get(os.path.basename(f)[:-4], 99)
    chapters[key] = load(f, True)
for f in refs:
    chapters[f] = load(f, False)


def where(key, off):
    """(page, paragraph) at offset off of chapter key."""
    p = (None, None)
    for o, pg, para in chapters[key][1]:
        if o > off:
            break
        p = (pg, para)
    return p


def find(q, prefer):
    # Lenient on case and on the quote's own leading/trailing punctuation,
    # since notes legitimately turn a source comma into a full stop.
    qn = norm(q).lower().strip(" .,;:!?'\"")
    order = ([prefer] if prefer in chapters else []) + [k for k in chapters if k != prefer]
    # An ellipsis in a quote marks an elision: every fragment must appear, in order.
    frags = [f.strip(" .,;:!?'\"") for f in re.split(r"\.\.\.", qn)]
    frags = [f for f in frags if f]
    for k in order:
        text, pos, first = chapters[k][0], 0, None
        for f in frags:
            i = text.find(f, pos)
            if i == -1 or (first is not None and i - pos > 600):
                break
            first = i if first is None else first
            pos = i + len(f)
        else:
            return k, *where(k, first)
    return None, None, None


QUOTE = re.compile(r'"([^"]+)"|“([^”]+)”')
PAGE = re.compile(r"\bp\.(\d+)(~?)")
PARA = re.compile(r"¶ ?(\d+)(?: ?[\u2013-] ?¶? ?(\d+))?")
tot = missing = moved = fixed = in_refs = 0
for doc in docs:
    m = re.search(r"ch(\d+)", os.path.basename(doc))
    file_ch = int(m.group(1)) if m else None
    lines = Path(doc).read_text(encoding="utf-8").split("\n")
    for n, line in enumerate(lines):
        quotes = [a or b for a, b in QUOTE.findall(line)]
        quotes = [q for q in quotes if len(q.split()) >= 3]
        if not quotes:
            continue
        cm = re.search(r"\bCh\.? ?(\d+)", line)
        prefer = int(cm.group(1)) if cm else file_ch
        cites = [("p", int(a), None, t) for a, t in PAGE.findall(line)]
        cites += [("¶", int(a), int(b) if b else None, "") for a, b in PARA.findall(line)]
        for q in quotes:
            tot += 1
            ch, pg, para = find(q, prefer)
            name = f"{os.path.basename(doc)}:{n + 1:d}"
            if ch is None:
                missing += 1
                print(f'MISSING {name}  "{q[:80]}"')
                continue
            if isinstance(ch, str):
                in_refs += 1
                continue
            if len(cites) != 1 or len(quotes) != 1:
                continue
            kind, cited, upto, approx = cites[0]
            if kind == "p" and pg is not None:  # a printed page
                if cited != pg and (ch != prefer or abs(cited - pg) > 2):
                    print(
                        f"CHECK   {name}  cites p.{cited:d} "
                        f'but quote found in ch{ch:02d} p.{pg:d}  "{q[:60]}"'
                    )
                    continue
                if cited != pg or approx:
                    if cited != pg:
                        moved += 1
                        print(f'MOVED   {name}  p.{cited:d}{approx} -> p.{pg:d}  "{q[:60]}"')
                    if fix:
                        lines[n] = PAGE.sub(f"p.{pg:d}", line, count=1)
                        fixed += 1
                continue
            if para is None:  # a paragraph cite against a paginated source: nothing to check
                continue
            mark = "p." if kind == "p" else "¶"
            if upto is not None:
                if not cited <= para <= upto:
                    print(
                        f"CHECK   {name}  cites ¶{cited:d}\u2013{upto:d} "
                        f'but quote found in ch{ch:02d} ¶{para:d}  "{q[:60]}"'
                    )
                continue
            if cited == para:
                continue
            if ch != prefer or abs(cited - para) > 2:
                print(
                    f"CHECK   {name}  cites {mark}{cited:d} "
                    f'but quote found in ch{ch:02d} ¶{para:d}  "{q[:60]}"'
                )
                continue
            moved += 1
            print(f'MOVED   {name}  {mark}{cited:d} -> {mark}{para:d}  "{q[:60]}"')
            if fix:
                rx = PAGE if kind == "p" else PARA
                lines[n] = rx.sub(f"{mark}{para:d}", line, count=1)
                fixed += 1
    if fix:
        Path(doc).write_text("\n".join(lines), encoding="utf-8")
print(
    "\n{:d} quotes checked, {:d} missing (paraphrase or not in source), "
    "{:d} near-miss cites{}{}".format(
        tot,
        missing,
        moved,
        " (rewritten)" if fix else "",
        f"; {in_refs:d} found only in --ref files" if refs else "",
    )
)
sys.exit(1 if missing else 0)
