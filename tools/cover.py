#!/usr/bin/env python3
"""Build the whole cover as one readable markdown file, from the .jabbic.

  python3 -I tools/cover.py BOOKDIR IN.jabbic OUT.md [--titles]

Builds every chapter with jabbic.py (which checks fingerprints and output
checksums), then joins them under "## Chapter N" headings. Working titles from
the specs are left out unless --titles is given: they can give the plot away
to a fresh reader. OUT.md is overwritten; its directory is created.
"""

import glob
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    args = [a for a in sys.argv[1:] if a != "--titles"]
    if len(args) != 3:
        sys.exit(__doc__)
    book, jab, out = args
    with tempfile.TemporaryDirectory() as d:
        r = subprocess.run(
            [sys.executable, "-I", os.path.join(HERE, "jabbic.py"), "build", book, jab, d],
            capture_output=True,
            text=True,
        )
        if r.returncode:
            sys.exit(r.stdout + r.stderr)
        title = re.search(r'^title "(.*)"$', Path(jab).read_text(encoding="utf-8"), re.M)
        parts = ["# {}\n".format(title.group(1) if title else os.path.basename(book.rstrip("/")))]
        for i, f in enumerate(sorted(glob.glob(os.path.join(d, "ch*.md"))), 1):
            t = Path(f).read_text(encoding="utf-8")
            m = re.match(r"# Ch \d+ · (.*)\n", t)
            head = "## Chapter {:d}{}\n".format(
                i, ": " + m.group(1) if m and "--titles" in sys.argv else ""
            )
            parts.append(re.sub(r"\A# .*\n", head, t).strip() + "\n")
    text = "\n".join(parts)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"{out}: {len(parts) - 1:d} chapters, {len(text.split()):d} words; {r.stdout.strip()}")


if __name__ == "__main__":
    main()
