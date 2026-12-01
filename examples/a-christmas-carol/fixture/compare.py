#!/usr/bin/env python3
"""Compare the fixture built from the Gutenberg edition with the reference build, and
classify each rejected operation. For the align test only: it reads both editions.

  python3 -I examples/a-christmas-carol/fixture/compare.py REF_OUTDIR GUTENBERG_OUTDIR
"""

import difflib
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "align", os.path.join(HERE, "..", "..", "..", "tools", "align.py")
)
al = importlib.util.module_from_spec(spec)
spec.loader.exec_module(al)
ae, jb = al.ae, al.jb
OTHER = os.path.join(HERE, "..", "editions", "gutenberg", "canon")


def why(anchor, text):
    """What keeps anchor from matching text, by the first folding that would find it."""
    sym = anchor.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    if ae.matches(text, sym):
        return "curly quotes in the anchor, straight in the edition"
    dash = sym.replace("—", "--")
    if ae.matches(text, dash) or ae.matches(text, dash.replace("--", "-- ")):
        return 'em dash in the anchor, "--" in the edition' + (
            " (and quotes)" if sym != anchor else ""
        )
    if al.mfold(anchor) in al.mfold(text):
        return "capitals differ: %r vs %r" % (
            anchor,
            text[al.mfold(text).index(al.mfold(anchor)) :][: len(anchor)],
        )
    a, t = al.mfold(anchor), al.mfold(text)
    best = max(
        ((al.partial(a, t[i : i + len(a) + 4]), i) for i in range(max(1, len(t) - len(a)))),
        default=(0, 0),
    )
    got = text[best[1] : best[1] + len(anchor) + 4]
    return "text differs: %r vs %r" % (anchor, got.strip())


KINDS = ["same", "quotes and dashes only", "capitals or punctuation", "spelling or words"]


def kind(x, y):
    if x == y:
        return "same"
    if (
        (al.mfold(x) == al.mfold(y)
        and x.lower() != y.lower())
        or re.sub(r"\s+", " ", x.translate(jb.FOLD))
        == re.sub(r"\s+", " ", y.translate(jb.FOLD).replace("--", "-"))
    ):
        return "quotes and dashes only"
    if re.sub(r"[\W_]", "", x.lower()) == re.sub(r"[\W_]", "", y.lower()):
        return "capitals or punctuation"
    return "spelling or words"


def main():
    ref, out = sys.argv[1:3]
    rej = [
        l.rstrip("\n").split("\t")
        for l in open(os.path.join(out, "REJECTS.txt"), encoding="utf-8")
        if not l.startswith("#")
    ]
    print("## Rejected operations: %d\n" % len(rej))
    targets, _, _ = jb.read_map(os.path.join(HERE, "gutenberg.map.txt"))
    cover = al.read_cover(os.path.join(HERE, "carol-fixture.jabbic"))
    jab = open(os.path.join(HERE, "carol-fixture.jabbic"), encoding="utf-8").read().split("\n")
    for ch, line, opline, reason in rej:
        m = re.search(r"anchor '(.*)' found (\d+) times", reason)
        # the paragraph the op worked on: the last P line above it
        k = next(
            re.findall(r"\bP(\d+)@", jab[i])[-1]
            for i in range(int(line) - 1, 0, -1)
            if re.match(r"\s*(\+ )?P\d+@", jab[i])
        )
        src = next(
            int(jab[i].split()[1]) for i in range(int(line) - 1, 0, -1) if jab[i].startswith("src ")
        )
        t = targets[(src, int(k))]
        text = " ".join(
            ae.source_paras(os.path.join(OTHER, "ch%02d.txt" % t[0]))[j - 1] for j in t[1]
        )
        print(
            "- %s line %s, `%s`: %s"
            % (ch, line, opline.split()[0], why(m.group(1), text) if m else reason)
        )
    # The reference rebuilt without the rejected operations: reference vs that is what the
    # rejects cost; that vs Gutenberg is the editions' own differences.
    import tempfile

    drop = {int(r[1]) for r in rej}
    with tempfile.TemporaryDirectory() as d:
        j = os.path.join(d, "minus.jabbic")
        with open(j, "w", encoding="utf-8") as f:
            f.write("\n".join(l for i, l in enumerate(jab, 1) if i not in drop))
        jb.build(HERE, j, os.path.join(d, "out"), quiet=True)
        print("\n## What the rejects change: reference against reference without them\n")
        table(ref, os.path.join(d, "out"), "without")
        print("\n## Edition differences: reference without the rejects against Gutenberg\n")
        table(os.path.join(d, "out"), out, "Gutenberg")


def table(x, y, name):
    tot = {}
    for f in sorted(os.listdir(x)):
        if not f.endswith(".md"):
            continue
        a = open(os.path.join(x, f), encoding="utf-8").read().split("\n\n")
        b = open(os.path.join(y, f), encoding="utf-8").read().split("\n\n")
        c = dict.fromkeys(KINDS + ["only in reference", "only in " + name], 0)
        sm = difflib.SequenceMatcher(
            None, [al.mfold(p) for p in a], [al.mfold(p) for p in b], autojunk=False
        )
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            n = min(i2 - i1, j2 - j1)
            for p, q in zip(a[i1 : i1 + n], b[j1 : j1 + n]):
                c[kind(p, q)] += 1
            c["only in reference"] += i2 - i1 - n
            c["only in " + name] += j2 - j1 - n
        print(
            "- %s: %d paragraphs; %s"
            % (f, len(a), ", ".join("%s %d" % kv for kv in c.items() if kv[1]))
        )
        for k, v in c.items():
            tot[k] = tot.get(k, 0) + v
    print("- total: %s" % ", ".join("%s %d" % kv for kv in tot.items() if kv[1]))


if __name__ == "__main__":
    main()
