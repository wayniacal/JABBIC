#!/usr/bin/env python3
"""Regression tests for applyedits.py. Run after any change to the tool:

  python3 -I tools/test_applyedits.py

1. Edge cases, each from a bug found in practice or a format rule.
2. Golden builds: every examples/a-christmas-carol/fixture/10-draft/chNN.edits
   must rebuild its chNN.md byte for byte, and the fixture must survive a
   .jabbic export and check. A mismatch means the tool changed behavior.
   Alongside Night's goldens are copyrighted and run from ~/src/lit-remix.
"""

import ast
import glob
import importlib.util
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

# realpath: the tools may be reached through a symlink (see CLAUDE.md, Gotchas).
HERE = os.path.dirname(os.path.realpath(__file__))
FIXTURE = os.path.join(os.path.dirname(HERE), "examples", "a-christmas-carol", "fixture")
TOOL = os.path.join(HERE, "applyedits.py")
fails = 0


def run(args):
    return subprocess.run([sys.executable, "-I", TOOL, *args], capture_output=True, text=True)


def case(name, source, script, want=None, error=None):
    """source: text of a fake ch01.txt; script: edit script; want: expected
    draft paragraphs (list) or error: substring expected in the error."""
    global fails
    with tempfile.TemporaryDirectory() as d:
        Path(os.path.join(d, "ch01.txt")).write_text(source, encoding="utf-8")
        sp = os.path.join(d, "s.edits")
        out = os.path.join(d, "out.md")
        Path(sp).write_text("src 1\n" + script, encoding="utf-8")
        r = run([d, sp, out])
        if error is not None:
            ok = r.returncode != 0 and error in (r.stderr + r.stdout)
            got = (r.stderr + r.stdout).strip()
        else:
            got = (
                Path(out).read_text(encoding="utf-8").strip().split("\n\n")
                if r.returncode == 0
                else r.stderr.strip()
            )
            ok = got == want
        if not ok:
            fails += 1
            print(f"FAIL {name}\n  want: {want if error is None else error!r}\n  got:  {got!r}")
        else:
            print(f"ok   {name}")


# --- source rebuilding ------------------------------------------------------
case(
    "page marker mid-paragraph rejoins",
    "He walked\n\n{p.16}\non home.\n",
    "P1\n",
    ["He walked on home."],
)
case(
    "line break before lowercase rejoins",
    "“You saw her?”\nhe whispered.\n",
    "P1\n",
    ["“You saw her?” he whispered."],
)
case(
    "hyphen at line end mends the word",
    "a point ap-\n\n{p.27}\n\npropriate to it.\n",
    "P1\n",
    ["a point appropriate to it."],
)
case(
    "em dash at line end joins without space",
    "she said—\nfrowning.\n",
    "P1\n",
    ["she said—frowning."],
)
case(
    'epub "heading" that is book text is kept',
    "MEANS POSSIBLE.\n\n## BEWARE FOR YOUR LIVES!\n—Alliance\n",
    "P1\nP2\n",
    ["MEANS POSSIBLE.", "BEWARE FOR YOUR LIVES!"],
)
case(
    'epub "heading" mid-sentence joins the next line',
    "## THE DOCUMENT WILL\nCONSTITUTE YOUR CONTRACT.\n",
    "P1\n",
    ["THE DOCUMENT WILL CONSTITUTE YOUR CONTRACT."],
)
case("sentence end starts a new paragraph", "One.\nTwo.\n", "P1\nP2\n", ["One.", "Two."])
case(
    "chapter heading and epub marker skipped",
    "## Chapter 1\n{p.15 (carried)}\nText.\n===== x.html =====\n",
    "P1\n",
    ["Text."],
)

# --- operations ---------------------------------------------------------------
case(
    "cut exact text",
    "He felt uneasy. He sat down.\n",
    'P1\n  cut "He felt uneasy. "\n',
    ["He sat down."],
)
case("cut a range", "A one. B two. C three.\n", 'P1\n  cut "B" .. "two. "\n', ["A one. C three."])
case(
    "cut a dash aside keeps a space",
    "All the students—with one exception—were here.\n",
    'P1\n  cut "—with one exception—"\n',
    ["All the students were here."],
)
case(
    "cut before closing punctuation leaves none dangling",
    "He left, slowly.\n",
    'P1\n  cut ", slowly"\n',
    ["He left."],
)
case(
    "keep-from / keep-to",
    "X. Keep this part. Y.\n",
    'P1\n  keep-from "Keep"\n  keep-to "part."\n',
    ["Keep this part."],
)
case(
    "swap",
    "the headmaster\u2019s office\n",
    'P1\n  swap "headmaster\u2019s" => "headmistress\u2019s"\n',
    ["the headmistress\u2019s office"],
)
case(
    "swap a range",
    "A one. B two. C three.\n",
    'P1\n  swap "B" .. "two." => "Bee."\n',
    ["A one. Bee. C three."],
)
case(
    "swap a range matches curly quotes at both ends",
    "He said, “Go now,” and went. Then.\n",
    'P1\n  swap "\\"Go" .. "now,\\"" => "“Stay,”"\n',
    ["He said, “Stay,” and went. Then."],
)
case(
    'swap a range: "to" is looked for from "from" on',
    "x end. A b end. C.\n",
    'P1\n  swap "A" .. "end." => "Z."\n',
    ["x end. Z. C."],
)
case(
    'swap a range: "to" before "from" is an error',
    "A b. C d.\n",
    'P1\n  swap "C" .. "b." => "Z"\n',
    error="found 0 times",
)
case(
    'swap a range with an ambiguous "from" is an error',
    "A b. A c.\n",
    'P1\n  swap "A" .. "c." => "Z"\n',
    error="found 2 times",
)
case(
    "swap with three strings and no range is an error",
    "A b.\n",
    'P1\n  swap "A" "b" => "Z"\n',
    error="swap needs",
)
case("split", "First. Second.\n", 'P1\n  split "First."\n', ["First.", "Second."])
case('join with "+" and multi-P', "A.\nB.\nC.\n", "P1 P2\n+ P3\n", ["A. B. C."])
case(
    "new / add / pre",
    "Middle.\n",
    'P1\n  pre "Start."\n  add "End."\nnew "Fresh."\n',
    ["Start. Middle. End.", "Fresh."],
)
case(
    "typed space in anchor matches a no-break space",
    "Mr.\u00a0Smith left.\n",
    'P1\n  cut " left"\n  swap "Mr. Smith" => "He"\n',
    ["He."],
)
case(
    "straight quote in anchor matches curly",
    "He said, “Go.”\n",
    'P1\n  cut " \\"Go.\\""\n',
    ["He said,"],
)
case("escaped quote in new text", "X.\n", 'new "She said \\"hi.\\""\n', ['She said "hi."'])

# --- tidy and punctuation edge cases -------------------------------------------
case(
    '".38" keeps its space',
    "Inside was a .38 caliber revolver.\n",
    "P1\n",
    ["Inside was a .38 caliber revolver."],
)
case(
    "apostrophe word keeps its space",
    "Count \u2018em now.\n",
    'P1\n  swap "Count \u2018em" => "Count \u2019em"\n',
    ["Count \u2019em now."],
)
case(
    "apostrophe after a cut keeps its space",
    "Ask nicely. \u2019Cause why not.\n",
    'P1\n  cut "nicely. "\n',
    ["Ask \u2019Cause why not."],
)
case(
    "ellipsis spacing untouched",
    "“Good. For the record, then …”\n",
    "P1\n",
    ["“Good. For the record, then …”"],
)
case("double spaces collapse", "A  B.\n", "P1\n", ["A B."])


# --- lint and mend reports (stdout) -----------------------------------------------
def report(name, source, script, want_in, want_out=()):
    global fails
    with tempfile.TemporaryDirectory() as d:
        Path(os.path.join(d, "ch01.txt")).write_text(source, encoding="utf-8")
        sp = os.path.join(d, "s.edits")
        Path(sp).write_text("src 1\n" + script, encoding="utf-8")
        r = run([d, sp, os.path.join(d, "o.md")])
        ok = all(w in r.stdout for w in want_in) and not any(w in r.stdout for w in want_out)
        print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"\n  stdout: {r.stdout!r}"))
        fails += 0 if ok else 1


report("mend is reported", "self-\nmade man.\n", "P1\n", ["mended self- made → selfmade"])
report(
    "cut leaving two commas is flagged",
    "Yes, well, no.\n",
    'P1\n  cut "well"\n',
    ["two punctuation marks"],
)
report(
    "cut leaving a repeated word is flagged",
    "the big the dog.\n",
    'P1\n  cut "big "\n',
    ["repeated word"],
)
report("unclosed quote is flagged", "“Go, he said.\n", "P1\n", ["unbalanced double quotes"])
report(
    "speech running on to the next paragraph is not flagged",
    "“First part.\n“Second part.”\n",
    "P1\nP2\n",
    [],
    ["unbalanced"],
)

# --- comments -------------------------------------------------------------------
case("# comment after an operation", "A b.\n", 'P1   # keep it\n  cut " b"   # reason\n', ["A."])
case(
    "# inside quotes is text",
    "Item #3 here.\n",
    'P1\n  swap "#3" => "#4"   # renumber\n',
    ["Item #4 here."],
)

# --- errors ---------------------------------------------------------------------
case("missing anchor is an error", "Text.\n", 'P1\n  cut "absent"\n', error="found 0 times")
case("ambiguous anchor is an error", "a a.\n", 'P1\n  cut "a"\n', error="found 2 times")
case("unknown paragraph is an error", "Text.\n", "P9\n", error="no source paragraph P9")
case(
    "operation before a paragraph is an error",
    "Text.\n",
    '  cut "Text"\n',
    error="no current paragraph",
)
case("unknown operation is an error", "Text.\n", 'P1\n  delete "Text"\n', error="unknown operation")

# --- sidediff and applyedits number source paragraphs the same way ------------------


def _load_applyedits():
    spec = importlib.util.spec_from_file_location("applyedits", TOOL)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _sidediff_join_lines():
    tree = ast.parse(Path(os.path.join(HERE, "sidediff.py")).read_text(encoding="utf-8"))
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "join_lines")
    ns = {"re": re, "PAGE": re.compile(r"\{p\.(\d+)[^}]*\}")}
    exec(compile(ast.Module(body=[fn], type_ignores=[]), "sidediff.py", "exec"), ns)
    return ns["join_lines"]


def norm(t):
    return re.sub(r"\W+", " ", re.sub(r"(\w)- ?(\w)", r"\1\2", t)).split()[:6]


ae, jl = _load_applyedits(), _sidediff_join_lines()
bad = []
# The Carol canon without its "canon 1" marker, so both tools run their repair rules.
for path in sorted(glob.glob(os.path.join(FIXTURE, "work", "source", "ch*.txt"))):
    with open(path, encoding="utf-8") as f:
        lines = f.readlines()[2:]
    with tempfile.TemporaryDirectory() as d:
        legacy = os.path.join(d, "ch01.txt")
        Path(legacy).write_text("".join(lines), encoding="utf-8")
        a = ae.source_paras(legacy)
    b = [t for t, _, _ in jl(lines)]
    if len(a) != len(b) or any(norm(x) != norm(y) for x, y in zip(a, b, strict=False)):
        bad.append(os.path.basename(path))
if bad:
    fails += 1
    print(
        "FAIL paragraph numbering differs between applyedits and sidediff: {}".format(
            ", ".join(bad)
        )
    )
else:
    print(
        "ok   paragraph numbering agrees (applyedits --list = sidediff --from N:a-b), all chapters"
    )

# --- golden builds --------------------------------------------------------------
src = os.path.join(FIXTURE, "work", "source")
eds = sorted(glob.glob(os.path.join(FIXTURE, "10-draft", "ch*.edits")))
if len(eds) != 5:
    fails += 1
    print(f"FAIL golden: want 5 fixture scripts in {FIXTURE}, found {len(eds):d}")
for ed in eds:
    md = ed[: -len(".edits")] + ".md"
    with tempfile.TemporaryDirectory() as d:
        out = os.path.join(d, "x.md")
        r = run([src, ed, out])
        name = "golden " + os.path.basename(ed)
        if not os.path.exists(md):
            print(f"skip {name}: no {os.path.basename(md)} yet (a draft in progress)")
        elif r.returncode != 0:
            fails += 1
            print(f"FAIL {name}: {r.stderr.strip()}")
        elif Path(out).read_bytes() != Path(md).read_bytes():
            fails += 1
            print(f"FAIL {name}: rebuild differs from {os.path.basename(md)}")
        else:
            print(f"ok   {name}")

# --- .jabbic round trip: export all scripts, rebuild, compare --------------------
with tempfile.TemporaryDirectory() as d:
    jab = os.path.join(d, "cover.jabbic")
    book = FIXTURE
    r1 = subprocess.run(
        [sys.executable, "-I", os.path.join(HERE, "jabbic.py"), "export", book, jab],
        capture_output=True,
        text=True,
    )
    r2 = subprocess.run(
        [sys.executable, "-I", os.path.join(HERE, "jabbic.py"), "check", book, jab],
        capture_output=True,
        text=True,
    )
    if r1.returncode or r2.returncode:
        fails += 1
        print(f"FAIL jabbic round trip: {(r1.stderr + r2.stdout + r2.stderr).strip()[-300:]}")
    else:
        print(f"ok   jabbic round trip ({r2.stdout.strip()})")

print("\n{}".format("ALL PASS" if not fails else f"{fails:d} FAILED"))
sys.exit(1 if fails else 0)
