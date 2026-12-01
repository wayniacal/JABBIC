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
from pathlib import Path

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
    sym = anchor.replace("\u2019", "'").replace("\u2018", "'").replace("“", '"').replace("”", '"')
    if ae.matches(text, sym):
        return "curly quotes in the anchor, straight in the edition"
    dash = sym.replace("—", "--")
    if ae.matches(text, dash) or ae.matches(text, dash.replace("--", "-- ")):
        return 'em dash in the anchor, "--" in the edition' + (
            " (and quotes)" if sym != anchor else ""
        )
    if al.mfold(anchor) in al.mfold(text):
        return (
            f"capitals differ: {anchor!r} vs "
            f"{text[al.mfold(text).index(al.mfold(anchor)) :][: len(anchor)]!r}"
        )
    a, t = al.mfold(anchor), al.mfold(text)
    best = max(
        ((al.partial(a, t[i : i + len(a) + 4]), i) for i in range(max(1, len(t) - len(a)))),
        default=(0, 0),
    )
    got = text[best[1] : best[1] + len(anchor) + 4]
    return f"text differs: {anchor!r} vs {got.strip()!r}"


KINDS = ["same", "quotes and dashes only", "capitals or punctuation", "spelling or words"]


def kind(x, y):
    if x == y:
        return "same"
    if (al.mfold(x) == al.mfold(y) and x.lower() != y.lower()) or re.sub(
        r"\s+", " ", x.translate(jb.FOLD)
    ) == re.sub(r"\s+", " ", y.translate(jb.FOLD).replace("--", "-")):
        return "quotes and dashes only"
    if re.sub(r"[\W_]", "", x.lower()) == re.sub(r"[\W_]", "", y.lower()):
        return "capitals or punctuation"
    return "spelling or words"


def main():
    ref, out = sys.argv[1:3]
    with open(os.path.join(out, "REJECTS.txt"), encoding="utf-8") as f:
        rej = [s.rstrip("\n").split("\t") for s in f if not s.startswith("#")]
    print(f"## Rejected operations: {len(rej):d}\n")
    targets, _, _ = jb.read_map(os.path.join(HERE, "gutenberg.map.txt"))
    jab = Path(os.path.join(HERE, "carol-fixture.jabbic")).read_text(encoding="utf-8").split("\n")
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
            ae.source_paras(os.path.join(OTHER, f"ch{t[0]:02d}.txt"))[j - 1] for j in t[1]
        )
        print(
            f"- {ch} line {line}, `{opline.split()[0]}`: {why(m.group(1), text) if m else reason}"
        )
    # The reference rebuilt without the rejected operations: reference vs that is what the
    # rejects cost; that vs Gutenberg is the editions' own differences.
    import tempfile

    drop = {int(r[1]) for r in rej}
    with tempfile.TemporaryDirectory() as d:
        j = os.path.join(d, "minus.jabbic")
        with open(j, "w", encoding="utf-8") as f:
            f.write("\n".join(s for i, s in enumerate(jab, 1) if i not in drop))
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
        a = Path(os.path.join(x, f)).read_text(encoding="utf-8").split("\n\n")
        b = Path(os.path.join(y, f)).read_text(encoding="utf-8").split("\n\n")
        c = dict.fromkeys([*KINDS, "only in reference", "only in " + name], 0)
        sm = difflib.SequenceMatcher(
            None, [al.mfold(p) for p in a], [al.mfold(p) for p in b], autojunk=False
        )
        for _op, i1, i2, j1, j2 in sm.get_opcodes():
            n = min(i2 - i1, j2 - j1)
            for p, q in zip(a[i1 : i1 + n], b[j1 : j1 + n], strict=False):
                c[kind(p, q)] += 1
            c["only in reference"] += i2 - i1 - n
            c["only in " + name] += j2 - j1 - n
        print(
            "- {}: {:d} paragraphs; {}".format(
                f, len(a), ", ".join("{} {:d}".format(*kv) for kv in c.items() if kv[1])
            )
        )
        for k, v in c.items():
            tot[k] = tot.get(k, 0) + v
    print("- total: {}".format(", ".join("{} {:d}".format(*kv) for kv in tot.items() if kv[1])))


if __name__ == "__main__":
    main()
