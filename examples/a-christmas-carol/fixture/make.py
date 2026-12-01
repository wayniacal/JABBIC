#!/usr/bin/env python3
"""Write the test-fixture cover: 10-draft/ch01-05.edits against the Standard
Ebooks canon (../work/source), every operation type in every stave, with no
creative intent. Deterministic: the same canon gives the same scripts.

  python3 -I examples/a-christmas-carol/fixture/make.py
"""

import importlib.util
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.join(HERE, "..", "..", "..", "tools")
spec = importlib.util.spec_from_file_location("applyedits", os.path.join(TOOLS, "applyedits.py"))
ae = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ae)
SRC = os.path.join(HERE, "work", "source")  # a symlink to ../work/source
TYPES = [
    "cut",
    "swap",
    "swap-range",
    "keep-from",
    "keep-to",
    "split",
    "cut-range",
    "add",
    "pre",
    "new",
]


def q(s):
    return '"%s"' % s.replace('"', '\\"')


def grow(t, i, j, right=True, within=None):
    """The shortest unique 3-8 word span starting at word i (right) or ending at word j (left)."""
    ws = list(re.finditer(r"\S+", t))
    base = within or 0
    for n in range(3, 9):
        a, b = (i, i + n - 1) if right else (j - n + 1, j)
        if a < 0 or b >= len(ws) or ws[a].start() < base:
            return None
        s = t[ws[a].start() : ws[b].end()]
        if len(ae.matches(t[base:], s)) == 1:
            return s
    return None


def op(kind, t, tag):
    """One operation line for paragraph t, or None if t is too short for it."""
    w = len(t.split())
    if kind in ("add", "pre"):
        return "  %s %s" % (kind, q("[fixture %s %s]" % (kind, tag)))
    if kind == "new":
        return "new %s" % q("[fixture new paragraph %s]" % tag)
    if w < 16:
        return None
    if kind == "cut":
        a = grow(t, w * 2 // 5, 0)
        return a and "  cut %s" % q(a)
    if kind == "swap":
        a = grow(t, w * 3 // 5, 0)
        return a and "  swap %s => %s" % (q(a), q("[fixture swap %s]" % tag))
    if kind == "keep-from":
        a = grow(t, w // 4, 0)
        return a and "  keep-from %s" % q(a)
    if kind == "keep-to":
        a = grow(t, 0, w * 3 // 4, right=False)
        return a and "  keep-to %s" % q(a)
    if kind == "split":
        a = grow(t, 0, w // 2, right=False)
        return a and "  split %s" % q(a)
    a = grow(t, w // 5, 0)
    if not a:
        return None
    b = grow(t, 0, w // 2, right=False, within=t.index(a))
    if not b:
        return None
    if kind == "cut-range":
        return "  cut %s .. %s" % (q(a), q(b))
    return "  swap %s .. %s => %s" % (q(a), q(b), q("[fixture range swap %s]" % tag))


def script(n):
    paras = ae.source_paras(os.path.join(SRC, "ch%02d.txt" % n))
    m = len(paras)
    step = max(2, m // 20)
    out = ["title Stave %d (test fixture)" % n, "src %d" % n]
    t, k, used, want = 0, 1, 0, 0
    while k <= m:
        if k > 1 and k % 17 == 5:  # cut whole
            k += 1
            continue
        if k % 23 == 7 and k < m:  # two paragraphs joined
            out.append("P%d P%d" % (k, k + 1))
            k += 2
            continue
        if k % 29 == 11 and k < m:  # a "+" append
            out += ["P%d" % k, "+ P%d" % (k + 1)]
            k += 2
            continue
        out.append("P%d" % k)
        if k % step == 2 % step:
            want += 1
        line = op(TYPES[t % len(TYPES)], paras[k - 1], "%d.%d" % (n, k)) if want and k > 1 else None
        if line:  # the type due next, on the first paragraph long enough for it
            out.append(line)
            used, want, t = used + 1, want - 1, t + 1
        k += 1
    return out, used


def main():
    os.makedirs(os.path.join(HERE, "10-draft"), exist_ok=True)
    for n in range(1, 6):
        lines, used = script(n)
        ed = os.path.join(HERE, "10-draft", "ch%02d.edits" % n)
        with open(ed, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
        r = subprocess.run(
            [
                sys.executable,
                "-I",
                os.path.join(TOOLS, "applyedits.py"),
                SRC,
                ed,
                ed[: -len(".edits")] + ".md",
            ],
            capture_output=True,
            text=True,
        )
        if r.returncode:
            sys.exit("%s: %s" % (ed, r.stderr.strip()))
        kinds = {}
        for l in lines:
            w = l.split()[0]
            w = w + "-range" if w in ("cut", "swap") and '" .. "' in l else w
            kinds[w] = kinds.get(w, 0) + 1
        print(
            "ch%02d: %d paragraphs touched; %s"
            % (
                n,
                used,
                ", ".join(
                    "%s %d" % kv
                    for kv in sorted(kinds.items())
                    if not re.fullmatch(r"P\d+|title|src", kv[0])
                ),
            )
        )


if __name__ == "__main__":
    main()
