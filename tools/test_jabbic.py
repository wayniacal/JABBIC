#!/usr/bin/env python3
"""Self-contained checks for tools/jabbic.py (file format 0.5). No copyrighted fixture.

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
