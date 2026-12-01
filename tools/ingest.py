#!/usr/bin/env python3
"""Turn an EPUB, plain text, markdown or HTML book into canon: one file per
chapter, one paragraph per line.

  python3 -I tools/ingest.py BOOK.epub BOOKDIR
  python3 -I tools/ingest.py BOOK.txt|.md|.html BOOKDIR [--heading REGEX] [--end REGEX]
  python3 -I tools/ingest.py BOOK.(any) -o CANON_DIR [--heading REGEX] [--end REGEX]

Writes BOOKDIR/work/source/chNN.txt (or CANON_DIR/chNN.txt), one per body
chapter in reading order, and MANIFEST.txt beside them. Each chNN.txt is:

  canon 1
  <blank>
  heading
  <blank>
  paragraph
  ...

The "canon 1" line tells applyedits.source_paras that every non-blank line
is exactly one paragraph, with no repairs to make.

What counts as a paragraph: each <p>, heading, <li>, <td> and other block
element; text between blocks is a paragraph of its own. An <hgroup> is one
paragraph, its parts joined by ": " ("Stave I: Marley's Ghost"). A verse
stanza in one <p> is one paragraph, its <br/> lines joined by a space.
Inline markup is dropped, ASCII whitespace runs become one space, soft
hyphens and zero-width characters are deleted, text is NFC. Quotes, dashes,
no-break and hair spaces stay as the EPUB has them. Note references
(epub:type noteref) are dropped with their numbers.

Skipped spine items, each reported: linear="no", the nav document, items
whose epub:type is front or back matter (titlepage, imprint, preface,
colophon, endnotes, ...) unless they are also bodymatter or chapter, items
without epub:type whose file name says cover, title, toc, copyright,
colophon, imprint, dedication or notes, and items with no text.

Plain text (Project Gutenberg's .txt): a BOM and CR line ends are removed;
a blank line ends a paragraph, and the lines inside one are joined with a
space (with none after a line ending in "--" or "—"); _underscore_ italic
marks are dropped. Markdown: the same, with each "#" line a paragraph of its
own, its marks dropped, and *, ** and _ emphasis marks dropped. HTML: as
for an epub chapter. In all three, the Project Gutenberg "*** START OF ..."
header and "*** END OF ..." footer are skipped, and a chapter starts at each
heading that matches --heading: a one-line paragraph in plain text, a "#" line
in markdown, an <h1>-<h6> in HTML. The default matches "# " and "## " lines,
and headings such as "STAVE I:", "Chapter 12", "BOOK ONE". Text before the
first heading (front matter) and chapters with nothing but their heading
(a table of contents) are skipped and reported. The heading is the chapter's
first paragraph, as in an epub. With --end, the first heading-like paragraph
(as for --heading) that matches it ends the book: it and everything after are
skipped and reported as back matter ("THE END" and a publisher's list of the
series). Without --end nothing is cut there.

MANIFEST.txt: "epub|text|markdown|html <sha256> <file name>", one
tab-separated line per chapter (file, title, paragraphs, sha256 of the file),
one "skip" line per skipped item (where, why, paragraphs).
"""

import glob
import hashlib
import html.parser
import os
import posixpath
import re
import sys
import unicodedata
import urllib.parse
import xml.etree.ElementTree as ET
import zipfile

CANON = "canon 1"
BLOCK = {
    "p",
    "div",
    "h1",
    "h2",
    "h3",
    "h4",
    "h5",
    "h6",
    "li",
    "ul",
    "ol",
    "dl",
    "dt",
    "dd",
    "blockquote",
    "section",
    "article",
    "aside",
    "header",
    "footer",
    "main",
    "nav",
    "figure",
    "figcaption",
    "table",
    "tr",
    "td",
    "th",
    "caption",
    "pre",
    "hr",
    "body",
}
HIDDEN = {"head", "script", "style", "svg", "math"}
KEEP = {"bodymatter", "chapter", "part", "division", "volume", "prologue", "epilogue"}
MATTER = {
    "frontmatter",
    "backmatter",
    "cover",
    "titlepage",
    "halftitlepage",
    "imprint",
    "colophon",
    "copyright-page",
    "uncopyright",
    "dedication",
    "toc",
    "landmarks",
    "endnotes",
    "footnotes",
    "rearnotes",
    "loi",
    "lot",
    "acknowledgments",
    "preface",
    "foreword",
    "introduction",
    "epigraph",
    "afterword",
    "appendix",
    "index",
    "glossary",
    "bibliography",
    "errata",
    "contributors",
    "other-credits",
}
NAMES = re.compile(r"cover|title|toc|copyright|colophon|imprint|dedication|notes|nav")
HEADING = (
    r"(?i)^(#{1,2}\s|(stave|chapter|book|part)\s+([ivxlcdm]+|\d+|one|two|three|four|five|six|seven"
    r"|eight|nine|ten|eleven|twelve)\b)"
)
PG_START = re.compile(r"\*\*\* ?START OF (THE|THIS) PROJECT GUTENBERG", re.I)
PG_END = re.compile(r"\*\*\* ?END OF (THE|THIS) PROJECT GUTENBERG", re.I)
INVISIBLE = dict.fromkeys(map(ord, "\u00ad\u200b\u200c\u200d\u2060\ufeff"))
# XXX: deleting U+200C/U+200D is right for English; they carry meaning in Indic scripts and emoji.


def clean(s):
    s = unicodedata.normalize("NFC", s.translate(INVISIBLE))
    return re.sub(r"[ \t\n\r\f]+", " ", s).strip()


class Chapter(html.parser.HTMLParser):
    """Collects block-level paragraphs and the epub:type tokens of body and sections."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.paras, self.buf, self.parts, self.hidden, self.types = [], [], None, 0, set()
        self.heads, self.inhead = [], 0  # heads[i]: paras[i] came from <h1>-<h6> or <hgroup>

    def flush(self):
        t = clean("".join(self.buf))
        self.buf = []
        if t and self.parts is not None:
            self.parts.append(t)
        elif t:
            self.paras.append(t)
            self.heads.append(self.inhead > 0)

    def handle_starttag(self, tag, attrs):
        if self.hidden:
            self.hidden += 1
            return
        types = {t.split(":")[-1] for t in (dict(attrs).get("epub:type") or "").split()}
        if tag in HIDDEN or "noteref" in types:
            self.hidden = 1
            return
        if tag in ("body", "section", "article"):
            self.types |= types
        if tag in BLOCK or tag == "hgroup":
            self.flush()
        if tag == "hgroup":
            self.parts = []
        if re.fullmatch(r"h[1-6]", tag):
            self.inhead += 1

    def handle_endtag(self, tag):
        if self.hidden:
            self.hidden -= 1
            return
        if tag in BLOCK:
            self.flush()
        if re.fullmatch(r"h[1-6]", tag):
            self.inhead = max(0, self.inhead - 1)
        elif tag == "hgroup" and self.parts is not None:
            self.flush()
            parts, self.parts = self.parts, None
            if parts:
                self.paras.append(": ".join(parts))
                self.heads.append(True)

    def handle_startendtag(self, tag, attrs):
        if self.hidden:
            return
        if tag == "br":
            self.buf.append(" ")
        elif tag in BLOCK:
            self.flush()

    def handle_data(self, data):
        if not self.hidden:
            self.buf.append(data)


def spine(z):
    """[(path in zip, linear, properties)] in spine order."""
    root = ET.fromstring(z.read("META-INF/container.xml"))
    opf = root.find(".//{*}rootfile").get("full-path")
    pkg = ET.fromstring(z.read(opf))
    base = posixpath.dirname(opf)
    items = {i.get("id"): i for i in pkg.find("{*}manifest").findall("{*}item")}
    out = []
    for ref in pkg.find("{*}spine").findall("{*}itemref"):
        it = items[ref.get("idref")]
        path = posixpath.normpath(posixpath.join(base, urllib.parse.unquote(it.get("href"))))
        out.append((path, ref.get("linear", "yes") != "no", (it.get("properties") or "").split()))
    return out


def skip_reason(path, linear, props, ch):
    if not linear:
        return 'linear="no"'
    if "nav" in props:
        return "nav document"
    if not ch.paras:
        return "no text"
    if ch.types & KEEP:
        return None
    if ch.types & MATTER:
        return "epub:type " + " ".join(sorted(ch.types & MATTER))
    if not ch.types and NAMES.search(posixpath.basename(path).lower()):
        return "file name"
    return None


def read_epub(epub):
    """(chapters, skipped): chapters [(where, paras)], skipped [(where, why, paragraphs)]."""
    chapters, skipped = [], []
    with zipfile.ZipFile(epub) as z:
        for path, linear, props in spine(z):
            ch = Chapter()
            ch.feed(z.read(path).decode("utf-8"))
            ch.close()
            ch.flush()
            why = skip_reason(path, linear, props, ch)
            if why:
                skipped.append((path, why, len(ch.paras)))
            else:
                chapters.append((path, ch.paras))
    return chapters, skipped


def unmark(t, md):
    """Drop _italic_ marks (and in markdown *, ** too)."""
    if md:
        t = re.sub(r"\*\*(\S(?:.*?\S)?)\*\*", r"\1", t)
        t = re.sub(r"\*(\S(?:.*?\S)?)\*", r"\1", t)
    return re.sub(r"(?<![^\W_])_(\S(?:[^_]*?\S)?)_(?![^\W_])", r"\1", t)


def text_paras(data, md):
    """Plain text or markdown -> [(text, is heading candidate, first line number)]."""
    out, block = [], []

    def end():
        if block:
            t = block[0][1]
            for _, l in block[1:]:
                t += l if t.endswith(("--", "—")) else " " + l
            t = clean(unmark(t, md))
            if t:
                out.append((t, len(block) == 1 and not md, block[0][0]))
        block.clear()

    for i, line in enumerate(data.split("\n"), 1):
        line = line.strip()
        if not line:
            end()
        elif md and line.startswith("#"):
            end()
            out.append((clean(unmark(line, md)), True, i))
        else:
            block.append((i, line))
    end()
    return out


def read_flat(path, kind, heading, end_pat=None):
    """A text, markdown or HTML book -> (chapters, skipped), split at headings."""
    with open(path, "rb") as f:
        data = f.read().decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
    name = os.path.basename(path)
    if kind == "html":
        ch = Chapter()
        ch.feed(data)
        ch.close()
        ch.flush()
        paras = [(t, h, i) for i, (t, h) in enumerate(zip(ch.paras, ch.heads), 1)]
        unit = "paragraph"
    else:
        paras = text_paras(data, kind == "markdown")
        unit = "line"
    skipped = []
    start = next((i for i, p in enumerate(paras) if PG_START.match(p[0])), None)
    if start is not None:
        skipped.append(
            (
                "%s %ss %d-%d" % (name, unit, paras[0][2], paras[start][2]),
                "Project Gutenberg header",
                start + 1,
            )
        )
        paras = paras[start + 1 :]
    end = next((i for i, p in enumerate(paras) if PG_END.match(p[0])), None)
    if end is not None:
        skipped.append(
            (
                "%s %s %d on" % (name, unit, paras[end][2]),
                "Project Gutenberg footer",
                len(paras) - end,
            )
        )
        paras = paras[:end]
    if end_pat:
        stop = next((i for i, (t, h, _) in enumerate(paras) if h and re.search(end_pat, t)), None)
        if stop is not None:
            skipped.append(
                (
                    "%s %s %d on" % (name, unit, paras[stop][2]),
                    "back matter, from --end",
                    len(paras) - stop,
                )
            )
            paras = paras[:stop]
    pat = re.compile(heading)
    heads = [i for i, (t, h, _) in enumerate(paras) if h and pat.search(t)]
    if not heads:
        sys.exit(
            "%s: no heading matches %r; give the chapter heading pattern with --heading"
            % (path, heading)
        )
    if heads[0]:
        skipped.append(
            (
                "%s %ss %d-%d" % (name, unit, paras[0][2], paras[heads[0] - 1][2]),
                "front matter, before the first heading",
                heads[0],
            )
        )
    chapters = []
    for a, b in zip(heads, heads[1:] + [len(paras)]):
        where = "%s %s %d" % (name, unit, paras[a][2])
        body = [re.sub(r"^#+\s*", "", t) if kind == "markdown" else t for t, _, _ in paras[a:b]]
        if len(body) == 1:
            skipped.append((where, "a heading with no text", 1))
        else:
            chapters.append((where, body))
    return chapters, skipped


KINDS = {
    ".epub": "epub",
    ".txt": "text",
    ".md": "markdown",
    ".markdown": "markdown",
    ".html": "html",
    ".htm": "html",
    ".xhtml": "html",
}


def ingest(src, out, heading=HEADING, end_pat=None):
    kind = KINDS.get(os.path.splitext(src)[1].lower())
    if kind is None:
        sys.exit("%s: not one of %s" % (src, ", ".join(sorted(KINDS))))
    os.makedirs(out, exist_ok=True)
    # Refuse to overwrite a source directory that ingest didn't write (hand-repaired text).
    for f in sorted(os.listdir(out)):
        p = os.path.join(out, f)
        if f == "MANIFEST.txt":
            continue
        if not re.fullmatch(r"ch\d\d\.txt", f):
            sys.exit("%s: not written by ingest (%s); not overwriting" % (out, f))
        with open(p, encoding="utf-8") as g:
            if g.readline().rstrip("\n") != CANON:
                sys.exit('%s has no "%s" line; not overwriting' % (p, CANON))
    with open(src, "rb") as f:
        src_sha = hashlib.sha256(f.read()).hexdigest()
    chapters, skipped = read_epub(src) if kind == "epub" else read_flat(src, kind, heading, end_pat)
    if not chapters:
        sys.exit("%s: no body chapters found" % src)
    if len(chapters) > 99:
        sys.exit("%s: %d chapters; chNN names allow 99" % (src, len(chapters)))
    for f in glob.glob(os.path.join(out, "ch[0-9][0-9].txt")):
        os.unlink(f)
    lines = ["%s %s %s" % (kind, src_sha, os.path.basename(src))]
    for n, (path, paras) in enumerate(chapters, 1):
        name = "ch%02d.txt" % n
        data = (CANON + "\n\n" + "\n\n".join(paras) + "\n").encode("utf-8")
        with open(os.path.join(out, name), "wb") as f:
            f.write(data)
        lines.append(
            "%s\t%s\t%d\t%s" % (name, paras[0], len(paras), hashlib.sha256(data).hexdigest())
        )
        print(
            "%s  %4d paragraphs %6d words  %s  (%s)"
            % (name, len(paras), sum(len(p.split()) for p in paras), paras[0], path)
        )
    for path, why, k in skipped:
        lines.append("skip\t%s\t%s\t%d" % (path, why, k))
        print("skipped %s: %s (%d paragraphs)" % (path, why, k))
    with open(os.path.join(out, "MANIFEST.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    words = sum(len(p.split()) for _, ps in chapters for p in ps)
    print("%s: %d chapters, %d words" % (out, len(chapters), words))


def main():
    a = sys.argv[1:]
    heading = HEADING
    if "--heading" in a:
        i = a.index("--heading")
        if i + 1 >= len(a):
            sys.exit("--heading needs a regular expression")
        heading = a[i + 1]
        del a[i : i + 2]
        try:
            re.compile(heading)
        except re.error as e:
            sys.exit("--heading %r: %s" % (heading, e))
    end_pat = None
    if "--end" in a:
        i = a.index("--end")
        if i + 1 >= len(a):
            sys.exit("--end needs a regular expression")
        end_pat = a[i + 1]
        del a[i : i + 2]
        try:
            re.compile(end_pat)
        except re.error as e:
            sys.exit("--end %r: %s" % (end_pat, e))
    if len(a) == 3 and a[1] == "-o":
        ingest(a[0], a[2], heading, end_pat)
    elif len(a) == 2:
        ingest(a[0], os.path.join(a[1], "work", "source"), heading, end_pat)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
