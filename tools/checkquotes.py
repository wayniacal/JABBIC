"""Verify every quotation in markdown notes against the paginated source and fix page cites.

Usage: python3 -I checkquotes.py SOURCE_DIR NOTES_OR_DOC.md [...] [--fix]

For each line holding a "double-quoted" string of 3+ words:
  - looks for it in the source (the chapter named by the file/line first, then all);
  - reports MISSING if it isn't an exact substring (whitespace-normalised);
  - if the line cites exactly one page (p.N or p.N~) and the quote sits on a
    different page, reports MOVED and, with --fix, rewrites that page cite.
  - Lines citing several pages are only checked, never rewritten.
Prints a summary; exit status 1 if any quote is MISSING.
"""

import glob
import os
import re
import sys

args = [a for a in sys.argv[1:] if not a.startswith("--")]
fix = "--fix" in sys.argv
srcdir, docs = args[0], args[1:]


def norm(s):
    s = s.replace("­", "")
    s = re.sub(r"[‘’]", "'", s)
    s = re.sub(r"[“”]", '"', s)
    s = s.replace("…", "...").replace(" ...", "...")
    s = re.sub(r"\s+", " ", s)
    return re.sub(r" ?— ?", "—", s).strip()


chapters = {}
# Chapters are keyed by number; part title pages and epigraphs (part-*.txt) are
# keys 96-98; back matter (zz-afterwords.txt) is key 99.
PARTS = {"part-one": 96, "part-two": 97, "part-three": 98}
for f in sorted(
    glob.glob(os.path.join(srcdir, "ch*.txt"))
    + glob.glob(os.path.join(srcdir, "part-*.txt"))
    + glob.glob(os.path.join(srcdir, "zz-*.txt"))
):
    mm = re.search(r"ch(\d+)", os.path.basename(f))
    key = int(mm.group(1)) if mm else PARTS.get(os.path.basename(f)[:-4], 99)
    flat, pages, page = [], [], None
    pos = 0
    for line in open(f, encoding="utf-8"):
        m = re.match(r"\{p\.(\d+)", line)
        if m:
            page = int(m.group(1))
            continue
        t = norm(line)
        if not t:
            continue
        flat.append(t)
        pages.append((pos, page))
        pos += len(t) + 1
    joined = " ".join(flat).lower()
    # collapse the space a line-join leaves after a line-final dash (keeps offsets close enough)
    chapters[key] = (joined.replace("— ", "—"), pages)


def page_at(key, off):
    p = None
    for o, pg in chapters[key][1]:
        if o > off:
            break
        p = pg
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
            return k, page_at(k, first)
    return None, None


QUOTE = re.compile(r'"([^"]+)"|“([^”]+)”')
PAGE = re.compile(r"\bp\.(\d+)(~?)")
tot = missing = moved = fixed = 0
for doc in docs:
    m = re.search(r"ch(\d+)", os.path.basename(doc))
    file_ch = int(m.group(1)) if m else None
    lines = open(doc, encoding="utf-8").read().split("\n")
    for n, line in enumerate(lines):
        quotes = [a or b for a, b in QUOTE.findall(line)]
        quotes = [q for q in quotes if len(q.split()) >= 3]
        if not quotes:
            continue
        cm = re.search(r"\bCh\.? ?(\d+)", line)
        prefer = int(cm.group(1)) if cm else file_ch
        cites = PAGE.findall(line)
        for q in quotes:
            tot += 1
            ch, pg = find(q, prefer)
            if ch is None:
                missing += 1
                print('MISSING %s:%d  "%s"' % (os.path.basename(doc), n + 1, q[:80]))
                continue
            if len(cites) == 1 and len(quotes) == 1:
                cited = int(cites[0][0])
                if cited != pg and (ch != prefer or abs(cited - pg) > 2):
                    print(
                        'CHECK   %s:%d  cites p.%s but quote found in ch%02d p.%d  "%s"'
                        % (os.path.basename(doc), n + 1, cites[0][0], ch, pg, q[:60])
                    )
                    continue
                if cited != pg or cites[0][1]:
                    if cited != pg:
                        moved += 1
                        print(
                            'MOVED   %s:%d  p.%s%s -> p.%d  "%s"'
                            % (os.path.basename(doc), n + 1, cites[0][0], cites[0][1], pg, q[:60])
                        )
                    if fix:
                        lines[n] = PAGE.sub("p.%d" % pg, line, count=1)
                        fixed += 1
    if fix:
        open(doc, "w", encoding="utf-8").write("\n".join(lines))
print(
    "\n%d quotes checked, %d missing (paraphrase or not in source), "
    "%d near-miss page cites%s" % (tot, missing, moved, " (rewritten)" if fix else "")
)
sys.exit(1 if missing else 0)
