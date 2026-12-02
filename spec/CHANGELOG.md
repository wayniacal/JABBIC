# JABBIC changelog

Newest first. Each release's full spec is in `history/`; the current one is `DESIGN.md`. Entries before 2026-12-01 name paths as they were in `~/src/lit-remix` (`tools/`, `a-christmas-carol/`); those now live in this repo under `tools/` and `examples/a-christmas-carol/`.

## 0.10, 2026-12-02: what the final passes taught

No format changed and no built byte changed: the Carol fixture, the three covers' checks (full and compact) and *Alongside Night*'s 24 goldens all rebuild as before. The 0.9 spec is archived as `history/DESIGN-0.9.md`.

Three fresh sessions ran the *Tower Treasure* covers' final passes from 0.7's docs (`examples/*/REPORT-final.md` §3). 0.7 had fixed 16 of tardy-boys' 17 first-run gaps (one partly), 13 of pardy-boys' 13 and 14 of bardy-boys' 14. The passes then found 24 new ones (a few found twice), the next layer: what happens to a CR when the human answers, and the shape of a pass that starts after step 11.

- added the records lifecycle: superseded in part or whole, held CRs answered
- added `Confirms: CR-n`, for a human answer that confirms a delegated CR
- added the rules for several `You` fields, option letters and mixed logs
- added the PROCESS verb, for decisions about the process itself
- added the final pass to PLAYBOOK §Two modes, with its mode
- added rules: restore chains, chat answers transcribed, snapshot names, stale side files
- added step 7's notes: reversing a global swap; P1 in pre-0.7 scripts
- fixed review file numbering: review0, then review1 on; a final pass continues
- added what counts as overlap between two readers' findings
- added how a session finds its root ID for `agentstats.py`
- fixed the cold-read template's header: both lines go; IDs keep the book's form
- fixed `records.py`: a held CR the human answered needs no `You` line
- added `records.py`'s check that `Confirms:` names an existing CR
- fixed `metrics.py`: "no spec records cuts" when no spec has the section
- fixed `metrics.py` reading a cut list that ends its spec
- added `checkquotes.py --ref-dir DIR`; a checked file never vouches for itself
- fixed `stats.py -o` printing the whole report as well as writing it
- added 5 checks to `test_notes.py` and 3 to `test_vocab_habits.py`

Left open: `jabbic.py stats` on a compact file counts references, not paragraphs, so tardy-boys' 1,520 reads against the full file's 1,518 (two paragraphs used twice); `stats.py` counts an operation under its first reason tag only; `cover.py` doesn't warn when a chapter's first paragraph repeats its title.

## 0.9, 2026-12-02: portable compact patches

The full `.jabbic` (format 0.5) is unchanged, byte for byte, and no built byte changed: the Carol fixture, the three covers' checks and *Alongside Night*'s 24 goldens all rebuild as before. `--compact --build-only` writes release 0.8's compact file (format 0.6) byte for byte. The 0.8 spec is archived as `history/DESIGN-0.8.md`.

The human: "what size would the .jabbic be if it was compacted but still contained enough information to function against a different original text file? i feel like that is an important feature and maybe is worth being slightly bigger." The build-only file couldn't: it has no fingerprint table, so align and `build --map` refused it.

- added the portable compact form, format 0.7: the default `export --compact`
- added the positional fingerprint table: fingerprint and signature per entry, `+N` gaps
- added align and `build --map` on portable files, ranges expanded per paragraph
- added the reference build's check of every table entry against canon
- reworked the build-only form as `export --compact --build-only`, unchanged
- added `export --compact --sparse N`, an experiment: thinner tables, placed by order
- added align's `forced` level, for a paragraph a sparse table leaves out
- archived release 0.8's reader as `tools/attic/jabbic06.py`; it refuses 0.7
- added 25 checks to `test_jabbic.py` and 21 to `test_align.py`
- reworked playbook step 11: the full file is the record, the portable one is shared

The Carol fixture against the Gutenberg edition (`examples/a-christmas-carol/fixture/align-test.md`), 671 source paragraphs. Every target, including the top proposal of each ambiguous line, was checked against an order-keeping alignment of the two editions' texts, stave by stave (difflib ratios, splits allowed), made from the reference text align never reads. "Forced slot" is the full file's rule: the one slot order leaves, with two of three signature hashes; the 0.6 notes' 28 counted every sig line scoring under 1.00, which also includes anchors under 1. Builds through each map use `--accept-proposals`, as answering y to every `--ask` question did in the 0.6 test.

| patch | KB | gzip -9 | exact | sig | forced slot | forced, no entry | fuzzy | ambiguous | orphan | targets right | rejects | map build |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| full | 46 | 22 | 297 | 344 | 22 | 0 | 5 | 3 | 0 | 671 | 13 | |
| portable | 32 | 17 | 297 | 344 | 22 | 0 | 5 | 3 | 0 | 671 | 13 | the full one's, and the same map |
| sparse 5 | 26 | 14 | 210 | 241 | 13 | 199 | 5 | 3 | 0 | 671 | 13 | the full one's |
| sparse 10, 20 | 25 | 13 | 204 | 230 | 13 | 216 | 5 | 3 | 0 | 671 | 13 | the full one's |
| build-only | 11 | 6 | refused | | | | | | | | | refused |

The fixture's kept runs are 2 to 9 paragraphs, so sparse 10 and 20 write the same file. A variant with every paragraph kept and three edits per stave (runs of 20 to 70, 713 paragraphs) tests long runs:

| patch | KB | exact | sig | forced slot | forced, no entry | fuzzy | ambiguous | settled wrong | wrong top proposal |
|---|---|---|---|---|---|---|---|---|---|
| full, portable | 45, 24 | 314 | 366 | 29 | 0 | 1 | 3 | 0 | 0 |
| sparse 5 | 8 | 73 | 96 | 6 | 527 | 1 | 10 | 0 | 0 |
| sparse 10 | 6 | 39 | 69 | 3 | 592 | 1 | 9 | 0 | 1 |
| sparse 20 | 5 | 28 | 48 | 1 | 616 | 1 | 19 | 0 | 5 |

The wrong proposals sit next to Gutenberg's split of stave 1 P168: with no entry for P168, align can't see the split, and the gap's counts differ. A reader asked about them sees only positions.

Sizes of the real patches (KB; the cover as `cover.py` builds it):

| book | full | build-only | portable | gzip -9 | sparse 10 | gzip -9 | cover | portable / cover |
|---|---|---|---|---|---|---|---|---|
| *Alongside Night*, final | 419 | 172 | 212 | 92 | 205 | 88 | 273 | 78% |
| *Alongside Night*, human-in-the-loop | 322 | 131 | 174 | 79 | 166 | 74 | 275 | 63% |
| tardy-boys | 133 | 25 | 71 | 38 | 39 | 19 | 228 | 31% |
| pardy-boys | 163 | 47 | 93 | 46 | 72 | 34 | 234 | 40% |
| bardy-boys | 139 | 27 | 75 | 39 | 41 | 20 | 236 | 32% |

Portable is the default compact form. Its table costs 40 to 48 KB per book and makes align's results identical to the full file's. Sparse 10 saves 7 to 8 KB on *Alongside Night* and 21 to 34 KB on the *Tower Treasure* covers, where most kept paragraphs would then carry no evidence of their own; it stays an experiment.

## 0.8, 2026-12-02: compact export

The full `.jabbic` (format 0.5) is unchanged, byte for byte, and no built byte changed: the Carol fixture, the three covers' checks and *Alongside Night*'s 24 goldens all rebuild as before. The 0.7 spec is archived as `history/DESIGN-0.7.md`.

The full file was heavier than the cover it builds: *Alongside Night*'s 419 KB against a 273 KB cover, the *Tower Treasure* covers' 57 to 69% of their text. The weight was the reason comments (15 to 43%), one `P12@hash` line per kept paragraph, and the fingerprint table repeating those hashes with align's signatures (13 to 50%).

- added `jabbic.py export BOOK OUT --compact`: format 0.6, a build-only patch for sharing
- added the range line `P12..P40@HASH` for runs of bare kept paragraphs
- added build and check of compact files, each range checked against canon
- added a compact summary to `stats`: bytes, words, no reasons
- added align's and `build --map`'s refusal of compact files
- added export's self-check: a compact file that rebuilds differently is deleted
- added 19 compact checks to `test_jabbic.py`, older readers' refusal included
- added step 11's second export to the playbook: the record and the shared patch

Measured on 2026-12-02 (`--compact`, then `gzip -9`; the cover as `cover.py` builds it):

| book | full | compact | gzip -9 | original | cover | compact / cover |
|---|---|---|---|---|---|---|
| *Alongside Night*, final | 419 KB | 172 KB | 68 KB | 376 KB | 273 KB | 63% |
| *Alongside Night*, human-in-the-loop | 322 KB | 131 KB | 54 KB | 376 KB | 275 KB | 48% |
| tardy-boys | 133 KB | 25 KB | 12 KB | 236 KB | 228 KB | 11% |
| pardy-boys | 163 KB | 47 KB | 20 KB | 236 KB | 234 KB | 20% |
| bardy-boys | 139 KB | 27 KB | 13 KB | 236 KB | 236 KB | 12% |

*Alongside Night*'s compact file is mostly its own text: 13,116 new words in the final version. Gzipped, every compact file is smaller than the gzipped cover: 67% for *Alongside Night*, 15 to 25% for the *Tower Treasure* covers.

## 0.7, 2026-12-01: consolidation and the first fresh-agent covers

The file format stays 0.5, and no built byte changed: the Carol fixture, the three covers' `.jabbic` checks and *Alongside Night*'s 24 goldens all rebuild as before.

Three fresh agents, each in its own session with only this repo's docs and a kickoff file, made a delegated cover of *The Tower Treasure* in parallel (`examples/tardy-boys/`, `pardy-boys/`, `bardy-boys/`): 91 to 96% of each cover is the source's words, and cold readers graded them 6 to 7 against the original's 5 to 6 under the same prompt. Each `REPORT.md` listed where the docs failed and the tool bugs. What they found, in short:

- every template for notes, maps, specs, style sheet, threads and drafter brief was in the private workshop;
- canon has no pages, and nothing said how to cite a paragraph; `checkquotes.py` crashed on a page cite;
- step 9 and the revision loop named different prompts; the `.jabbic` the read needs is step 11's;
- nothing covered a whole delegated cover, or who answers `You:` lines;
- the canon's heading paragraph doubled every chapter heading;
- several tools assumed *Alongside Night* (titles, notes, tags, subagent names).

Process:

- added templates: notes, maps, chapter spec, book style, threads, side file, first-draft brief, informed read
- added the delegate form to the brief and decision-log templates
- fixed the decision log's schema path to `spec/DESIGN.md`
- added "A fully delegated cover" to the playbook's two modes
- added the paragraph cite `¶N` for canon; `p.N` stays for printed pages
- added the chapter-heading rule: no P1 in scripts, the title line, `--titles`
- reworked step 9 as the revision loop's first read, with the baseline beside it
- added `review0.md` for the compile pass and the reader IDs `FR1a`, `FR1b`
- added notes on verse, TOML apostrophes, `just check` over the examples
- replaced every template pointer into `lit-remix` with `templates/` and an example
- added parallel covers and no-break spaces in names to CLAUDE.md

Tools, each fix with a test (a seventh suite, `test_notes.py`):

- added `cover.py --title` and `cover.py --source` (the original, for the baseline read)
- added `checkquotes.py --ref FILE` and `¶N` cites; fixed the crash on canon
- fixed `checkquotes.py`'s offsets, which drifted after dash joins
- fixed `compile_low.py`'s heading, trailing blank line and paragraph-cited problem types
- fixed `metrics.py`'s dead zones and lectures on canon, which read 0 words
- fixed `records.py` on `FR1a-1` and `CP-A1-1` IDs
- fixed `stats.py`: the STYLE tag, delegated answers, *Alongside Night*'s note
- reworked `agentstats.py`'s task labels from title keywords
- fixed `habits.py` counting italic verse as narration
- fixed `vocab.py` reading a pacing table's "STR1" as an ID
- regenerated the three covers' `03-low-level.md` with the fixed `compile_low.py`

Examples and spec:

- added the three covers, as their sessions delivered them
- added the held decisions to `DESIGN.md` (Q6); archived the 0.6 spec

Consolidation:

- moved the spec into `spec/`, the earlier specs into `spec/history/`
- moved the "Changes from" sections out of `DESIGN.md` into this file
- moved the core vocabulary from `tools/vocab.toml` to `spec/vocab.toml`
- added `process/`: the playbook, lessons, rationale and templates from lit-remix
- added `tools/`: the Python reference implementation, copied from lit-remix
- added `examples/`: *A Christmas Carol* and *The Tower Treasure*, with three empty cover directories
- replaced the *Alongside Night* goldens in `test_applyedits.py` with the Carol fixture
- added `ingest.py --end REGEX`, to stop before a plain text's back matter
- reformatted the tools with ruff and fixed its findings; every output unchanged
- added the legendary-taste wiring: justfile, `.mise.toml`, `pyproject.toml`, ruff
- licensed code Apache-2.0, spec and process CC0

## 0.6, 2026-11-28: changes from 0.5

Release 0.6, part one: "Shorter anchors" (Q2).

- **The rule:** every quoted source anchor is the shortest one unique in its paragraph, 3 to 8 words, with a range form for longer spans. `tools/anchors.py rewrite` applies it.
  - **It needs the paragraph as it stands at that operation,** after earlier edits, so it reuses the build engine rather than copying its logic.
  - **Each rewritten operation must change its paragraph exactly as the old one did,** and each chapter must rebuild byte for byte. If one doesn't, it's rolled back and retried one rewrite at a time.
  - On Alongside Night, 369 lines were rewritten, with none left non-compliant. All 24 chapters are identical, and the output checksums are unchanged.
- **A range form for swaps:** `swap "from" .. "to" => "new"`, which searches like `cut "a" .. "b"`.
- **File format 0.4:**
  - The fingerprint table's quoted "first words … last words" hint is replaced by a lexical signature (`sig word,word,word`): the paragraph's three rarest words by document frequency, for align.
  - A new header line, `ref words N`: the source's word count, so `stats` can report the share of the book the file quotes.
  - `check` warns on anchors over 8 words.
  - Tools read 0.1–0.3 files too.
- **Measured on Alongside Night** (0.3 → 0.4):
  - Anchors quote 6,751 → 4,311 words; the longest went from 56 to 8.
  - The fingerprint table quotes 8,694 → 4,103 words.
  - In all, **15,445 → 8,414 of the book's 60,410 words: 25.6% → 13.9%**.
  - The file is 366 KB → 325 KB.
  - The 3-word floor and the 3-word signatures set what's left. Hashing the signatures would remove 4,103 words, to about 7%; proposed, not decided.
- **`stats`' new-word count isn't netted for range swaps**, whose old length is only in the source. It now says so in its output.

Release 0.6, part two: "Align" (G3, D-3, PA-1).

- **File format 0.5: hashed signatures.** `sig h1,h2,h3`, each the first 6 hex digits of sha256 of the NFC-lowercased word. The signature exists only for align, so nothing is lost by making it unreadable, and the fingerprint table now quotes no source words. Decided by the LLM as its lean, under the human's delegation ("less readable", but machine-only). Tools read 0.1–0.4.
  - **Alongside Night after review 6:** 4,578 of 60,410 source words quoted, **7.6%**, all of it in 1,340 anchors of 3 to 8 words (0.3: 25.6%).
- **A second-edition reader.** `ingest.py` takes plain text, markdown and HTML as well as EPUB. For Project Gutenberg text it strips the BOM, CRLF, the START and END banners, unwraps hard-wrapped lines and drops `_italic_` marks. The chapter-heading pattern is an option; the default matches `STAVE I`, `Chapter 12`, `BOOK ONE` and markdown headings.
- **`align.py COVER.jabbic OTHER_CANON -o MAP.txt [--min 0.85] [--report] [--ask]`.** It reads only the `.jabbic` and the other edition, never the reference text, so it works for a reader who owns only their own edition. Levels:
  1. **exact:** the fingerprint, anywhere.
  2. **sig:** the signature hashes near the expected position. A "forced slot" (both neighbours fixed, the same number of paragraphs between them in both editions) needs only 2 of 3 hashes.
  3. **fuzzy:** the anchors of the edits on that paragraph, as text (0.75 × anchor similarity + 0.25 × hashes found), at or above the minimum, in order between fixed neighbours.
  - Ties, near-ties and anything below the minimum are **ambiguous** (`?`). A paragraph the other edition splits maps to two (`1 P168 -> 1 P168+P169`) and is rejoined.
  - **MAP.txt is plain text a person can edit:** one line per reference paragraph, with level and score, and the top three candidates commented out under ambiguous ones. Lines a human confirmed are marked `human` and survive re-runs.
  - **`--report` shows only what a reader must check:** the ambiguous lines, most ambiguous first, and two random non-exact matches per chapter as drift checks. Proven exact matches are never shown.
  - **`--ask`** walks the ambiguous lines one at a time (y, n, 1–3, s), marking each anchor ✓, ~ or ✗ against the candidate, and re-aligns after each answer.
- **`jabbic.py build … --map MAP.txt --source OTHER_CANON`.** Mapped paragraphs skip the fingerprint check, but every anchor must still be found. An operation whose anchor isn't found, or whose paragraph is unmapped, is skipped and listed in `OUTDIR/REJECTS.txt`, like patch's `.rej`. Build refuses a map that still has `?` lines unless given `--accept-proposals`. Chapters that differ from the output checksums are listed, which is expected for another edition.
- **Folding.** Align folds case, quotes, dashes, `--`, underscores and whitespace for matching. Build anchors stay exact plus the old one-way rule (a straight quote finds a curly one) in a reference build. **A map build also folds typography both ways:** a curly quote finds a straight one, and an em or en dash finds `--`. Capitals, words and other punctuation must still match. This tier runs only after the exact and one-way tiers find nothing, and only with `--map`, so a reference build can't change or start accepting typos. Decided by the LLM as its lean, under the delegation.
- **Smaller fixes:** the header takes `title` and `author` from `BOOK/book.toml`. `stats.py` counts the source as the build sees it (no canon or page markers: Alongside Night is 61,580 words, not 62,272), measures verbatim text without side reports, and runs on a book with no decision log.
- **The Carol test** (`a-christmas-carol/fixture/`, a test fixture with no creative intent): 91 operations touching 17–19 paragraphs per stave, built against Standard Ebooks, aligned to Gutenberg.
  - **Alignment:** 671 paragraphs in 0.3 s; 297 exact, 366 by signature (28 in a forced slot), 5 fuzzy, 3 ambiguous, 0 orphaned. All 671 targets are correct, checked by position, including the top proposal for each ambiguous one.
  - **Build:** 26 operations rejected at first. 13 were typography (12 curly against straight quotes, 1 em dash against `--`), which the two-way fold recovers. **The 13 left are real differences between the editions:** spelling (*potbellied* / *pot-bellied*, *learned* / *learnt*, *forevermore* / *for evermore*), punctuation (`?` / `!`, `;` / `:`), capitals ("One." / "ONE."), a word (*directions* / *direction*). Refusing them is correct: the build must not guess at text.
  - The write-up is `a-christmas-carol/fixture/align-test.md`.

## 0.5, 2026-11-28: changes from 0.4

Release 0.5, "Vocabulary and habits" (D-5, D-6, D-7, D-10, D-13, PA-65):

- **One vocabulary, in a file** (`tools/vocab.toml`): the ID prefixes, the prose-problem types, the habits, the beat function tags and the score notation (N, C, E), each with a label and a definition (§Vocabulary). A book adds its own terms in `BOOK/vocab.toml`. `vocab.py check` refuses a book term that redefines a core one, and reports terms used in a book's analysis that nobody declared.
- **Problem types revised (D-6).** There are 15, against Alongside Night's ad hoc 16:
  - TONE is split by subtype (`TONE:leering`, `TONE:ethnic`, `TONE:dated` …).
  - The near-empty types are merged (HUMOR-MISS, OVERWRITTEN, CHAR, TYPO become subtypes).
  - New types are added for what editors check and the first analysis lacked: POV, DIALOGUE, STAKES, CHEAT, SEAM.
  - Old names map in through `aliases`, so Alongside Night's 325 items still group correctly.
- **The habit ledger (D-13).** `habits.py` counts every declared habit per 10,000 words in the source, the kept text and the new text. It needs no LLM.
- **The seam detector.** `habits.py` also scores each new paragraph's habit mix against the kept text's, and lists the outliers. Both fresh readers heard two voices; the measurements found the two forms they took (withholding, then narrative contractions).
  - **The test** (the release plan's analysis experiment), on the version the first cold reader saw: 16 of the detector's top 30 paragraphs fell in the passages that reader named, against about 7 for a random 30.
  - **What it missed:** paragraphs under its first 25-word floor, which is where the clipped voice lives. With a 10-word floor, 23 of 30 hit, so the floor is now 10.
  - **After two rounds of fixes** the top score fell from 36.6 to 23.6 to 14.3, and new narration has no contractions at all.
- **A copyeditor's word list (D-10):** `wordlist.py`.
- **SKOS export (PA-65):** `vocab.py skos`, so the vocabulary can be published and linked.
- **Facets (D-7).** `by:` (who made a claim) and `told:` (where a timeline event is revealed) are adopted, because both were used in practice. `fn:`, `value:` and `see:` stay optional and undeclared until a book uses them.

## 0.4, 2026-11-28: changes from 0.3

Release 0.4, "Ingest and playbook". The order was changed on 2026-11-28 so that a fresh agent can make the *A Christmas Carol* cover. The vocabulary work moves to 0.5.

- **Canon from a clean epub:** `ingest.py BOOK.epub BOOKDIR`. It writes one file per chapter in spine order, one paragraph per line, in NFC, with soft hyphens and zero-width characters removed and curly quotes, dashes and no-break spaces kept. Front and back matter are skipped and listed in `MANIFEST.txt`, along with the epub hash and each chapter's title, paragraph count and hash.
- **The canon marker.** A chapter file whose first line is `canon 1` is read with every non-blank line as exactly one paragraph. That turns off the repair rules (joins, hyphen mends, heading skips) written for Alongside Night's damaged epub, which would otherwise merge a stave heading into its first paragraph. Files without the marker read as before, and Alongside Night is unchanged.
- **Anchors:** a typed space matches a no-break, narrow no-break or hair space, as straight quotes already match curly ones. The fingerprint is unaffected.
- **`ref epub`** is taken from `MANIFEST.txt` when there is one.

## 0.3, 2026-11-28: changes from 0.2

Release 0.3, "Records" (D-4, D-8, D-16):

- **Reason tags carry decision IDs** (goal G4): `# [FIX CR-118 CR-122] free text`. The tags are SPEC, CUT, FIX, SEAM, EPUB and STYLE. STYLE is new; 0.2 left it untagged.
- **`jabbic stats` reads the file alone:** operations by reason and by decision, and new words. On Alongside Night it agrees with the project's own tally: 1,245 operations.
- **Change requests and review items have a schema** (§Records), checked by `records.py`. That makes the decision log machine-checkable, and the 0.5 Web Annotation export a mapping rather than a guess.

## 0.2, 2026-11-28: changes from 0.1

Release 0.2, "Identity" (plan: `~/src/lit-remix/prior-art-pass-02.md` §1; decisions D-1, D-2, D-17):

- **NFC.** Canon is Unicode NFC. The fingerprint normalizes to NFC before folding, and apply runs against NFC copies of the source, so a copy whose accents are stored decomposed fingerprints and anchors the same way, and builds the same bytes. Alongside Night: 0 of 1,960 source paragraphs change under NFC, so its fingerprints are unchanged.
- **The fingerprint method is named** in the header: `fp sha256-nfc-fold-12`. A tool refuses a method it doesn't know. A future change is a new name, never a silent break.
- **Output checksums (D-1).** One `out NN <sha256>` line per cover chapter, the hash of the built chapter. `build` reports any chapter that differs, so a reader can confirm they rebuilt exactly the cover, not only that their source matched. `check` no longer needs the drafter's files.
- **Stable IDs take insert suffixes (D-17)**, below.
- 0.2 tools still build 0.1 files, without output checks.
