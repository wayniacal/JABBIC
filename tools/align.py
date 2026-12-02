#!/usr/bin/env python3
"""Map a cover's source paragraphs onto another edition (JABBIC 0.6 align mode; 0.9: compact).

  python3 -I tools/align.py COVER.jabbic OTHER_CANON_DIR -o MAP.txt [--min 0.85] [--report] [--ask]

Reads only the .jabbic (fingerprints, hashed signatures, anchors) and the
other edition's canon (tools/ingest.py), so a reader without the reference
edition can run it. The full file (0.5) and the portable compact one (0.7)
align alike; the build-only compact file (0.6) carries no table and is
refused. Each source paragraph the cover uses (src N P k) is matched to a
paragraph of the other edition, in levels:

  exact   its fingerprint, anywhere in the book. Proven; never shown to a reader.
  sig     every signature hash among the candidate's word hashes, and the
          anchors of its edits (if any) at least --min similar, inside its gap;
          or two thirds of the hashes in the one slot order leaves (both
          neighbours fixed, as many paragraphs between them in both editions)
  forced  the one slot order leaves, for a paragraph a sparse patch (export
          --sparse N) gives no fingerprint or signature
  fuzzy   score >= --min: 0.75 x anchor similarity + 0.25 x signature share,
          or the signature share alone for a paragraph without edits

Order is kept. The exact matches that agree with the book's order (the
longest increasing run) fix the frame; every other paragraph is looked for
only between the targets of its fixed neighbours. The best unambiguous
proposals are fixed one at a time, best first, and the rest re-aligned, until
nothing more settles. A paragraph is ambiguous when its best candidate scores
under --min, when the second scores within 0.05 of it, when it lies far from
where its neighbours put it, or when it and a neighbouring paragraph nobody
took score better together ("1 P8+P9": the other edition split it). Exact
matches outside the frame (a moved paragraph) are kept and marked "out of
order".

Anchor similarity: each anchor's best ratio (difflib) against a window of the
candidate of the anchor's length, both folded (NFC, lowercase, curly quotes
and dashes to ASCII, "--" to "-", whitespace collapsed), weighted by length.
Only anchors of edits on a paragraph taken alone, before any add or pre, count.

MAP.txt is plain text for a human to edit: one line per source paragraph,
"N Pk -> M Pj LEVEL SCORE" ("M Pj+Pj2" for a split paragraph, which build
joins again), or "N Pk -> - orphan" where no candidate is left between its
neighbours. An ambiguous line ends in "?" and is followed by its
top three candidates, commented out. To settle
one, write the right target (or "-") and replace the rest of the line with
"human". An existing MAP.txt's "human" lines are kept as fixed points when
align runs again. jabbic.py build refuses "?" lines unless --accept-proposals.

  --report  print what a reader must check: the ambiguous paragraphs, most
            ambiguous first, and two random non-exact matches per chapter as
            drift checks. Never the exact ones.
  --ask     ask about each ambiguous paragraph, most ambiguous first: the
            candidate beside what the .jabbic knows of the paragraph (its
            anchors; the signature is hashes). Answer y (the candidate), 1/2/3
            (that candidate), n (none: unmapped), s (skip). Each answer is
            written to MAP.txt as "human", and the rest re-aligned.
"""

import bisect
import difflib
import glob
import hashlib
import importlib.util
import os
import random
import re
import sys
import textwrap
import unicodedata
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("jabbic", os.path.join(HERE, "jabbic.py"))
jb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(jb)
ae = jb.ae

MIN = 0.85
MARGIN = 0.05  # a second candidate this close to the best makes it a near-tie


def mfold(t):
    t = unicodedata.normalize("NFC", t).translate(jb.FOLD).replace("--", "-").replace("_", "")
    return re.sub(r"\s+", " ", t).strip().lower()


def read_cover(path):
    """-> (refs, fps, sigs, ev, shown): refs in source order; ev[r] the anchors that
    count as evidence; shown[r] every anchor of the edits on a paragraph holding r."""
    with open(path, encoding="utf-8") as f:
        text = f.read().split("\n")
    version = text[0].split()[1] if text[0].startswith("jabbic ") else None
    if version not in jb.VERSIONS:
        sys.exit("{}: not a jabbic file of version {}".format(path, ", ".join(jb.VERSIONS)))
    if version == "0.6":
        sys.exit(
            f"{path}: a build-only compact patch carries no signatures; align the full .jabbic "
            "or a portable compact one (export --compact)"
        )
    fps, sigs = {}, {}
    if version == "0.7":  # the positional table; a sparse file leaves some paragraphs out
        for r, (h, s) in jb.read_table(text).items():
            fps[r], sigs[r] = h, s
    for line in text[text.index("fingerprints") + 1 :] if "fingerprints" in text else []:
        m = re.match(r"(\d+) P(\d+) ([0-9a-f]{12})(?: sig (\S+))?", line)
        if m:
            r = (int(m.group(1)), int(m.group(2)))
            fps[r] = m.group(3)
            s = m.group(4).split(",") if m.group(4) else []
            sigs[r] = s if version == "0.5" else [jb.sighash(w) for w in s]  # 0.4: words
    ev, shown, used = {}, {}, set()
    inside, src, members, alone = False, None, [], False
    for i, raw in enumerate(text, 1):
        if raw.startswith("chapter ") or raw == "end":
            inside, members = raw != "end", []
            continue
        s = ae.strip_comment(raw.strip())
        word = s.split()[0] if s and inside else ""
        if word == "src":
            src = int(s.split()[1])
        elif version == "0.7" and jb.RANGE.fullmatch(s):  # bare: nothing applies to them
            a, b, _ = jb.RANGE.fullmatch(s).groups()
            used.update((src, k) for k in range(int(a), int(b) + 1))
            members, alone = [], False
        elif re.fullmatch(r"P\d+@[0-9a-f]+", word) or word == "+":
            got = [(src, int(k)) for k in re.findall(r"\bP(\d+)@", s)]
            used.update(got)
            members = got if word != "+" else members + got
            alone = word != "+" and len(got) == 1
        elif word == "new":
            members = []
        elif word in ("add", "pre"):
            alone = False
        elif word in ae.EDITS:
            a = ae.parse(s, i)[1]
            for r in members:
                shown.setdefault(r, []).extend(a)
            if alone:
                ev.setdefault(members[0], []).extend(a)
    return sorted(used if version == "0.7" else fps), fps, sigs, ev, shown


def read_other(d):
    """-> [(chapter, P, text)] in reading order, and {file name: sha256}."""
    files = sorted(glob.glob(os.path.join(d, "ch[0-9][0-9].txt")))
    if not files:
        sys.exit(f"{d}: no chNN.txt canon files")
    out = [
        (int(os.path.basename(f)[2:4]), j, t)
        for f in files
        for j, t in enumerate(ae.source_paras(f), 1)
    ]
    return out, {os.path.basename(f): jb.sha(f) for f in files}


def partial(a, b):
    """The best ratio of a against any len(a) window of b (both folded)."""
    if not a or a in b:
        return 1.0 if a else 0.0
    if len(b) <= len(a):
        return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()
    best = 0.0
    for i, j, n in difflib.SequenceMatcher(None, b, a, autojunk=False).get_matching_blocks():
        if n:
            s = max(0, min(i - j, len(b) - len(a)))
            best = max(
                best, difflib.SequenceMatcher(None, a, b[s : s + len(a)], autojunk=False).ratio()
            )
    return best


class Aligner:
    def __init__(self, cover, other_dir, smin=MIN):
        self.refs, self.fps, self.sigs, self.ev, self.shown = read_cover(cover)
        self.other, self.hashes = read_other(other_dir)
        self.smin, self.cache, self.fcache = smin, {}, {}
        self.ofp = [self.feats((g,))[0] for g in range(len(self.other))]
        self.evf = {r: [mfold(a) for a in an] for r, an in self.ev.items()}

    def feats(self, t):
        """(fingerprint, folded text, word hashes, words) of target t, a tuple of other
        paragraphs."""
        if t not in self.fcache:
            x = self.text(t)
            self.fcache[t] = (
                jb.fp(x),
                mfold(x),
                set(map(jb.sighash, jb.words(x))),
                set(jb.words(x)),
            )
        return self.fcache[t]

    def text(self, t):
        return " ".join(self.other[g][2] for g in t)

    def name(self, t):
        return "{:d} P{}".format(self.other[t[0]][0], "+P".join(str(self.other[g][1]) for g in t))

    def score(self, r, t):
        """(score, level, signature share or None, anchor similarity or None) of target t for r."""
        if (r, t) in self.cache:
            return self.cache[(r, t)]
        ofp, ofold, owords, oplain = self.feats(t)
        if self.fps.get(r) == ofp:
            res = (1.0, "exact", None, None)
        else:
            sig = self.sigs.get(r)
            s = sum(h in owords for h in sig) / len(sig) if sig else None
            an = self.evf.get(r)
            a = None
            if an:
                tot = num = 0
                for x in an:
                    w = set(jb.words(x))
                    hit = len(w & oplain) / len(w) if w else 0
                    # Under half the anchor's words: it can't reach the minimum; skip difflib.
                    num += len(x) * (partial(x, ofold) if hit >= 0.5 else hit / 2)
                    tot += len(x)
                a = num / tot
            if s is None and a is None:
                res = (0.0, "fuzzy", None, None)
            else:
                sc = s if a is None else a if s is None else 0.75 * a + 0.25 * s
                res = (sc, "sig" if s == 1 and (a is None or a >= self.smin) else "fuzzy", s, a)
        self.cache[(r, t)] = res
        return res

    def forced_ok(self, r, t):
        """Enough to take the slot order forces: two thirds of the signature, and the anchors
        (if any) at least the minimum; or nothing at all for a paragraph a sparse patch
        lists no fingerprint for, which order alone places."""
        _sc, level, sig, an = self.score(r, t)
        return (
            level == "exact"
            or r not in self.fps
            or (sig is not None and sig >= 2 / 3 - 1e-9 and (an is None or an >= self.smin))
        )

    def run(self, confirmed):
        """confirmed {r: target or None}; a target is a tuple of other-paragraph indexes (two or
        more: the other edition split r). Returns {r: (target or None, level, score, why or None,
        candidates)}: why is the reason r is ambiguous; candidates [(target, score)], best first."""
        refs, n = self.refs, len(self.other)
        res = {}
        where = {}
        for g, h in enumerate(self.ofp):
            where.setdefault(h, []).append(g)
        count = {}
        for r in self.fps:
            count[self.fps[r]] = count.get(self.fps[r], 0) + 1
        pairs = [(r, confirmed[r], True) for r in refs if confirmed.get(r) is not None]
        pairs += [
            (r, (where[self.fps[r]][0],), False)
            for r in refs
            if r not in confirmed
            and r in self.fps
            and len(where.get(self.fps[r], [])) == 1
            and count[self.fps[r]] == 1
        ]
        pairs.sort()
        # The frame: the heaviest increasing run of targets; a confirmed pair outweighs
        # any number of exact ones.
        w = [10**6 if c else 1 for _, _, c in pairs]
        best, prev = list(w), [-1] * len(pairs)
        for i in range(len(pairs)):
            for j in range(i):
                if pairs[j][1][-1] < pairs[i][1][0] and best[j] + w[i] > best[i]:
                    best[i], prev[i] = best[j] + w[i], j
        frame, i = set(), max(range(len(pairs)), key=best.__getitem__) if pairs else -1
        while i >= 0:
            frame.add(i)
            i = prev[i]
        keys, tgts, taken = [], [], set()
        for i, (r, t, c) in enumerate(pairs):
            res[r] = (t, "human" if c else "exact", 1.0, None if i in frame else "out of order", [])
            taken.update(t)
            if i in frame:
                keys.append(r)
                tgts.append(t)
        for r in refs:
            if r in confirmed and confirmed[r] is None:
                res[r] = (None, "human", 0.0, None, [])

        def look(r, split=False):
            i = bisect.bisect_left(keys, r)
            lo, hi = (tgts[i - 1][-1] if i else -1), (tgts[i][0] if i < len(keys) else n)
            exp = expect(i, r)
            free = [g for g in range(lo + 1, hi) if g not in taken]
            ts = [(g,) for g in free]
            if split:  # two neighbouring paragraphs of one chapter, together
                ts += [
                    (g, g + 1)
                    for g in free
                    if g + 1 in free and self.other[g][0] == self.other[g + 1][0]
                ]
            cands = sorted(
                ((self.score(r, t), t) for t in ts),
                key=lambda x: (-x[0][0], abs(x[1][0] - exp) if exp is not None else 0, x[1]),
            )
            return lo, hi, cands, exp

        def expect(i, r):
            p = keys[i - 1] if i else None
            q = keys[i] if i < len(keys) else None
            if p and q and p[0] == q[0] == r[0]:
                return tgts[i - 1][-1] + (r[1] - p[1]) * (tgts[i][0] - tgts[i - 1][-1]) / (
                    q[1] - p[1]
                )
            if p and p[0] == r[0]:
                return tgts[i - 1][-1] + r[1] - p[1]
            if q and q[0] == r[0]:
                return tgts[i][0] - (q[1] - r[1])
            return None

        def forced(r):
            """The one other paragraph order allows for r: both neighbours fixed in r's chapter, as
            many paragraphs between them in both editions (each in one chapter). Else None."""
            i = bisect.bisect_left(keys, r)
            if not 0 < i < len(keys) or not keys[i - 1][0] == r[0] == keys[i][0]:
                return None
            a, b = tgts[i - 1][-1], tgts[i][0]
            if self.other[a][0] != self.other[b][0] or b - a != keys[i][1] - keys[i - 1][1]:
                return None
            return (a + r[1] - keys[i - 1][1],)

        def judge(r, lo, hi, cands, exp):
            """-> (why r is ambiguous or None, the chosen candidate, its level)."""
            if not cands:
                return "no candidate between its neighbours", None, None
            (s, level, _, _), t = cands[0]
            why = None
            if len(t) > 1:
                why = "split in the other edition?"
            elif level != "exact" and s < self.smin:
                why = f"below the minimum {self.smin:.2f}"
            elif len(cands) > 1 and cands[1][0][0] >= s - MARGIN:
                why = "near-tie"
            elif level != "exact" and exp is not None and abs(t[0] - exp) > max(5, (hi - lo) // 4):
                why = "far from the expected place"
            if why:
                # Order may still force it: the one slot left, with enough of the signature.
                f = forced(r)
                hit = next((c for c, x in cands if x == f), None)
                if hit and hit[0] >= s - MARGIN and self.forced_ok(r, f):
                    lv = "exact" if hit[1] == "exact" else "sig" if r in self.fps else "forced"
                    return None, f, lv
            return why, t, level

        while True:
            props = []
            for r in refs:
                if r not in res:
                    lo, hi, cands, exp = look(r)
                    why, t, _ = judge(r, lo, hi, cands, exp)
                    if not why:
                        m = cands[0][0][0] - (cands[1][0][0] if len(cands) > 1 else 0)
                        props.append((-self.score(r, t)[0], -m, r, t))
            if not props:
                break
            for _, _, r, t0 in sorted(props):
                lo, hi, cands, exp = look(r)
                why, t, level = judge(r, lo, hi, cands, exp)
                if not why and t == t0:
                    res[r] = (t, level, self.score(r, t)[0], None, [])
                    i = bisect.bisect_left(keys, r)
                    keys.insert(i, r)
                    tgts.insert(i, t)
                    taken.update(t)
        # A proposal beside a paragraph nobody took may be half of a split: ask, if the
        # two together score higher.
        for r in refs:
            t, level, s = res.get(r, (None, None, 0))[:3]
            if level not in ("sig", "fuzzy"):
                continue
            for j in (t[0] - 1, t[-1] + 1):
                if 0 <= j < n and j not in taken and self.other[j][0] == self.other[t[0]][0]:
                    u = tuple(sorted((*t, j)))
                    su = self.score(r, u)[0]
                    if su > s + MARGIN:
                        res[r] = (u, level, su, "split in the other edition?", [(u, su), (t, s)])
                        break
        for r in refs:
            if r not in res:
                # Still in doubt: a split in the other edition is proposed when it scores
                # clearly better.
                lo, hi, cands, exp = look(r, split=True)
                single = [c for c in cands if len(c[1]) == 1]
                if (
                    cands
                    and len(cands[0][1]) > 1
                    and not (
                        cands[0][0][0] >= self.smin
                        and (not single or cands[0][0][0] > single[0][0][0] + MARGIN)
                    )
                ):
                    cands = single + [c for c in cands if len(c[1]) > 1]
                top = [(t, c[0]) for c, t in cands[:3]]
                res[r] = (
                    top[0][0] if top else None,
                    cands[0][0][1] if cands else "-",
                    cands[0][0][0] if cands else 0.0,
                    judge(r, lo, hi, cands, exp)[0],
                    top,
                )
        return res


def snippet(t, n=80):
    return t if len(t) <= n else t[: n - 1] + "…"


def write_map(al, res, cover, path):
    lines = ["jabbic-map 1", f"cover {os.path.basename(cover)} {jb.sha(cover)}"]
    lines += ["other {} {}".format(*kv) for kv in sorted(al.hashes.items())]
    lines += [
        '# One line per source paragraph the cover uses: "src P -> other-edition chapter P, '
        'level, score".',
        "# exact: same fingerprint (proven). sig: every signature hash (two thirds in the "
        "one slot order",
        f"# leaves), anchors (if any) at least {al.smin:.2f}.",
        '# fuzzy: anchors and signature, scored 0-1. human: confirmed by a person. "- '
        'orphan": no candidate.',
        *(
            ["# forced: no fingerprint in the (sparse) patch; the one slot order leaves."]
            if len(al.fps) < len(al.refs)
            else []
        ),
        '# A line ending in "?" is ambiguous; its top candidates follow, commented out. To '
        "settle one,",
        '# write the right target (or "-") and replace the rest of the line with "human".',
        '# jabbic.py build refuses "?" lines unless given --accept-proposals.',
    ]
    for r in al.refs:
        g, level, s, why, top = res[r]
        tgt = al.name(g) if g is not None else "-"
        if level == "human":
            line = f"{r[0]:d} P{r[1]:d} -> {tgt} human"
        elif g is None:
            line = "{:d} P{:d} -> - orphan".format(*r)
        else:
            line = f"{r[0]:d} P{r[1]:d} -> {tgt} {level} {s:.2f}"
        if why == "out of order":
            line += "   # out of order"
        elif why:
            line += (" ?" if g is not None else "") + "   # " + why
        lines.append(line)
        if why and why != "out of order":
            lines += [
                f"#   {i:d}) {al.name(c)} {cs:.2f} {snippet(al.text(c))}"
                for i, (c, cs) in enumerate(top, 1)
            ]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def doubtful(res):
    """The ambiguous source paragraphs, most ambiguous first."""
    amb = [r for r, x in res.items() if x[3] and x[3] != "out of order"]

    def key(r):
        top = res[r][4]
        if not top:
            return (0, 0, 0, r)
        return (1, top[0][1] - (top[1][1] if len(top) > 1 else 0), top[0][1], r)

    return sorted(amb, key=key)


def anchors_line(al, r):
    a = al.shown.get(r)
    if a:
        return "anchors: " + ", ".join(f'"{x}"' for x in a)
    if r not in al.fps:
        return "no edits and no fingerprint in this sparse patch: known only by its position"
    return "no edits: known only by its fingerprint and hashed signature"


def report(al, res, seed):
    amb = doubtful(res)
    print(f"{len(amb):d} of {len(al.refs):d} source paragraphs ambiguous, most ambiguous first:")
    for r in amb:
        print(f"  {r[0]:d} P{r[1]:d} ({res[r][3]})\n    {anchors_line(al, r)}")
        for i, (c, cs) in enumerate(res[r][4], 1):
            print(f"    {i:d}) {al.name(c)} {cs:.2f} {snippet(al.text(c), 160)}")
    rnd = random.Random(seed)
    print("drift checks: two non-exact matches per chapter, at random:")
    for ch in sorted({r[0] for r in al.refs}):
        pool = [
            r
            for r in al.refs
            if r[0] == ch
            and res[r][0] is not None
            and not res[r][3]
            and res[r][1] in ("sig", "forced", "fuzzy")
        ]
        for r in sorted(rnd.sample(pool, min(2, len(pool)))):
            g, level, s = res[r][:3]
            print(
                f"  {r[0]:d} P{r[1]:d} -> {al.name(g)} {level} {s:.2f}\n    "
                f"{anchors_line(al, r)}\n    {snippet(al.text(g), 160)}"
            )


def side(left, right, w=38):
    a = [s for p in left for s in (textwrap.wrap(p, w) or [""])]
    b = textwrap.wrap(right, w)
    return "\n".join(
        f"  {x:<{w}} | {y}"
        for x, y in zip(a + [""] * (len(b) - len(a)), b + [""] * (len(a) - len(b)), strict=False)
    )


def ask(al, res, confirmed, cover, out):
    skipped = set()
    while True:
        todo = [r for r in doubtful(res) if r not in skipped]
        if not todo:
            print(
                "nothing left in doubt"
                if not skipped
                else f"{len(skipped):d} skipped, still ambiguous"
            )
            return
        r = todo[0]
        top = res[r][4]
        print(f"\n{r[0]:d} P{r[1]:d}: {res[r][3]} ({len(todo):d} left)")
        if not top:
            print("  no candidate between its neighbours; n leaves it unmapped")
        for i, (c, cs) in enumerate(top, 1):
            known = ["the .jabbic knows {:d} P{:d}".format(*r)] + (
                [
                    '{} "{}"'.format(
                        "✓"
                        if ae.matches(al.text(c), a)
                        else "~"
                        if partial(mfold(a), al.feats(c)[1]) >= al.smin
                        else "✗",
                        a,
                    )
                    for a in al.shown.get(r, [])
                ]
                or ["(no edits: only its fingerprint and hashed signature)"]
            )
            print(f"{i:d}) {al.name(c)}, score {cs:.2f}\n{side(known, al.text(c))}")
        try:
            a = (
                input(
                    "y (= 1){} / n (none) / s (skip)? ".format(
                        f" / 1-{len(top):d}" if len(top) > 1 else ""
                    )
                )
                .strip()
                .lower()
            )
        except EOFError:
            print()
            return
        if a == "s":
            skipped.add(r)
            continue
        if a == "y":
            a = "1"
        if a == "n":
            confirmed[r] = None
        elif a.isdigit() and 1 <= int(a) <= len(top):
            confirmed[r] = top[int(a) - 1][0]
        else:
            print(f"answer y, 1-{len(top):d}, n or s")
            continue
        res = al.run(confirmed)
        write_map(al, res, cover, out)


def main():
    a = sys.argv[1:]
    flags = {f for f in ("--report", "--ask") if f in a}
    a = [x for x in a if x not in flags]
    smin = MIN
    if "--min" in a:
        i = a.index("--min")
        smin = float(a[i + 1])
        del a[i : i + 2]
    if len(a) != 4 or a[2] != "-o":
        sys.exit(__doc__)
    cover, other, out = a[0], a[1], a[3]
    al = Aligner(cover, other, smin)
    confirmed = {}
    if os.path.exists(out):
        targets, fl, hashes = jb.read_map(out)
        if hashes != al.hashes:
            sys.exit(
                f"{out} was made for a different copy of {other}; remove it or write elsewhere"
            )
        pos = {al.other[g][:2]: g for g in range(len(al.other))}
        refs = set(al.refs)
        for r, t in targets.items():
            if fl[r][0] == "human" and r in refs:
                if t is not None and any((t[0], j) not in pos for j in t[1]):
                    sys.exit(
                        f"{out}: {r[0]:d} P{r[1]:d}: no paragraph {t[0]:d} "
                        f"P{'+P'.join(map(str, t[1]))} in {other}"
                    )
                confirmed[r] = tuple(pos[(t[0], j)] for j in t[1]) if t else None
    res = al.run(confirmed)
    write_map(al, res, cover, out)
    levels = {}
    for r in al.refs:
        x = res[r]
        k = (
            "orphan"
            if x[0] is None and x[1] != "human"
            else "ambiguous"
            if x[3] and x[3] != "out of order"
            else x[1]
        )
        levels[k] = levels.get(k, 0) + 1
    print(
        "{}: {:d} source paragraphs: {}".format(
            out,
            len(al.refs),
            ", ".join(
                f"{k} {levels[k]:d}"
                for k in ("exact", "sig", "forced", "fuzzy", "human", "ambiguous", "orphan")
                if k in levels
            ),
        )
    )
    if "--report" in flags:
        report(al, res, hashlib.sha256(Path(cover).read_bytes()).hexdigest())
    if "--ask" in flags:
        ask(al, res, confirmed, cover, out)


if __name__ == "__main__":
    main()
