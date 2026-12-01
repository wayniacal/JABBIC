#!/usr/bin/env python3
"""Add one operation to an edit script, under the paragraph that holds the anchor.

Usage:
  python3 -I tools/addedit.py SOURCE_DIR SCRIPT.edits 'swap "old" => "new"   # reason'

It finds the source paragraph (in whichever `src` chapters the script uses)
that contains the operation's first quoted anchor, finds the line in the
script that starts that paragraph (`P12`, `P12 P13` or `+ P12`), and inserts
the operation after that line's existing operations. It refuses if the
anchor is in no used paragraph, or in more than one.

After editing, rebuild and run tests/side-by-side as usual.
"""

import importlib.util
import os
import re
import sys
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("applyedits", os.path.join(HERE, "applyedits.py"))
ae = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ae)

src_dir, script, op = sys.argv[1:4]
anchor = ae.strings(op, 0)[0]
lines = Path(script).read_text(encoding="utf-8").split("\n")

hits = []  # (line index of the P line)
cur_src, paras = None, None
for i, raw in enumerate(lines):
    line = ae.strip_comment(raw.strip())
    if not line:
        continue
    word = line.split()[0]
    if word == "src":
        cur_src = int(line.split()[1])
        paras = ae.source_paras(os.path.join(src_dir, f"ch{cur_src:02d}.txt"))
    elif re.fullmatch(r"P\d+", word) or word == "+":
        nums = [int(x) for x in re.findall(r"P(\d+)", line)]
        if any(anchor in paras[n - 1] for n in nums):
            hits.append(i)
        else:
            # straight quotes in the anchor may stand for curly ones
            pat = re.escape(anchor).replace('"', '["“”]').replace("'", "['\u2018\u2019]")
            if any(re.search(pat, paras[n - 1]) for n in nums):
                hits.append(i)
if len(hits) != 1:
    sys.exit(
        "anchor {!r} is in {:d} paragraphs used by the script (lines {})".format(
            anchor, len(hits), ", ".join(str(h + 1) for h in hits)
        )
    )
j = hits[0] + 1
while j < len(lines) and lines[j].startswith("  "):
    j += 1
lines.insert(j, "  " + op.strip())
Path(script).write_text("\n".join(lines), encoding="utf-8")
print(f"added at line {j + 1:d}, under: {lines[hits[0]].strip()}")
