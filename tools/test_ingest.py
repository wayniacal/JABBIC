#!/usr/bin/env python3
"""Self-contained checks for tools/ingest.py and the "canon 1" marker. Builds its own epub.

python3 -I tools/test_ingest.py
"""

import hashlib
import os
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
fails = []

CONTAINER = """<?xml version="1.0"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
  <rootfiles><rootfile full-path="OEBPS/content.opf" \
media-type="application/oebps-package+xml"/></rootfiles>
</container>"""
OPF = """<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="id">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title>Tiny</dc:title></metadata>
  <manifest>
    <item id="tp" href="text/titlepage.xhtml" media-type="application/xhtml+xml"/>
    <item id="c1" href="text/chapter%201.xhtml" media-type="application/xhtml+xml"/>
    <item id="c2" href="text/chapter-2.xhtml" media-type="application/xhtml+xml"/>
  </manifest>
  <spine><itemref idref="tp"/><itemref idref="c1"/><itemref idref="c2"/></spine>
</package>"""
PAGE = """<?xml version="1.0" encoding="utf-8"?>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops">
<head><title>Not text</title></head>
<body epub:type="%s">%s</body></html>"""
TITLEPAGE = PAGE % ("frontmatter", '<section epub:type="titlepage"><h1>A Tiny Book</h1></section>')
CH1 = PAGE % (
    "bodymatter",
    """
<section epub:type="chapter"><h2>Chapter 1</h2>
<p>It was a won\u00adder\u00adful <em>cafe\u0301</em> in a breezy spot\ufeff—say
   <abbr>St.</abbr>\u00a0Paul\u2019s.<a href="n.xhtml#1" epub:type="noteref">1</a></p>
<blockquote><p><span>“God bless you, merry gentleman,</span><br/>
<span>May nothing you dismay</span></p></blockquote>
<p>and the singer fled. A word broken ap-</p>
<p>propriate to it.</p>
</section>""",
)
CH2 = PAGE % (
    "bodymatter",
    """
<section epub:type="chapter"><hgroup><h2><span>Stave</span> <span>II</span></h2>\
<p>The End</p></hgroup>
<p>He went home.</p></section>""",
)
WANT1 = (
    "canon 1\n\nChapter 1\n\n"
    "It was a wonderful caf\u00e9 in a breezy spot—say St.\u00a0Paul\u2019s."
    "\n\n"
    "“God bless you, merry gentleman, May nothing you dismay\n\n"
    "and the singer fled. A word broken ap-\n\n"
    "propriate to it.\n"
)
WANT2 = "canon 1\n\nStave II: The End\n\nHe went home.\n"


def check(name, ok, detail=""):
    if not ok:
        fails.append(name)
        print("FAIL", name, str(detail).strip()[:400])


def run(tool, *args):
    r = subprocess.run(
        [sys.executable, "-I", os.path.join(HERE, tool), *args],
        capture_output=True,
        text=True,
    )
    return r.returncode, r.stdout + r.stderr


with tempfile.TemporaryDirectory() as t:
    epub, book = os.path.join(t, "tiny.epub"), os.path.join(t, "book")
    with zipfile.ZipFile(epub, "w") as z:
        z.writestr("mimetype", "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        z.writestr("META-INF/container.xml", CONTAINER)
        z.writestr("OEBPS/content.opf", OPF)
        z.writestr("OEBPS/text/titlepage.xhtml", TITLEPAGE)
        z.writestr("OEBPS/text/chapter 1.xhtml", CH1)
        z.writestr("OEBPS/text/chapter-2.xhtml", CH2)
    code, out = run("ingest.py", epub, book)
    check("ingest runs", code == 0, out)
    src = os.path.join(book, "work", "source")
    check(
        "two chapters, titlepage skipped",
        sorted(os.listdir(src)) == ["MANIFEST.txt", "ch01.txt", "ch02.txt"]
        and "skipped OEBPS/text/titlepage.xhtml: epub:type frontmatter titlepage" in out,
        out,
    )
    got1 = Path(os.path.join(src, "ch01.txt")).read_text(encoding="utf-8")
    got2 = Path(os.path.join(src, "ch02.txt")).read_text(encoding="utf-8")
    check(
        "ch01: soft hyphen, word joiner, noteref gone; NFC; <br/> a space; NBSP kept",
        got1 == WANT1,
        repr(got1),
    )
    check("ch02: hgroup is one heading paragraph", got2 == WANT2, repr(got2))

    def sha(p):
        return hashlib.sha256(Path(p).read_bytes()).hexdigest()

    man = Path(os.path.join(src, "MANIFEST.txt")).read_text(encoding="utf-8").split("\n")
    check(
        "manifest",
        man[:5]
        == [
            f"epub {sha(epub)} tiny.epub",
            "ch01.txt\tChapter 1\t5\t{}".format(sha(os.path.join(src, "ch01.txt"))),
            "ch02.txt\tStave II: The End\t2\t{}".format(sha(os.path.join(src, "ch02.txt"))),
            "skip\tOEBPS/text/titlepage.xhtml\tepub:type frontmatter titlepage\t1",
            "",
        ],
        man,
    )

    # The marker: each line is one paragraph. Without it, P3 and P4 would be joined
    # ("dismay" lacks end punctuation; "and" is lowercase) and "ap-" mended into P5.
    code, out = run("applyedits.py", src, "--list", "1")
    check(
        "applyedits --list reads 5 paragraphs",
        code == 0 and out.count("\nP") == 4 and "P5 " in out,
        out,
    )
    ed, md = os.path.join(t, "ch01.edits"), os.path.join(t, "ch01.md")
    with open(ed, "w", encoding="utf-8") as f:
        f.write(
            'title Test\nsrc 1\nP2\n  swap "breezy spot—say" => "windy spot—say"\n'
            '  swap "wonderful café" => "fine café"\nP3\nP4\nP5\n'
        )
    code, out = run("applyedits.py", src, ed, md)
    check("build against canon", code == 0 and "mended" not in out, out)
    built = Path(md).read_text(encoding="utf-8") if code == 0 else ""
    check(
        "canon paragraphs not joined or mended",
        built.split("\n\n")[2:]
        == [
            "“God bless you, merry gentleman, May nothing you dismay",
            "and the singer fled. A word broken ap-",
            "propriate to it.\n",
        ],
        repr(built),
    )
    code, out = run("sidediff.py", src, md, "--from", "1")
    check("sidediff reads canon", code == 0 and "VERBATIM 3" in out and "p.None" not in out, out)

    code, out = run("ingest.py", epub, book)
    check("re-ingest over its own output", code == 0, out)
    with open(os.path.join(src, "ch03.txt"), "w", encoding="utf-8") as f:
        f.write("## Chapter 3\nhand-repaired text\n")
    code, out = run("ingest.py", epub, book)
    check("refuses a source dir it did not write", code != 0 and "not overwriting" in out, out)

# Plain text, Project Gutenberg style: BOM, CRLF, header and footer, hard wraps, "--", _italics_.
GUT = (
    "﻿The Project Gutenberg eBook of Tiny\r\n\r\nTitle: Tiny\r\n\r\n"
    "*** START OF THE PROJECT GUTENBERG EBOOK TINY ***\r\n\r\n\r\nTINY\r\n\r\nPREFACE\r\n\r\n"
    "A word to the reader,\r\nin two lines.\r\n\r\nCONTENTS\r\n\r\nStave I: One\r\nStave "
    "II: Two\r\n\r\n\r\n"
    "STAVE I:  ONE\r\n\r\nMARLEY was dead: to begin\r\nwith. A breezy spot--say\r\nSaint "
    "Paul's for instance--\r\n"
    'literally _so_ weak.\r\n\r\n        "God bless you,\r\n         merry gentleman!"\r\n\r\n'
    "STAVE II:  TWO\r\n\r\nHe went home.\r\n\r\n*** END OF THE PROJECT GUTENBERG EBOOK TINY "
    "***\r\n\r\n"
    "License text\r\nmore license.\r\n"
)
with tempfile.TemporaryDirectory() as t:
    txt, out = os.path.join(t, "tiny.txt"), os.path.join(t, "canon")
    Path(txt).write_bytes(GUT.encode("utf-8"))
    code, log = run("ingest.py", txt, "-o", out)
    check(
        "text: ingest -o",
        code == 0 and sorted(os.listdir(out)) == ["MANIFEST.txt", "ch01.txt", "ch02.txt"],
        log,
    )
    got = Path(os.path.join(out, "ch01.txt")).read_text(encoding="utf-8") if code == 0 else ""
    check(
        'text: unwrapped, "--" joined, italics dropped, verse one paragraph',
        got
        == (
            "canon 1\n\nSTAVE I: ONE\n\nMARLEY was dead: to begin with. A breezy spot--say "
            "Saint Paul's for "
            'instance--literally so weak.\n\n"God bless you, merry gentleman!"\n'
        ),
        repr(got),
    )
    check(
        "text: chapter 2, footer gone",
        code == 0
        and Path(os.path.join(out, "ch02.txt")).read_text(encoding="utf-8")
        == "canon 1\n\nSTAVE II: TWO\n\nHe went home.\n",
        "",
    )
    check(
        "text: skips reported",
        "skipped tiny.txt lines 1-5: Project Gutenberg header (3 paragraphs)" in log
        and "skipped tiny.txt lines 8-17: front matter, before the first heading (5 paragraphs)"
        in log
        and "skipped tiny.txt line 35 on: Project Gutenberg footer (2 paragraphs)" in log,
        log,
    )
    man = Path(os.path.join(out, "MANIFEST.txt")).read_text(encoding="utf-8") if code == 0 else ""
    check(
        "text: manifest names the kind",
        man.startswith("text {} tiny.txt\n".format(hashlib.sha256(GUT.encode("utf-8")).hexdigest()))
        and "ch01.txt\tSTAVE I: ONE\t3\t" in man,
        man,
    )
    code, log = run("ingest.py", txt, "-o", os.path.join(t, "c2"), "--heading", r"^STAVE II\b")
    check(
        "text: --heading",
        code == 0 and "ch01.txt     2 paragraphs" in log and "ch02" not in log,
        log,
    )
    code, log = run("ingest.py", txt, "-o", os.path.join(t, "c3"), "--heading", r"^Chapter \d")
    check("text: no heading matches, refused", code != 0 and "no heading matches" in log, log)
    tail = GUT.replace(
        "He went home.\r\n",
        "He went home.\r\n\r\n    THE END\r\n\r\nMORE TINY BOOKS\r\n\r\nTiny Two\r\n",
    )
    txt2 = os.path.join(t, "tail.txt")
    Path(txt2).write_bytes(tail.encode("utf-8"))
    code, log = run("ingest.py", txt2, "-o", os.path.join(t, "c4"))
    check(
        "text: without --end, back matter stays",
        code == 0
        and Path(os.path.join(t, "c4", "ch02.txt"))
        .read_text(encoding="utf-8")
        .endswith("He went home.\n\nTHE END\n\nMORE TINY BOOKS\n\nTiny Two\n"),
        log,
    )
    code, log = run("ingest.py", txt2, "-o", os.path.join(t, "c5"), "--end", r"^THE END$")
    check(
        "text: --end cuts back matter",
        code == 0
        and Path(os.path.join(t, "c5", "ch02.txt")).read_text(encoding="utf-8")
        == "canon 1\n\nSTAVE II: TWO\n\nHe went home.\n"
        and "skipped tail.txt line 35 on: back matter, from --end (3 paragraphs)" in log,
        log,
    )
    code, log = run("ingest.py", txt2, "-o", os.path.join(t, "c6"), "--end", "(")
    check("text: bad --end refused", code != 0 and "--end" in log, log)

    md = os.path.join(t, "tiny.md")
    Path(md).write_text(
        "# Tiny\n\nby someone\n\n## One\nIt was *very* dark\nand **cold**.\n\n"
        "## Two\n\nThe _end_.\n",
        encoding="utf-8",
    )
    code, log = run("ingest.py", md, "-o", os.path.join(t, "md"))
    got = (
        [
            Path(os.path.join(t, "md", f)).read_text(encoding="utf-8")
            for f in ("ch01.txt", "ch02.txt", "ch03.txt")
        ]
        if code == 0 and len(os.listdir(os.path.join(t, "md"))) == 4
        else []
    )
    check(
        "markdown: # lines split chapters, marks dropped",
        got
        == [
            "canon 1\n\nTiny\n\nby someone\n",
            "canon 1\n\nOne\n\nIt was very dark and cold.\n",
            "canon 1\n\nTwo\n\nThe end.\n",
        ],
        log + repr(got),
    )

    html = os.path.join(t, "tiny.html")
    Path(html).write_text(
        "<html><body><p>*** START OF THE PROJECT GUTENBERG EBOOK TINY "
        "***</p><h1>Tiny</h1><h2>Contents</h2>"
        "<p>Stave I</p><h2>Chapter 0</h2><h2>STAVE I</h2><p>It was "
        "<i>dark</i>.</p><h2>STAVE II</h2><p>Then light.</p>"
        "<p>*** END OF THE PROJECT GUTENBERG EBOOK TINY ***</p><p>license</p></body></html>",
        encoding="utf-8",
    )
    code, log = run("ingest.py", html, "-o", os.path.join(t, "h"))
    check(
        "html: headings split chapters, front matter skipped",
        code == 0
        and Path(os.path.join(t, "h", "ch01.txt")).read_text(encoding="utf-8")
        == "canon 1\n\nSTAVE I\n\nIt was dark.\n"
        and "front matter, before the first heading (3 paragraphs)" in log
        and "ch02.txt" in log
        and "tiny.html paragraph 5: a heading with no text (1 paragraphs)" in log,
        log,
    )

import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "ae", os.path.join(os.path.dirname(os.path.abspath(__file__)), "applyedits.py")
)
ae = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ae)
# A typed space in an anchor matches a no-break space (clean epubs put them after "Mrs.").
_t = "said Mrs.\u00a0Dilber, \u201cit\u2019s so.\u201d"
check(
    "anchor matches a no-break space",
    ae.find(_t, "Mrs. Dilber", 1) == (5, 16) and ae.find(_t, "Mrs. Dilber, \"it's", 1) == (5, 23),
    _t,
)

print("ALL PASS" if not fails else "{:d} FAILED: {}".format(len(fails), ", ".join(fails)))
sys.exit(1 if fails else 0)
