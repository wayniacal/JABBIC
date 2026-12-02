#!/usr/bin/env python3
"""Self-contained checks for tools/align.py and jabbic.py build --map. Two tiny editions:
the other one moves a paragraph, splits one, changes a word, changes punctuation,
rewrites one, and adds a decoy before the frame.

  python3 -I tools/test_align.py
"""

import importlib.util
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
fails = []

REF = [
    "Chapter One",
    "Alpha walked to the harbour at dawn with a basket of herring.",
    "Bravo kept the lighthouse ledger in violet ink.",
    "Charlie mended nets beside the tarred capstan.",
    "Delta sang hymns while the kettle boiled.",
    "Echo counted gulls on the breakwater. Then she rowed the dinghy home across the grey bay.",
    "Foxtrot sold lanterns from a crooked barrow.",
    "Golf painted the hull the colour of ash and pitch.",
    "Hotel swept the chapel steps every Sunday morning.",
    "India wrote letters, slowly, to her cousin in Lisbon.",
    "Juliet whistled at the pier until the ferry came.",
    "Kilo locked the warehouse and pocketed the brass key.",
    "Lima walked home along the cliff path.",
]
OTHER = [
    "CHAPTER ONE",  # P1  capitals: sig
    "Juliet whistled at the pier until the ferry came, as the song "
    "says.",  # P2  decoy, before the frame
    REF[1],
    REF[3],
    REF[4],  # P3-P5 exact
    "Echo counted gulls on the breakwater.",  # P6  REF P6 split
    "Then she rowed the dinghy home across the grey bay.",  # P7
    REF[6],  # P8  exact
    "Golf painted the hull the color of ash and pitch.",  # P9  a changed word: fuzzy
    REF[8],  # P10 exact
    REF[2],  # P11 REF P3, moved: exact
    "India wrote letters; slowly; to her cousin in Lisbon.",  # P12 punctuation: sig
    "Juliet stood on the jetty for an hour, until at last the boat arrived.",  # P13 rewritten
    REF[11],
    REF[12],
]  # P14-P15 exact
EDITS = """title Test
src 1
P1
P2
  cut " at dawn"
P3
P4
P5
P6
  cut "Then she rowed" .. "the dinghy home"
P7
P8
  swap "the colour of ash" => "the shade of ash"
P9
P10
P11
  swap "whistled at the pier" => "waited at the pier"
  add "And then some."
P12
  keep-to "locked the warehouse"
P13
new "A new last line."
"""


def check(name, ok, detail=""):
    if not ok:
        fails.append(name)
        print("FAIL", name, str(detail).strip()[:600])


def run(tool, *args, stdin=None):
    r = subprocess.run(
        [sys.executable, "-I", os.path.join(HERE, tool), *args],
        capture_output=True,
        text=True,
        input=stdin,
    )
    return r.returncode, r.stdout + r.stderr


def canon(d, paras):
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "ch01.txt"), "w", encoding="utf-8") as f:
        f.write("canon 1\n\n" + "\n\n".join(paras) + "\n")


def lines(path):
    return {
        m.group(1): m.group(2)
        for m in re.finditer(
            r"^(\d+ P\d+) -> (.*?)\s*(?:#.*)?$", Path(path).read_text(encoding="utf-8"), re.M
        )
    }


with tempfile.TemporaryDirectory() as t:
    book, other, jab, mp = (os.path.join(t, x) for x in ("book", "other", "c.jabbic", "map.txt"))
    canon(os.path.join(book, "work", "source"), REF)
    canon(other, OTHER)
    os.makedirs(os.path.join(book, "10-draft"))
    Path(os.path.join(book, "10-draft", "ch01.edits")).write_text(EDITS, encoding="utf-8")
    code, out = run(
        "applyedits.py",
        os.path.join(book, "work", "source"),
        os.path.join(book, "10-draft", "ch01.edits"),
        os.path.join(book, "10-draft", "ch01.md"),
    )
    code, out = run("jabbic.py", "export", book, jab)
    check("export", code == 0, out)

    code, out = run("align.py", jab, other, "-o", mp)
    check(
        "align runs",
        code == 0
        and "exact 8, sig 2, fuzzy 1, ambiguous 2" in out
        and "13 source paragraphs" in out,
        out,
    )
    m = lines(mp)
    check(
        "level 1: exact, anywhere",
        m["1 P2"] == "1 P3 exact 1.00" and m["1 P13"] == "1 P15 exact 1.00",
        m,
    )
    check(
        "level 1: a moved paragraph is exact, out of order",
        m["1 P3"] == "1 P11 exact 1.00"
        and "1 P3 -> 1 P11 exact 1.00   # out of order" in Path(mp).read_text(encoding="utf-8"),
        m,
    )
    check(
        "level 2: signature (capitals, punctuation)",
        m["1 P1"] == "1 P1 sig 1.00" and m["1 P10"] == "1 P12 sig 1.00",
        m,
    )
    check(
        "level 3: fuzzy on the anchors (a changed word)",
        re.fullmatch(r"1 P9 fuzzy 0\.(8[5-9]|9\d)", m["1 P8"]),
        m,
    )
    check("split: proposed joined, ambiguous", m["1 P6"] == "1 P6+P7 fuzzy 1.00 ?", m)
    check(
        "order: the rewritten paragraph stays in its gap, not the better decoy",
        m["1 P11"].startswith("1 P13 fuzzy ") and m["1 P11"].endswith("?"),
        m,
    )
    text = Path(mp).read_text(encoding="utf-8")
    check(
        "ambiguous lines list candidates, commented out",
        re.search(
            r"^1 P11 -> .*# below the minimum 0.85\n#   1\) 1 P13 0\.\d\d Juliet stood", text, re.M
        ),
        text,
    )
    check(
        "map header",
        text.startswith("jabbic-map 1\ncover c.jabbic ") and "\nother ch01.txt " in text,
        text[:200],
    )

    code, out = run("align.py", jab, other, "-o", mp, "--report")
    rep = out.split("drift checks")
    check(
        "report: the ambiguous ones, most ambiguous first",
        code == 0
        and "2 of 13 source paragraphs ambiguous" in rep[0]
        and rep[0].index("1 P6 (") < rep[0].index("1 P11 (")
        and 'anchors: "whistled at the pier"' in rep[0],
        out,
    )
    check(
        "report: drift checks are non-exact, never exact",
        len(rep) == 2
        and rep[1].count(" -> ") == 2
        and " exact " not in rep[1]
        and "Alpha" not in out,
        out,
    )

    # Build refuses unconfirmed proposals; --accept-proposals builds them, and lists
    # what it couldn't apply.
    o1 = os.path.join(t, "o1")
    code, out = run("jabbic.py", "build", book, jab, o1, "--map", mp, "--source", other)
    check(
        'build refuses "?" lines',
        code != 0 and '2 lines still marked "?"' in out and not os.path.exists(o1),
        out,
    )
    code, out = run(
        "jabbic.py", "build", book, jab, o1, "--map", mp, "--source", other, "--accept-proposals"
    )
    check(
        "build --accept-proposals",
        code == 0 and "2 operations rejected" in out and "differ" in out,
        out,
    )
    rej = Path(os.path.join(o1, "REJECTS.txt")).read_text(encoding="utf-8") if code == 0 else ""
    check(
        "REJECTS: chapter, line, operation, reason",
        re.search(
            r'^01\t\d+\tswap "the colour of ash" => "the shade of ash"\tanchor \'the colour '
            r"of ash\' found 0 times$",
            rej,
            re.M,
        )
        and re.search(r'^01\t\d+\tswap "whistled at the pier" .*found 0 times$', rej, re.M),
        rej,
    )
    built = Path(os.path.join(o1, "ch01.md")).read_text(encoding="utf-8") if code == 0 else ""
    check(
        "split joined again, its cut applied; exact paragraphs fingerprinted",
        "Echo counted gulls on the breakwater. across the grey bay." in built
        and "Kilo locked the warehouse\n" in built
        and "Alpha walked to the harbour with" in built,
        built,
    )
    check(
        "a rejected swap leaves the paragraph, a later add still applies",
        "Juliet stood on the jetty for an hour, until at last the boat arrived. And then some."
        in built,
        built,
    )

    # --ask: take the split, leave the rewritten paragraph unmapped; the answers
    # become "human" lines.
    code, out = run("align.py", jab, other, "-o", mp, "--ask", stdin="1\nn\n")
    m = lines(mp)
    check(
        "ask: answers written as human",
        code == 0
        and m["1 P6"] == "1 P6+P7 human"
        and m["1 P11"] == "- human"
        and "nothing left in doubt" in out,
        out + str(m),
    )
    check(
        "ask: shows the anchors beside the candidate",
        '✗ "whistled at the pier"' in out and "| Juliet stood" in out,
        out,
    )
    code, out = run("align.py", jab, other, "-o", mp)
    check(
        "re-align keeps the human lines",
        lines(mp)["1 P6"] == "1 P6+P7 human" and "human 2" in out,
        out,
    )
    o2 = os.path.join(t, "o2")
    code, out = run("jabbic.py", "build", book, jab, o2, "--map", mp, "--source", other)
    rej = Path(os.path.join(o2, "REJECTS.txt")).read_text(encoding="utf-8") if code == 0 else ""
    check(
        "unmapped paragraph: its edits rejected, the build goes on",
        code == 0
        and re.search(r"^01\t\d+\tsrc 1 P11\tparagraph unmapped$", rej, re.M)
        and re.search(r'^01\t\d+\tadd "And then some."\tparagraph unmapped$', rej, re.M)
        and "4 operations rejected" in out,
        out + rej,
    )
    built = Path(os.path.join(o2, "ch01.md")).read_text(encoding="utf-8") if code == 0 else ""
    check(
        "unmapped paragraph left out", "Juliet" not in built and "A new last line." in built, built
    )

    # A stale map: "exact" to a paragraph whose fingerprint differs, or made from
    # another copy of the edition.
    bad = os.path.join(t, "bad.txt")
    Path(bad).write_text(
        Path(mp).read_text(encoding="utf-8").replace("1 P2 -> 1 P3 exact", "1 P2 -> 1 P4 exact"),
        encoding="utf-8",
    )
    code, out = run(
        "jabbic.py", "build", book, jab, os.path.join(t, "o3"), "--map", bad, "--source", other
    )
    check(
        "exact line checked against the fingerprint",
        code != 0 and 'mapped "exact" to 1 P4' in out,
        out,
    )
    canon(os.path.join(t, "other2"), [*OTHER[:-1], "Lima walked home."])
    code, out = run(
        "jabbic.py",
        "build",
        book,
        jab,
        os.path.join(t, "o4"),
        "--map",
        mp,
        "--source",
        os.path.join(t, "other2"),
    )
    check("map made from another copy is refused", code != 0 and "different copy" in out, out)

    # The same edition aligns as all exact, and builds the cover byte for byte through the map.
    code, out = run(
        "align.py",
        jab,
        os.path.join(book, "work", "source"),
        "-o",
        os.path.join(t, "self.txt"),
        "--report",
    )
    check(
        "same edition: all exact, nothing to report",
        code == 0 and "exact 13" in out and "0 of 13" in out and out.count(" -> ") == 0,
        out,
    )
    code, out = run(
        "jabbic.py",
        "build",
        book,
        jab,
        os.path.join(t, "o5"),
        "--map",
        os.path.join(t, "self.txt"),
        "--source",
        os.path.join(book, "work", "source"),
    )
    check(
        "same edition through a map: checksums match, no rejects",
        code == 0 and "all chapters match" in out and "0 operations rejected" in out,
        out,
    )


def body(path):
    """A map without its "cover" line (the patch's name and hash)."""
    return [
        s for s in Path(path).read_text(encoding="utf-8").split("\n") if not s.startswith("cover ")
    ]


def same_build(a, b):
    return sorted(os.listdir(a)) == sorted(os.listdir(b)) and all(
        Path(a, f).read_bytes() == Path(b, f).read_bytes()
        for f in os.listdir(a)
        if f.endswith(".md")
    )


def rejected(d):
    """REJECTS.txt without line numbers, which differ between a full and a compact patch."""
    rows = Path(d, "REJECTS.txt").read_text(encoding="utf-8").split("\n")[2:]
    return [re.sub(r"^(\S+)\t\d+\t", r"\1\t", s) for s in rows if s]


# The portable compact patch (0.7) aligns and builds through a map exactly as the full one;
# a sparse one leaves P4 (inside the range P3..P5) out of its table.
with tempfile.TemporaryDirectory() as t:
    book, other = os.path.join(t, "book"), os.path.join(t, "other")
    canon(os.path.join(book, "work", "source"), REF)
    canon(other, OTHER)
    os.makedirs(os.path.join(book, "10-draft"))
    Path(os.path.join(book, "10-draft", "ch01.edits")).write_text(EDITS, encoding="utf-8")
    run("jabbic.py", "export", book, os.path.join(t, "full.jabbic"))
    run("jabbic.py", "export", book, os.path.join(t, "port.jabbic"), "--compact")
    run("jabbic.py", "export", book, os.path.join(t, "sp.jabbic"), "--compact", "--sparse", "2")
    run("jabbic.py", "export", book, os.path.join(t, "bo.jabbic"), "--compact", "--build-only")
    for name in ("full", "port", "sp"):
        code, out = run(
            "align.py",
            os.path.join(t, name + ".jabbic"),
            other,
            "-o",
            os.path.join(t, name + ".txt"),
        )
        check(f"align {name}", code == 0, out)
    check(
        "portable: the same map as the full patch",
        body(os.path.join(t, "full.txt")) == body(os.path.join(t, "port.txt")),
        body(os.path.join(t, "port.txt")),
    )
    for name in ("full", "port"):
        code, out = run(
            "jabbic.py",
            "build",
            book,
            os.path.join(t, name + ".jabbic"),
            os.path.join(t, "o-" + name),
            "--map",
            os.path.join(t, name + ".txt"),
            "--source",
            other,
            "--accept-proposals",
        )
        check(f"build {name} through the map", code == 0 and "2 operations rejected" in out, out)
    check(
        "portable: the same chapters and rejects through the map",
        same_build(os.path.join(t, "o-full"), os.path.join(t, "o-port"))
        and rejected(os.path.join(t, "o-full")) == rejected(os.path.join(t, "o-port")),
    )
    m = lines(os.path.join(t, "sp.txt"))
    check(
        "sparse: P4 has no table entry and its gap's counts differ (P3 moved): ambiguous",
        m["1 P4"].endswith("?") and m["1 P5"] == "1 P5 exact 1.00",
        m,
    )
    code, out = run(
        "align.py", os.path.join(t, "bo.jabbic"), other, "-o", os.path.join(t, "bo.txt")
    )
    check(
        "build-only: align refuses",
        code != 0 and "build-only compact patch carries no signatures" in out,
        out,
    )

# Sparse: order alone places a paragraph with no table entry ("forced") when both
# neighbours are fixed and the counts match, and leaves it in doubt when they don't.
LONG = ["Heading"] + [f"Line {k:d} of the long run, with token{k:d} in it." for k in range(2, 12)]
with tempfile.TemporaryDirectory() as t:
    book, mp = os.path.join(t, "book"), os.path.join(t, "map.txt")
    canon(os.path.join(book, "work", "source"), LONG)
    os.makedirs(os.path.join(book, "10-draft"))
    Path(os.path.join(book, "10-draft", "ch01.edits")).write_text(
        "src 1\n" + "".join(f"P{k:d}\n" for k in range(1, 12)), encoding="utf-8"
    )
    jab = os.path.join(t, "sp.jabbic")
    run("jabbic.py", "export", book, jab, "--compact", "--sparse", "5")
    check(
        "sparse 5: the run's ends and every 5th paragraph",
        re.fullmatch(
            r"1 [0-9a-f]{18} \+4 [0-9a-f]{30} \+4 [0-9a-f]{30}",
            Path(jab).read_text(encoding="utf-8").split("\n")[-2],
        ),
        Path(jab).read_text(encoding="utf-8"),
    )
    upper = [p.upper() for p in LONG]  # no paragraph exact; signatures still match
    canon(os.path.join(t, "o1"), upper)
    code, out = run("align.py", jab, os.path.join(t, "o1"), "-o", mp)
    m = lines(mp)
    check(
        "sparse: forced by order, every target right",
        code == 0
        and "sig 3, forced 8" in out
        and all(m[f"1 P{k:d}"].startswith(f"1 P{k:d} ") for k in range(1, 12))
        and m["1 P4"] == "1 P4 forced 0.00",
        out + str(m),
    )
    os.remove(mp)
    canon(os.path.join(t, "o2"), [*upper[:3], "AN EXTRA PARAGRAPH.", *upper[3:]])
    code, out = run("align.py", jab, os.path.join(t, "o2"), "-o", mp)
    m = lines(mp)
    check(
        "sparse: an extra paragraph inside the gap leaves it in doubt, nothing forced there",
        code == 0
        and all(m[f"1 P{k:d}"].endswith("?") for k in range(2, 6))
        and all(m[f"1 P{k:d}"] == f"1 P{k + 1:d} forced 0.00" for k in range(7, 11)),
        out + str(m),
    )

# The Carol fixture against Gutenberg: the portable patch's map and map build equal the full
# one's; every target a sparse patch settles is the full patch's.
with tempfile.TemporaryDirectory() as t:
    ex = os.path.join(os.path.dirname(HERE), "examples", "a-christmas-carol")
    carol, gut = os.path.join(ex, "fixture"), os.path.join(ex, "editions", "gutenberg", "canon")
    res = {}
    for name, opts in (
        ("full", []),
        ("port", ["--compact"]),
        ("sp", ["--compact", "--sparse", "10"]),
    ):
        jab, mp = os.path.join(t, name + ".jabbic"), os.path.join(t, name + ".txt")
        run("jabbic.py", "export", carol, jab, *opts)
        code, out = run("align.py", jab, gut, "-o", mp)
        res[name] = out
        check(f"Carol: align {name}", code == 0, out)
        code, out = run(
            "jabbic.py",
            "build",
            carol,
            jab,
            os.path.join(t, "o-" + name),
            "--map",
            mp,
            "--source",
            gut,
            "--accept-proposals",
        )
        check(f"Carol: {name}: 13 rejects", code == 0 and "13 operations rejected" in out, out)
    check(
        "Carol: portable aligns as the full patch",
        body(os.path.join(t, "full.txt")) == body(os.path.join(t, "port.txt"))
        and "exact 297, sig 366, fuzzy 5, ambiguous 3" in res["port"],
        res["port"],
    )
    full, sp = lines(os.path.join(t, "full.txt")), lines(os.path.join(t, "sp.txt"))
    check(
        "Carol: sparse 10 settles every paragraph where the full patch does",
        "forced 216" in res["sp"]
        and "ambiguous 3" in res["sp"]
        and all(v.split()[:2] == full[r].split()[:2] for r, v in sp.items() if not v.endswith("?")),
        res["sp"],
    )
    check(
        "Carol: portable and sparse build the full patch's chapters, same rejects",
        all(
            same_build(os.path.join(t, "o-full"), os.path.join(t, "o-" + n)) for n in ("port", "sp")
        )
        and rejected(os.path.join(t, "o-full"))
        == rejected(os.path.join(t, "o-port"))
        == rejected(os.path.join(t, "o-sp")),
    )

spec = importlib.util.spec_from_file_location("align", os.path.join(HERE, "align.py"))
al = importlib.util.module_from_spec(spec)
spec.loader.exec_module(al)
check(
    'fold: quotes, dashes, "--", case, spacing',
    al.mfold("“Spot—say”  St. Paul\u2019s") == al.mfold('"spot--say" st. paul\'s'),
)
check(
    "partial: an exact substring scores 1",
    al.partial("the grey bay", "home across the grey bay.") == 1.0,
)
check(
    "partial: one changed letter scores high, unrelated text low",
    al.partial("the colour of ash", "painted the hull the color of ash and pitch") > 0.9
    and al.partial("the colour of ash", "hotel swept the chapel steps every sunday") < 0.6,
)

# build --map folds typography both ways; a reference build stays strict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import applyedits as ae  # noqa: E402

t = 'He said "no"--never, Bob\u2019s way.'
check(
    'strict build: a curly quote or em dash in the anchor does not find straight or "--"',
    ae.matches(t, "said “no”—never") == [],
)
ae.LOOSE = True
check(
    'map build: curly quotes and an em dash find straight quotes and "--"',
    ae.matches(t, "said “no”—never") == [(3, 19)],
)
check(
    "map build: a straight apostrophe still finds a curly one", len(ae.matches(t, "Bob's way")) == 1
)
check("map build: capitals still have to match", ae.matches("ONE. Two.", "One.") == [])
check(
    "map build: the exact match wins when there is one", ae.matches("a—b a--b", "a--b") == [(4, 8)]
)
ae.LOOSE = False

print("ALL PASS" if not fails else "{:d} FAILED: {}".format(len(fails), ", ".join(fails)))
sys.exit(1 if fails else 0)
