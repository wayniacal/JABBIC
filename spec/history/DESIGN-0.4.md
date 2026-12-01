# (ARCHIVED; current spec: ../DESIGN.md) JABBIC design draft, format 0.4

JABBIC (Judge A Book By Its Cover): a deterministic engine for book covers, meaning a remix of a source text, plus the documented workflow that produces them. Draft 2026-11-27; this 0.4 copy 2026-11-28, for review. The 0.1, 0.2 and 0.3 drafts are unchanged. The prototype is the Python tooling in lit-remix, which made the Alongside Night cover: `tools/jabbic.py` is 0.1, `tools/jabbic02.py` 0.2, `tools/jabbic03.py` 0.3, `tools/records.py` checks the 0.3 record schema, and `tools/ingest.py` (0.4) makes canon from a clean epub. The operational workflow, for an agent with no memory of earlier sessions, is `~/src/lit-remix/PLAYBOOK.md`.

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
