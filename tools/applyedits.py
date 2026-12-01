#!/usr/bin/env python3
"""Build a draft chapter by applying an edit script to the source text.

The drafter never writes out the source. It writes a short script of
operations on numbered source paragraphs, and this tool copies the text.

Usage:
  python3 -I tools/applyedits.py SOURCE_DIR --list N        # numbered paragraphs of source ch N
  python3 -I tools/applyedits.py SOURCE_DIR SCRIPT OUT.md   # apply a script

Script format (one operation per line; '#' outside quotes starts a comment, at
the start of a line or after an operation; blank lines ignored):

  title Ch 03 · The pledge         the draft's heading (written as "# ...")
  src 3                            which source chapter the P numbers refer to
  P12                              start a new draft paragraph from source P12
  P12 P13                          ... or from several source paragraphs, joined
  + P14                            append source P14 to the current draft paragraph
    cut "anchor"                   delete this exact text from the current paragraph
    cut "from" .. "to"             delete from the start of "from" to the end of "to"
    keep-from "anchor"             delete everything before "anchor"
    keep-to "anchor"               delete everything after the end of "anchor"
    swap "old" => "new"            replace exact text (old must occur once)
    swap "from" .. "to" => "new"   replace from the start of "from" to the end of "to"
    split "anchor"                 end the paragraph after "anchor"; the rest
                                   becomes the next draft paragraph
  new "text"                       a new paragraph of new text
  add "text"                       append new text to the current paragraph
  pre "text"                       prepend new text to the current paragraph

Anchors are matched exactly (curly quotes and dashes included; straight
quotes in an anchor also match curly ones, and a space matches a no-break
space). Each must occur once in the current paragraph, or the tool stops with
an error. In the range forms
("from" .. "to", for cut and swap), "to" is looked for from the start of
"from" on, and must occur once there. Inside "...", write \\" for a literal
double quote.

Source paragraphs are rebuilt the way sidediff.py does it: {p.N} markers
dropped, paragraphs split by page or line breaks rejoined, "ap- propriate"
style breaks mended. A source file whose first line is "canon 1" (written by
tools/ingest.py) is taken as it is: every non-blank line after it is one
paragraph.
"""

import os
import re
import sys

PAGE = re.compile(r"\{p\.(\d+)[^}]*\}")
CANON = "canon 1"  # first line of a tools/ingest.py chapter file
MENDS = []  # "ap-" + "propriate" joins, reported so a real "self-" + "made" can be caught


def source_paras(path):
    with open(path, encoding="utf-8") as f:
        lines = f.readlines()
    if lines and lines[0].rstrip("\n") == CANON:
        # Canon from tools/ingest.py: repairs already made, one paragraph per line.
        return [s.strip() for s in lines[1:] if s.strip()]
    paras, cur = [], None
    for raw in lines:
        line = raw.rstrip("\n")
        if PAGE.fullmatch(line.strip()) or not line.strip():
            continue
        if re.match(r"## Chapter \d+\s*$", line) or line.startswith("====="):
            continue
        # The epub marks some signs, headlines and screen text as headings: keep them.
        text = re.sub(r"^## ", "", line.strip())
        if cur is not None:
            ends = bool(re.search(r'[.!?]["”\u2019\']?$|:$', cur.rstrip()))
            if not ends or text[:1].islower():
                if re.search(r"[a-z]-$", cur):
                    w0 = re.search(r"(\w+)-$", cur).group(1)
                    w1 = re.match(r"\w*", text).group(0)
                    MENDS.append(f"{w0}- {w1} → {w0}{w1}")
                    cur = cur[:-1] + text  # "ap-" + "propriate"
                elif cur.endswith("—"):
                    cur = cur + text
                else:
                    cur = cur + " " + text
                continue
            paras.append(cur)
        cur = text
    if cur is not None:
        paras.append(cur)
    return paras


def strip_comment(line):
    """Drop a '#' comment that is outside any "quoted" argument."""
    inq, esc = False, False
    for i, c in enumerate(line):
        if esc:
            esc = False
        elif c == "\\":
            esc = True
        elif c == '"':
            inq = not inq
        elif c == "#" and not inq:
            return line[:i].rstrip()
    return line


def die(n, msg):
    sys.exit(f"line {n:d}: {msg}")


QUOTED = re.compile(r'"((?:[^"\\]|\\.)*)"')
LOOSE = False  # set by jabbic.py build --map: fold typography both ways (see matches)
EDITS = ("cut", "keep-from", "keep-to", "swap", "split")  # operations on the current paragraph


def strings(s, n):
    out = [m.group(1).replace('\\"', '"') for m in QUOTED.finditer(s)]
    if not out:
        die(n, 'expected a "quoted" argument')
    return out


def matches(text, anchor):
    """The (start, end) spans where anchor matches text: exactly, or failing that
    with straight quotes matching curly ones and a typed space matching a
    no-break, narrow no-break or hair space (clean epubs use them)."""
    hits = [(m.start(), m.end()) for m in re.finditer(re.escape(anchor), text)]
    if hits:
        return hits
    pat = re.escape(anchor).replace('"', '["“”]').replace("'", "['\u2018\u2019]")
    pat = pat.replace("\\ ", "[ \u00a0\u202f\u200a]")
    hits = [(m.start(), m.end()) for m in re.finditer(pat, text)]
    if hits or not LOOSE:
        return hits
    # Another edition (jabbic build --map only): typography folds both ways, so a
    # curly quote finds a straight one and an em dash finds "--". Words, case and
    # other punctuation still have to match. A reference build never gets here.
    fold = {
        '"': '["“”]',
        "“": '["“”]',
        "”": '["“”]',
        "'": "['\u2018\u2019]",
        "\u2018": "['\u2018\u2019]",
        "\u2019": "['\u2018\u2019]",
        "—": "(?:—|\u2013|--)",
        "\u2013": "(?:—|\u2013|--)",
        " ": "[ \u00a0\u202f\u200a]",
    }
    pat = "".join(fold.get(c, re.escape(c)) for c in anchor)
    return [(m.start(), m.end()) for m in re.finditer(pat, text)]


def find(text, anchor, n):
    hits = matches(text, anchor)
    if len(hits) != 1:
        die(n, f"anchor {anchor!r} found {len(hits):d} times in: {text[:70]}…")
    return hits[0]


def span(text, a, b, n):
    """ "a" .. "b": from the start of a to the end of b, b looked for from a on."""
    a0, _ = find(text, a, n)
    _, b1 = find(text[a0:], b, n)
    return a0, a0 + b1


def parse(line, n):
    """An operation in EDITS -> (word, anchors, new): the one anchor, or the two
    of a range, and a swap's new text (else None)."""
    word, args = line.split()[0], strings(line, n)
    ranged = re.search(r'"\s*\.\.\s*"', line) is not None
    if word == "swap":
        if "=>" not in line or len(args) not in (2, 3) or (len(args) == 3 and not ranged):
            die(n, 'swap needs "old" => "new" or "from" .. "to" => "new"')
        return word, args[:-1], args[-1]
    if word == "cut" and len(args) == 2 and ranged:
        return word, args, None
    return word, args[:1], None


def edit(cur, line, n):
    """Apply one operation in EDITS to paragraph cur. Returns (cur, rest):
    rest is the text a split leaves for the next paragraph, else None."""
    word, a, new = parse(line, n)
    a0, a1 = span(cur, a[0], a[1], n) if len(a) == 2 else find(cur, a[0], n)
    if word == "cut":
        return glue(cur[:a0], cur[a1:]), None
    if word == "swap":
        return cur[:a0] + new + cur[a1:], None
    if word == "keep-from":
        return cur[a0:], None
    if word == "keep-to":
        return cur[:a1], None
    return cur[:a1], cur[a1:]  # split


def glue(left, right):
    """Join the two sides of a cut, keeping a space between words."""
    if left[-1:].isalnum() and right[:1].isalnum():
        return left + " " + right
    return left + right


def tidy(t):
    t = re.sub(r"[ \t]+", " ", t).strip()
    # No space before closing punctuation, but keep "a .38" and "Count 'em".
    t = re.sub(r" ([,;:!?)]|\.(?!\d)|[\u2019”](?![A-Za-z]))", r"\1", t)
    t = re.sub(r"([(“\u2018]) ", r"\1", t)
    return t


LINT = [
    (r"\s{2,}", "double space"),
    (r"\s[,;:!?]", "space before punctuation"),
    (r"\s\.(?!\d|\.)", "space before a period"),
    (r"[,;:]\s*[,;:.]", "two punctuation marks in a row"),
    (r"(?<!\.)\.\.(?!\.)", "double period"),
    (r"“\s*”|\u2018\s*\u2019", "empty quotes"),
    (r"—\s*—", "two dashes in a row"),
    (r"^[,;:.!?)\u2019”]", "paragraph starts with punctuation"),
    (r"^[a-z]", "paragraph starts lowercase"),
    (r"\b(\w+) \1\b", "repeated word"),
]


def lint(paras):
    out = []
    for i, p in enumerate(paras, 1):
        for pat, what in LINT:
            for m in re.finditer(pat, p, flags=re.M | re.I if "repeated" in what else re.M):
                a = max(0, m.start() - 30)
                out.append(f"WARN P{i:d} {what}: …{p[a : m.end() + 30]}…")
        quotes = p.count("“") - p.count("”")
        # A speech that runs on into the next paragraph leaves its quote open,
        # and the next paragraph opens a new one: that's the convention, not a bug.
        if quotes == 1 and i < len(paras) and paras[i].startswith("“"):
            quotes = 0
        if quotes:
            out.append(f"WARN P{i:d} unbalanced double quotes ({quotes:+d}): {p[:60]}…")
    return out


def apply(lines, src_dir, before=None, skip=None):
    """Run an edit script (a list of lines). Returns (title, draft paragraphs).
    before(n, cur), if given, sees the paragraph just before the edit on line n.
    skip(n, why), if given, is called for an edit whose anchor isn't found once,
    and the edit is skipped; without it the script stops there."""
    paras, draft, title, cur = None, [], None, None

    def flush():
        nonlocal cur
        if cur is not None:
            t = tidy(cur)
            if t:
                draft.append(t)
        cur = None

    for n, raw in enumerate(lines, 1):
        line = strip_comment(raw.strip())
        if not line:
            continue
        word = line.split()[0]
        if word == "title":
            title = line[6:].strip()
        elif word == "src":
            paras = source_paras(os.path.join(src_dir, f"ch{int(line.split()[1]):02d}.txt"))
        elif re.fullmatch(r"P\d+", word) or word == "+":
            if paras is None:
                die(n, 'no "src" line yet')
            nums = re.findall(r"P(\d+)", line)
            if not nums:
                die(n, "expected paragraph numbers")
            for x in nums:
                if not 1 <= int(x) <= len(paras):
                    die(n, f"no source paragraph P{x}")
            text = " ".join(paras[int(x) - 1] for x in nums)
            if word == "+":
                if cur is None:
                    die(n, '"+" with no current paragraph')
                cur = cur + " " + text
            else:
                flush()
                cur = text
        elif word in ("new",):
            flush()
            cur = strings(line, n)[0]
        elif word in ("add", "pre"):
            if cur is None:
                die(n, f'"{word}" with no current paragraph')
            t = strings(line, n)[0]
            cur = (cur + " " + t) if word == "add" else (t + " " + cur)
        elif word in EDITS:
            if cur is None:
                die(n, f'"{word}" with no current paragraph')
            if before:
                before(n, cur)
            try:
                cur, rest = edit(cur, line, n)
            except SystemExit as e:
                if skip is None:
                    raise
                skip(n, re.sub(r"^line \d+: | in: .*$", "", str(e)))
                continue
            if rest is not None:
                flush()
                cur = rest
        else:
            die(n, f"unknown operation {word!r}")
    flush()
    return title, draft


def render(title, draft):
    return (f"# {title}\n\n" if title else "") + "\n\n".join(draft) + "\n"


def main():
    if len(sys.argv) == 4 and sys.argv[2] == "--list":
        paras = source_paras(os.path.join(sys.argv[1], f"ch{int(sys.argv[3]):02d}.txt"))
        for i, p in enumerate(paras, 1):
            words = len(p.split())
            print("P{:<3d} {:4d}w  {}{}".format(i, words, p[:70], "…" if len(p) > 70 else ""))
        return
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    src_dir, script, out = sys.argv[1:]
    with open(script, encoding="utf-8") as f:
        title, draft = apply(f.read().split("\n"), src_dir)
    with open(out, "w", encoding="utf-8") as f:
        f.write(render(title, draft))
    print(f"{out}: {len(draft):d} paragraphs, {sum(len(p.split()) for p in draft):d} words")
    for m in MENDS:
        print(f"mended {m}")
    for w in lint(draft):
        print(w)


if __name__ == "__main__":
    main()
