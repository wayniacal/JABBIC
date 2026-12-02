#!/usr/bin/env python3
"""What the cover removed, measured. Reads only; prints markdown.

  python3 -I tools/metrics.py BOOK [--cover FILE] [--first "phrase"] > metrics.md

Cover: FILE, else BOOK/cover/*-cover.md, else built from BOOK/10-draft/chNN.md.
--first names the book's first event; the shape section counts the words before it.
Sections whose inputs a book lacks (the LB and DZ tables, beats, PR items) are left out.

Two kinds of measurement, kept apart:

  Label-based: the analysis files' own items (PR prose problems, ST strengths,
  beat tags, the lecture budget LB, dead zones DZ), checked against the cover.
  An item "survives" if its quoted text is still in the cover word for word.
  These depend on the LLM's labels, which the human reviewed but didn't write.

  Text-based: counts on the raw words of the book and the cover (repeated
  phrases, tics, ethnic tags, paragraph length). No labels involved.

The baseline for every survival rate is the share of the book's words that
survive verbatim anywhere in the cover. Cutting at random would keep that
share of everything.
"""

import collections
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import habits
import vocab


def opt(a, name):
    if name not in a:
        return None
    i = a.index(name)
    if i + 1 >= len(a):
        sys.exit(__doc__)
    v = a[i + 1]
    del a[i : i + 2]
    return v


args = sys.argv[1:]
COVER, FIRST = opt(args, "--cover"), opt(args, "--first")
if len(args) != 1:
    sys.exit(__doc__)
B = args[0]
VOC, errs = vocab.load(B)
if errs:
    sys.exit("\n".join("vocab: " + e for e in errs))
FOLD = str.maketrans(
    {"“": '"', "”": '"', "\u2018": "'", "\u2019": "'", "—": " - ", "\u2013": "-", "…": "..."}
)
WRE = re.compile(r"[a-z0-9]+(?:'[a-z]+)?")
SH = 5  # shingle length for "survives verbatim"


def norm(s):
    return re.sub(r"\s+", " ", s.translate(FOLD)).strip()


def W(s):
    return WRE.findall(s.lower())


def read(p, default=None):
    if default is not None and not os.path.exists(p):
        return default
    with open(p, encoding="utf-8") as f:
        return f.read()


def src_text(p):
    t = read(p)
    return t.split("\n", 1)[1] if t.startswith(habits.applyedits.CANON + "\n") else t


def pct(a, b):
    return f"{round(100 * a / b):d}%" if b else "n/a"


# --- texts -------------------------------------------------------------------
src = {
    int(re.search(r"ch(\d+)", f).group(1)): src_text(f)
    for f in sorted(glob.glob(B + "/work/source/ch*.txt"))
}
if not src:
    sys.exit(f"{B}: no work/source/ch*.txt")
MARK = re.compile(r"\{p\.(\d+)[^}]*\}")
if not COVER:
    COVER = next(
        (
            f
            for f in sorted(glob.glob(B + "/cover/*-cover.md"))
            if "prompt" not in os.path.basename(f)
        ),
        None,
    )
cover_raw = read(COVER) if COVER else habits.draft_text(B)
cover_txt = re.sub(r"^#.*$", "", cover_raw, flags=re.M)
cover = norm(cover_txt)
book = norm(MARK.sub(" ", "\n\n".join(src[k] for k in sorted(src))))
cw = W(cover)
cshing = {tuple(cw[i : i + SH]) for i in range(len(cw) - SH + 1)}


def kept_words(text):
    """(words in text, words of it that sit inside a 5-word run found in the cover)."""
    w = W(text)
    hit = [False] * len(w)
    for i in range(len(w) - SH + 1):
        if tuple(w[i : i + SH]) in cshing:
            for j in range(i, i + SH):
                hit[j] = True
    return len(w), sum(hit)


bw_n, bw_k = kept_words(book)
BASE = bw_k / bw_n


def pages(ch, a, b):
    """Text of book chapter ch from page a through page b."""
    t = src[ch]
    out, cur = [], None
    pos = 0
    for m in MARK.finditer(t):
        if cur is not None and a <= cur <= b:
            out.append(t[pos : m.start()])
        cur, pos = int(m.group(1)), m.end()
    if cur is not None and a <= cur <= b:
        out.append(t[pos:])
    return " ".join(out)


def page_kept(ch, a, b):
    t = pages(ch, a, b)
    return kept_words(MARK.sub(" ", t))


# Canon from ingest.py has no page markers: there LB and DZ ranges are paragraphs,
# numbered as applyedits.py --list numbers them (P1 is the chapter heading).
PAGED = any(MARK.search(t) for t in src.values())
SPAN = re.compile(r"Ch ?(\d+)|(p\.|¶|P)?~?(\d+)(?: ?[\u2013-] ?(?:p\.|¶|P)?~?(\d+))?")


def spans(s, ch=None, bare=False):
    """[(chapter, first, last)] in s: "Ch6 p.53\u201362 + Ch7 p.63", "Ch19 P2\u2013P18 + P23",
    "Ch9 ¶28 and ¶42". A number needs a p., ¶ or P mark unless bare (an LB table's own
    column, "219, 226"); "Ch N" sets the chapter for what follows."""
    out = []
    for m in SPAN.finditer(s):
        if m.group(1):
            ch = int(m.group(1))
        elif ch is not None and (bare or m.group(2)):
            a = int(m.group(3))
            out.append((ch, a, int(m.group(4) or a)))
    return out


def span_kept(sp):
    n = k = 0
    for ch, a, b in sp:
        if PAGED:
            x = page_kept(ch, min(a, b), max(a, b))
        else:
            x = kept_words(" ".join(src[ch].split("\n")[i] for i in para_lines(ch)[a - 1 : b]))
        n += x[0]
        k += x[1]
    return n, k


def para_lines(ch):
    """Line indexes of chapter ch's paragraphs in canon (one paragraph per non-blank line)."""
    return [i for i, x in enumerate(src[ch].split("\n")) if x.strip()]


low = read(B + "/03-low-level.md", "")
out = []
p = out.append
p("# What the cover removed (generated by tools/metrics.py; do not edit)")
p("")
p(
    f"Baseline: {bw_k:d} of the book's {bw_n:d} words survive verbatim in the cover "
    f"({pct(bw_k, bw_n)}), counting a word as kept when it sits inside a 5-word run found "
    f"in the cover. Cutting at random would keep about that share of everything below."
)
p("")

# --- 1. flagged problems and strengths --------------------------------------
ITEM = re.compile(r"^- \*\*((PR|ST)-(\d+)\.(\d+))\*\* (?:((?:p\.|¶)\S+) )?(.*)$", re.M)


def quotes(rest):
    return [
        q for q in re.findall(r'"([^"]{8,})"', rest.translate(FOLD)) if norm(q).strip(". ,") in book
    ]


def fate(q):
    q = norm(q).strip(". ,")
    if q in cover:
        return "kept"
    w = q.split()
    if any(" ".join(w[i : i + 5]) in cover for i in range(max(1, len(w) - 4))):
        return "partly"
    return "gone"


items = []
for m in ITEM.finditer(low):
    rest = m.group(6)
    t = re.match(r"([A-Z][A-Z -]*?[A-Z])(?: \(([^)]*)\))? —", rest)
    q = quotes(rest)
    typ, sub = (t.group(1), t.group(2) or "") if t else ("", "")
    r = vocab.resolve_type(VOC, typ) if typ else None
    if r:  # legacy names group under the core type; keep a declared subtype
        typ, sub = r[0], r[1] or (sub if sub in VOC["type"][r[0]].get("subtypes", []) else "")
    else:
        sub = ""
    items.append(
        dict(
            id=m.group(1),
            kind=m.group(2),
            type=typ,
            sub=sub,
            note=rest,
            quote=q[0] if q else None,
            fate=fate(q[0]) if q else None,
        )
    )
for kind, name in (("PR", "prose problems"), ("ST", "strengths")):
    if not any(x["kind"] == kind for x in items):
        continue
    it = [x for x in items if x["kind"] == kind and x["fate"]]
    c = collections.Counter(x["fate"] for x in it)
    p(f"## {kind}: flagged {name}" if kind == "PR" else "## ST: flagged strengths")
    p("")
    p(
        "- {:d} flagged; {:d} have a quote that can be checked. Kept word for word: {:d} "
        "({}). Partly kept: {:d}. Gone: {:d} ({}).".format(
            sum(1 for x in items if x["kind"] == kind),
            len(it),
            c["kept"],
            pct(c["kept"], len(it)),
            c["partly"],
            c["gone"],
            pct(c["gone"], len(it)),
        )
    )
    if kind == "PR":
        p("- By type, legacy names grouped under the vocabulary's types (kept / partly / gone):")
        byt = collections.defaultdict(collections.Counter)
        bys = collections.defaultdict(collections.Counter)
        for x in it:
            byt[x["type"] or "(untyped)"][x["fate"]] += 1
            if x["sub"]:
                bys[x["type"] + ":" + x["sub"]][x["fate"]] += 1
        for t, v in sorted(byt.items(), key=lambda kv: -sum(kv[1].values())):
            p(
                "  - {}: {:d} / {:d} / {:d} ({} gone)".format(
                    t, v["kept"], v["partly"], v["gone"], pct(v["gone"], sum(v.values()))
                )
            )
            for s, w in sorted(
                ((s, w) for s, w in bys.items() if s.split(":")[0] == t),
                key=lambda kv: -sum(kv[1].values()),
            ):
                p("    - {}: {:d} / {:d} / {:d}".format(s, w["kept"], w["partly"], w["gone"]))
    p("")

# --- 2. TONE, by kind --------------------------------------------------------
KINDS = [
    ("ethnic or racial tags", r"ethnic|racial|racializ|Aryan|Semitic|Oriental|Calcutta"),
    # Both conditions: about the teenagers AND sexual. PR-07.5 (the bookstore's sign)
    # is "other leering".
    (
        "sexualizing the teenage characters",
        r"(?=.*(minor|(?-i:teen)|17-year|girl Elliot|Elliot\'s "
        r"age|virginity))(?=.*(breast|leer|ogl|sexuali|brothel|bordello|fuck|proposition|fetish|streetwalker|virgin|development))",
    ),
    ("other leering", r"leering|male gaze|attractive|sex-club|striptease"),
    ("the teenagers drinking or moving in together", r"17-year-old drinking|two teens move in"),
    ("in-jokes and name-drops", r"in-joke|self-insert|roll call|insiders"),
    ("dated tech and anachronisms", r"anachron|dated tech|1979|retro-tech|1999"),
    ("gun fetish", r"gun fetish"),
]
# KINDS and REP group Alongside Night's free-text notes (before 0.5). New books record
# TYPE:subtype and need neither.
tone = [x for x in items if x["kind"] == "PR" and x["type"] == "TONE"]
if tone:
    p("## TONE problems, by kind")
    p("")
    p(
        "Sorted by the analysis note on each item; an item counts in the first kind it "
        "matches. Items about the teenage characters are counted only, never quoted."
    )
    p("")
seen = set()
for label, rx in KINDS if tone else ():
    xs = [
        x
        for x in items
        if x["kind"] == "PR"
        and x["type"] == "TONE"
        and x["id"] not in seen
        and re.search(rx, x["note"], re.I)
    ]
    seen |= {x["id"] for x in xs}
    c = collections.Counter(x["fate"] or "no quote" for x in xs)
    p(
        "- {}: {:d} flagged; gone {:d}, partly {:d}, kept {:d}{}.".format(
            label,
            len(xs),
            c["gone"],
            c["partly"],
            c["kept"],
            ", no checkable quote {:d}".format(c["no quote"]) if c["no quote"] else "",
        )
    )
    if label != "sexualizing the teenage characters":
        for x in xs:
            p('  - {} {}: "{}"'.format(x["id"], x["fate"] or "?", norm(x["quote"] or "")[:90]))
if tone:
    p("")

# --- 3. lectures and dead zones, by printed page or paragraph ---------------
pace = read(B + "/06-pacing-map.md", "")
LB = list(
    re.finditer(
        r"^\| (LB-\d+) \| (\d+) \| ([^|]+?) \| ([\d,]+) \| ([^|]+) \| ([^|]+) \|",
        pace,
        re.M,
    )
)
DZ = list(re.finditer(r"^\| (DZ-\d+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|", pace, re.M))
# The list form: "- LB-4 Ch5 ¶29\u2013¶38, about 440 words: what it is".
LIST = {
    k: list(re.finditer(rf"^- \*{{0,2}}({k}-\d+)\*{{0,2}} (Ch ?\d[^:\n]*): (.*)$", pace, re.M))
    for k in ("LB", "DZ")
}
unit = "printed page" if PAGED else "paragraph"
if LB or DZ or LIST["LB"] or LIST["DZ"]:
    p(f"## Lectures and dead zones, by {unit}")
    p("")
    p(
        "Words on the listed pages of the book, and how many survive verbatim. The pages "
        "also hold some non-lecture text, so this is approximate."
        if PAGED
        else "Words in the listed paragraphs of the book, and how many survive verbatim."
    )
    p("")
tot = [0, 0]
if LB or LIST["LB"]:
    p("- Lecture budget (LB):")
for m in LB:
    ch = int(m.group(2))
    n, k = span_kept(spans(m.group(3), ch, bare=True))
    tot[0] += n
    tot[1] += k
    p(
        "  - {}, book Ch{:d} {}{}, {}: {:d} words {}, {:d} survive ({}). Analysis said: {}.".format(
            m.group(1),
            ch,
            "p." if PAGED else "",
            m.group(3).strip(),
            m.group(5).strip(),
            n,
            "on the pages" if PAGED else "in the paragraphs",
            k,
            pct(k, n),
            m.group(6).strip().replace("**", ""),
        )
    )
for m in LIST["LB"]:
    n, k = span_kept(spans(m.group(2)))
    tot[0] += n
    tot[1] += k
    p(
        f"  - {m.group(1)}, {m.group(2).strip()} ({m.group(3).strip()}): {n:d} words, "
        f"{k:d} survive ({pct(k, n)})."
    )
if LB or LIST["LB"]:
    p(
        f"  - All lecture {'pages' if PAGED else 'paragraphs'}: {tot[0]:d} words, "
        f"{tot[1]:d} survive ({pct(tot[1], tot[0])})."
    )
dz = [0, 0]
if DZ or LIST["DZ"]:
    p("- Dead zones (DZ):")
for m, where, what in [(m, m.group(2), m.group(4)) for m in DZ] + [
    (m, m.group(2), m.group(3)) for m in LIST["DZ"]
]:
    n, k = span_kept(spans(where))
    dz[0] += n
    dz[1] += k
    p(
        f"  - {m.group(1)}, {where.strip()} ({what.strip()}): {n:d} words, {k:d} "
        f"survive ({pct(k, n)})."
    )
if DZ or LIST["DZ"]:
    p(f"  - All dead zones: {dz[0]:d} words, {dz[1]:d} survive ({pct(dz[1], dz[0])}).")
if LB or DZ or LIST["LB"] or LIST["DZ"]:
    p("")

# --- 4. beats by tag, against the chapter specs' cut lists ------------------
cut, cutlists = set(), 0
for f in glob.glob(B + "/09-spec/ch*.md"):
    s = read(f)
    sec = re.search(r"^## Cut from the book\n(.*?)(?=^## |\Z)", s, re.M | re.S)
    if not sec:
        continue
    cutlists += 1
    for line in sec.group(1).splitlines():
        head = line.split(":")[0]
        for a, b in re.findall(r"(\d{2}\.\d+)(?:[\u2013-](\d{2}\.\d+|\d+))?", head):
            ch, i = a.split(".")
            j = b.split(".")[-1] if b else i
            for k in range(int(i), int(j) + 1):
                cut.add(f"{ch}.{k:d}")
beats = re.findall(r"^- (\d{2}\.\d+) (?:p\.|¶)\S+ \[([A-Z/ -]+)\]", low, re.M)
if beats:
    p("## Beats, by tag (from the chapter specs' cut lists)")
    p("")
    if cutlists:
        p(
            f"{len(beats):d} beats in the reading notes; "
            f"{sum(1 for b, _ in beats if b in cut):d} are on a spec's cut list (some of those "
            f'are "cut down to a line", so this counts planned cuts, not exact words).'
        )
    else:
        p(
            f"{len(beats):d} beats in the reading notes; no spec records cuts (no "
            '"## Cut from the book" section in `09-spec/ch*.md`), so none is counted as cut.'
        )
    p("")
bt = collections.defaultdict(lambda: [0, 0])
for b, tags in beats:
    for t in {x.strip() for x in tags.split("/")}:
        bt[t][0] += 1
        bt[t][1] += b in cut
for t, (n, c) in sorted(bt.items(), key=lambda kv: -kv[1][0]):
    p(f"- {t}: {n:d} beats, {c:d} cut ({pct(c, n)})." if cutlists else f"- {t}: {n:d} beats.")
if beats:
    p("")

# --- 5. repetition -----------------------------------------------------------
p("## Repetition")
p("")
REP = [
    ("the same name twice in a sentence or two", r"names? twice|the name twice"),
    (
        "a word or phrase echoed close by",
        r'"[^"]+" (twice|again)|twice in (?:\w+ )?(?:lines|sentences)|\btwice in a '
        r"row|\bnot twice\b",
    ),
    (
        "a sentence that says it again",
        r"says it twice|repeats|said again|said twice|the next sentence",
    ),
    ("a beat or detail that recurs", r"\(the [^)]* again\)|\bagain\)|recap"),
]
ops = []
for f in sorted(glob.glob(B + "/10-draft/ch*.edits")):
    for line in read(f).splitlines():
        if "   #" in line and re.match(r"\s*(cut|swap)", line):
            ops.append((os.path.basename(f)[2:4], line, line.split("   #", 1)[1]))
        elif re.match(r"# .*left out", line):  # whole paragraphs cut, reason on the comment line
            ops.append((os.path.basename(f)[2:4], line, line))
if glob.glob(B + "/10-draft/ch*.edits"):
    p("- Fixes in the edit scripts whose reason names a repetition:")
    total = 0
    for label, rx in REP:
        xs = [o for o in ops if re.search(rx, o[2], re.I)]
        total += len(xs)
        p(f"  - {label}: {len(xs):d}")
    p(
        "  - In all: {:d}. (The analysis labelled only {:d} problems REPETITION; the rest "
        "were caught line by line in drafting and review.)".format(
            total, sum(1 for x in items if x["type"] == "REPETITION")
        )
    )
bw = W(book)


def grams(w, n):
    return collections.Counter(tuple(w[i : i + n]) for i in range(len(w) - n + 1))


STOP = set(
    [
        "the",
        "a",
        "an",
        "of",
        "to",
        "and",
        "in",
        "he",
        "she",
        "it",
        "was",
        "his",
        "her",
        "that",
        "i",
        "you",
        "on",
        "at",
        "for",
        "with",
        "as",
        "is",
        "had",
        "be",
        "but",
        "not",
        "they",
        "him",
        "this",
        "from",
        "by",
    ]
)
p("- The book's most repeated phrases (4 words, at least 5 times), book → cover:")
gb, gc = grams(bw, 4), grams(cw, 4)
for g, c in gb.most_common():
    if c < 5:
        break
    if sum(x in STOP for x in g) <= 2:
        p('  - "{}": {:d} → {:d}'.format(" ".join(g), c, gc[g]))
p("")

# --- 6. text scans -----------------------------------------------------------
p("## Text scans, book → cover (count, and per 10,000 words)")
p("")
p(
    f"The cover is {len(cw):d} words against the book's {len(bw):d}. A count that falls "
    f"faster than that was cut on purpose; a rate that stays flat or rises was not touched."
)
p("")
for hname, h in sorted(VOC["habit"].items(), key=lambda kv: (kv[1]["origin"] != "core", kv[0])):
    a, c = len(h["re"].findall(book)), len(h["re"].findall(cover))
    if not a and not c:
        continue
    label = h.get("label", hname) + ("" if h["origin"] == "core" else " (book)")
    p(f"- {label}: {a:d} → {c:d} ({a / len(bw) * 1e4:.1f} → {c / len(cw) * 1e4:.1f} per 10k)")
p("")

# --- 6b. habits, kept text against new text --------------------------------
bp = habits.source_paras(B)
hc = habits.classify(habits.Source(bp), habits.cover_paras(cover_raw))
hg = {"source": bp}
for k in ("kept", "mixed", "new"):
    hg[k] = [x["text"] for x in hc if x["cls"] == k]
p("## Habits: kept text against new text (per 10,000 words)")
p("")
p(
    "From tools/habits.py. A cover paragraph is kept when 90% or more of its words sit "
    "inside a 5-word run found in the book, new at 10% or less, mixed between: {}. Two "
    "writers with opposite habits show up as opposite rates. Habits marked (narration) "
    "count outside quoted speech, per 10,000 words of narration.".format(
        ", ".join(
            "{} {:d} words".format(k, sum(x["words"] for x in hc if x["cls"] == k))
            for k in ("kept", "mixed", "new")
        )
    )
)
p("")
for k, row in habits.ledger(VOC, hg).items():
    h = VOC["habit"][k]
    p(
        "- {}{}: {}".format(
            h["label"],
            " (narration)" if h.get("scope") == "narration" else "",
            ", ".join(f"{g} {a / b * 1e4 if b else 0:.1f}" for g, (a, b) in row.items()),
        )
    )
p("")

# --- 7. shape -----------------------------------------------------------------
cp = [x for x in re.split(r"\n\s*\n", cover_txt) if x.strip()]


def para_stats(ps):
    L = sorted(len(W(x)) for x in ps)
    return len(ps), sum(1 for x in L if x >= 200), sum(1 for x in L if x >= 300), L[-1]


def sent_len(t):
    s = [x for x in re.split(r'(?<=[.!?])["\']?\s+', t) if W(x)]
    return sum(len(W(x)) for x in s) / len(s)


a, c = para_stats(bp), para_stats(cp)
p("## Shape")
p("")
p(f"- Chapters: {len(src):d} → {len({ch for ch, _ in habits.cover_paras(cover_raw)} - {0}):d}.")
p(
    f"- Paragraphs: {a[0]:d} → {c[0]:d}. Of 200 words or more: {a[1]:d} → {c[1]:d}. Of 300 "
    f"or more: {a[2]:d} → {c[2]:d}. Longest: {a[3]:d} → {c[3]:d} words."
)
p(f"- Average sentence: {sent_len(book):.1f} → {sent_len(cover):.1f} words.")
if FIRST:
    f = norm(FIRST)
    i, j = book.find(f), cover.find(f)
    p(
        '- Words before "{}" (the first thing that happens): {} → {}.'.format(
            f,
            len(W(book[:i])) if i >= 0 else "not found",
            len(W(cover[:j])) if j >= 0 else "not found",
        )
    )
print("\n".join(out))
