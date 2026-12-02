#!/usr/bin/env python3
"""Prototype .jabbic exporter and builder (file format 0.5 and its compact forms, 0.7
portable and 0.6 build-only, JABBIC release 0.9; spec: spec/DESIGN.md). Older
versions of this tool are in tools/attic/; this one builds 0.1 to 0.7 files.

  python3 -I tools/jabbic.py export BOOKDIR OUT.jabbic   # bundle 10-draft/chNN.edits
        [--compact]                          # portable compact patch, format 0.7 (below)
        [--compact --build-only]             # build-only, format 0.6: align can't read it
        [--compact --sparse N]               # experiment: 0.7, every Nth table entry in runs
  python3 -I tools/jabbic.py build  BOOKDIR IN.jabbic OUTDIR  # verify + rebuild chapters
        [--source CANON_DIR]                 # another copy of the canon
                                             # (default BOOKDIR/work/source)
        [--map MAP.txt --source OTHER_CANON] # another edition, through tools/align.py's map
        [--accept-proposals]                 # use map lines still marked ambiguous ("?")
  python3 -I tools/jabbic.py check  BOOKDIR IN.jabbic     # build to a temp dir, compare to
                                                           # the file's output checksums
                                                           # (0.1 files: to 10-draft);
                                                           # warn on anchors over 8 words
  python3 -I tools/jabbic.py stats  IN.jabbic           # counts from the file alone

A .jabbic is one UTF-8 file:

  jabbic 0.5
  fp sha256-nfc-fold-12                             the fingerprint method, by name
  title "..."                                       from BOOK/book.toml if present (0.6)
  author "..."                                      optional, from BOOK/book.toml (0.6)
  ref epub <sha256>
  ref src N <sha256 of work/source/chNN.txt>        one per source chapter used
  ref words N                                       the source's words, all chapters (0.4)
  out NN <sha256 of the built chNN.md>              one per cover chapter (0.2)
  chapter NN
  <the chapter's edit script, as applyedits.py reads it, except:>
    paragraph lines carry a fingerprint:  P12@3fa2c1b0e4d9   P12@.. P13@..
    ('@', not '#': '#' starts a comment, and 'P40#.. P41#..' would lose P41)
    a reason tag may lead a comment:       # [FIX CR-118 CR-122] ...   (0.3: decision IDs inside)
    swap may take a range:                 swap "from" .. "to" => "new"   (0.4)
  end
  ...
  fingerprints
  N P12 3fa2c1b0e4d9 sig 1a2b3c,4d5e6f,7a8b9c       every source paragraph referenced

The signature (0.5): the paragraph's three rarest words by document frequency
over the book's source paragraphs, rarest first, ties broken alphabetically,
each written as the first 6 hex digits of the sha256 of the word (UTF-8). A
word is a run of letters and digits, with inner apostrophes, after NFC, the
fingerprint's folding and lowercasing. It quotes nothing: align hashes the
other edition's words the same way. 0.4 wrote the words themselves; 0.1 to
0.3 a quoted "first words … last words" hint.

Fingerprint (sha256-nfc-fold-12): the paragraph text as applyedits rebuilds it,
Unicode NFC, curly quotes and dashes folded to ASCII, whitespace collapsed and
trimmed; sha256 of the UTF-8; first 12 hex digits. Build refuses any paragraph
whose fingerprint doesn't match, and reports any built chapter whose sha256
differs from its out line. 0.1 files (no fp line, no out lines) still build.

Building through a map (another edition): each source paragraph is taken from
the other edition's paragraph the map names. Fingerprints are checked only on
"exact" map lines. Every anchor must still be found, by applyedits' own rules.
An operation whose anchor isn't found once, or whose paragraph is unmapped,
is skipped and listed in OUTDIR/REJECTS.txt, like patch's .rej. Build refuses
a map with lines still marked "?" unless given --accept-proposals.

The compact forms are the full file with no comments and no blank lines, a
second line "compact", and each run of consecutive bare kept paragraphs
(P12@.. P13@.. on lines of their own, nothing under them, no "+") as one line,
each still its own output paragraph:

  P12..P40@<first 12 hex of sha256 of the run's fingerprints joined by spaces>

Portable (first line "jabbic 0.7") replaces the fingerprint table with a
positional one, a line per source chapter, its entries in paragraph order from P1:

  fingerprints
  1 +2 3fa2c1b0e4d91a2b3c4d5e6f7a8b9c +5 ...    fingerprint + signature hashes,
                                               run together; "+N": N paragraphs
                                               with no entry

Align and build --map read it as they read the full file. With --sparse N, only
paragraphs outside ranges, the ends of each range and every Nth paragraph
inside one get an entry; align places the rest by position ("forced").
Build-only (first line "jabbic 0.6") has no table, so align and build --map
refuse it. Each form builds the same bytes as the full file.
"""

import glob
import hashlib
import importlib.util
import os
import re
import sys
import tempfile
import tomllib
import unicodedata
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("applyedits", os.path.join(HERE, "applyedits.py"))
ae = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ae)

FOLD = str.maketrans({"\u2018": "'", "\u2019": "'", "“": '"', "”": '"', "—": "-", "\u2013": "-"})
TAGS = {"SPEC", "CUT", "FIX", "SEAM", "EPUB", "STYLE"}
VERSIONS = ("0.1", "0.2", "0.3", "0.4", "0.5", "0.6", "0.7")  # 0.6, 0.7: compact only
RANGE = re.compile(r"P(\d+)\.\.P(\d+)@([0-9a-f]{12})")
MAX_ANCHOR = 8  # words; DESIGN.md Q2


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


FP = "sha256-nfc-fold-12"


def fp(text):
    norm = re.sub(r"\s+", " ", unicodedata.normalize("NFC", text).translate(FOLD)).strip()
    return hashlib.sha256(norm.encode("utf-8")).hexdigest()[:12]


def runhash(fps):
    return hashlib.sha256(" ".join(fps).encode("ascii")).hexdigest()[:12]


def is_compact(text):
    return text[:1] in (["jabbic 0.6"], ["jabbic 0.7"])


def compact(lines, table=True, sparse=0):
    """A full export's lines -> a compact form's: format 0.7 with the positional
    fingerprint table, or 0.6 (table=False) without. sparse=N keeps only the table
    entries outside ranges, at each range's ends and every Nth inside it."""
    k = next(i for i, s in enumerate(lines) if s.startswith("chapter "))
    body = []
    for raw in lines[k:]:
        if raw == "fingerprints":
            break
        s = ae.strip_comment(raw.strip())
        if s:
            body.append(s)

    def bare(i):
        m = re.fullmatch(r"P(\d+)@([0-9a-f]{12})", body[i])
        nxt = body[i + 1].split()[0] if i + 1 < len(body) else ""
        return m if m and nxt not in (*ae.EDITS, "add", "pre", "+") else None

    out, i = ["jabbic 0.7" if table else "jabbic 0.6", "compact", *lines[1:k]], 0
    listed, src = set(), None  # (source chapter, paragraph) given a table entry
    while i < len(body):
        m, j = bare(i), i + 1
        if body[i].startswith("src "):
            src = int(body[i].split()[1])
        if m:
            hs = [m.group(2)]
            while j < len(body) and (n := bare(j)) and int(n.group(1)) == int(m.group(1)) + len(hs):
                hs.append(n.group(2))
                j += 1
        if j - i > 1:
            a, b = int(m.group(1)), int(m.group(1)) + len(hs) - 1
            out.append(f"P{a:d}..P{b:d}@{runhash(hs)}")
            listed.update(
                (src, x) for x in range(a, b + 1) if not sparse or x == b or (x - a) % sparse == 0
            )
        else:
            out.append(body[i])
            listed.update((src, int(x)) for x in re.findall(r"\bP(\d+)@", body[i]))
        i = j
    if not table:
        return out
    out.append("fingerprints")
    tab = {}
    for s in lines[lines.index("fingerprints") + 1 :]:
        f = s.split()
        if len(f) >= 3 and (int(f[0]), int(f[1][1:])) in listed:
            tab.setdefault(int(f[0]), []).append(
                (int(f[1][1:]), f[2] + "".join(f[4].split(",") if len(f) > 4 else []))
            )
    for n, es in sorted(tab.items()):
        toks, pos = [str(n)], 1
        for x, e in sorted(es):
            toks += [f"+{x - pos:d}", e] if x > pos else [e]
            pos = x + 1
        out.append(" ".join(toks))
    return out


def read_table(text):
    """A 0.7 file's positional table -> {(n, k): (fingerprint, [signature hashes])}."""
    out = {}
    start = text.index("fingerprints") + 1 if "fingerprints" in text else len(text)
    for i, line in enumerate(text[start:], start + 1):
        if not line:
            continue
        n, *toks = line.split()
        if not n.isdigit():
            sys.exit(f"line {i:d}: expected a source chapter number, got {n!r}")
        pos = 1
        for t in toks:
            if re.fullmatch(r"\+[1-9]\d*", t):
                pos += int(t[1:])
            elif re.fullmatch(r"[0-9a-f]{12}(?:[0-9a-f]{6}){0,3}", t):
                out[(int(n), pos)] = (t[:12], [t[x : x + 6] for x in range(12, len(t), 6)])
                pos += 1
            else:
                sys.exit(
                    f"line {i:d}: expected a table entry (12 to 30 hex digits) or +N, got {t!r}"
                )
    return out


def src_path(book, n):
    return os.path.join(book, "work", "source", f"ch{n:02d}.txt")


def words(text):
    return re.findall(
        r"[^\W_]+(?:'[^\W_]+)*", unicodedata.normalize("NFC", text).translate(FOLD).lower()
    )


def book_paras(book):
    """Every source paragraph of the book, all chapters."""
    return [
        p
        for f in sorted(glob.glob(os.path.join(book, "work", "source", "ch[0-9][0-9].txt")))
        for p in ae.source_paras(f)
    ]


def sighash(w):
    return hashlib.sha256(w.encode("utf-8")).hexdigest()[:6]


def signer(paras):
    """sig(text): the three rarest words of text by document frequency over paras."""
    import collections

    df = collections.Counter(w for p in paras for w in set(words(p)))
    return lambda text: sorted(set(words(text)), key=lambda w: (df[w], w))[:3]


def anchors(text):
    """(line number, words) for every anchor in a .jabbic's chapter sections."""
    out, inside = [], False
    for i, raw in enumerate(text, 1):
        if raw.startswith("chapter ") or raw == "end":
            inside = raw != "end"
            continue
        body = ae.strip_comment(raw.strip())
        if inside and body and body.split()[0] in ae.EDITS:
            out += [(i, len(a.split())) for a in ae.parse(body, i)[1]]
    return out


def tag_comment(line):
    """'  cut "x"   # FIX: why (CR-118)' -> '  cut "x"   # [FIX CR-118] why (CR-118)'."""
    body = ae.strip_comment(line)
    rest = line[len(body) :]
    m = re.match(r"(\s*#\s*)(SPEC|CUT|FIX|SEAM|STYLE|epub|EPUB)\b[:,]?\s*(.*)", rest)
    if m:
        crs = sorted(set(re.findall(r"\bCR-\d+\b", m.group(3))), key=lambda c: int(c[3:]))
        return body + m.group(1) + "[{}] ".format(" ".join([m.group(2).upper(), *crs])) + m.group(3)
    return line


def export(book, out, small=False, table=True, sparse=0):
    paras_cache, used = {}, {}
    meta = {}
    if os.path.exists(os.path.join(book, "book.toml")):  # title and author, else the directory name
        with open(os.path.join(book, "book.toml"), "rb") as f:
            meta = tomllib.load(f)

    def q(v):
        return str(v).replace('"', '\\"')

    lines = [
        "jabbic 0.5",
        "fp " + FP,
        'title "{}"'.format(q(meta.get("title", os.path.basename(book.rstrip("/")) + " (cover)"))),
    ]
    if meta.get("author"):
        lines.append('author "{}"'.format(q(meta["author"])))
    manifest = os.path.join(book, "work", "source", "MANIFEST.txt")
    epub = glob.glob(os.path.join(book, "*.epub"))
    if os.path.exists(manifest):  # canon from tools/ingest.py names the epub it came from
        with open(manifest, encoding="utf-8") as f:
            lines.append(f"ref epub {f.readline().split()[1]}")
    elif epub:
        lines.append(f"ref epub {sha(epub[0])}")
    body = []
    srcs = set()
    for ed in sorted(glob.glob(os.path.join(book, "10-draft", "ch[0-9][0-9].edits"))):
        n = int(re.search(r"ch(\d+)\.edits$", ed).group(1))
        body.append(f"chapter {n:02d}")
        cur = None
        for raw in Path(ed).read_text(encoding="utf-8").split("\n"):
            s = ae.strip_comment(raw.strip())
            word = s.split()[0] if s else ""
            if word == "src":
                cur = int(s.split()[1])
                srcs.add(cur)
                if cur not in paras_cache:
                    paras_cache[cur] = ae.source_paras(src_path(book, cur))
            elif re.fullmatch(r"P\d+", word) or word == "+":

                def add_fp(m, cur=cur):
                    k = int(m.group(1))
                    t = paras_cache[cur][k - 1]
                    used[(cur, k)] = t
                    return f"P{k:d}@{fp(t)}"

                head = re.sub(r"\bP(\d+)\b", add_fp, ae.strip_comment(raw))
                raw = head + raw[len(ae.strip_comment(raw)) :]
            body.append(tag_comment(raw))
        body.append("end")
    for n in sorted(srcs):
        lines.append(f"ref src {n:d} {sha(src_path(book, n))}")
    paras = book_paras(book)
    lines.append(f"ref words {sum(len(p.split()) for p in paras):d}")
    lines += body
    lines.append("fingerprints")
    sig = signer(paras)
    for (n, k), t in sorted(used.items()):
        lines.append(
            ("{:d} P{:d} {} sig {}".format(n, k, fp(t), ",".join(map(sighash, sig(t))))).rstrip()
        )
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    # Output checksums: build what was just written, hash each chapter, add 'out' lines.
    with tempfile.TemporaryDirectory() as d:
        chs, _, _ = build(book, out, d, quiet=True)
        outs = ["out {} {}".format(c, sha(os.path.join(d, f"ch{c}.md"))) for c in chs]
    k = max(i for i, s in enumerate(lines) if s.startswith("ref ")) + 1
    lines[k:k] = outs
    if small:
        lines = compact(lines, table, sparse)
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    if small:  # the compact file must rebuild what the full one did
        with tempfile.TemporaryDirectory() as d:
            try:
                _, wrong, _ = build(book, out, d, quiet=True)
            except SystemExit:
                os.remove(out)
                raise
        if wrong:
            os.remove(out)
            sys.exit(
                "compact export differs from the full one in chapters {}; not written".format(
                    ", ".join(wrong)
                )
            )
    return len(used)


def read_map(path):
    """A tools/align.py map -> (targets, flags, other): targets[(n, k)] is (m, (j, ...))
    or None (unmapped), several j where the other edition split the paragraph ("1 P8+P9");
    flags[(n, k)] is the level word and '?' if still ambiguous;
    other[name] is the sha256 of each other-edition chapter the map was made from."""
    targets, flags, other = {}, {}, {}
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    if not lines or lines[0] != "jabbic-map 1":
        sys.exit(f'{path}: not a map (first line "jabbic-map 1")')
    for i, raw in enumerate(lines[1:], 2):
        s = raw.split("#", 1)[0].split()
        if not s or s[0] == "cover":
            continue
        if s[0] == "other" and len(s) == 3:
            other[s[1]] = s[2]
            continue
        m = re.fullmatch(r"(\d+) P(\d+) -> (?:(\d+) P(\d+(?:\+P\d+)*)|-)((?: \S+)*)", " ".join(s))
        if not m:
            sys.exit(f'{path} line {i:d}: expected "N Pk -> M Pj LEVEL SCORE" or "N Pk -> -"')
        key = (int(m.group(1)), int(m.group(2)))
        targets[key] = (
            (int(m.group(3)), tuple(int(j) for j in m.group(4).split("+P"))) if m.group(3) else None
        )
        rest = m.group(5).split()
        flags[key] = (rest[0] if rest else "human", "?" in rest)
    return targets, flags, other


def build(book, jab, outdir, quiet=False, source=None, mapfile=None, accept=False):
    """Build every chapter into outdir. Returns (chapters, checksum mismatches or
    None for 0.1, rejects): rejects are (chapter, line, operation, reason), from a map build."""
    text = Path(jab).read_text(encoding="utf-8").split("\n")
    version = text[0].split()[1] if text and text[0].startswith("jabbic ") else None
    if version not in VERSIONS:
        sys.exit("not a jabbic file of version {}".format(", ".join(VERSIONS)))
    method = next((s.split()[1] for s in text if s.startswith("fp ")), None)
    if version != "0.1" and method != FP:
        sys.exit(f"unknown fingerprint method {method!r} (this tool knows {FP})")
    small = version in ("0.6", "0.7")
    if small and text[1:2] != ["compact"]:
        sys.exit(f'a jabbic {version} file is compact: its second line must be "compact"')
    if version == "0.6" and mapfile:
        sys.exit(
            "build-only compact patches carry no per-paragraph fingerprints; build through a "
            "map from the full .jabbic or a portable compact one (export --compact)"
        )
    table = read_table(text) if version == "0.7" else {}
    src_dir = source or os.path.join(book, "work", "source")
    outsums = dict(re.findall(r"^out (\S+) ([0-9a-f]{64})$", "\n".join(text), re.M))
    targets = None
    if mapfile:
        targets, flags, other = read_map(mapfile)
        bad = [
            n
            for n, h in sorted(other.items())
            if not os.path.exists(os.path.join(src_dir, n)) or sha(os.path.join(src_dir, n)) != h
        ]
        if bad:
            sys.exit(
                "{} was made from a different copy of {}: {}".format(
                    mapfile, src_dir, ", ".join(bad)
                )
            )
        unsure = sorted(k for k, (_, q) in flags.items() if q)
        if unsure and not accept:
            sys.exit(
                f'{mapfile}: {len(unsure):d} lines still marked "?" '
                f"(first: {unsure[0][0]:d} P{unsure[0][1]:d}); confirm them in the map, "
                "or pass --accept-proposals"
            )
    else:
        refs = {
            int(n): h
            for n, h in re.findall(r"^ref src (\d+) ([0-9a-f]{64})$", "\n".join(text), re.M)
        }
        bad = [
            n
            for n, h in sorted(refs.items())
            if not os.path.exists(os.path.join(src_dir, f"ch{n:02d}.txt"))
            or sha(os.path.join(src_dir, f"ch{n:02d}.txt")) != h
        ]
        if bad and not quiet:
            print(
                "WARN source chapters differ from the reference edition: {} (fingerprints "
                "decide)".format(", ".join(map(str, bad)))
            )
    paras = {}

    def para(n, k):
        if n not in paras:
            p = os.path.join(src_dir, f"ch{n:02d}.txt")
            paras[n] = ae.source_paras(p) if os.path.exists(p) else []
        return paras[n][k - 1] if 1 <= k <= len(paras[n]) else None

    chapters, cur_ch, cur_src = {}, None, None
    errors, rejects = 0, []
    if targets is None:  # align trusts the table, so a reference build checks it
        for (n, k), (h, _) in sorted(table.items()):
            t = para(n, k)
            if t is None or fp(t) != h:
                print(f"ERROR fingerprint table: src {n:d} P{k:d} fingerprint mismatch")
                errors += 1
    dead = False  # map build: the current paragraph's source is unmapped
    for i, raw in enumerate(text, 1):
        if raw.startswith("chapter "):
            cur_ch, ls, origin = raw.split()[1], [], []
            continue
        if raw == "end":
            chapters[cur_ch] = (ls, origin)
            cur_ch = None
            continue
        if cur_ch is None:
            continue
        s = ae.strip_comment(raw.strip())
        word = s.split()[0] if s else ""
        raw = re.sub(r"#\s*\[({})(?: CR-\d+)*\]\s*".format("|".join(TAGS)), "# ", raw)
        if word == "src":
            cur_src = int(s.split()[1])
            if targets is not None:
                continue
            para(cur_src, 0)
        elif small and RANGE.fullmatch(s) and targets is None:
            a, b, h = RANGE.fullmatch(s).groups()
            a, b = int(a), int(b)
            para(cur_src, 0)
            if not 1 <= a < b <= len(paras[cur_src]) or h != runhash(
                [fp(para(cur_src, k)) for k in range(a, b + 1)]
            ):
                print(f"ERROR line {i:d}: src {cur_src:d} P{a:d}..P{b:d} fingerprint mismatch")
                errors += 1
                continue
            for k in range(a, b + 1):
                ls.append(f"P{k:d}")
                origin.append((i, s))
            continue
        elif re.fullmatch(r"P\d+@[0-9a-f]+", word) or word == "+" or (small and RANGE.fullmatch(s)):
            refs = [(int(k), h) for k, h in re.findall(r"\bP(\d+)@([0-9a-f]{12})", s)]
            if targets is None:
                for k, h in refs:
                    t = para(cur_src, k)
                    if t is None or fp(t) != h:
                        print(f"ERROR line {i:d}: src {cur_src:d} P{k:d} fingerprint mismatch")
                        errors += 1
                ls.append(re.sub(r"\b(P\d+)@[0-9a-f]{12}", r"\1", raw))
                origin.append((i, s))
                continue
            # Through the map: one "src M" + "P j" (or "+ P j") per mapped member. Each
            # paragraph of a range is its own group, its fingerprint from the table (if listed).
            if RANGE.fullmatch(s):
                a, b, _ = RANGE.fullmatch(s).groups()
                groups = [
                    [(k, table.get((cur_src, k), (None,))[0])] for k in range(int(a), int(b) + 1)
                ]
            else:
                groups = [refs]
            for refs in groups:
                joined = word == "+" and not dead
                for k, h in refs:
                    tgt = targets.get((cur_src, k))
                    ts = [para(tgt[0], j) for j in tgt[1]] if tgt else [None]
                    if None in ts:
                        rejects.append(
                            (
                                cur_ch,
                                i,
                                f"src {cur_src:d} P{k:d}",
                                "paragraph unmapped"
                                if tgt is None
                                else "no paragraph {:d} P{} in the other edition".format(
                                    tgt[0], "+P".join(map(str, tgt[1]))
                                ),
                            )
                        )
                        continue
                    if flags[(cur_src, k)][0] == "exact" and (h is None or fp(" ".join(ts)) != h):
                        print(
                            f'ERROR line {i:d}: src {cur_src:d} P{k:d} is mapped "exact" to '
                            f"{tgt[0]:d} P{tgt[1][0]:d}, whose fingerprint "
                            + ("the patch doesn't carry" if h is None else "differs")
                        )
                        errors += 1
                    ls.append(f"src {tgt[0]:d}")
                    origin.append((i, s))
                    for j in tgt[1]:  # a paragraph the other edition split is joined again
                        ls.append(("+ P%d" if joined else "P%d") % j)
                        origin.append((i, s))
                        joined = True
                dead = not joined
            continue
        elif word == "new":
            dead = False
        elif dead and (word in ae.EDITS or word in ("add", "pre")):
            rejects.append((cur_ch, i, s, "paragraph unmapped"))
            continue
        ls.append(raw)
        origin.append((i, s))
    if errors:
        sys.exit(f"{errors:d} fingerprint errors; not building")
    os.makedirs(outdir, exist_ok=True)
    import shutil

    # Canon is NFC: apply against NFC copies of the source, so anchors match as fingerprints do.
    canon = tempfile.mkdtemp()
    for n in sorted(paras):
        with open(os.path.join(src_dir, f"ch{n:02d}.txt"), encoding="utf-8") as f:
            t = unicodedata.normalize("NFC", f.read())
        with open(os.path.join(canon, f"ch{n:02d}.txt"), "w", encoding="utf-8") as f:
            f.write(t)
    for ch, (ls, origin) in sorted(chapters.items()):

        def skip(n, why, ch=ch, origin=origin):
            rejects.append((ch, origin[n - 1][0], origin[n - 1][1], why))

        try:
            ae.LOOSE = targets is not None
            title, draft = ae.apply(ls, canon, skip=skip if targets is not None else None)
            ae.LOOSE = False
        except SystemExit as e:
            shutil.rmtree(canon)
            sys.exit(f"chapter {ch}: {e}")
        with open(os.path.join(outdir, f"ch{ch}.md"), "w", encoding="utf-8") as f:
            f.write(ae.render(title, draft))
    shutil.rmtree(canon)
    if targets is not None:
        rejects.sort(key=lambda r: (r[0], r[1]))
        with open(os.path.join(outdir, "REJECTS.txt"), "w", encoding="utf-8") as f:
            f.write(
                f"# operations not applied to {src_dir} through {mapfile}: "
                f"{len(rejects):d}\n# chapter\tline\toperation\treason\n"
            )
            f.writelines("{}\t{:d}\t{}\t{}\n".format(*r) for r in rejects)
    if version == "0.1" or not outsums:
        return sorted(chapters), None, rejects
    wrong = [
        c for c in sorted(chapters) if outsums.get(c) != sha(os.path.join(outdir, f"ch{c}.md"))
    ]
    return sorted(chapters), wrong, rejects


def stats(jab):
    """Counts from the .jabbic alone: operations by reason and by decision, new words."""
    import collections

    text = Path(jab).read_text(encoding="utf-8").split("\n")
    by_tag, by_cr, chapters, newwords, ops = collections.Counter(), collections.Counter(), 0, 0, 0
    ranged = []  # new-text words of each range swap: its old length is in the source, not the file
    inside, small, kept = False, is_compact(text), 0
    for raw in text:
        if raw.startswith("chapter "):
            inside, chapters = True, chapters + 1
            continue
        if raw == "end":
            inside = False
            continue
        body = ae.strip_comment(raw.strip())
        if not inside or not body:
            continue
        word = body.split()[0]
        if word in ("title", "src") or re.fullmatch(r"P\d+(@[0-9a-f]+)?", word) or word == "+":
            kept += len(re.findall(r"\bP\d+@", body))
            continue
        if small and RANGE.fullmatch(body):
            a, b, _ = RANGE.fullmatch(body).groups()
            kept += int(b) - int(a) + 1
            continue
        ops += 1
        m = re.search(r"#\s*\[([A-Z]+)((?: CR-\d+)*)\]", raw)
        by_tag[m.group(1) if m else "OTHER"] += 1
        for c in m.group(2).split() if m else []:
            by_cr[c] += 1
        q = re.findall(r'"((?:[^"\\]|\\.)*)"', body)
        if word in ("new", "add", "pre") and q:
            newwords += len(q[0].split())
        elif word == "swap" and len(q) == 2:
            newwords += max(0, len(q[1].split()) - len(q[0].split()))
        elif word == "swap" and len(q) == 3:
            ranged.append(len(q[2].split()))
    fps = [s for s in text if re.match(r"\d+ P\d+ [0-9a-f]{12}( |$)", s)]
    # Source words the file quotes: anchors, plus each signature (0.4) or "first … last"
    # hint (0.1-0.3).
    # A 0.5 signature is hashes, and quotes nothing.
    hashed = text[0] == "jabbic 0.5"
    an = [w for _, w in anchors(text)]
    hints = sum(
        0
        if hashed
        else len(s.split(" sig ", 1)[1].split(","))
        if " sig " in s
        else len(s.split('"', 1)[1].rstrip('"').replace("…", "").split())
        if '"' in s
        else 0
        for s in fps
    )
    total = next((int(s.split()[2]) for s in text if re.match(r"ref words \d+$", s)), None)
    if small:
        form = "format 0.6, build-only"
        if text[0] == "jabbic 0.7":
            form = f"format 0.7, portable: {len(read_table(text)):d} fingerprint table entries"
        print(
            "{}: compact ({}), {:d} bytes, {:d} words; {:d} chapters, {:d} operations, "
            "{:d} source paragraphs referenced, about {:d} new words{}".format(
                jab,
                form,
                os.path.getsize(jab),
                len(Path(jab).read_text(encoding="utf-8").split()),
                chapters,
                ops,
                kept,
                newwords,
                f" (not netted: {len(ranged):d} range swaps)" if ranged else "",
            )
        )
        print(
            "source words quoted: {:d} in {:d} anchors{}; reasons and decisions: none in a "
            "compact file (stats on the full .jabbic)".format(
                sum(an),
                len(an),
                f", {100 * sum(an) / total:.1f}% of the source's {total:d}" if total else "",
            )
        )
        return
    print(
        "{}: {:d} chapters, {:d} operations, {:d} source paragraphs fingerprinted, about "
        "{:d} new words{}".format(
            jab,
            chapters,
            ops,
            len(fps),
            newwords,
            f" (not netted: {len(ranged):d} range swaps, {sum(ranged):d} words of new text)"
            if ranged
            else "",
        )
    )
    print(
        "source words quoted: {:d} ({:d} in {:d} anchors, {:d} in the fingerprint table){}; "
        "anchors over {:d} words: {:d}".format(
            sum(an) + hints,
            sum(an),
            len(an),
            hints,
            f", {100 * (sum(an) + hints) / total:.1f}% of the source's {total:d}" if total else "",
            MAX_ANCHOR,
            sum(1 for w in an if w > MAX_ANCHOR),
        )
    )
    print("by reason: " + ", ".join("{} {:d}".format(*kv) for kv in by_tag.most_common()))
    print(
        "decisions cited: {:d}; most cited: {}".format(
            len(by_cr), ", ".join("{} {:d}".format(*kv) for kv in by_cr.most_common(8))
        )
    )


def main():
    a = sys.argv[1:]

    def opt(name):
        if name not in a:
            return None
        i = a.index(name)
        if i + 1 >= len(a):
            sys.exit(f"{name} needs a value")
        v = a[i + 1]
        del a[i : i + 2]
        return v

    source, mapfile, sparse = opt("--source"), opt("--map"), opt("--sparse")
    accept, small, only = "--accept-proposals" in a, "--compact" in a, "--build-only" in a
    a = [s for s in a if s not in ("--accept-proposals", "--compact", "--build-only")]
    if mapfile and not source:
        sys.exit("--map needs --source OTHER_CANON_DIR, the edition the map points into")
    if (small or only or sparse) and a[:1] != ["export"]:
        sys.exit("--compact, --build-only and --sparse are export options")
    if (only or sparse) and not small:
        sys.exit("--build-only and --sparse need --compact")
    if only and sparse:
        sys.exit("--build-only has no fingerprint table to thin; drop --sparse")
    if sparse and not (sparse.isdigit() and int(sparse) >= 2):
        sys.exit("--sparse needs a whole number, 2 or more")
    if len(a) == 3 and a[0] == "export":
        n = export(a[1], a[2], small, not only, int(sparse or 0))
        print(f"{a[2]}: {n:d} source paragraphs fingerprinted")
    elif len(a) == 4 and a[0] == "build":
        chs, wrong, rejects = build(a[1], a[2], a[3], source=source, mapfile=mapfile, accept=accept)
        if mapfile:
            print(
                "built {:d} chapters into {} from {} through {}; {:d} operations rejected "
                "({})".format(
                    len(chs), a[3], source, mapfile, len(rejects), os.path.join(a[3], "REJECTS.txt")
                )
            )
            if wrong:
                print(
                    "chapters that differ from the cover's checksums (expected for another "
                    "edition): {}".format(", ".join(wrong))
                )
            elif wrong is not None:
                print("all chapters match the cover's checksums")
        elif wrong is None:
            print(
                f"built {len(chs):d} chapters into {a[3]} (0.1 file: no output checksums to verify)"
            )
        elif wrong:
            sys.exit(
                "built {:d} chapters into {}, but these differ from the cover: {}".format(
                    len(chs), a[3], ", ".join(wrong)
                )
            )
        else:
            print(f"built {len(chs):d} chapters into {a[3]}; all match the cover's checksums")
    elif len(a) == 3 and a[0] == "check":
        book = a[1]
        over = [
            (i, w)
            for i, w in anchors(Path(a[2]).read_text(encoding="utf-8").split("\n"))
            if w > MAX_ANCHOR
        ]
        for i, w in over:
            print(f"WARN line {i:d}: an anchor of {w:d} words (over {MAX_ANCHOR:d})")
        with tempfile.TemporaryDirectory() as d:
            chs, wrong, _ = build(book, a[2], d, source=source)
            if wrong is None:
                wrong = [
                    c
                    for c in chs
                    if Path(os.path.join(d, f"ch{c}.md")).read_bytes()
                    != Path(os.path.join(book, "10-draft", f"ch{c}.md")).read_bytes()
                ]
                against = "10-draft"
            else:
                against = "the output checksums"
        print(
            "{:d} chapters rebuilt from {}; {}".format(
                len(chs),
                a[2],
                "all match " + against
                if not wrong
                else "DIFFER from {}: {}".format(against, ", ".join(wrong)),
            )
        )
        sys.exit(1 if wrong else 0)
    elif len(a) == 2 and a[0] == "stats":
        stats(a[1])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
