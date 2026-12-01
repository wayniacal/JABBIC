#!/usr/bin/env python3
"""A copyeditor's word list from the cover, for the style sheet. Reads only; prints markdown.

  python3 -I tools/wordlist.py BOOK [--cover FILE]

Cover: FILE, else BOOK/10-draft/chNN.md. Source: BOOK/work/source.

- Names: runs of capitalized words, counted where they are not the first word
  of a sentence or of a quotation (a run of two or more that starts a sentence
  keeps its first word only if that word is capitalized mid-sentence elsewhere).
  All-capitals runs (signs, headlines) are left out.
- Coinages: hyphenated, camel-case and all-capitals terms (acronyms: no
  lowercase twin in the cover), split into those
  the source also has and those new in the cover.
- Inconsistencies: one term with different capitals, hyphens or spacing,
  and numbers written both as digits and as words.
"""

import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import habits

TOK = re.compile(r"[A-Za-z0-9]+(?:[-\u2019'][A-Za-z0-9]+)*")
LINK = {"of", "the", "for", "a", "de", "la", "du", "del", "des", "le", "von", "van", "y"}
ONES = [
    "zero",
    "one",
    "two",
    "three",
    "four",
    "five",
    "six",
    "seven",
    "eight",
    "nine",
    "ten",
    "eleven",
    "twelve",
    "thirteen",
    "fourteen",
    "fifteen",
    "sixteen",
    "seventeen",
    "eighteen",
    "nineteen",
]
TENS = ["twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
MULT = {"hundred": 100, "thousand": 1000, "million": 10**6}
DIGITS = re.compile(r"(?<![\w.,:-])(\d{1,3}(?:,\d{3})+|\d+)(?![\w,:]|\.\d)")


def tokens(p):
    """[(token, gap before it, is_start)]: is_start for the first word of a sentence,
    a quotation, or what follows a closing quote, a colon or a dash ("Feb. 20—The")."""
    out, pos = [], 0
    for m in TOK.finditer(p):
        gap = p[pos : m.start()]
        start = not out or bool(re.search(r'[.!?…“”"\u2018:]|—$', gap))
        out.append((m.group(), gap, start))
        pos = m.end()
    return out


def cap(t):
    return t[0].isupper() and not re.fullmatch(r"I(['\u2019]\w+)?", t)


def bare(t):
    return re.sub(r"['\u2019]s$", "", t)


def names(paras):
    mid = {bare(t) for p in paras for t, _, s in tokens(p) if not s and cap(t)}
    c = collections.Counter()
    for p in paras:
        tk = tokens(p)
        i = 0
        while i < len(tk):
            t, _, s = tk[i]
            if not cap(t) or (
                s
                and bare(t) not in mid
                and not (i + 1 < len(tk) and cap(tk[i + 1][0]) and tk[i + 1][1] == " ")
            ):
                i += 1
                continue
            run, j = [t], i + 1
            while j < len(tk) and tk[j][1] in (" ", "\u00a0") and not tk[j][2]:
                if cap(tk[j][0]) or (
                    tk[j][0] in LINK
                    and j + 1 < len(tk)
                    and cap(tk[j + 1][0])
                    and tk[j + 1][1] == " "
                ):
                    run.append(tk[j][0])
                    j += 1
                else:
                    break
            if s and (
                len(run) == 1 or bare(t) not in mid
            ):  # "The Times" at a sentence start: drop "The"
                run = run[1:]
            if run and not shout(" ".join(run)):  # all-capitals signs and headlines left out
                run[-1] = bare(run[-1])
                c[" ".join(run)] += 1
            i = j
    return c


def shout(t):
    return not re.search(r"[a-z]", t)


class Counts:
    """Counts of n-token runs anywhere in some paragraphs, built once per n."""

    def __init__(self, paras, starts=True):
        self.tk, self.starts, self.c = [tokens(p) for p in paras], starts, {}

    def __getitem__(self, ph):
        n = len(ph.split())
        if n not in self.c:
            self.c[n] = collections.Counter()
            for tk in self.tk:
                for i in range(len(tk) - n + 1):
                    if (tk[i][2] and not self.starts) or any(
                        tk[k][1] != " " or tk[k][2] for k in range(i + 1, i + n)
                    ):
                        continue
                    self.c[n][
                        " ".join(
                            bare(x[0]) if k == n - 1 else x[0] for k, x in enumerate(tk[i : i + n])
                        )
                    ] += 1
        return self.c[n][ph]

    def grams(self, n):
        self["x " * (n - 1) + "x"]
        return self.c[n]


def coinages(paras):
    c = collections.Counter()
    for p in paras:
        for t, _, _ in tokens(p):
            t = bare(t)
            if (
                ("-" in t and not all(x.lower() in ONES + TENS for x in t.split("-")))
                or re.search(r"[a-z][A-Z]", t)
                or re.fullmatch(r"[A-Z]{2,}", t)
            ):
                c[t] += 1
    low = {t for p in paras for t, _, _ in tokens(p) if not shout(t)}
    # an all-capitals word that is also a plain word ("ACCEPTED" on a sign) is not an acronym
    return collections.Counter(
        {t: k for t, k in c.items() if not (shout(t) and any(x.lower() == t.lower() for x in low))}
    )


def case_variants(nm, mid):
    """Groups of one name in different capitals, mid-sentence, all-capitals signs left out."""
    out = {}
    for name in nm:
        if shout(name) or name.lower() in out:
            continue
        forms = collections.Counter()
        for g, k in mid.grams(len(name.split())).items():
            if g.lower() == name.lower() and not shout(g):
                forms[g] += k
        if len(forms) > 1:
            out[name.lower()] = forms
    return out.values()


def spacing_variants(paras, mid):
    one = collections.Counter(bare(t).lower() for p in paras for t, _, _ in tokens(p))
    low = {}
    for n in (2, 3, 4):
        low[n] = collections.Counter()
        for g, k in mid.grams(n).items():
            low[n][g.lower()] += k
    out = {}
    for t in [t for t in one if "-" in t]:
        parts = t.split("-")
        forms = {t: one[t]}
        if len(parts) in low and low[len(parts)][" ".join(parts)]:
            forms[" ".join(parts)] = low[len(parts)][" ".join(parts)]
        if one["".join(parts)]:
            forms["".join(parts)] = one["".join(parts)]
        if len(forms) > 1:
            out["".join(parts)] = forms
    for g, v in low[2].items():
        a, b = g.split()
        if (
            len(a) >= 3
            and len(b) >= 3
            and one[a + b]
            and a + b not in out
            and not re.search("['\u2019]", g)
        ):
            out[a + b] = {a + b: one[a + b], g: v}
    return out


def word_value(t):
    t = t.lower()
    if t in ONES:
        return ONES.index(t)
    p = t.split("-")
    if p[0] in TENS and (len(p) == 1 or (len(p) == 2 and p[1] in ONES[1:10])):
        return 20 + 10 * TENS.index(p[0]) + (ONES.index(p[1]) if len(p) == 2 else 0)
    return None


def numbers(cp):
    words, digits, ex = (
        collections.defaultdict(collections.Counter),
        collections.defaultdict(collections.Counter),
        {},
    )
    for ch, p in cp:
        tk = tokens(p)
        for i, (t, _, _) in enumerate(tk):
            m = MULT.get(t.lower())
            if m and i and tk[i][1] == " ":
                prev = tk[i - 1][0]
                v = 1 if prev.lower() == "a" else word_value(prev)
                if v:
                    words[v * m][f"{prev} {t}"] += 1
                continue
            v = word_value(t)
            if v is not None and not (
                i + 1 < len(tk) and tk[i + 1][0].lower() in MULT and tk[i + 1][1] == " "
            ):
                words[v][t.lower()] += 1
        for d in DIGITS.finditer(p):
            v = int(d.group(1).replace(",", ""))
            digits[v][d.group(1)] += 1
            ex.setdefault(
                v,
                'Ch{:d} "…{}…"'.format(
                    ch, p[max(0, d.start() - 30) : d.end() + 20].replace("\n", " ")
                ),
            )
    # "one" is mostly a pronoun ("no one", "one of them"): left out
    return [(v, words[v], digits[v], ex[v]) for v in sorted(set(words) & set(digits)) if v != 1]


def fmt(c):
    return ", ".join(f"{k} ({v:d})" for k, v in sorted(c.items(), key=lambda kv: (-kv[1], kv[0])))


def report(book, cover=None):
    cp = habits.cover_paras(habits.load_cover(book, cover))
    paras = [p for _, p in cp]
    src = Counts(habits.source_paras(book))
    mid = Counts(paras, starts=False)
    out = [
        "# Word list (generated by tools/wordlist.py; do not edit)",
        "",
        "Cover: {}, {:d} paragraphs. Counts are the cover's; \"source\" is the book's count of the same spelling.".format(
            cover or os.path.join(book, "10-draft"), len(paras)
        ),
        "",
    ]
    nm = names(paras)
    out += ["## Names and capitalized terms (not counting sentence starts)", ""]
    for k in sorted(nm, key=str.lower):
        out.append(f"- {k}: {nm[k]:d}; source {src[k]:d}")
    co = coinages(paras)
    ins = {k: src[k] for k in co}
    out += ["", "## Coinages: hyphenated, camel-case and all-capitals terms also in the source", ""]
    out += [f"- {k}: {co[k]:d}; source {ins[k]:d}" for k in sorted(co, key=str.lower) if ins[k]]
    out += ["", "## The same, new in the cover", ""]
    out += [f"- {k}: {co[k]:d}" for k in sorted(co, key=str.lower) if not ins[k]]
    out += ["", "## Inconsistencies", "", "### Capitals", ""]
    out += ["- " + fmt(f) for f in sorted(case_variants(nm, mid), key=lambda f: -sum(f.values()))]
    out += ["", "### Hyphens and spacing", ""]
    sv = spacing_variants(paras, mid)
    out += ["- " + fmt(sv[k]) for k in sorted(sv)]
    out += ["", "### Numbers as words and as digits", ""]
    for v, w, d, e in numbers(cp):
        out.append(f"- {v:d}: {fmt(w)}; {fmt(d)}; first digits: {e}")
    return "\n".join(out) + "\n"


def main():
    a = sys.argv[1:]
    cover = None
    if "--cover" in a:
        i = a.index("--cover")
        if i + 1 >= len(a):
            sys.exit(__doc__)
        cover = a[i + 1]
        del a[i : i + 2]
    if len(a) != 1:
        sys.exit(__doc__)
    sys.stdout.write(report(a[0], cover))


if __name__ == "__main__":
    main()
