#!/usr/bin/env python3
"""ARCHIVED. Self-contained checks for tools/attic/jabbic04.py (file format 0.4). No copyrighted fixture.

  python3 -I tools/attic/test_jabbic04.py
"""
import importlib.util
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(HERE, 'jabbic04.py')
fails = []

SOURCE = ('## Chapter 1\n'
          'Marley was dead, to begin with.\n\n'
          'There is no doubt whatever about that.\n\n'
          'Scrooge signed it, and the café was shut.\n\n'
          'The firm was known as Scrooge and Marley, then and for years after.\n')
EDITS = ('title Ch 01 · Test\n'
         'src 1\n'
         'P1\n'
         '  swap "dead" => "quite dead"   # FIX: test (CR-7, CR-12)\n'
         'P3\n'
         '  cut ", and the café was shut"   # CUT: test\n'
         'new "A new line of cover text."   # SPEC: test\n')


def run(*args):
    r = subprocess.run([sys.executable, '-I', TOOL] + list(args), capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def check(name, ok, detail=''):
    if not ok:
        fails.append(name)
        print('FAIL', name, detail.strip()[:300])


def book(d, source=SOURCE, draft=True, edits=EDITS):
    os.makedirs(os.path.join(d, 'work', 'source'))
    os.makedirs(os.path.join(d, '10-draft'))
    with open(os.path.join(d, 'work', 'source', 'ch01.txt'), 'w', encoding='utf-8') as f:
        f.write(source)
    with open(os.path.join(d, '10-draft', 'ch01.edits'), 'w', encoding='utf-8') as f:
        f.write(edits)
    if draft:
        subprocess.run([sys.executable, '-I', os.path.join(os.path.dirname(HERE), 'applyedits.py'), os.path.join(d, 'work', 'source'),
                        os.path.join(d, '10-draft', 'ch01.edits'), os.path.join(d, '10-draft', 'ch01.md')],
                       check=True, capture_output=True)


with tempfile.TemporaryDirectory() as t:
    b, j = os.path.join(t, 'book'), os.path.join(t, 'c.jabbic')
    book(b)
    code, out = run('export', b, j)
    check('export', code == 0, out)
    text = open(j, encoding='utf-8').read()
    check('header 0.4', text.startswith('jabbic 0.4\nfp sha256-nfc-fold-12\n'), text[:80])
    check('ref words: the source\'s words, all chapters', '\nref words 34\n' in text, text)
    # Rarest first ("marley" and "was" are in more than one paragraph), ties alphabetical.
    check('signatures', re.search(r'^1 P1 [0-9a-f]{12} sig begin,dead,to$', text, re.M) is not None
          and re.search(r'^1 P3 [0-9a-f]{12} sig café,it,shut$', text, re.M) is not None, text[-200:])
    check('out line', '\nout 01 ' in text, text)
    code, out = run('check', b, j)
    check('round trip', code == 0 and 'all match the output checksums' in out, out)

    # NFC: a decomposed "e" + combining accent gives the same fingerprints as the composed character.
    b2 = os.path.join(t, 'book2')
    nfd = SOURCE.replace('caf\u00e9', 'cafe\u0301')
    assert nfd != SOURCE
    book(b2, nfd, draft=False)
    code, out = run('build', b2, j, os.path.join(t, 'o2'))
    check('NFC: fingerprints and anchors match a decomposed source, same output bytes',
          code == 0 and 'all match' in out, out)

    # A changed source paragraph is refused before anything is built.
    b3 = os.path.join(t, 'book3')
    book(b3, SOURCE.replace('no doubt', 'some doubt').replace('Marley', 'Marly'), draft=False)
    code, out = run('build', b3, j, os.path.join(t, 'o3'))
    check('fingerprint refusal', code != 0 and 'fingerprint mismatch' in out, out)

    # Changed new text builds, but the output checksum catches it.
    bad = os.path.join(t, 'bad.jabbic')
    open(bad, 'w', encoding='utf-8').write(text.replace('A new line of cover text.', 'A different line.'))
    code, out = run('build', b, bad, os.path.join(t, 'o4'))
    check('output checksum', code != 0 and 'differ from the cover: 01' in out, out)

    # An unknown fingerprint method is refused.
    unk = os.path.join(t, 'unk.jabbic')
    open(unk, 'w', encoding='utf-8').write(text.replace('fp sha256-nfc-fold-12', 'fp md5-9'))
    code, out = run('build', b, unk, os.path.join(t, 'o5'))
    check('unknown method', code != 0 and 'unknown fingerprint method' in out, out)

    # A 0.1 file (no fp line, no out lines) still builds.
    old = os.path.join(t, 'old.jabbic')
    lines = [l for l in text.split('\n') if not l.startswith(('fp ', 'out '))]
    lines[0] = 'jabbic 0.1'
    open(old, 'w', encoding='utf-8').write('\n'.join(lines))
    code, out = run('build', b, old, os.path.join(t, 'o6'))
    check('reads 0.1', code == 0 and 'no output checksums' in out, out)

    # A 0.3 file ("first … last" hints, no ref words line) still builds and checks.
    v3 = os.path.join(t, 'v3.jabbic')
    lines = [l for l in text.split('\n') if not l.startswith('ref words ')]
    lines[0] = 'jabbic 0.3'
    lines = [re.sub(r' sig \S+$', ' "Marley was dead, …"', l) for l in lines]
    open(v3, 'w', encoding='utf-8').write('\n'.join(lines))
    code, out = run('build', b, v3, os.path.join(t, 'o7'))
    check('reads 0.3', code == 0 and 'all match' in out, out)
    code, out = run('stats', v3)
    check('stats on 0.3: hints counted, no share', code == 0 and 'source words quoted: 13 (7 in 2 anchors, 6 in'
          in out and '%' not in out, out)

# 0.3: decision IDs move into the reason tag, and stats reads the file alone.
with tempfile.TemporaryDirectory() as t:
    b, j = os.path.join(t, 'book'), os.path.join(t, 'c.jabbic')
    book(b)
    run('export', b, j)
    text = open(j, encoding='utf-8').read()
    check('reason tag carries decisions', '# [FIX CR-7 CR-12] test (CR-7, CR-12)' in text, text)
    code, out = run('stats', j)
    check('stats', code == 0 and '3 operations' in out and 'FIX 1' in out and 'CR-7 1' in out
          and 'about 7 new words' in out, out)
    # Anchors: "dead" (1 word) and ", and the café was shut" (6: the comma counts); signatures: 2 x 3 words.
    check('stats: source words quoted', 'source words quoted: 13 (7 in 2 anchors, 6 in the fingerprint table), '
          '38.2% of the source\'s 34; anchors over 8 words: 0' in out, out)

# 0.4: check warns on an anchor over 8 words, and still passes; the range form of swap builds.
with tempfile.TemporaryDirectory() as t:
    b, j = os.path.join(t, 'book'), os.path.join(t, 'c.jabbic')
    book(b, edits='src 1\nP4\n  cut " as Scrooge and Marley, then and for years after"   # [CUT]\n'
                  'P1\n  swap "was dead," .. "begin with." => "was gone."   # [FIX]\n')
    run('export', b, j)
    code, out = run('check', b, j)
    check('check warns on a long anchor', code == 0 and 'WARN line' in out and 'an anchor of 9 words (over 8)' in out
          and 'all match' in out, out)
    code, out = run('stats', j)
    check('stats counts anchors over 8 words', 'anchors over 8 words: 1' in out, out)
    check('stats: range swaps not netted', 'about 0 new words (not netted: 1 range swaps, 2 words of new text)' in out, out)
    check('swap range in a .jabbic', 'The firm was known.\n\nMarley was gone.\n' in
          open(os.path.join(b, '10-draft', 'ch01.md'), encoding='utf-8').read(), '')

# The signature's rarity and word rules, directly.
spec = importlib.util.spec_from_file_location('jabbic', TOOL)
jb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(jb)
check('signature: rarest first, ties alphabetical', jb.signer(['a b c', 'a b d', 'a x'])('a b c d') == ['c', 'd', 'b'])
check('signature words: lowercased, NFC, curly apostrophes folded',
      jb.words('Don’t STOP cafe\u0301 — 1960s') == ["don't", 'stop', 'café', '1960s'])

print('ALL PASS' if not fails else '%d FAILED: %s' % (len(fails), ', '.join(fails)))
sys.exit(1 if fails else 0)
