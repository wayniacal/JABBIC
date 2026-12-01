#!/usr/bin/env python3
"""ARCHIVED (superseded by tools/jabbic.py). Prototype .jabbic exporter and builder (format 0.1, see ~/src/JABBIC/DESIGN-draft.md).

  python3 -I tools/attic/jabbic01.py export BOOKDIR OUT.jabbic   # bundle 10-draft/chNN.edits
  python3 -I tools/attic/jabbic01.py build  BOOKDIR IN.jabbic OUTDIR  # verify + rebuild chapters
  python3 -I tools/attic/jabbic01.py check  BOOKDIR IN.jabbic     # build to a temp dir, compare to 10-draft

A .jabbic is one UTF-8 file:

  jabbic 0.1
  title "..."
  ref epub <sha256>
  ref src N <sha256 of work/source/chNN.txt>        one per source chapter used
  chapter NN
  <the chapter's edit script, as applyedits.py reads it, except:>
    paragraph lines carry a fingerprint:  P12@3fa2c1b0e4d9   P12@.. P13@..
    ('@', not '#': '#' starts a comment, and 'P40#.. P41#..' would lose P41)
    a reason tag may lead a comment:       # [FIX] ...
  end
  ...
  fingerprints
  N P12 3fa2c1b0e4d9 "first words … last words"    every source paragraph referenced

Fingerprint: first 12 hex of sha256 over the paragraph text as applyedits rebuilds
it, with whitespace collapsed and curly quotes and dashes folded to ASCII. Build
refuses any paragraph whose fingerprint doesn't match.
"""
import glob
import hashlib
import importlib.util
import os
import re
import sys
import tempfile

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # tools/, from tools/attic/
spec = importlib.util.spec_from_file_location('applyedits', os.path.join(HERE, 'applyedits.py'))
ae = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ae)

FOLD = str.maketrans({'‘': "'", '’': "'", '“': '"', '”': '"', '—': '-', '–': '-'})
TAGS = {'SPEC', 'CUT', 'FIX', 'SEAM', 'EPUB'}


def sha(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def fp(text):
    norm = re.sub(r'\s+', ' ', text.translate(FOLD)).strip()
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
    lines = ['jabbic 0.1', 'title "%s (cover)"' % os.path.basename(book.rstrip('/'))]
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
    return len(used)


def build(book, jab, outdir):
    text = open(jab, encoding='utf-8').read().split('\n')
    if not text or not text[0].startswith('jabbic 0.1'):
        sys.exit('not a jabbic 0.1 file')
    refs = {}
    for line in text:
        m = re.match(r'ref src (\d+) ([0-9a-f]{64})$', line)
        if m:
            refs[int(m.group(1))] = m.group(2)
    bad = [n for n, h in refs.items() if sha(src_path(book, n)) != h]
    if bad:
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
    import subprocess
    for ch, ls in sorted(chapters.items()):
        with tempfile.NamedTemporaryFile('w', suffix='.edits', delete=False, encoding='utf-8') as t:
            t.write('\n'.join(ls) + '\n')
        r = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'applyedits.py'),
                            os.path.join(book, 'work', 'source'), t.name,
                            os.path.join(outdir, 'ch%s.md' % ch)], capture_output=True, text=True)
        os.unlink(t.name)
        if r.returncode:
            sys.exit('chapter %s: %s' % (ch, r.stderr.strip()))
    return sorted(chapters)


def main():
    if len(sys.argv) >= 4 and sys.argv[1] == 'export':
        n = export(sys.argv[2], sys.argv[3])
        print('%s: %d source paragraphs fingerprinted' % (sys.argv[3], n))
    elif len(sys.argv) >= 5 and sys.argv[1] == 'build':
        chs = build(sys.argv[2], sys.argv[3], sys.argv[4])
        print('built %d chapters into %s' % (len(chs), sys.argv[4]))
    elif len(sys.argv) >= 4 and sys.argv[1] == 'check':
        book = sys.argv[2]
        with tempfile.TemporaryDirectory() as d:
            chs = build(book, sys.argv[3], d)
            diff = [c for c in chs if open(os.path.join(d, 'ch%s.md' % c), 'rb').read()
                    != open(os.path.join(book, '10-draft', 'ch%s.md' % c), 'rb').read()]
        print('%d chapters rebuilt from %s; %s' % (len(chs), sys.argv[3],
              'all byte-identical to 10-draft' if not diff else 'DIFFER: ' + ', '.join(diff)))
        sys.exit(1 if diff else 0)
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
