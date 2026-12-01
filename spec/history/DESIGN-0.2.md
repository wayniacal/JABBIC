# (ARCHIVED; current spec: ../DESIGN.md) JABBIC design draft, format 0.2

JABBIC (Judge A Book By Its Cover): a deterministic engine for book covers, meaning a remix of a source text, plus the documented workflow that produces them. Draft 2026-11-27; this 0.2 copy 2026-11-28, for review. The 0.1 draft (`DESIGN-draft.md`) is unchanged. The prototype is the Python tooling in lit-remix, which made the Alongside Night cover: `tools/jabbic.py` is 0.1, `tools/jabbic02.py` is 0.2.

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
2. fingerprint: each canon paragraph gets an ID (chapter, ordinal) and a fingerprint (sha256 of a normalized form: whitespace collapsed, quotes and dashes folded, page markers dropped), plus its first and last few words for humans.
3. align: for another edition, match its canon paragraphs to the reference fingerprints. Exact hash match first, then fuzzy match on normalized text with a threshold. Output is a mapping file plus a report of unmatched, split and merged paragraphs.
4. apply: run the .jabbic operations against canon, or against an aligned edition through the mapping. Each paragraph reference is checked against its fingerprint before any edit touches it.
5. diff: the side-by-side report, with edit IDs keyed by content as in sidediff --ids.
6. stats: totals from the .jabbic and the review files (edits by reason, words kept and new, per chapter and per book).

## The .jabbic file

One UTF-8 text file per book, readable and diffable, the format the prototype's .edits scripts already use, extended with:

- A header: format version (`jabbic 0.2`), the fingerprint method (`fp sha256-nfc-fold-12`), title, author, the reference edition's epub sha256 and per-chapter canon hashes (`ref src N <sha256>`), the output checksums (`out NN <sha256>`, one per cover chapter), the tool version that wrote it.
- Chapter sections: `chapter 12 "The broker"` followed by the operations, which may cite several source chapters (`src 15`).
- Paragraph references with a fingerprint check: `P56@3fa2c1b0e4d9` (12 hex digits). The method `sha256-nfc-fold-12`: the paragraph as canon holds it; Unicode NFC; curly quotes to `'` and `"`, em and en dashes to `-`; whitespace runs collapsed to one space, then trimmed; sha256 of the UTF-8; the first 12 hex digits. Bare `P56` is an error. The separator is `@`, not `#`: the prototype exporter first used `#`, which also starts a comment, so a joined `P40#… P41#…` silently dropped P41. The round-trip check caught it.
- Structured reasons: `[FIX clunky] [CR-118]` in place of free comments. Free comments stay allowed and are ignored by stats.
- The reference fingerprint table, at the end of the file, one line per paragraph used, about 25 bytes each. Paragraphs the cover cuts whole are listed too, so align can confirm the cut is where it should be.
- Anchor length capped (proposed: 12 words) to keep G2 honest. The tool refuses longer anchors outside `new`, `add` and `pre`, which hold the cover's own text.

Operations as in the prototype: cut, cut A .. B, keep-from, keep-to, swap, split, join (+), new, add, pre. The prototype's tidy rules (spacing around punctuation, ".38", apostrophe words, glue across a cut) become normative and are written out in the format spec, since they decide bytes.

## Stable IDs

The analysis and decision layers (arcs, characters, beats, problems, change requests, review items) use typed IDs that are never renumbered: new items take the next free number, and cut items keep their ID with a status. **Insert suffixes (D-17):** an item added between two numbered items takes the earlier one's ID plus a letter. A new beat between book beats `23.21` and `23.22` is `23.21A`, then `23.21B`. This is the shooting-script rule ("12A", "OMITTED"). It lets reviews and change requests cite the cover's new text as stably as the book's. In Alongside Night, new beats had no IDs, and reviews had to say "beat 9 of the new Ch20".

## Conformance

The prototype's golden builds become the conformance suite. The Rust apply must reproduce all 24 Alongside Night chapters byte for byte from the same canon. That fixture is copyrighted and stays local: the test reads it from a path in `.env.local` and is skipped when the path is absent. The public repo needs its own fixture: a short public-domain book, covered with a few dozen operations, so CI exercises every operation and edge case. The 38 edge-case tests in test_applyedits.py port as unit tests.

## Repo

legendary-taste Rust lane: jj colocated with git, justfile verbs (check, fix, test, run, audit, ship, save), pinned toolchain in .mise.toml, clippy lints from configs/rust-lints.toml, style.md for code and prose. One crate to start (lib plus a `jabbic` bin). Split only if `cargo check` passes 5 seconds.

- `jabbic ingest book.epub -o canon/`
- `jabbic fingerprint canon/`
- `jabbic align canon-other/ --ref cover.jabbic -o map.toml`
- `jabbic apply cover.jabbic canon/ -o out/` (or `--map map.toml`)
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
- Q2. Anchor cap: 12 words, or a character cap? Measured on the Alongside Night cover: 811 anchors, median 4 words, 90th percentile 12, maximum 39; 75 are over 12 words and 10 over 25. Most long ones are swaps that change a word inside a long phrase, and a range cut (`"A" .. "B"` plus a short swap) can replace them. A 12-word cap is feasible.
- Q3. Do the review files (side files, decision log) belong in the .jabbic, or beside it? Proposed: beside it, with `jabbic stats` reading both. The .jabbic stays the minimal reproducible artifact.
- Q4. GitHub repo name and visibility. Private until the rights holders answer?
- License.
