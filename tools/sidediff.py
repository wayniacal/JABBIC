#!/usr/bin/env python3
"""Line a draft chapter up against the source, paragraph by paragraph.

Usage:
  python3 -I tools/sidediff.py SOURCE_DIR DRAFT.md --from 1[,2,...] [--min-block 4]

For each draft paragraph it finds the stretch of the given source chapters
that the paragraph reuses, and prints:
  - a class: VERBATIM, CUT-ONLY (only deletions), EDITED, or NEW
  - how many of the paragraph's words come from the source, in order
  - every edit as an ID (PD-NN.k): CUT, CHANGE or ADD, with the text

The comparison ignores what isn't the author's: {p.N} markers, line breaks
inside paragraphs, curly vs. straight quotes, and "down- fall" style
hyphenation breaks from the epub. A "canon 1" source (tools/ingest.py) is
read with applyedits.source_paras, one paragraph per line, without pages.
Markdown headings and lines starting with '<!--' or '>' in the draft are
skipped.

The output is markdown. With --ids FILE (a JSON map, created if missing),
PD IDs are stable: an edit keeps its ID across runs, new edits get the next
free number, and an ID whose edit disappears is retired, never reused.
Without --ids, edits are numbered fresh on every run.
"""

import argparse
import difflib
import importlib.util
import json
import os
import re
import sys

ap = argparse.ArgumentParser()
ap.add_argument("source_dir")
ap.add_argument("draft")
ap.add_argument(
    "--from",
    dest="chapters",
    required=True,
    help='source chapters, comma-separated; "10:47-56" limits ch10 to paragraphs 47-56 '
    "(numbered as by applyedits.py --list)",
)
ap.add_argument("--ids", help="JSON file mapping edits to stable PD IDs")
ap.add_argument(
    "--min-block",
    type=int,
    default=4,
    help="shortest run of tokens that counts as reused (default 4)",
)
args = ap.parse_args()
spec = importlib.util.spec_from_file_location(
    "applyedits", os.path.join(os.path.dirname(os.path.abspath(__file__)), "applyedits.py")
)
ae = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ae)

PAGE = re.compile(r"\{p\.(\d+)[^}]*\}")
TOK = re.compile(r"\w+(?:['\u2019]\w+)*|[^\w\s]")
QUOTES = str.maketrans({"\u2018": "'", "\u2019": "'", "“": '"', "”": '"'})


def norm_tok(t):
    return t.translate(QUOTES)


def join_lines(lines):
    """Rebuild paragraphs from a source file: one per line, except where a
    line or page break split a paragraph mid-sentence."""
    paras, cur, page = [], None, None
    for raw in lines:
        line = raw.rstrip("\n")
        m = PAGE.fullmatch(line.strip())
        if m:
            page = int(m.group(1))
            continue
        if not line.strip() or re.match(r"## Chapter \d+\s*$", line) or line.startswith("====="):
            continue
        # The epub marks some signs, headlines and screen text as headings: keep them.
        text = re.sub(r"^## ", "", line.strip())
        if cur is not None:
            prev = cur[0]
            ends = bool(re.search(r'[.!?]["”\u2019\']?$|:$', prev.rstrip()))
            if not ends or text[:1].islower():
                cur[0] = prev + ("" if prev.endswith("—") else " ") + text
                cur[2].append((len(cur[0]) - len(text), page))
                continue
            paras.append(cur)
        cur = [text, page, [(0, page)]]
    if cur:
        paras.append(cur)
    return paras


def load_source(src_dir, chapters):
    """chapters: list of (chapter, first_para, last_para); None means open-ended.
    Paragraph numbers are the ones `applyedits.py --list N` prints."""
    toks, pages, where = [], [], []
    for ch, lo, hi in chapters:
        path = os.path.join(src_dir, f"ch{ch:02d}.txt")
        with open(path, encoding="utf-8") as f:
            lines = f.readlines()
        # Canon (tools/ingest.py) has no pages and needs no repairs: take applyedits' paragraphs.
        canon = lines[:1] == [ae.CANON + "\n"]
        paras = (
            [(t, None, [(0, None)]) for t in ae.source_paras(path)] if canon else join_lines(lines)
        )
        for k, (text, start_page, marks) in enumerate(paras, 1):
            if (lo and k < lo) or (hi and k > hi):
                continue
            if not canon:
                text = re.sub(r"(\w)- (\w)", r"\1\2", text)
            for m in TOK.finditer(text):
                p = start_page
                for off, pg in marks:
                    if m.start() >= off and pg is not None:
                        p = pg
                toks.append(m.group())
                pages.append(p)
                where.append(ch)
            toks.append("¶")
            pages.append(start_page)
            where.append(ch)
    return toks, pages, where


def draft_paras(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    out = []
    for block in re.split(r"\n\s*\n", text):
        lines = [
            s
            for s in block.split("\n")
            if s.strip() and not s.startswith("#") and not s.startswith(">")
        ]
        if lines:
            out.append(" ".join(s.strip() for s in lines))
    return out


def at(page, fmt=" p.%s"):
    return "" if page is None else fmt % page


def detok(ts):
    s = ""
    for t in ts:
        if t == "¶":
            s += " /"
        elif (
            not s
            or re.fullmatch(r"[.,;:!?)\]\u2019”—-]", t)
            or s.endswith(("—", "“", "\u2018", "(", "-"))
        ):
            s += t
        else:
            s += " " + t
    return s.strip()


def parse_from(spec):
    """ "8,9,10" or "10:47-56" or "10:47-" (paragraphs as in applyedits --list)."""
    out = []
    for part in spec.split(","):
        m = re.fullmatch(r"(\d+)(?::(\d*)-(\d*))?", part.strip())
        if not m:
            sys.exit(f"bad --from part: {part!r}")
        out.append(
            (
                int(m.group(1)),
                int(m.group(2)) if m.group(2) else None,
                int(m.group(3)) if m.group(3) else None,
            )
        )
    return out


chapters = parse_from(args.chapters)
stoks, spages, swhere = load_source(args.source_dir, chapters)
snorm = [norm_tok(t) for t in stoks]
m = re.search(r"ch(\d+)", os.path.basename(args.draft))
dch = int(m.group(1)) if m else 0


def nwords(ts):
    return sum(1 for t in ts if re.match(r"\w", t))


used = [False] * len(stoks)
paras = draft_paras(args.draft)
idmap = {}
if args.ids and os.path.exists(args.ids):
    with open(args.ids, encoding="utf-8") as f:
        idmap = json.load(f)
next_id = max([v for v in idmap.values()] + [0]) + 1
seen = set()


def new_id(key):
    """Stable ID for an edit. Identical edits in one run get #2, #3 suffixes."""
    global next_id, pd
    pd += 1
    if not args.ids:
        return pd
    k, n = key, 1
    while k in seen:
        n += 1
        k = f"{key}#{n:d}"
    seen.add(k)
    if k not in idmap:
        idmap[k] = next_id
        next_id += 1
    return idmap[k]


total = reused = 0
pd = 0
report = []  # strings, or ('op', ...) tuples resolved after the loop
counts = {}
for n, para in enumerate(paras, 1):
    dt = TOK.findall(para)
    dn = [norm_tok(t) for t in dt]
    sm = difflib.SequenceMatcher(None, snorm, dn, autojunk=False)
    mb = min(args.min_block, max(2, len(dn) // 2))
    blocks = [b for b in sm.get_matching_blocks() if b.size >= mb]
    got = sum(nwords(dn[b.b : b.b + b.size]) for b in blocks)
    for b in blocks:
        for i in range(b.a, b.a + b.size):
            used[i] = True
    nw = nwords(dt)
    total += nw
    reused += got
    share = got / nw if nw else 0
    if not blocks or share < 0.5:
        cls = "NEW"
        report.append(f"- **P{n:d} · NEW** · {nw:d} words, {round(100 * share):d}% from the book")
        report.append('  - "{}"'.format(para[:160] + ("…" if len(para) > 160 else "")))
        counts[cls] = counts.get(cls, 0) + 1
        continue
    a0 = blocks[0].a
    a1 = blocks[-1].a + blocks[-1].size
    # Widen to whole source paragraphs, so cuts at either end show up.
    while a0 > 0 and stoks[a0 - 1] != "¶":
        a0 -= 1
    while a1 < len(stoks) and stoks[a1] != "¶":
        a1 += 1
    span, spann = stoks[a0:a1], snorm[a0:a1]
    sm2 = difflib.SequenceMatcher(None, spann, dn, autojunk=False)
    ops = [o for o in sm2.get_opcodes() if o[0] != "equal"]
    ops = [o for o in ops if not (o[0] == "delete" and set(spann[o[1] : o[2]]) <= {"¶"})]
    # Typography only: quote marks added or dropped around kept text.
    ops = [
        o for o in ops if not (set(spann[o[1] : o[2]]) | set(dn[o[3] : o[4]])) <= {'"', "'", "¶"}
    ]
    p0, p1 = spages[a0], spages[a1 - 1]
    pg = at(p0) if p0 == p1 else f" p.{p0}\u2013{p1}"
    report.append(("para", n, nw, share, swhere[a0], pg, a0, span, dt, ops))

final = []
reported = [False] * len(stoks)
for entry in report:
    if isinstance(entry, str):
        final.append(entry)
        continue
    _, n, nw, share, ch, pg, a0, span, dt, ops = entry
    # A "cut" whose words another draft paragraph uses is a moved paragraph
    # break (epub repair), not a cut. Report only the unused runs, once.
    split = []
    for o in ops:
        if o[0] != "delete":
            split.append(o)
            continue
        i = o[1]
        while i < o[2]:
            if used[a0 + i] or reported[a0 + i] or stoks[a0 + i] == "¶":
                i += 1
                continue
            j = i
            while j < o[2] and not used[a0 + j] and not reported[a0 + j]:
                j += 1
            for k in range(i, j):
                reported[a0 + k] = True
            if any(re.match(r"\w", t) for t in span[i:j]):
                split.append(("delete", i, j, o[3], o[3]))
            i = j
    ops = split
    adds = [o for o in ops if o[0] != "delete"]
    cls = "VERBATIM" if not ops else ("CUT-ONLY" if not adds else "EDITED")
    counts[cls] = counts.get(cls, 0) + 1
    p1 = None
    final.append(
        f"- **P{n:d} · {cls}** · {nw:d} words, {round(100 * share):d}% from the book · "
        f"ch{ch:02d}{pg}"
    )
    for tag, i1, i2, j1, j2 in ops:
        old = detok(span[i1:i2])
        new = detok(dt[j1:j2])
        page = spages[a0 + min(i1, len(span) - 1)]
        eid = new_id(
            "{}|{}|{}".format(
                tag,
                " ".join(norm_tok(t) for t in span[i1:i2]),
                " ".join(norm_tok(t) for t in dt[j1:j2]),
            )
        )
        if tag == "delete":
            words = len([t for t in span[i1:i2] if re.match(r"\w", t)])
            shown = old if len(old) <= 200 else old[:90] + " … " + old[-90:]
            final.append(
                '  - PD-{:02d}.{:d} · CUT ({:d} words{}): "{}"'.format(
                    dch, eid, words, at(page, ", p.%s"), shown
                )
            )
        elif tag == "insert":
            final.append(f'  - PD-{dch:02d}.{eid:d} · ADD: "{new}"')
        else:
            final.append(
                '  - PD-{:02d}.{:d} · CHANGE{}: "{}" → "{}"'.format(
                    dch, eid, at(page, " (p.%s)"), old, new
                )
            )
report = final

# Book paragraphs the draft doesn't use at all.
left = []
i = 0
while i < len(stoks):
    j = i
    while j < len(stoks) and stoks[j] != "¶":
        j += 1
    if j > i and not any(used[i:j]) and not any(reported[i:j]):
        left.append((i, j))
    i = j + 1
for i, j in left:
    eid = new_id("para|" + " ".join(snorm[i:j]))
    text = detok(stoks[i:j])
    shown = text if len(text) <= 200 else text[:90] + " … " + text[-90:]
    report.append(
        f"  - PD-{dch:02d}.{eid:d} · CUT whole paragraph ({nwords(stoks[i:j]):d} words, "
        f'ch{swhere[i]:02d}{at(spages[i])}): "{shown}"'
    )
if left:
    k = len(report) - len(left)
    report.insert(k, "\n## Book paragraphs left out\n")

print(
    "# Side by side: {} against source ch{}\n".format(
        os.path.basename(args.draft),
        ", ch".join(
            f"{c:02d}" + (":{}-{}".format(lo or "", hi or "") if (lo or hi) else "")
            for c, lo, hi in chapters
        ),
    )
)
print(
    f"- Draft: {total:d} words in {len(paras):d} paragraphs. Verbatim from the book, in "
    f"order: {reused:d} words ({round(100 * reused / total) if total else 0:d}%)."
)
print(
    "- Paragraphs: "
    + ", ".join(f"{k} {counts.get(k, 0):d}" for k in ("VERBATIM", "CUT-ONLY", "EDITED", "NEW"))
    + "."
)
if args.ids:
    with open(args.ids, "w", encoding="utf-8") as f:
        json.dump(idmap, f, ensure_ascii=False, indent=0, sort_keys=True)
    live = sorted(idmap[k] for k in seen)
    retired = sorted(set(idmap.values()) - set(live))
    print(
        "- Edits: {:d}. IDs from {}{}.\n".format(
            pd,
            args.ids,
            (
                "; retired (edit undone or changed): "
                + ", ".join(f"PD-{dch:02d}.{r:d}" for r in retired)
            )
            if retired
            else "",
        )
    )
else:
    print(f"- Edits: {pd:d} (PD-{dch:02d}.1 to PD-{dch:02d}.{pd:d}).\n")
print("\n".join(report))
