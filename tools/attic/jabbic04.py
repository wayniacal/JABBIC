#!/usr/bin/env python3
"""ARCHIVED (superseded by tools/jabbic.py on 2026-11-28, format 0.5). Prototype .jabbic exporter and builder (file format 0.4, JABBIC release 0.6; spec: ~/src/JABBIC/DESIGN.md).
Older versions of this tool are in tools/attic/; this one builds 0.1 to 0.4 files.

  python3 -I tools/attic/jabbic04.py export BOOKDIR OUT.jabbic   # bundle 10-draft/chNN.edits
  python3 -I tools/attic/jabbic04.py build  BOOKDIR IN.jabbic OUTDIR  # verify + rebuild chapters
  python3 -I tools/attic/jabbic04.py check  BOOKDIR IN.jabbic     # build to a temp dir, compare to the
                                                           # file's output checksums (0.1 files: to 10-draft);
                                                           # warn on anchors over 8 words
  python3 -I tools/attic/jabbic04.py stats  IN.jabbic           # counts from the file alone

A .jabbic is one UTF-8 file:

  jabbic 0.4
  fp sha256-nfc-fold-12                             the fingerprint method, by name
  title "..."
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
  N P12 3fa2c1b0e4d9 sig word,word,word             every source paragraph referenced

The signature (0.4; 0.1 to 0.3 quoted "first words … last words"): the
paragraph's three rarest words by document frequency over the book's source
paragraphs, lowercased after NFC and the fingerprint's folding, ties broken
alphabetically. A word is a run of letters and digits, with inner apostrophes.

Fingerprint (sha256-nfc-fold-12): the paragraph text as applyedits rebuilds it,
Unicode NFC, curly quotes and dashes folded to ASCII, whitespace collapsed and
trimmed; sha256 of the UTF-8; first 12 hex digits. Build refuses any paragraph
whose fingerprint doesn't match, and reports any built chapter whose sha256
differs from its out line. 0.1 files (no fp line, no out lines) still build.
"""
import glob
import hashlib
import importlib.util
import os
import re
import sys
import tempfile
import unicodedata

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # tools/, from tools/attic/
spec = importlib.util.spec_from_file_location('applyedits', os.path.join(HERE, 'applyedits.py'))
ae = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ae)

FOLD = str.maketrans({'‘': "'", '’': "'", '“': '"', '”': '"', '—': '-', '–': '-'})
TAGS = {'SPEC', 'CUT', 'FIX', 'SEAM', 'EPUB', 'STYLE'}
VERSIONS = ('0.1', '0.2', '0.3', '0.4')
MAX_ANCHOR = 8   # words; DESIGN.md Q2


def sha(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


FP = 'sha256-nfc-fold-12'


def fp(text):
    norm = re.sub(r'\s+', ' ', unicodedata.normalize('NFC', text).translate(FOLD)).strip()
    return hashlib.sha256(norm.encode('utf-8')).hexdigest()[:12]


def src_path(book, n):
    return os.path.join(book, 'work', 'source', 'ch%02d.txt' % n)


def words(text):
    return re.findall(r"[^\W_]+(?:'[^\W_]+)*", unicodedata.normalize('NFC', text).translate(FOLD).lower())


def book_paras(book):
    """Every source paragraph of the book, all chapters."""
    return [p for f in sorted(glob.glob(os.path.join(book, 'work', 'source', 'ch[0-9][0-9].txt')))
            for p in ae.source_paras(f)]


def signer(paras):
    """sig(text): the three rarest words of text by document frequency over paras."""
    import collections
    df = collections.Counter(w for p in paras for w in set(words(p)))
    return lambda text: sorted(set(words(text)), key=lambda w: (df[w], w))[:3]


def anchors(text):
    """(line number, words) for every anchor in a .jabbic's chapter sections."""
    out, inside = [], False
    for i, raw in enumerate(text, 1):
        if raw.startswith('chapter ') or raw == 'end':
            inside = raw != 'end'
            continue
        body = ae.strip_comment(raw.strip())
        if inside and body and body.split()[0] in ae.EDITS:
            out += [(i, len(a.split())) for a in ae.parse(body, i)[1]]
    return out


def tag_comment(line):
    """'  cut "x"   # FIX: why (CR-118)' -> '  cut "x"   # [FIX CR-118] why (CR-118)'."""
    body = ae.strip_comment(line)
    rest = line[len(body):]
    m = re.match(r'(\s*#\s*)(SPEC|CUT|FIX|SEAM|STYLE|epub|EPUB)\b[:,]?\s*(.*)', rest)
    if m:
        crs = sorted(set(re.findall(r'\bCR-\d+\b', m.group(3))), key=lambda c: int(c[3:]))
        return body + m.group(1) + '[%s] ' % ' '.join([m.group(2).upper()] + crs) + m.group(3)
    return line


def export(book, out):
    paras_cache, used = {}, {}
    lines = ['jabbic 0.4', 'fp ' + FP, 'title "%s (cover)"' % os.path.basename(book.rstrip('/'))]
    manifest = os.path.join(book, 'work', 'source', 'MANIFEST.txt')
    epub = glob.glob(os.path.join(book, '*.epub'))
    if os.path.exists(manifest):   # canon from tools/ingest.py names the epub it came from
        with open(manifest, encoding='utf-8') as f:
            lines.append('ref epub %s' % f.readline().split()[1])
    elif epub:
        lines.append('ref epub %s' % sha(epub[0]))
    body = []
    srcs = set()
    for ed in sorted(glob.glob(os.path.join(book, '10-draft', 'ch[0-9][0-9].edits'))):
        n = int(re.search(r'ch(\d+)\.edits$', ed).group(1))
        body.append('chapter %02d' % n)
        cur = None
        for raw in open(ed, encoding='utf-8').read().split('\n'):
            s = ae.strip_comment(raw.strip())
            word = s.split()[0] if s else ''
            if word == 'src':
                cur = int(s.split()[1])
                srcs.add(cur)
                if cur not in paras_cache:
                    paras_cache[cur] = ae.source_paras(src_path(book, cur))
            elif re.fullmatch(r'P\d+', word) or word == '+':
                def add_fp(m):
                    k = int(m.group(1))
                    t = paras_cache[cur][k - 1]
                    used[(cur, k)] = t
                    return 'P%d@%s' % (k, fp(t))
                head = re.sub(r'\bP(\d+)\b', add_fp, ae.strip_comment(raw))
                raw = head + raw[len(ae.strip_comment(raw)):]
            body.append(tag_comment(raw))
        body.append('end')
    for n in sorted(srcs):
        lines.append('ref src %d %s' % (n, sha(src_path(book, n))))
    paras = book_paras(book)
    lines.append('ref words %d' % sum(len(p.split()) for p in paras))
    lines += body
    lines.append('fingerprints')
    sig = signer(paras)
    for (n, k), t in sorted(used.items()):
        lines.append(('%d P%d %s sig %s' % (n, k, fp(t), ','.join(sig(t)))).rstrip())
    with open(out, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    # Output checksums: build what was just written, hash each chapter, add 'out' lines.
    with tempfile.TemporaryDirectory() as d:
        chs, _ = build(book, out, d, quiet=True)
        outs = ['out %s %s' % (c, sha(os.path.join(d, 'ch%s.md' % c))) for c in chs]
    k = max(i for i, l in enumerate(lines) if l.startswith('ref ')) + 1
    lines[k:k] = outs
    with open(out, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    return len(used)


def build(book, jab, outdir, quiet=False):
    """Build every chapter into outdir. Returns (chapters, checksum mismatches or None for 0.1)."""
    text = open(jab, encoding='utf-8').read().split('\n')
    version = text[0].split()[1] if text and text[0].startswith('jabbic ') else None
    if version not in VERSIONS:
        sys.exit('not a jabbic file of version %s' % ', '.join(VERSIONS))
    method = next((l.split()[1] for l in text if l.startswith('fp ')), None)
    if version != '0.1' and method != FP:
        sys.exit('unknown fingerprint method %r (this tool knows %s)' % (method, FP))
    outsums = dict(re.findall(r'^out (\S+) ([0-9a-f]{64})$', '\n'.join(text), re.M))
    refs = {}
    for line in text:
        m = re.match(r'ref src (\d+) ([0-9a-f]{64})$', line)
        if m:
            refs[int(m.group(1))] = m.group(2)
    bad = [n for n, h in refs.items() if sha(src_path(book, n)) != h]
    if bad and not quiet:
        print('WARN source chapters differ from the reference edition: %s (fingerprints decide)'
              % ', '.join(map(str, bad)))
    paras = {}
    chapters, cur_ch, cur_lines, cur_src = {}, None, [], None
    errors = 0
    for i, raw in enumerate(text, 1):
        if raw.startswith('chapter '):
            cur_ch, cur_lines = raw.split()[1], []
            continue
        if raw == 'end':
            chapters[cur_ch] = cur_lines
            cur_ch = None
            continue
        if cur_ch is None:
            continue
        s = ae.strip_comment(raw.strip())
        word = s.split()[0] if s else ''
        if word == 'src':
            cur_src = int(s.split()[1])
            paras.setdefault(cur_src, ae.source_paras(src_path(book, cur_src)))
        elif re.fullmatch(r'P\d+@[0-9a-f]+', word) or word == '+':
            for k, h in re.findall(r'\bP(\d+)@([0-9a-f]{12})', ae.strip_comment(raw)):
                k = int(k)
                if k > len(paras[cur_src]) or fp(paras[cur_src][k - 1]) != h:
                    print('ERROR line %d: src %d P%d fingerprint mismatch' % (i, cur_src, k))
                    errors += 1
            raw = re.sub(r'\b(P\d+)@[0-9a-f]{12}', r'\1', raw)
        raw = re.sub(r'#\s*\[(%s)(?: CR-\d+)*\]\s*' % '|'.join(TAGS), '# ', raw)
        cur_lines.append(raw)
    if errors:
        sys.exit('%d fingerprint errors; not building' % errors)
    os.makedirs(outdir, exist_ok=True)
    import shutil
    import subprocess
    # Canon is NFC: apply against NFC copies of the source, so anchors match as fingerprints do.
    canon = tempfile.mkdtemp()
    for n in sorted(paras):
        with open(src_path(book, n), encoding='utf-8') as f:
            t = unicodedata.normalize('NFC', f.read())
        with open(os.path.join(canon, 'ch%02d.txt' % n), 'w', encoding='utf-8') as f:
            f.write(t)
    for ch, ls in sorted(chapters.items()):
        with tempfile.NamedTemporaryFile('w', suffix='.edits', delete=False, encoding='utf-8') as t:
            t.write('\n'.join(ls) + '\n')
        r = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'applyedits.py'),
                            canon, t.name,
                            os.path.join(outdir, 'ch%s.md' % ch)], capture_output=True, text=True)
        os.unlink(t.name)
        if r.returncode:
            shutil.rmtree(canon)
            sys.exit('chapter %s: %s' % (ch, r.stderr.strip()))
    shutil.rmtree(canon)
    if version == '0.1' or not outsums:
        return sorted(chapters), None
    wrong = [c for c in sorted(chapters) if outsums.get(c) != sha(os.path.join(outdir, 'ch%s.md' % c))]
    return sorted(chapters), wrong


def stats(jab):
    """Counts from the .jabbic alone: operations by reason and by decision, new words."""
    import collections
    text = open(jab, encoding='utf-8').read().split('\n')
    by_tag, by_cr, chapters, newwords, ops = collections.Counter(), collections.Counter(), 0, 0, 0
    ranged = []   # new-text words of each range swap: its old length is in the source, not the file
    inside = False
    for raw in text:
        if raw.startswith('chapter '):
            inside, chapters = True, chapters + 1
            continue
        if raw == 'end':
            inside = False
            continue
        body = ae.strip_comment(raw.strip())
        if not inside or not body:
            continue
        word = body.split()[0]
        if word in ('title', 'src') or re.fullmatch(r'P\d+(@[0-9a-f]+)?', word) or word == '+':
            continue
        ops += 1
        m = re.search(r'#\s*\[([A-Z]+)((?: CR-\d+)*)\]', raw)
        by_tag[m.group(1) if m else 'OTHER'] += 1
        for c in (m.group(2).split() if m else []):
            by_cr[c] += 1
        q = re.findall(r'"((?:[^"\\]|\\.)*)"', body)
        if word in ('new', 'add', 'pre') and q:
            newwords += len(q[0].split())
        elif word == 'swap' and len(q) == 2:
            newwords += max(0, len(q[1].split()) - len(q[0].split()))
        elif word == 'swap' and len(q) == 3:
            ranged.append(len(q[2].split()))
    fps = [l for l in text if re.match(r'\d+ P\d+ [0-9a-f]{12}( |$)', l)]
    # Source words the file quotes: anchors, plus each signature (0.4) or "first … last" hint (0.1-0.3).
    an = [w for _, w in anchors(text)]
    hints = sum(len(l.split(' sig ', 1)[1].split(',')) if ' sig ' in l
                else len(l.split('"', 1)[1].rstrip('"').replace('…', '').split()) if '"' in l else 0 for l in fps)
    total = next((int(l.split()[2]) for l in text if re.match(r'ref words \d+$', l)), None)
    print('%s: %d chapters, %d operations, %d source paragraphs fingerprinted, about %d new words%s'
          % (jab, chapters, ops, len(fps), newwords, ' (not netted: %d range swaps, %d words of new text)'
             % (len(ranged), sum(ranged)) if ranged else ''))
    print('source words quoted: %d (%d in %d anchors, %d in the fingerprint table)%s; anchors over %d words: %d'
          % (sum(an) + hints, sum(an), len(an), hints,
             ', %.1f%% of the source\'s %d' % (100 * (sum(an) + hints) / total, total) if total else '',
             MAX_ANCHOR, sum(1 for w in an if w > MAX_ANCHOR)))
    print('by reason: ' + ', '.join('%s %d' % kv for kv in by_tag.most_common()))
    print('decisions cited: %d; most cited: %s' % (len(by_cr), ', '.join('%s %d' % kv for kv in by_cr.most_common(8))))


def main():
    if len(sys.argv) >= 4 and sys.argv[1] == 'export':
        n = export(sys.argv[2], sys.argv[3])
        print('%s: %d source paragraphs fingerprinted' % (sys.argv[3], n))
    elif len(sys.argv) >= 5 and sys.argv[1] == 'build':
        chs, wrong = build(sys.argv[2], sys.argv[3], sys.argv[4])
        if wrong is None:
            print('built %d chapters into %s (0.1 file: no output checksums to verify)' % (len(chs), sys.argv[4]))
        elif wrong:
            sys.exit('built %d chapters into %s, but these differ from the cover: %s'
                     % (len(chs), sys.argv[4], ', '.join(wrong)))
        else:
            print('built %d chapters into %s; all match the cover\'s checksums' % (len(chs), sys.argv[4]))
    elif len(sys.argv) >= 4 and sys.argv[1] == 'check':
        book = sys.argv[2]
        over = [(i, w) for i, w in anchors(open(sys.argv[3], encoding='utf-8').read().split('\n'))
                if w > MAX_ANCHOR]
        for i, w in over:
            print('WARN line %d: an anchor of %d words (over %d)' % (i, w, MAX_ANCHOR))
        with tempfile.TemporaryDirectory() as d:
            chs, wrong = build(book, sys.argv[3], d)
            if wrong is None:
                wrong = [c for c in chs if open(os.path.join(d, 'ch%s.md' % c), 'rb').read()
                         != open(os.path.join(book, '10-draft', 'ch%s.md' % c), 'rb').read()]
                against = '10-draft'
            else:
                against = 'the output checksums'
        print('%d chapters rebuilt from %s; %s' % (len(chs), sys.argv[3],
              'all match ' + against if not wrong else 'DIFFER from %s: %s' % (against, ', '.join(wrong))))
        sys.exit(1 if wrong else 0)
    elif len(sys.argv) == 3 and sys.argv[1] == 'stats':
        stats(sys.argv[2])
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
