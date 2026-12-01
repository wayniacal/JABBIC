#!/usr/bin/env python3
"""Habit ledger and seam detector. Reads only; prints markdown.

  python3 -I tools/habits.py BOOK [--cover FILE] [--top N]

Source: BOOK/work/source/ch*.txt. Cover: FILE, else BOOK/10-draft/chNN.md.
A cover paragraph is kept, new or mixed by the share of its words that sit
inside a 5-word run found in the source: kept >= 90%, new <= 10%.

The ledger counts every habit in spec/vocab.toml and BOOK/vocab.toml per
10,000 words. A habit with scope "narration" counts outside “quoted speech”
and verse (a paragraph set in *italics*) only, per 10,000 words of narration.

The seam detector scores each new or mixed paragraph of 10+ words: per-word
rates of a few habits plus mean sentence length, each z-scored against the
kept paragraphs of 10+ words, summed as |z|.
"""

import glob
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import applyedits
import vocab

FOLD = str.maketrans(
    {"“": '"', "”": '"', "\u2018": "'", "\u2019": "'", "—": " - ", "\u2013": "-", "…": "..."}
)
WRE = re.compile(r"[a-z0-9]+(?:'[a-z]+)?")
SH = 5
KEPT, NEW = 0.9, 0.1
MIN_WORDS = 10  # 25 missed the clipped voice, which writes short paragraphs (0.5 experiment)
FEATURES = ("contraction-narration", "ly-adverb", "short-sentence", "withholding", "said-bookism")
QUOTE = re.compile(r"“[^”]*(?:”|$)")
VERSE = re.compile(r"\*[^*]+\*")
SENT = re.compile(r'(?<=[.!?…])[”\u2019"\']?\s+')


def words(s):
    return WRE.findall(s.translate(FOLD).lower())


def narration(s):
    """s without quoted speech; empty for verse, a paragraph set in italics (*...*)."""
    return "" if VERSE.fullmatch(s.strip()) else QUOTE.sub(" ", s)


def sentences(s):
    return [x for x in SENT.split(s) if words(x)]


def source_paras(book):
    fs = sorted(glob.glob(os.path.join(book, "work", "source", "ch*.txt")))
    if not fs:
        sys.exit(f"{book}: no work/source/ch*.txt")
    return [p for f in fs for p in applyedits.source_paras(f)]


def draft_text(book):
    fs = sorted(
        f
        for f in glob.glob(os.path.join(book, "10-draft", "ch*.md"))
        if re.fullmatch(r"ch\d+\.md", os.path.basename(f))
    )
    if not fs:
        sys.exit(f"{book}: no 10-draft/chNN.md")
    out = []
    for f in fs:
        with open(f, encoding="utf-8") as fh:
            out.append(fh.read())
    return "\n\n".join(out)


def cover_paras(text):
    """[(chapter, paragraph)]. A heading with a number ("## Chapter 12", "# Ch 12 · x")
    sets the chapter."""
    out, ch = [], 0
    for block in re.split(r"\n\s*\n", text):
        lines = []
        for line in block.splitlines():
            if line.startswith("#"):
                m = re.search(r"\b(?:Chapter|Ch)\.?\s*(\d+)", line)
                if m:
                    ch = int(m.group(1))
            elif line.strip():
                lines.append(line.strip())
        if lines:
            out.append((ch, " ".join(lines)))
    return out


class Source:
    def __init__(self, paras):
        self.w = [x for p in paras for x in words(p)]
        self.shing = {tuple(self.w[i : i + SH]) for i in range(len(self.w) - SH + 1)}
        self.joined = " {} ".format(" ".join(self.w))

    def share(self, p):
        """(words, words inside a 5-word run found in the source)."""
        w = words(p)
        if len(w) < SH:  # too short for a shingle: kept if it occurs whole
            return len(w), len(w) if w and " {} ".format(" ".join(w)) in self.joined else 0
        hit = [False] * len(w)
        for i in range(len(w) - SH + 1):
            if tuple(w[i : i + SH]) in self.shing:
                hit[i : i + SH] = [True] * SH
        return len(w), sum(hit)


def classify(src, paras):
    """[dict(ch, text, cls, words)] for each cover paragraph with words."""
    out = []
    for ch, p in paras:
        n, k = src.share(p)
        if n:
            out.append(
                dict(
                    ch=ch,
                    text=p,
                    words=n,
                    cls="kept" if k >= KEPT * n else "new" if k <= NEW * n else "mixed",
                )
            )
    return out


def count(h, p):
    """(hits, words counted against) for habit h in paragraph p."""
    if h.get("scope") == "narration":
        p = narration(p)
    return len(h["re"].findall(p)), len(words(p))


def ledger(voc, groups):
    """{habit: {group: (hits, words)}} for groups {name: [paragraph text]}."""
    out = {}
    for k, h in voc["habit"].items():
        if h["re"] is None:
            continue
        out[k] = {}
        for g, ps in groups.items():
            a = b = 0
            for p in ps:
                x, y = count(h, p)
                a += x
                b += y
            out[k][g] = (a, b)
    return out


def features(voc, p):
    # Rates per word of the whole paragraph: per narration word, a speech with a
    # five-word tag scored z = +77 on Alongside Night.
    f, n = {}, len(words(p))
    for k in FEATURES:
        if k in voc["habit"] and voc["habit"][k]["re"] is not None:
            f[k] = count(voc["habit"][k], p)[0] / n
    s = sentences(p)
    f["sentence-length"] = sum(len(words(x)) for x in s) / len(s) if s else 0.0
    return f


def seams(voc, cls, top):
    """Top new/mixed paragraphs by total |z| against kept ones: [(score, para, [(feature, z)])]."""
    base = [features(voc, x["text"]) for x in cls if x["cls"] == "kept" and x["words"] >= MIN_WORDS]
    if len(base) < 2:
        return []
    stat = {}
    for k in base[0]:
        v = [f[k] for f in base]
        m = sum(v) / len(v)
        sd = math.sqrt(sum((x - m) ** 2 for x in v) / len(v))
        if sd > 0:
            stat[k] = (m, sd)
    out = []
    for x in cls:
        if x["cls"] == "kept" or x["words"] < MIN_WORDS:
            continue
        f = features(voc, x["text"])
        z = sorted(
            ((k, (f[k] - m) / sd) for k, (m, sd) in stat.items()), key=lambda kz: -abs(kz[1])
        )
        out.append((sum(abs(v) for _, v in z), x, z))
    out.sort(key=lambda t: -t[0])
    return out[:top]


def load_cover(book, cover):
    if cover:
        with open(cover, encoding="utf-8") as f:
            return f.read()
    return draft_text(book)


def report(book, cover=None, top=30):
    voc, errs = vocab.load(book)
    if errs:
        sys.exit("\n".join("vocab: " + e for e in errs))
    sp = source_paras(book)
    src = Source(sp)
    cls = classify(src, cover_paras(load_cover(book, cover)))
    groups = {"source": sp}
    for c in ("kept", "mixed", "new"):
        groups[c] = [x["text"] for x in cls if x["cls"] == c]
    out = [
        "# Habits and seams (generated by tools/habits.py; do not edit)",
        "",
        "Cover: {}. A paragraph is kept when 90% or more of its words sit inside a 5-word "
        "run found in the source, new at 10% or less, mixed between.".format(
            cover or os.path.join(book, "10-draft")
        ),
        "",
    ]
    for c in ("kept", "mixed", "new"):
        xs = [x for x in cls if x["cls"] == c]
        out.append(
            "- {}: {:d} paragraphs, {:d} words".format(c, len(xs), sum(x["words"] for x in xs))
        )
    out += [
        "",
        "## Ledger (per 10,000 words; narration-only habits per 10,000 words of narration)",
        "",
        "| habit | origin | source | kept | mixed | new |",
        "|---|---|---:|---:|---:|---:|",
    ]
    for k, row in ledger(voc, groups).items():
        h = voc["habit"][k]
        out.append(
            "| {}{} | {} | {} |".format(
                k,
                " (narration)" if h.get("scope") == "narration" else "",
                h["origin"],
                " | ".join(f"{a / b * 1e4 if b else 0:.1f}" for a, b in row.values()),
            )
        )
    out += [
        "",
        "## Seams: new and mixed paragraphs least like the kept text",
        "",
        "Features: {}, and mean sentence length. Each is z-scored against the kept "
        "paragraphs of {:d}+ words; the score is the sum of |z|. Drivers are features with "
        "|z| >= 1.".format(", ".join(FEATURES), MIN_WORDS),
        "",
    ]
    for i, (s, x, z) in enumerate(seams(voc, cls, top), 1):
        drv = ", ".join(f"{k} {v:+.1f}" for k, v in z if abs(v) >= 1) or "none above 1"
        out.append(
            '{:d}. Ch{:d} {} {:.1f}: "{}…" ({})'.format(
                i, x["ch"], x["cls"], s, " ".join(x["text"].split()[:15]), drv
            )
        )
    return "\n".join(out) + "\n"


def main():
    a = sys.argv[1:]
    cover, top = None, 30
    if "--cover" in a:
        i = a.index("--cover")
        cover = a[i + 1]
        del a[i : i + 2]
    if "--top" in a:
        i = a.index("--top")
        top = int(a[i + 1])
        del a[i : i + 2]
    if len(a) != 1:
        sys.exit(__doc__)
    sys.stdout.write(report(a[0], cover, top))


if __name__ == "__main__":
    main()
