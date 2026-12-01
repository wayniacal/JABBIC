#!/usr/bin/env python3
"""Self-contained checks for tools/anchors.py. No copyrighted fixture.

python3 -I tools/test_anchors.py
"""

import contextlib
import importlib.util
import io
import os
import tempfile
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("anchors", os.path.join(HERE, "anchors.py"))
an = importlib.util.module_from_spec(spec)
spec.loader.exec_module(an)
ae = an.ae
fails = []

SOURCE = (
    "canon 1\n"
    "One two three four five six seven eight nine ten eleven twelve.\n"
    "The cat sat on the mat. The cat sat on the rug. Then it slept.\n"
    "He said, “Go now and do not come back here ever again,” and left.\n"
    "a b c d e f g h i. a b c d e f g h i j.\n"
)


def check(name, ok, detail=""):
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else "\n  " + str(detail)[:400]))
    if not ok:
        fails.append(name)


def book(d, edits):
    os.makedirs(os.path.join(d, "work", "source"))
    os.makedirs(os.path.join(d, "10-draft"))
    with open(os.path.join(d, "work", "source", "ch01.txt"), "w", encoding="utf-8") as f:
        f.write(SOURCE)
    ed = os.path.join(d, "10-draft", "ch01.edits")
    with open(ed, "w", encoding="utf-8") as f:
        f.write(edits)
    with open(os.path.join(d, "10-draft", "ch01.md"), "wb") as f:
        f.write(an.build(an.read_lines(ed), os.path.join(d, "work", "source")))
    return ed


def run(edits, *opts):
    """Rewrite a one-chapter book: (old script, new script, printed report, rebuild unchanged)."""
    with tempfile.TemporaryDirectory() as d:
        ed = book(d, edits)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            an.rewrite(d, None, "--dry-run" in opts)
        new = Path(ed).read_text(encoding="utf-8")
        same = (
            an.build(an.read_lines(ed), os.path.join(d, "work", "source"))
            == Path(os.path.join(d, "10-draft", "ch01.md")).read_bytes()
        )
        return edits, new, out.getvalue(), same


def case(name, op, want, para="P1"):
    _old, new, out, same = run(f"src 1\n{para}\n{op}   # [CUT] why\n")
    got = new.split("\n")[2]
    check(name, got == want + "   # [CUT] why" and same, (got, out))


case(
    "keep-from: the shortest unique prefix",
    '  keep-from "three four five six seven eight nine"',
    '  keep-from "three four five"',
)
case(
    "keep-from: a repeated 3-word prefix grows until unique",
    '  keep-from "The cat sat on the rug. Then it slept."',
    '  keep-from "The cat sat on the rug."',
    "P2",
)
case(
    "keep-from: none shorter is unique, so it stays",
    '  keep-from "The cat sat on the mat."',
    '  keep-from "The cat sat on the mat."',
    "P2",
)
case(
    "keep-to: the shortest unique suffix",
    '  keep-to "cat sat on the rug."',
    '  keep-to "on the rug."',
    "P2",
)
case(
    "split: the shortest unique suffix",
    '  split "The cat sat on the mat."',
    '  split "on the mat."',
    "P2",
)
case(
    "cut over 8 words: the range form",
    '  cut " three four five six seven eight nine ten eleven"',
    '  cut " three four five" .. "nine ten eleven"',
)
case(
    "cut of 8 words or fewer: left as it is",
    '  cut " three four five six seven eight nine"',
    '  cut " three four five six seven eight nine"',
)
case(
    "swap over 8 words: the range form, new text kept",
    '  swap "One two three four five six seven eight nine" => "A long new text of the '
    'cover\u2019s own, not capped at all."',
    '  swap "One two three" .. "seven eight nine" => "A long new text of the cover\u2019s '
    'own, not capped at all."',
)
case(
    "cut range: both ends shortened",
    '  cut "two three four five" .. "nine ten eleven twelve."',
    '  cut "two three four" .. "ten eleven twelve."',
)
case(
    "straight quotes match curly ones, and stay straight",
    '  cut " \\"Go now and do not come back here ever again,\\""',
    '  cut " \\"Go now and" .. "here ever again,\\""',
    "P3",
)

old, new, out, same = run('src 1\nP4\n  keep-from "a b c d e f g h i j."   # why\n')
check(
    "no unique 3-8 word anchor: left, and reported",
    new == old and same and "line 3: keep-from: no unique" in out,
    out,
)

old, new, out, same = run(
    '# head\nsrc 1\nP1\n\n  keep-from "three four five six"   # c\n', "--dry-run"
)
check("dry run writes nothing", new == old and "1 operations rewritten (dry run" in out, out)

# The rollback: a rewrite that passes its own check but changes the chapter is undone.
real = an.shorten
an.shorten = lambda raw, cur, n: (
    raw.replace('"three four five six"', '"three four five"').replace('" eleven"', '" ten"'),
    None,
)
old, new, out, same = run('src 1\nP1\n  keep-from "three four five six"\nP1\n  cut " eleven"\n')
an.shorten = real
check(
    "a rewrite that changes the chapter is rolled back; the rest are kept",
    same
    and '"three four five"' in new
    and '" eleven"' in new
    and "line 5: the chapter rebuilds differently" in out,
    (new, out),
)

with tempfile.TemporaryDirectory() as d:
    ed = book(d, 'src 1\nP1\n  keep-from "three four five six"\n')
    Path(os.path.join(d, "10-draft", "ch01.md")).write_text("changed by hand\n")
    o = io.StringIO()
    with contextlib.redirect_stdout(o):
        an.rewrite(d)
    check(
        "a chapter that does not rebuild its .md is skipped",
        'six"' in Path(ed).read_text() and "skipped" in o.getvalue(),
        o.getvalue(),
    )

print("ALL PASS" if not fails else "{:d} FAILED: {}".format(len(fails), ", ".join(fails)))
raise SystemExit(1 if fails else 0)
