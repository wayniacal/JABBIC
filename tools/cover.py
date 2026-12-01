#!/usr/bin/env python3
"""Build the whole cover as one readable markdown file, from the .jabbic.

  python3 -I tools/cover.py BOOKDIR IN.jabbic OUT.md [--titles] [--title TEXT]
  python3 -I tools/cover.py --source BOOKDIR OUT.md [--title TEXT]

Builds every chapter with jabbic.py (which checks fingerprints and output
checksums), then joins them under "## Chapter N" headings. Working titles from
the scripts' title lines are left out unless --titles is given: they can give
the plot away to a fresh reader. The first line is "# " and the .jabbic's
title; --title TEXT replaces it, so a cold reader sees the bare title and not
"(a cover of ...)". OUT.md is overwritten; its directory is created.

--source builds the book itself, for a baseline read with the same prompt: every
chapter of BOOKDIR/work/source (or of BOOKDIR, if it holds the chNN.txt files),
no .jabbic needed. A canon chapter's first paragraph is its heading (ingest.py
puts it there) and becomes the "## " line; a paginated chapter is headed
"## Chapter N". The title defaults to the directory's name.
"""

import glob
import importlib.util
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))


def opt(a, name):
    if name not in a:
        return None
    i = a.index(name)
    if i + 1 >= len(a):
        sys.exit(__doc__)
    v = a[i + 1]
    del a[i : i + 2]
    return v


def from_jabbic(book, jab, titles):
    """(default title, [chapter text]) built from IN.jabbic, and jabbic.py's report."""
    with tempfile.TemporaryDirectory() as d:
        r = subprocess.run(
            [sys.executable, "-I", os.path.join(HERE, "jabbic.py"), "build", book, jab, d],
            capture_output=True,
            text=True,
        )
        if r.returncode:
            sys.exit(r.stdout + r.stderr)
        title = re.search(r'^title "(.*)"$', Path(jab).read_text(encoding="utf-8"), re.M)
        parts = []
        for i, f in enumerate(sorted(glob.glob(os.path.join(d, "ch*.md"))), 1):
            t = Path(f).read_text(encoding="utf-8")
            m = re.match(r"# Ch \d+ · (.*)\n", t)
            head = "## Chapter {:d}{}\n".format(i, ": " + m.group(1) if m and titles else "")
            parts.append(re.sub(r"\A# .*\n", head, t).strip() + "\n")
    return (title.group(1) if title else None), parts, r.stdout.strip()


def from_source(book):
    spec = importlib.util.spec_from_file_location(
        "applyedits", os.path.join(HERE, "applyedits.py")
    )
    ae = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ae)
    src = os.path.join(book, "work", "source")
    fs = sorted(glob.glob(os.path.join(src if os.path.isdir(src) else book, "ch[0-9]*.txt")))
    if not fs:
        sys.exit(f"{book}: no work/source/chNN.txt")
    parts = []
    for i, f in enumerate(fs, 1):
        paras = ae.source_paras(f)
        with open(f, encoding="utf-8") as fh:
            canon = fh.readline().rstrip("\n") == ae.CANON
        head, body = (paras[0], paras[1:]) if canon and paras else (f"Chapter {i:d}", paras)
        parts.append("## {}\n\n{}\n".format(head, "\n\n".join(body)))
    return parts, f"{len(fs):d} source chapters"


def main():
    a = sys.argv[1:]
    title = opt(a, "--title")
    source = "--source" in a
    titles = "--titles" in a
    a = [x for x in a if x not in ("--source", "--titles")]
    if source:
        if len(a) != 2 or titles:
            sys.exit(__doc__)
        book, out = a
        parts, note = from_source(book)
        default = None
    else:
        if len(a) != 3:
            sys.exit(__doc__)
        book, jab, out = a
        default, parts, note = from_jabbic(book, jab, titles)
    title = title or default or os.path.basename(os.path.abspath(book))
    text = "\n".join([f"# {title}\n", *parts])
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"{out}: {len(parts):d} chapters, {len(text.split()):d} words; {note}")


if __name__ == "__main__":
    main()
