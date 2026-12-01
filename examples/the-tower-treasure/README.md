# The Tower Treasure

Franklin W. Dixon, 1927: the first Hardy Boys book, ghostwritten by Leslie McFarlane. The shared source for three covers: `../tardy-boys/`, `../pardy-boys/` and `../bardy-boys/`.

## Rights, before anything is published

**Decided by the human, 2026-12-01: these examples will be published** ("i think we will publish the hardy boys examples regardless"). The points below stay on record; titles use the parody names, never "Hardy Boys".

- The 1927 text is public domain in the US: its copyright expired on 2023-01-01.
- Leslie McFarlane died in 1977. In countries with a term of life plus 70 years, the text stays in copyright until the end of 2047.
- "Hardy Boys" is a live trademark. A title, cover or blurb that uses it, or a parody close to it, needs checking before release.

Both points matter before anything leaves this machine. Until then the covers are private work, like *Alongside Night*.

## Files

- `epub/franklin-w-dixon_the-tower-treasure.epub`: Standard Ebooks, the 1927 first-edition text; the reference edition. Downloaded 2026-12-01, sha256 `bcd83290880245865cc376508beca4e807dd8087f9315b21d09be9477afd25e6`.
- `work/source/`: its canon, 24 chapters, 41,163 words, from `python3 -I tools/ingest.py epub/… examples/the-tower-treasure`. `MANIFEST.txt` lists the four skipped files: the title page, the imprint, the colophon and the uncopyright.
- `editions/gutenberg/70083-0.txt`: Project Gutenberg #70083, the second edition for align. sha256 `054f4a7a4eb4183ec4cc242e564c46e2e2edff7401b08cb46bbc43141182180c`.
- `editions/gutenberg/canon/`: its canon, 24 chapters, 41,222 words, from `python3 -I tools/ingest.py editions/gutenberg/70083-0.txt -o editions/gutenberg/canon --end '^THE END$'`. Skipped: the Gutenberg header and footer; the front matter (title page, the "AUTHOR OF" list, the frontispiece caption, the contents); and from "THE END" on, the publisher's list of the series.
- Gutenberg prints each chapter heading as two paragraphs ("CHAPTER I", then "THE SPEED DEMON"), where Standard Ebooks has one ("I: The Speed Demon"). Align treats the extra one as a paragraph the reference doesn't have.
