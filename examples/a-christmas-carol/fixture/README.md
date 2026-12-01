# Test fixture, not a cover

`10-draft/ch01.edits` to `ch05.edits` exercise every JABBIC operation (cut, cut range, swap, swap range, keep-from, keep-to, split, new, add, pre, joins with `P a P b` and `+`, whole-paragraph cuts) on 17 to 19 paragraphs per stave, with no creative intent. The new text is placeholders such as `[fixture swap 1.10]`. `make.py` wrote them from the Standard Ebooks canon (`work/source`, a symlink to `../work/source`), choosing each anchor as the shortest unique 3 to 8 words. Rerun it to regenerate them.

- `carol-fixture.jabbic`: the export (`tools/jabbic.py export examples/a-christmas-carol/fixture …`).
- `gutenberg.map.txt`: `tools/align.py` against the Gutenberg canon in `../editions/gutenberg/canon/`.
- `out-gutenberg/`: the build through that map, with `REJECTS.txt`.

The commands and results are in `align-test.md`.
