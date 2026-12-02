#!/usr/bin/env python3
"""Self-contained checks for tools/jabbic.py (file format 0.5 and its compact form, 0.6).
No copyrighted fixture.

python3 -I tools/test_jabbic.py
"""

import hashlib
import importlib.util
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(HERE, "jabbic.py")
fails = []

SOURCE = (
    "## Chapter 1\n"
    "Marley was dead, to begin with.\n\n"
    "There is no doubt whatever about that.\n\n"
    "Scrooge signed it, and the café was shut.\n\n"
    "The firm was known as Scrooge and Marley, then and for years after.\n"
)
EDITS = (
    "title Ch 01 · Test\n"
    "src 1\n"
    "P1\n"
    '  swap "dead" => "quite dead"   # FIX: test (CR-7, CR-12)\n'
    "P3\n"
    '  cut ", and the café was shut"   # CUT: test\n'
    'new "A new line of cover text."   # SPEC: test\n'
)


def run(*args):
    r = subprocess.run([sys.executable, "-I", TOOL, *args], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def check(name, ok, detail=""):
    if not ok:
        fails.append(name)
        print("FAIL", name, detail.strip()[:300])


def book(d, source=SOURCE, draft=True, edits=EDITS):
    os.makedirs(os.path.join(d, "work", "source"))
    os.makedirs(os.path.join(d, "10-draft"))
    with open(os.path.join(d, "work", "source", "ch01.txt"), "w", encoding="utf-8") as f:
        f.write(source)
    with open(os.path.join(d, "10-draft", "ch01.edits"), "w", encoding="utf-8") as f:
        f.write(edits)
    if draft:
        subprocess.run(
            [
                sys.executable,
                "-I",
                os.path.join(HERE, "applyedits.py"),
                os.path.join(d, "work", "source"),
                os.path.join(d, "10-draft", "ch01.edits"),
                os.path.join(d, "10-draft", "ch01.md"),
            ],
            check=True,
            capture_output=True,
        )


with tempfile.TemporaryDirectory() as t:
    b, j = os.path.join(t, "book"), os.path.join(t, "c.jabbic")
    book(b)
    code, out = run("export", b, j)
    check("export", code == 0, out)
    text = Path(j).read_text(encoding="utf-8")
    check("header 0.5", text.startswith("jabbic 0.5\nfp sha256-nfc-fold-12\n"), text[:80])
    check("ref words: the source's words, all chapters", "\nref words 34\n" in text, text)

    # Rarest first ("marley" and "was" are in more than one paragraph), ties
    # alphabetical; hashed (0.5).
    def h(w):
        return hashlib.sha256(w.encode("utf-8")).hexdigest()[:6]

    check(
        "signatures, hashed",
        re.search(
            r"^1 P1 [0-9a-f]{{12}} sig {},{},{}$".format(h("begin"), h("dead"), h("to")), text, re.M
        )
        is not None
        and re.search(
            r"^1 P3 [0-9a-f]{{12}} sig {},{},{}$".format(h("café"), h("it"), h("shut")), text, re.M
        )
        is not None,
        text[-200:],
    )
    check(
        "no source words in the fingerprint table",
        not re.search(r" sig .*[g-z]", text),
        text[-200:],
    )
    check("out line", "\nout 01 " in text, text)
    code, out = run("check", b, j)
    check("round trip", code == 0 and "all match the output checksums" in out, out)

    # NFC: a decomposed "e" + combining accent gives the same fingerprints as the
    # composed character.
    b2 = os.path.join(t, "book2")
    nfd = SOURCE.replace("caf\u00e9", "cafe\u0301")
    assert nfd != SOURCE
    book(b2, nfd, draft=False)
    code, out = run("build", b2, j, os.path.join(t, "o2"))
    check(
        "NFC: fingerprints and anchors match a decomposed source, same output bytes",
        code == 0 and "all match" in out,
        out,
    )

    # A changed source paragraph is refused before anything is built.
    b3 = os.path.join(t, "book3")
    book(b3, SOURCE.replace("no doubt", "some doubt").replace("Marley", "Marly"), draft=False)
    code, out = run("build", b3, j, os.path.join(t, "o3"))
    check("fingerprint refusal", code != 0 and "fingerprint mismatch" in out, out)

    # Changed new text builds, but the output checksum catches it.
    bad = os.path.join(t, "bad.jabbic")
    Path(bad).write_text(
        text.replace("A new line of cover text.", "A different line."), encoding="utf-8"
    )
    code, out = run("build", b, bad, os.path.join(t, "o4"))
    check("output checksum", code != 0 and "differ from the cover: 01" in out, out)

    # An unknown fingerprint method is refused.
    unk = os.path.join(t, "unk.jabbic")
    Path(unk).write_text(text.replace("fp sha256-nfc-fold-12", "fp md5-9"), encoding="utf-8")
    code, out = run("build", b, unk, os.path.join(t, "o5"))
    check("unknown method", code != 0 and "unknown fingerprint method" in out, out)

    # A 0.1 file (no fp line, no out lines) still builds.
    old = os.path.join(t, "old.jabbic")
    lines = [s for s in text.split("\n") if not s.startswith(("fp ", "out "))]
    lines[0] = "jabbic 0.1"
    Path(old).write_text("\n".join(lines), encoding="utf-8")
    code, out = run("build", b, old, os.path.join(t, "o6"))
    check("reads 0.1", code == 0 and "no output checksums" in out, out)

    # A 0.3 file ("first … last" hints, no ref words line) still builds and checks.
    v3 = os.path.join(t, "v3.jabbic")
    lines = [s for s in text.split("\n") if not s.startswith("ref words ")]
    lines[0] = "jabbic 0.3"
    lines = [re.sub(r" sig \S+$", ' "Marley was dead, …"', s) for s in lines]
    Path(v3).write_text("\n".join(lines), encoding="utf-8")
    code, out = run("build", b, v3, os.path.join(t, "o7"))
    check("reads 0.3", code == 0 and "all match" in out, out)
    code, out = run("stats", v3)
    check(
        "stats on 0.3: hints counted, no share",
        code == 0 and "source words quoted: 13 (7 in 2 anchors, 6 in" in out and "%" not in out,
        out,
    )

# 0.3: decision IDs move into the reason tag, and stats reads the file alone.
with tempfile.TemporaryDirectory() as t:
    b, j = os.path.join(t, "book"), os.path.join(t, "c.jabbic")
    book(b)
    run("export", b, j)
    text = Path(j).read_text(encoding="utf-8")
    check("reason tag carries decisions", "# [FIX CR-7 CR-12] test (CR-7, CR-12)" in text, text)
    code, out = run("stats", j)
    check(
        "stats",
        code == 0
        and "3 operations" in out
        and "FIX 1" in out
        and "CR-7 1" in out
        and "about 7 new words" in out,
        out,
    )
    # Anchors: "dead" (1 word) and ", and the café was shut" (6: the comma counts);
    # hashed signatures: none.
    check(
        "stats: source words quoted",
        "source words quoted: 7 (7 in 2 anchors, 0 in the fingerprint table), "
        "20.6% of the source's 34; anchors over 8 words: 0" in out,
        out,
    )
    # A 0.4 file (signatures as words) builds, and stats counts its signature words.
    v4 = os.path.join(t, "v4.jabbic")
    lines = text.split("\n")
    lines[0] = "jabbic 0.4"
    lines = [re.sub(r" sig \S+$", " sig begin,dead,to", s) for s in lines]
    Path(v4).write_text("\n".join(lines), encoding="utf-8")
    code, out = run("build", b, v4, os.path.join(t, "o8"))
    check("reads 0.4", code == 0 and "all match" in out, out)
    code, out = run("stats", v4)
    check(
        "stats on 0.4: signature words counted",
        "source words quoted: 13 (7 in 2 anchors, 6 in" in out,
        out,
    )
    # --source: the same canon elsewhere builds the same bytes; a changed copy is refused.
    other = os.path.join(t, "copy")
    os.makedirs(other)
    Path(os.path.join(other, "ch01.txt")).write_text(SOURCE, encoding="utf-8")
    code, out = run("build", b, j, os.path.join(t, "o9"), "--source", other)
    check("build --source", code == 0 and "all match" in out, out)
    Path(os.path.join(other, "ch01.txt")).write_text(
        SOURCE.replace("signed it", "sealed it"), encoding="utf-8"
    )
    code, out = run("build", b, j, os.path.join(t, "o10"), "--source", other)
    check(
        "build --source: fingerprints still checked",
        code != 0 and "fingerprint mismatch" in out,
        out,
    )
    code, out = run("build", b, j, os.path.join(t, "o11"), "--map", os.path.join(t, "none.txt"))
    check("--map needs --source", code != 0 and "--map needs --source" in out, out)

# 0.4: check warns on an anchor over 8 words, and still passes; the range form of swap builds.
with tempfile.TemporaryDirectory() as t:
    b, j = os.path.join(t, "book"), os.path.join(t, "c.jabbic")
    book(
        b,
        edits='src 1\nP4\n  cut " as Scrooge and Marley, then and for years after"   # [CUT]\n'
        'P1\n  swap "was dead," .. "begin with." => "was gone."   # [FIX]\n',
    )
    run("export", b, j)
    code, out = run("check", b, j)
    check(
        "check warns on a long anchor",
        code == 0
        and "WARN line" in out
        and "an anchor of 9 words (over 8)" in out
        and "all match" in out,
        out,
    )
    code, out = run("stats", j)
    check("stats counts anchors over 8 words", "anchors over 8 words: 1" in out, out)
    check(
        "stats: range swaps not netted",
        "about 0 new words (not netted: 1 range swaps, 2 words of new text)" in out,
        out,
    )
    check(
        "swap range in a .jabbic",
        "The firm was known.\n\nMarley was gone.\n"
        in Path(os.path.join(b, "10-draft", "ch01.md")).read_text(encoding="utf-8"),
        "",
    )

# cover.py: the whole cover as one file; --title for a cold read; --source for the baseline.
with tempfile.TemporaryDirectory() as t:
    b, j = os.path.join(t, "book"), os.path.join(t, "c.jabbic")
    book(
        b,
        source="canon 1\n\nI: The Start\n\nMarley was dead.\n\nScrooge knew it.\n",
        edits='title Ch 01 · The Start\nsrc 1\nP2\n  swap "dead" => "gone"   # FIX: test\nP3\n',
    )
    with open(os.path.join(b, "book.toml"), "w", encoding="utf-8") as f:
        f.write('title = "Marley (a cover of A Carol)"\n')
    run("export", b, j)

    def cover(*args):
        r = subprocess.run(
            [sys.executable, "-I", os.path.join(HERE, "cover.py"), *args],
            capture_output=True,
            text=True,
        )
        return r.returncode, r.stdout + r.stderr

    out = os.path.join(t, "out.md")
    code, msg = cover(b, j, out)
    got = Path(out).read_text(encoding="utf-8")
    check("cover: exit 0", code == 0, msg)
    check(
        "cover: book.toml title, bare chapter heading",
        got == "# Marley (a cover of A Carol)\n\n## Chapter 1\n\n"
        "Marley was gone.\n\nScrooge knew it.\n",
        got,
    )
    cover(b, j, out, "--titles", "--title", "Marley")
    got = Path(out).read_text(encoding="utf-8")
    check(
        "cover: --title replaces the first line; --titles keeps the script's title",
        got.startswith("# Marley\n\n## Chapter 1: The Start\n\nMarley was gone.\n"),
        got,
    )
    code, msg = cover("--source", b, out, "--title", "A Carol")
    got = Path(out).read_text(encoding="utf-8")
    check(
        "cover --source: canon's heading paragraph heads each chapter, no .jabbic",
        code == 0
        and got == "# A Carol\n\n## I: The Start\n\nMarley was dead.\n\nScrooge knew it.\n",
        msg + got,
    )
    code, msg = cover("--source", os.path.join(b, "work", "source"), out)
    check(
        "cover --source: a canon directory directly, titled by its name",
        code == 0
        and Path(out).read_text(encoding="utf-8").startswith("# source\n\n## I: The Start"),
        msg,
    )
    code, msg = cover("--source", t, out)
    check("cover --source: no canon is an error", code != 0 and "no work/source" in msg, msg)

# The compact forms (0.6 build-only, 0.7 portable): runs, joins, splits, cuts, swaps,
# new/add/pre, two sources.
CH1 = "canon 1\n" + "".join(f"Para {k:d} of one, word{k:d} here and there.\n" for k in range(1, 11))
CH2 = "canon 1\n" + "".join(f"Para {k:d} of two, item{k:d} here and there.\n" for k in range(1, 7))
TWO = (
    "title Ch 01 · Runs\nsrc 1\n"
    "P1   # [SPEC] a run of three\nP2\n\nP3\n"
    "P4 P5   # joined\n"
    'P6\n  swap "word6 here" => "word6 swapped"\n+ P7\n'
    'P8\n  split "of one,"\n'
    'P9\nP10\nnew "New text of the cover."\n'
    'src 2\nP1\n  cut "item1 here and"\nP2\nP3\n  add "Added."\nP4\n  pre "Pre."\nP5\nP6\n'
)
with tempfile.TemporaryDirectory() as t:
    b, full, small = (os.path.join(t, x) for x in ("book", "full.jabbic", "small.jabbic"))
    book(b, source=CH1, edits=TWO, draft=False)
    Path(os.path.join(b, "work", "source", "ch02.txt")).write_text(CH2, encoding="utf-8")
    Path(os.path.join(b, "10-draft", "ch02.edits")).write_text(
        'src 2\nP1\nP3\nP4\n  keep-to "of two,"\nP6\n', encoding="utf-8"
    )
    run("export", b, full)
    code, out = run("export", b, small, "--compact", "--build-only")
    check("compact: export", code == 0, out)
    s = Path(small).read_text(encoding="utf-8")
    spec = importlib.util.spec_from_file_location("jabbic", TOOL)
    jb = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(jb)

    def rh(src, a, z):
        ps = [jb.fp(p) for p in src.split("\n")[a : z + 1]]
        return hashlib.sha256(" ".join(ps).encode()).hexdigest()[:12]

    check("compact: header", s.startswith("jabbic 0.6\ncompact\nfp sha256-nfc-fold-12\n"), s[:60])
    check(
        "compact: runs as ranges, the rest as they were",
        f"\nsrc 1\nP1..P3@{rh(CH1, 1, 3)}\nP4@" in s
        and f"\nP9..P10@{rh(CH1, 9, 10)}\nnew " in s
        and f"\nP5..P6@{rh(CH2, 5, 6)}\nend\n" in s
        and "\nP2@" in s
        and "\n+ P7@" in s
        and s.split("chapter 02")[1].split("\n")[2].startswith("P1@"),
        s,
    )
    check(
        "compact: no comments, blank lines or fingerprint table",
        "#" not in s and "\n\n" not in s and "fingerprints" not in s and " sig " not in s,
        s,
    )
    code, out = run("check", b, small)
    check("compact: check", code == 0 and "all match the output checksums" in out, out)
    run("build", b, full, os.path.join(t, "o1"))
    code, out = run("build", b, small, os.path.join(t, "o2"))
    check(
        "compact: same bytes as the full build",
        code == 0
        and all(
            Path(t, "o1", c).read_bytes() == Path(t, "o2", c).read_bytes()
            for c in ("ch01.md", "ch02.md")
        ),
        out,
    )
    code, out = run("stats", small)
    check(
        "compact: stats",
        code == 0
        and f"compact (format 0.6, build-only), {len(s.encode()):d} bytes" in out
        and "20 source paragraphs referenced" in out,
        out,
    )
    # A paragraph changed inside a range is caught, and the range named.
    other = os.path.join(t, "other")
    os.makedirs(other)
    Path(other, "ch01.txt").write_text(CH1.replace("word2 here", "word2 HERE"), encoding="utf-8")
    Path(other, "ch02.txt").write_text(CH2, encoding="utf-8")
    code, out = run("build", b, small, os.path.join(t, "o3"), "--source", other)
    check(
        "compact: a changed paragraph in a range",
        code != 0 and "src 1 P1..P3 fingerprint mismatch" in out,
        out,
    )
    # Older readers refuse it; so does this one without the "compact" line, or with
    # the version line of a full file.
    for old in ("jabbic01", "jabbic02", "jabbic03", "jabbic04"):
        r = subprocess.run(
            [
                sys.executable,
                "-I",
                os.path.join(HERE, "attic", old + ".py"),
                "build",
                b,
                small,
                os.path.join(t, "o-" + old),
            ],
            capture_output=True,
            text=True,
        )
        check(f"compact: {old} refuses", r.returncode != 0 and "not a jabbic" in r.stderr, r.stderr)
    bad = os.path.join(t, "bad.jabbic")
    Path(bad).write_text(s.replace("\ncompact\n", "\n", 1), encoding="utf-8")
    code, out = run("build", b, bad, os.path.join(t, "o4"))
    check("compact: 0.6 needs the compact line", code != 0 and '"compact"' in out, out)
    Path(bad).write_text(s.replace("jabbic 0.6\ncompact\n", "jabbic 0.5\n", 1), encoding="utf-8")
    code, out = run("build", b, bad, os.path.join(t, "o5"))
    check("compact: a range in a 0.5 file", code != 0 and "unknown operation" in out, out)
    r = subprocess.run(
        [
            sys.executable,
            "-I",
            os.path.join(HERE, "align.py"),
            small,
            other,
            "-o",
            os.path.join(t, "map.txt"),
        ],
        capture_output=True,
        text=True,
    )
    check(
        "compact: align refuses",
        r.returncode != 0 and "build-only compact patch carries no signatures" in r.stderr,
        r.stderr,
    )
    code, out = run("build", b, small, os.path.join(t, "o6"), "--map", bad, "--source", other)
    check(
        "compact: build --map refuses build-only",
        code != 0 and "from the full .jabbic or a portable compact one" in out,
        out,
    )
    code, out = run("export", b, os.path.join(t, "again.jabbic"))
    check(
        "compact: the default export is unchanged",
        Path(t, "again.jabbic").read_bytes() == Path(full).read_bytes()
        and Path(full).read_text(encoding="utf-8").startswith("jabbic 0.5\n"),
        out,
    )

    # Portable (0.7, the default --compact): the build-only body, then the full file's table
    # by position.
    port = os.path.join(t, "port.jabbic")
    code, out = run("export", b, port, "--compact")
    p = Path(port).read_text(encoding="utf-8")
    pl = p.split("\n")
    check(
        "portable: header, then the build-only body",
        p.startswith("jabbic 0.7\ncompact\nfp sha256-nfc-fold-12\n")
        and pl[1 : pl.index("fingerprints")] == s.split("\n")[1:-1],
        p,
    )
    check(
        "portable: no comments, blank lines or full table lines",
        "#" not in p and "\n\n" not in p and " sig " not in p and "\n1 P1 " not in p,
        p,
    )
    ft = {}
    for line in Path(full).read_text(encoding="utf-8").split("\n"):
        f = line.split()
        if len(f) >= 3 and re.fullmatch(r"\d+ P\d+ [0-9a-f]{12}", " ".join(f[:3])):
            ft[(int(f[0]), int(f[1][1:]))] = (f[2], f[4].split(",") if len(f) > 4 else [])
    check("portable: the table holds the full file's, entry for entry", jb.read_table(pl) == ft)
    check(
        "portable: positional lines, +N for paragraphs not referenced",
        pl[-2].startswith("2 ") and pl[-2].count(" +") == 0 and len(pl[-2].split()) == 7,
        pl[-3:],
    )
    code, out = run("check", b, port)
    check("portable: check", code == 0 and "all match the output checksums" in out, out)
    run("build", b, port, os.path.join(t, "o7"))
    check(
        "portable: same bytes as the full build",
        all(
            Path(t, "o1", c).read_bytes() == Path(t, "o7", c).read_bytes()
            for c in ("ch01.md", "ch02.md")
        ),
    )
    code, out = run("export", b, os.path.join(t, "port2.jabbic"), "--compact")
    check(
        "portable: export is deterministic",
        Path(t, "port2.jabbic").read_bytes() == Path(port).read_bytes(),
    )
    code, out = run("stats", port)
    check(
        "portable: stats",
        code == 0 and f"format 0.7, portable: {len(ft):d} fingerprint table entries" in out,
        out,
    )
    code, out = run("build", b, port, os.path.join(t, "o8"), "--source", other)
    check(
        "portable: a changed paragraph: the range and the table entry named",
        code != 0
        and "src 1 P1..P3 fingerprint mismatch" in out
        and "fingerprint table: src 1 P2 fingerprint mismatch" in out,
        out,
    )
    e = ft[(2, 6)][0]
    Path(bad).write_text(p.replace(" " + e, " " + e[::-1]), encoding="utf-8")
    code, out = run("build", b, bad, os.path.join(t, "o9"))
    check(
        "portable: a wrong table entry is refused",
        code != 0 and "fingerprint table: src 2 P6 fingerprint mismatch" in out,
        out,
    )
    Path(bad).write_text(p.replace(" " + e, " " + e[:11]), encoding="utf-8")
    code, out = run("build", b, bad, os.path.join(t, "o10"))
    check("portable: a malformed table entry", code != 0 and "expected a table entry" in out, out)
    Path(bad).write_text(p.replace("\ncompact\n", "\n", 1), encoding="utf-8")
    code, out = run("build", b, bad, os.path.join(t, "o11"))
    check("portable: 0.7 needs the compact line", code != 0 and '"compact"' in out, out)
    # Every older reader refuses 0.7, release 0.8's (format 0.6, tools/attic/jabbic06.py) too.
    for old in ("jabbic01", "jabbic02", "jabbic03", "jabbic04", "jabbic06"):
        r = subprocess.run(
            [
                sys.executable,
                "-I",
                os.path.join(HERE, "attic", old + ".py"),
                "build",
                b,
                port,
                os.path.join(t, "q-" + old),
            ],
            capture_output=True,
            text=True,
        )
        check(
            f"portable: {old} refuses", r.returncode != 0 and "not a jabbic" in r.stderr, r.stderr
        )

    # Sparse: P2, inside P1..P3, is the only paragraph left out of the table at N = 2.
    sp = os.path.join(t, "sp.jabbic")
    code, out = run("export", b, sp, "--compact", "--sparse", "2")
    tab = jb.read_table(Path(sp).read_text(encoding="utf-8").split("\n"))
    check(
        "sparse: one entry left out",
        code == 0 and tab == {k: v for k, v in ft.items() if k != (1, 2)},
        out,
    )
    code, out = run("check", b, sp)
    check("sparse: check", code == 0 and "all match" in out, out)
    for args, msg in (
        (["--sparse", "2"], "need --compact"),
        (["--compact", "--build-only", "--sparse", "2"], "no fingerprint table to thin"),
        (["--compact", "--sparse", "1"], "2 or more"),
        (["--build-only"], "need --compact"),
    ):
        code, out = run("export", b, os.path.join(t, "x.jabbic"), *args)
        check(f"export {' '.join(args)}: refused", code != 0 and msg in out, out)

# The Carol fixture: the default export is byte for byte the committed file; compact
# rebuilds it.
with tempfile.TemporaryDirectory() as t:
    carol = os.path.join(os.path.dirname(HERE), "examples", "a-christmas-carol", "fixture")
    run("export", carol, os.path.join(t, "c.jabbic"))
    check(
        "Carol: default export unchanged",
        Path(t, "c.jabbic").read_bytes() == Path(carol, "carol-fixture.jabbic").read_bytes(),
    )
    for opts in (["--compact"], ["--compact", "--build-only"], ["--compact", "--sparse", "10"]):
        run("export", carol, os.path.join(t, "s.jabbic"), *opts)
        code, out = run("check", carol, os.path.join(t, "s.jabbic"))
        check(f"Carol: {' '.join(opts)} checks", code == 0 and "all match" in out, out)

# The signature's rarity and word rules, directly.
spec = importlib.util.spec_from_file_location("jabbic", TOOL)
jb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(jb)
check(
    "sighash: 6 hex of sha256",
    jb.sighash("café") == hashlib.sha256("café".encode()).hexdigest()[:6],
)
check(
    "signature: rarest first, ties alphabetical",
    jb.signer(["a b c", "a b d", "a x"])("a b c d") == ["c", "d", "b"],
)
check(
    "signature words: lowercased, NFC, curly apostrophes folded",
    jb.words("Don\u2019t STOP cafe\u0301 — 1960s") == ["don't", "stop", "café", "1960s"],
)

print("ALL PASS" if not fails else "{:d} FAILED: {}".format(len(fails), ", ".join(fails)))
sys.exit(1 if fails else 0)
