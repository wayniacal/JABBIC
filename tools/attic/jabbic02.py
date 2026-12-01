#!/usr/bin/env python3
"""ARCHIVED (superseded by tools/jabbic.py). Prototype .jabbic exporter and builder (format 0.2, see ~/src/JABBIC/DESIGN-0.2-draft.md).

  python3 -I tools/attic/jabbic02.py export BOOKDIR OUT.jabbic   # bundle 10-draft/chNN.edits
  python3 -I tools/attic/jabbic02.py build  BOOKDIR IN.jabbic OUTDIR  # verify + rebuild chapters
  python3 -I tools/attic/jabbic02.py check  BOOKDIR IN.jabbic     # build to a temp dir, compare to the
                                                           # file's output checksums (0.1 files: to 10-draft)

A .jabbic is one UTF-8 file:

  jabbic 0.2
  fp sha256-nfc-fold-12                             the fingerprint method, by name
  title "..."
  ref epub <sha256>
  ref src N <sha256 of work/source/chNN.txt>        one per source chapter used
  out NN <sha256 of the built chNN.md>              one per cover chapter (0.2)
  chapter NN
  <the chapter's edit script, as applyedits.py reads it, except:>
    paragraph lines carry a fingerprint:  P12@3fa2c1b0e4d9   P12@.. P13@..
    ('@', not '#': '#' starts a comment, and 'P40#.. P41#..' would lose P41)
    a reason tag may lead a comment:       # [FIX] ...
  end
  ...
  fingerprints
  N P12 3fa2c1b0e4d9 "first words … last words"    every source paragraph referenced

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
TAGS = {'SPEC', 'CUT', 'FIX', 'SEAM', 'EPUB'}


def sha(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


FP = 'sha256-nfc-fold-12'


def fp(text):
    norm = re.sub(r'\s+', ' ', unicodedata.normalize('NFC', text).translate(FOLD)).strip()
    return hashlib.sha256(norm.encode('utf-8')).hexdigest()[:12]


def src_path(book, n):
    return os.path.join(book, 'work', 'source', 'ch%02d.txt' % n)


def tag_comment(line):
    """'  cut "x"   # SPEC: why' -> '  cut "x"   # [SPEC] why'."""
    body = ae.strip_comment(line)
    rest = line[len(body):]
    m = re.match(r'(\s*#\s*)(SPEC|CUT|FIX|SEAM|epub|EPUB)\b[:,]?\s*(.*)', rest)
    if m:
        return body + m.group(1) + '[%s] ' % m.group(2).upper() + m.group(3)
    return line


def export(book, out):
    paras_cache, used = {}, {}
    lines = ['jabbic 0.2', 'fp ' + FP, 'title "%s (cover)"' % os.path.basename(book.rstrip('/'))]
    epub = glob.glob(os.path.join(book, '*.epub'))
    if epub:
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
    lines += body
    lines.append('fingerprints')
    for (n, k), t in sorted(used.items()):
        w = t.split()
        hint = ' '.join(w[:4]) + (' … ' + ' '.join(w[-3:]) if len(w) > 7 else '')
        lines.append('%d P%d %s "%s"' % (n, k, fp(t), hint.replace('"', "'")))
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
    if version not in ('0.1', '0.2'):
        sys.exit('not a jabbic 0.1 or 0.2 file')
    method = next((l.split()[1] for l in text if l.startswith('fp ')), None)
    if version == '0.2' and method != FP:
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
        raw = re.sub(r'#\s*\[(%s)\]\s*' % '|'.join(TAGS), '# ', raw)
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
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
