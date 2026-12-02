# Align test: the fixture cover on the Gutenberg edition (2026-11-28)

Reference: Standard Ebooks (`../work/source`, 713 paragraphs). Other edition: Project Gutenberg #46, `../editions/gutenberg/46-0.txt` (updated 2018-03-04), ingested into `../editions/gutenberg/canon` (714 paragraphs; 173/152/149/167/72 against 174/152/149/167/72 per stave). Align read only the `.jabbic` and the Gutenberg canon. `compare.py` reads both editions, for this test only.

## Commands (from `~/src/JABBIC`; first run from `~/src/lit-remix`, without the `examples/` prefix)

```text
python3 -I tools/ingest.py examples/a-christmas-carol/editions/gutenberg/46-0.txt -o examples/a-christmas-carol/editions/gutenberg/canon
python3 -I examples/a-christmas-carol/fixture/make.py
python3 -I tools/jabbic.py export examples/a-christmas-carol/fixture examples/a-christmas-carol/fixture/carol-fixture.jabbic
python3 -I tools/jabbic.py check examples/a-christmas-carol/fixture examples/a-christmas-carol/fixture/carol-fixture.jabbic
python3 -I tools/align.py examples/a-christmas-carol/fixture/carol-fixture.jabbic examples/a-christmas-carol/editions/gutenberg/canon \
    -o examples/a-christmas-carol/fixture/gutenberg.map.txt --report > examples/a-christmas-carol/fixture/report.txt
python3 -I tools/jabbic.py build examples/a-christmas-carol/fixture examples/a-christmas-carol/fixture/carol-fixture.jabbic \
    examples/a-christmas-carol/fixture/out-gutenberg --map examples/a-christmas-carol/fixture/gutenberg.map.txt \
    --source examples/a-christmas-carol/editions/gutenberg/canon          # refused: 3 lines marked "?"
python3 -I tools/align.py … --ask                                # answered y, y, y
python3 -I tools/jabbic.py build …                               # as above, now builds
python3 -I examples/a-christmas-carol/fixture/compare.py examples/a-christmas-carol/fixture/10-draft examples/a-christmas-carol/fixture/out-gutenberg
```

## Results

- Ingest skipped the Gutenberg header (9 paragraphs), the front matter (title, preface, contents: 8) and the license footer (50).
- The fixture: 91 operations, 90 anchors, 671 source paragraphs fingerprinted; quotes 272 source words (1.0%), none in the fingerprint table.
- Align, 671 paragraphs in 0.3 s:
  - exact 297 (44%);
  - sig 366: 338 with every signature hash, 28 with two of three in the one slot order leaves;
  - fuzzy 5 (scores 0.88 to 0.92);
  - ambiguous 3; orphans 0; out of order 0.
- Checked against the reference text (which align never saw), every one of the 668 settled matches is at the right paragraph.
- The 3 ambiguous:
  - 1 P168: Gutenberg splits it in two; align proposed `1 P168+P169`, build joined them again.
  - 2 P51: "past?" against Gutenberg's "past!" (anchor score 0.70).
  - 2 P93: "forevermore" against "for evermore" (0.82).
- Build through the map: 64 of 90 anchored operations applied, 26 rejected (`out-gutenberg/REJECTS.txt`):
  - 12: curly quotes in the anchor, straight quotes in Gutenberg.
  - 1: an em dash in the anchor, `--` in Gutenberg.
  - 2: capitals ("One." against "ONE.", "Who’s" against "who's").
  - 11: the text differs:
    - spelling modernized: "potbellied" / "pot-bellied", "dark-brown" / "dark brown", "forevermore" / "for evermore", "learned" / "learnt";
    - punctuation: ";" / ":", "?" / "!", "," / ".", "in round" / "n, round", "poulterer’s in" / "poulterer's, in", "No more!" / "No more.";
    - a word: "directions" / "direction".
- All five chapters differ from the cover's checksums, as expected. Paragraph by paragraph (`compare.txt`):
  - The rejects change 26 paragraphs; 3 rejected splits leave 3 fewer paragraphs.
  - The rest is the editions' own differences: of 635 paragraphs, 68 are byte-identical, 233 differ only in quotes and dashes, 270 in capitals or punctuation, and 64 in spelling or words.

## Folding

- Align folds for matching: NFC, case, curly quotes, em and en dashes, `--` to `-`, `_`, and whitespace. The editions' quote and dash styles cost align nothing.
- Build anchors keep the existing rules: exact, with a straight quote in the anchor matching a curly one and a space matching a no-break space. The reverse direction (a curly quote in the anchor matching a straight one) would recover 12 of the 26 rejects, and `—` matching `--` one more.
  - Both directions fold the same pairs the fingerprint already folds.
  - Neither can change a reference build, because the fallback runs only where the exact match finds nothing.
  - Left undecided.

## Addendum (coordinator, 2026-11-28): two-way typography folding

Map builds (`--map`) now also fold typography in the other direction: a curly quote in an anchor finds a straight one, and an em or en dash finds `--`. It's a third matching tier, tried only after the exact and one-way tiers find nothing, and never in a reference build. Capitals, words and other punctuation must still match. Rejects fell from 26 to 13, and every one left is a real difference between the editions. Tests: `test_align.py` (five new checks).

## Addendum (2026-12-02, release 0.9): compact patches

The portable compact patch (`jabbic.py export … --compact`, format 0.7, 32 KB against the full file's 46 KB) aligns to the same map, line for line, and its map build gives the same five chapters and the same 13 rejects. Sparse tables (`--sparse 5`, `10`, `20`) also place all 671 paragraphs at the right target here. Correctness was checked against an order-keeping alignment of the two editions' texts per stave, made from the reference text. Results and a long-run variant: `spec/CHANGELOG.md`, 0.9. The tests (`tools/test_align.py`) repeat the portable and sparse 10 runs.
