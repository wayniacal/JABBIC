# A Christmas Carol

Charles Dickens, 1843. Public domain.

- `epub/`: the Standard Ebooks edition, the reference.
- `work/source/`: its canon (`tools/ingest.py`), five staves, 28,475 words; `MANIFEST.txt` lists what was skipped.
- `editions/gutenberg/`: Project Gutenberg #46 and its canon, the second edition for align.
- `fixture/`: a test cover with no creative intent, 91 operations; `tools/test_applyedits.py` rebuilds it. See `fixture/README.md` and `fixture/align-test.md`.
- `00-ideas.md`: the real cover, paused on the human's three questions.
