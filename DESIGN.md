# JABBIC design

Release 0.6; the `.jabbic` file format is 0.5, and align maps a cover onto another edition (goal G3).

JABBIC (Judge A Book By Its Cover): a deterministic engine for book covers, meaning a remix of a source text, plus the documented workflow that produces them. First drafted 2026-11-27; this is the current spec, made current on 2026-11-28. Each earlier release's spec is kept in `history/` (`DESIGN-0.1.md` to `DESIGN-0.4.md`), and the "Changes from" sections below are the changelog. The prototype is the Python tooling in lit-remix, which made the Alongside Night cover: `tools/jabbic.py` (export, build, check, stats; it reads 0.1, 0.2 and 0.3 files), `tools/ingest.py` (canon from a clean epub), `tools/records.py` (checks the record schema) and `tools/cover.py` (the readable cover). Superseded tools are in `tools/attic/`. The operational workflow, for an agent with no memory of earlier sessions, is `~/src/lit-remix/PLAYBOOK.md`.

## Changes from 0.5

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

## Changes from 0.4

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

## Changes from 0.3

Release 0.4, "Ingest and playbook". The order was changed on 2026-11-28 so that a fresh agent can make the *A Christmas Carol* cover. The vocabulary work moves to 0.5.

- **Canon from a clean epub:** `ingest.py BOOK.epub BOOKDIR`. It writes one file per chapter in spine order, one paragraph per line, in NFC, with soft hyphens and zero-width characters removed and curly quotes, dashes and no-break spaces kept. Front and back matter are skipped and listed in `MANIFEST.txt`, along with the epub hash and each chapter's title, paragraph count and hash.
- **The canon marker.** A chapter file whose first line is `canon 1` is read with every non-blank line as exactly one paragraph. That turns off the repair rules (joins, hyphen mends, heading skips) written for Alongside Night's damaged epub, which would otherwise merge a stave heading into its first paragraph. Files without the marker read as before, and Alongside Night is unchanged.
- **Anchors:** a typed space matches a no-break, narrow no-break or hair space, as straight quotes already match curly ones. The fingerprint is unaffected.
- **`ref epub`** is taken from `MANIFEST.txt` when there is one.

## Changes from 0.2

Release 0.3, "Records" (D-4, D-8, D-16):

- **Reason tags carry decision IDs** (goal G4): `# [FIX CR-118 CR-122] free text`. The tags are SPEC, CUT, FIX, SEAM, EPUB and STYLE. STYLE is new; 0.2 left it untagged.
- **`jabbic stats` reads the file alone:** operations by reason and by decision, and new words. On Alongside Night it agrees with the project's own tally: 1,245 operations.
- **Change requests and review items have a schema** (§Records), checked by `records.py`. That makes the decision log machine-checkable, and the 0.5 Web Annotation export a mapping rather than a guess.

## Changes from 0.1

Release 0.2, "Identity" (plan: `~/src/lit-remix/prior-art-pass-02.md` §1; decisions D-1, D-2, D-17):

- **NFC.** Canon is Unicode NFC. The fingerprint normalizes to NFC before folding, and apply runs against NFC copies of the source, so a copy whose accents are stored decomposed fingerprints and anchors the same way, and builds the same bytes. Alongside Night: 0 of 1,960 source paragraphs change under NFC, so its fingerprints are unchanged.
- **The fingerprint method is named** in the header: `fp sha256-nfc-fold-12`. A tool refuses a method it doesn't know. A future change is a new name, never a silent break.
- **Output checksums (D-1).** One `out NN <sha256>` line per cover chapter, the hash of the built chapter. `build` reports any chapter that differs, so a reader can confirm they rebuilt exactly the cover, not only that their source matched. `check` no longer needs the drafter's files.
- **Stable IDs take insert suffixes (D-17)**, below.
- 0.2 tools still build 0.1 files, without output checks.

## Goals

- G1. Same .jabbic file plus same source bytes gives the same cover bytes, on any machine, with any tool build of the same format version.
- G2. A .jabbic file holds no source text beyond short anchors. It carries the cover's own new text and the edit operations, so it can be shared without the book, like a patch.
- G3. A different edition of the same book can be aligned to the reference edition. A report names every paragraph that can't be placed, and nothing applies silently to the wrong text.
- G4. Every edit carries a machine-readable reason and an optional decision ID, so statistics come from the file and not from hand tallies.
- G5. One static binary, no runtime. Linux, macOS and Windows.

## Non-goals for v1

- Automating the LLM steps (analysis, specs, drafting). v1 ships them as documented templates; v2 may drive them.
- Rendering (epub or PDF output). v1 emits plain text and markdown chapters.

## Language

Rust. It's the legendary-taste default for a long-lived CLI, and it gives G5 directly (`cargo build --release`, a musl target for Linux). Dependencies, each replacing code the prototype wrote by hand:

- similar: diff (Myers and patience), replaces difflib in sidediff.
- zip and quick-xml: epub ingest.
- sha2: fingerprints.
- serde and toml: header and reference tables, if the format uses TOML sections.

The workflow layer is markdown templates, with no code to port. The Python prototype stays in lit-remix as the reference implementation until the Rust engine reproduces its outputs.

## Pipeline

1. ingest: epub (or plain text) to canon. Canon is one file per chapter with one paragraph per line, page markers, and the epub repairs already applied: page-break joins, mended hyphen breaks, epub "headings" that are body text. The prototype repeats the paragraph-rebuild rules in every tool, and a test checks that the two copies agree. Canon does it once, so no later step sees raw extraction. Ingest is the fragile step: pagination recovery is heuristic and tuned per book. Its output is hashed and the hashes go in the .jabbic, so a change in ingest shows up as a hash mismatch, never as a different cover.
2. fingerprint: each canon paragraph gets an ID (chapter, ordinal), a fingerprint (sha256 of a normalized form: whitespace collapsed, quotes and dashes folded, page markers dropped) and a signature of three hashed rare words for align.
3. align: for another edition, match its canon paragraphs to the reference fingerprints: exact hash, then hashed signatures by position, then the anchors as fuzzy text above a threshold. Output is an editable map file plus a report of ambiguous, split and orphaned paragraphs (see Changes from 0.5).
4. apply: run the .jabbic operations against canon, or against an aligned edition through the mapping. Each paragraph reference is checked against its fingerprint before any edit touches it.
5. diff: the side-by-side report, with edit IDs keyed by content as in sidediff --ids.
6. stats: totals from the .jabbic and the review files (edits by reason, words kept and new, per chapter and per book).

## The .jabbic file

One UTF-8 text file per book (format 0.5), readable and diffable, the format the prototype's .edits scripts already use, extended with:

- A header: format version (`jabbic 0.2`), the fingerprint method (`fp sha256-nfc-fold-12`), title, author, the reference edition's epub sha256 and per-chapter canon hashes (`ref src N <sha256>`), the output checksums (`out NN <sha256>`, one per cover chapter), the tool version that wrote it.
- Chapter sections: `chapter 12 "The broker"` followed by the operations, which may cite several source chapters (`src 15`).
- Paragraph references with a fingerprint check: `P56@3fa2c1b0e4d9` (12 hex digits). The method `sha256-nfc-fold-12`: the paragraph as canon holds it; Unicode NFC; curly quotes to `'` and `"`, em and en dashes to `-`; whitespace runs collapsed to one space, then trimmed; sha256 of the UTF-8; the first 12 hex digits. Bare `P56` is an error. The separator is `@`, not `#`: the prototype exporter first used `#`, which also starts a comment, so a joined `P40#… P41#…` silently dropped P41. The round-trip check caught it.
- Structured reasons: `[FIX clunky] [CR-118]` in place of free comments. Free comments stay allowed and are ignored by stats.
- The reference fingerprint table, at the end of the file, one line per paragraph used: the fingerprint and `sig h1,h2,h3`. Paragraphs the cover cuts whole are listed too, so align can confirm the cut is where it should be.
- Anchors are the shortest unique 3–8 words (Q2), to keep G2 honest. `check` warns on longer ones outside `new`, `add`, `pre` and a swap's new text, which hold the cover's own text.

Operations as in the prototype: cut, cut A .. B, keep-from, keep-to, swap, split, join (+), new, add, pre. The prototype's tidy rules (spacing around punctuation, ".38", apostrophe words, glue across a cut) become normative and are written out in the format spec, since they decide bytes.

## Vocabulary

The analysis and decision files use typed IDs and labels. 0.5 puts them in one place.

- **The core** (`tools/vocab.toml`):
  - `[prefix.X]` for ID families (A, C, P, T, S, M, SP, W, D, beats, PR, ST, L, X, TL, K, PM, Q, DZ, IX, HB; and for the cover B, CR, IDEA, SG, SQ, PD), each with a layer: descriptive, evaluative or operational.
  - `[type.X]` for prose problems, with optional subtypes written `TYPE:subtype`, and `aliases` for older names.
  - `[habit.X]` for countable patterns, with a regular expression and an optional scope (`narration` counts outside quoted speech).
- **A book's extensions** (`BOOK/vocab.toml`) use the same tables, for example Alongside Night's `LB` (lecture budget). A book may add terms but not redefine core ones. A term moves into the core by pull request once two or three books have used it.
- **Every term has a label and a definition.** That's what the SKOS export publishes, with aliases as `altLabel` and subtypes as `narrower`.
- **Habits are language-specific.** The core set is English. A book in another language declares its own.

## Records

Records live beside the `.jabbic` (Q3), as markdown the human edits in a terminal. 0.3 fixes their fields so tools can check them and export them.

**Change request** (one top-level bullet in the decision log):

```text
- **CR-12 · ACCEPTED** · VERB · targets
  - Change: what the cover does differently                      required
  - Why / source: the file and section, snapshotted, with date    required
  - You (where, date): "the human's words, verbatim"             required once decided
  - Supersedes: CR-n (in part: what)                             optional
  - Superseded by: CR-n                                          optional; reciprocal
  - Consequences: what breaks or must follow (X impacts)         optional
  - By: LLM | human | reader                                     optional; default: LLM proposed, human decided
```

- **Status lifecycle** (from ADRs): PROPOSED or OPEN, then ACCEPTED or REJECTED. A decided record is never edited to change its meaning. A later CR supersedes it, and both records say so: CR-149 "Supersedes: CR-110 (in part)", and CR-110 "Superseded by: CR-149 (in part)".
- **Verbs:** KEEP, CUT, REWORK, ADD, MOVE, MERGE, RESTORE, STYLE, FIX, REWORD, REPLACE, PROTECT.
- **Legacy forms are accepted:** "Why:", "Source:" and "Decided:" for the source line. Alongside Night's first 29 CRs predate the schema and quote the human inside their source lines.

**Review item** (a file the human answers inline):

```text
- **FR-12 · short title**
  - the quote, the problem, the suggested fix or options, the lean
  - Status: applied | stet | superseded | open                   optional (D-16)
  - You:                                                          exactly one; blank means "accept the lean"
```

- IDs are unique within a section, so a gathered file may have a Q1 per chapter.
- A review file opens with a short letter: the overall read and the top problems, ranked (D-16; a developmental editor's letter).
- The status vocabulary is the copyeditor's: "stet" means leave as is.

**Web Annotation profile (D-4).** Every record carries what a W3C Web Annotation needs, so the 0.5 export is one-to-one:

| Annotation field | Change request | Review item | Operation in the `.jabbic` |
|---|---|---|---|
| target source | the book (`ref epub`) | the cover chapter | the source chapter (`ref src`) |
| target selector | the targets' anchors | the item's quote | the paragraph fingerprint plus the quoted anchor |
| motivation | `editing` | `questioning` or `assessing` | `editing` |
| body | Change, purpose `editing`; Why, purpose `commenting` | the text and the human's answer | the new text; the reason tag as `classifying` |
| creator | By (default: the LLM, with the human as decider) | the reader | the drafter, through the decision ID |
| created | the date in Why / source or You | the file's snapshot date | the export date |

## Stable IDs

The analysis and decision layers (arcs, characters, beats, problems, change requests, review items) use typed IDs that are never renumbered: new items take the next free number, and cut items keep their ID with a status. **Insert suffixes (D-17):** an item added between two numbered items takes the earlier one's ID plus a letter. A new beat between book beats `23.21` and `23.22` is `23.21A`, then `23.21B`. This is the shooting-script rule ("12A", "OMITTED"). It lets reviews and change requests cite the cover's new text as stably as the book's. In Alongside Night, new beats had no IDs, and reviews had to say "beat 9 of the new Ch20".

## Conformance

The prototype's golden builds become the conformance suite. The Rust apply must reproduce all 24 Alongside Night chapters byte for byte from the same canon. That fixture is copyrighted and stays local: the test reads it from a path in `.env.local` and is skipped when the path is absent. The public repo needs its own fixture: a short public-domain book, covered with a few dozen operations, so CI exercises every operation and edge case. The 38 edge-case tests in test_applyedits.py port as unit tests.

## Repo

legendary-taste Rust lane (planned; the Python tools in `~/src/lit-remix/tools` are the reference implementation until then, and Q5 proposes moving them here): jj colocated with git, justfile verbs (check, fix, test, run, audit, ship, save), pinned toolchain in .mise.toml, clippy lints from configs/rust-lints.toml, style.md for code and prose. One crate to start (lib plus a `jabbic` bin). Split only if `cargo check` passes 5 seconds.

- `jabbic ingest book.epub -o canon/`
- `jabbic fingerprint canon/`
- `jabbic align cover.jabbic canon-other/ -o map.txt [--report] [--ask]`
- `jabbic apply cover.jabbic canon/ -o out/` (or `--map map.txt --source canon-other/`)
- `jabbic diff cover.jabbic canon/ --chapter 12`
- `jabbic stats cover.jabbic [review files]`
- `jabbic check cover.jabbic` (format, fingerprints, anchor limits; the fast oracle)

## Workflow checks (non-deterministic, documented in the templates)

- Payoff check per chapter: every planned payoff in a chapter spec is traced to its setup in the text of an earlier drafted chapter, not to the earlier spec. Prototype case: the broker's bond in Alongside Night was planned in two documents and drafted in none. A label match over the specs gave 64 flags and missed it. `jabbic` can help mechanically: given a name or keyword per thread, it can list where each appears in the drafted text, so the reader starts from the hits. The judgment stays with the reader.
- Blocking rule: a missing setup that would change an already-reviewed chapter stops sequential drafting until the human decides.
- Compile-time continuity pass: after all chapters are drafted, one reader goes through the whole cover for seams between kept and new text, setups cut from one chapter that a later chapter still uses (prototype case: "You bought me lunch" after the lunch was cut), and dates and times across chapters.

## Determinism hazards found in the prototype

Each became a test there and is a design rule here.

- Epub damage: words broken at line ends, paragraphs split at page breaks, backwards quote marks, body text marked as headings. Canon fixes these once, at ingest.
- Duplicate logic: two tools rebuilt paragraphs separately and had to be tested for agreement. Canon removes the duplication.
- Paragraph numbering is position-based. It broke when a heading fix shifted one chapter by one paragraph. Fingerprints catch that and refuse instead of misapplying.
- Edit IDs keyed by text changed when a neighboring edit changed. Acceptable for review reports; .jabbic operations carry their own IDs, assigned once.
- Hyphen mends can't tell "ap-propriate" from "self-made" split at a line end. Ingest reports every mend for review.

## For Alongside Night

Finish with the current tools. Export the .jabbic in a last pass. An exporter reads the 24 .edits scripts, adds fingerprints from work/source, maps the `#` comments to structured reasons, checks anchor lengths, and the Rust apply must then rebuild the drafts byte for byte. Future books start in JABBIC from ingest.

## Open questions

- Q1. Public-domain fixture for the repo: **decided 2026-11-28: *A Christmas Carol*** (Dickens), from Standard Ebooks as the reference edition and Gutenberg as the second edition for align. The transformation is still open (`~/src/lit-remix/a-christmas-carol/00-ideas.md`). It needs an ingest step for a book with no `work/source`, which the prototype has only as book-specific scripts.
- Q2. **Anchor length: decided 2026-11-28, for release 0.6.** The human: "as long as nothing as lost why not shorter anchors, minimizes copyrighted content and makes the file smaller right?" The rule: the tool picks the shortest anchor that's unique in its paragraph, **at least 3 words and at most 8**, with the range form for longer spans.
  - **Why the floor of 3:** uniqueness (one or two words often repeat), align (a short anchor must still be findable in a slightly different edition), and a readable patch.
  - **Why not character offsets:** they quote nothing and are safe for builds, but they're unreadable and break align on the first changed comma.
  - **Measured on the current Alongside Night `.jabbic`:** 1,063 anchors, median 5 words, 90th percentile 13, maximum 56. 115 are over 12 words (76 swaps, 39 cuts), and 19 are over 25. They quote 6,751 source words, and the fingerprint table's "first words … last words" hints quote another 8,699. So the file carries about 15,400 of the book's 62,000 words in fragments, about 25%. That breaks G2 in spirit.
  - **Proposal, for release 0.6 with align:**
    1. A range form for swaps, `swap "first words" .. "last words" => "new"`, as cuts already have. Any span can then be located by two short ends.
    2. Anchors of 3 to 8 words, the shortest unique, chosen by the tool. New text (`new`, `add`, `pre`, and the right side of a swap) is the cover's own and isn't capped.
    3. A tool that rewrites the existing long anchors into range forms, with the output checksums proving every chapter rebuilds byte for byte.
    4. The human-readable hints replaced by a lexical signature of three rare single words per paragraph, which align needs anyway (Robust Hyperlinks).
    5. `stats` reports the source words quoted in the file, as a percentage of the book.
  - **Measured:** 25.6% → 13.9% with readable signatures, then 7.6% once they were hashed (format 0.5). The first estimate, 5–7%, had left out the cost of the 3-word floor. Earlier expectation, for the record: about 5–7% of the book, and a file about a quarter smaller, in fragments of 8 words or fewer. **Nothing is lost**, because the source supplies the text; the anchor only has to find it. **Nothing breaks**, because the checksums verify every rewrite.
- Q3. **Decided 2026-11-28: beside it.** Review files (side files, decision log, review rounds) live next to the `.jabbic`, and tools read both. The `.jabbic` stays the minimal reproducible artifact.
- Q4. **Decided 2026-11-28: the repo is `JABBIC`, private for now.** The name is free on crates.io; the phrase "judge a book by its cover" appears in a few unrelated GitHub repos. **License, decided 2026-11-28: Apache-2.0 for the code; CC0 for the spec and the vocabulary**, so anyone can adopt the format without conditions.
- Q5. **Consolidation: JABBIC as the whole process (the human, 2026-12-01: "down the line I think actually JABBIC is the whole process and should have the playbook etc, think about if/how you would consolidated").** Not yet; this is the LLM's proposal.
  - **Yes, consolidate.** The format alone is a file nobody can produce without the process, and the *Alongside Night* rounds showed the process (the playbook, the two modes, the revision loop, the prompts) is where most of the value is. JABBIC becomes three layers in one repo: the spec, the process, and a reference implementation. `lit-remix` stays the workshop, holding the books, the research and the logs.
  - **Layout:**
    - `README.md`: what JABBIC is, and its three layers. `AGENTS.md`: the entry for a fresh agent: read `process/PLAYBOOK.md`, ask which mode, follow the rules.
    - `spec/`: this file split in two. `format.md` is normative (the `.jabbic` file, fingerprints, the tidy rules, determinism hazards, conformance). `records.md` and `vocab.toml` sit beside it. `CHANGELOG.md` takes the "Changes from" sections. `DESIGN.md` keeps the goals, the rationale and the open questions.
    - `process/`: `PLAYBOOK.md`, the lessons, and `templates/` (brief, decision log, review, drafter prompt, cold-read prompt, chapter spec, side file).
    - `tools/`: the Python reference implementation and its tests, stdlib only. A later Rust crate must pass the same conformance fixtures; until then the Python is the reference (this section's Rust plan stands, but behind it).
    - `examples/a-christmas-carol/`: public-domain canon, a worked cover, the align test.
  - **What stays in `lit-remix`:** `alongside-night/`, whose source and cover are copyrighted; the process log; the prior-art research; the blog drafts; and the book-specific tools (`extract.py` and `paginate.py`, written for that book's damaged epub). Books call the tools by path (`python3 -I ~/src/JABBIC/tools/…`).
  - **The hard part: the worked example.**
    - The playbook cites *Alongside Night* files about sixteen times, and `test_applyedits.py` uses its built chapters as goldens. Neither can ship.
    - The tests can move to the Carol fixture, with *Alongside Night*'s goldens kept as a book-level check in `lit-remix`.
    - The playbook needs a public-domain worked example, and the Carol has only an align fixture with no creative intent. **So the consolidation and the Carol cover belong together.**
  - **Order:**
    1. Finish *Alongside Night*.
    2. Put both directories under version control (neither is today; legendary-taste's jj-colocated-with-git, matching Q4's private repo), so the move keeps a history.
    3. Move and split: the spec, the process and the tools, with the tests passing in the new place.
    4. **The test:** a fresh agent makes the Carol cover from the JABBIC repo alone, in a scratch directory, with the human's brief. Where it stalls is what the docs lack, and its files become the worked example.
  - **For the human, when it's time:**
    - The license for the process docs and templates. The proposal is CC0, like the spec, so anyone can adopt the workflow.
    - Whether `lit-remix`'s history moves, or only its tools.
