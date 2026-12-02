# JABBIC design

Release 0.10; the `.jabbic` file format is 0.5. Its compact forms, for sharing, are 0.7 (portable: builds, and aligns to another edition) and 0.6 (build-only) (§The .jabbic file). No built byte changed.

JABBIC (Judge A Book By Its Cover): a deterministic engine for book covers, meaning a remix of a source text, plus the documented workflow that produces them. First drafted 2026-11-27; this is the current spec, made current on 2026-12-01. Each earlier release's spec is kept in `history/` (`DESIGN-0.1.md` to `DESIGN-0.9.md`). The prototype is the Python tooling in this repo's `tools/`, which made the Alongside Night cover and the three *Tower Treasure* covers in `../examples/`: `tools/jabbic.py` (export, build, check, stats; it reads 0.1 to 0.7 files), `tools/align.py` (another edition), `tools/ingest.py` (canon from a clean epub), `tools/records.py` (checks the record schema) and `tools/cover.py` (the readable cover). Superseded tools are in `tools/attic/`. The operational workflow, for an agent with no memory of earlier sessions, is `../process/PLAYBOOK.md`.

Changes by release, newest first: `CHANGELOG.md`.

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

The workflow layer is markdown templates, with no code to port. The Python prototype in `tools/` stays the reference implementation until the Rust engine reproduces its outputs.

## Pipeline

1. ingest: epub (or plain text) to canon. Canon is one file per chapter with one paragraph per line, page markers, and the epub repairs already applied: page-break joins, mended hyphen breaks, epub "headings" that are body text. The prototype repeats the paragraph-rebuild rules in every tool, and a test checks that the two copies agree. Canon does it once, so no later step sees raw extraction. Ingest is the fragile step: pagination recovery is heuristic and tuned per book. Its output is hashed and the hashes go in the .jabbic, so a change in ingest shows up as a hash mismatch, never as a different cover.
2. fingerprint: each canon paragraph gets an ID (chapter, ordinal), a fingerprint (sha256 of a normalized form: whitespace collapsed, quotes and dashes folded, page markers dropped) and a signature of three hashed rare words for align.
3. align: for another edition, match its canon paragraphs to the reference fingerprints, from the full file or the portable compact one: exact hash, then hashed signatures by position, then the anchors as fuzzy text above a threshold. Output is an editable map file plus a report of ambiguous, split and orphaned paragraphs (see `CHANGELOG.md`, 0.6).
4. apply: run the .jabbic operations against canon, or against an aligned edition through the mapping. Each paragraph reference is checked against its fingerprint before any edit touches it (a compact file's range of kept paragraphs, against the hash of their fingerprints).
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

### The compact forms (formats 0.7 and 0.6)

The full file is the record: reasons, decision IDs, and the fingerprint table align needs. It is also heavier than the cover it builds (*Alongside Night*: 419 KB against a 273 KB cover). Two compact forms drop the record and keep what a reader needs:

- portable (format 0.7), `jabbic.py export BOOK OUT --compact`: builds the cover, and aligns to another edition of the book. The one to share.
- build-only (format 0.6), `export BOOK OUT --compact --build-only`: builds the cover from the reference edition only. Release 0.8's compact export, byte for byte.

The default export (the full file) is unchanged, byte for byte. Both compact forms:

- The header: the version line, then a line `compact`, then the full file's header lines as they are (`fp`, `title`, `author`, `ref`, `ref words`, `out`).
- No comments and no blank lines. Leading indentation is dropped.
- A run of consecutive bare kept paragraphs is one line, `P12..P40@HASH`. Bare: a `P12@hash` line on its own, with no operation, `add` or `pre` under it and no `+` after it. Each paragraph in the run is still its own output paragraph, exactly as the separate lines were. HASH is the first 12 hex digits of sha256 over the run's per-paragraph fingerprints (12 hex each) joined by single spaces, in order. A single bare paragraph stays `P12@hash`.
- Every other line is kept as it is: joins (`P12@.. P13@..`, `+ P14@..`), lines with operations under them, `new`, `add`, `pre`, `src`, `title`, `chapter`, `end`.
- Build checks each range against canon before use (the per-paragraph fingerprints, hashed the same way); a mismatch is an error naming the range, `src 1 P12..P40`. The range can't say which of its paragraphs changed. The output is byte for byte the full file's.
- Export builds the compact file it wrote and deletes it unless every chapter matches the output checksums.
- `stats` reports the bytes and words, the form, and for 0.7 the table entries; reasons and decisions are only in the full file.

The portable form ends with a positional fingerprint table in place of the full file's:

```text
fingerprints
1 b51cfab741261aaa27463411ead6ef 756ce4f8e498928582e4da3d87780f d67368dafc8c4c679ae226650ac50e 7d1fb2ea01fb4194d19300b49574b7 +1 30ea710e0a9baeb24069eac63f6255 …
2 …
```

- One line per source chapter, the chapter number, then entries in paragraph order from P1. An entry is the paragraph's fingerprint and its signature hashes, run together: 12 hex digits plus 6 per hash, up to 30 (a paragraph of fewer than three distinct words has fewer hashes). `+N` stands for N paragraphs with no entry; in an export, paragraphs the cover doesn't use. The example is the Carol fixture's stave 1: P1 to P4 used, P5 cut whole, P6 used.
- It holds the full table's information, entry for entry. align and `build --map` read the portable file as they read the full one: each range expands to one reference per paragraph, with its fingerprint and signature from the table. On the Carol fixture the map is line for line the full file's, and the map build gives the same chapters and the same 13 rejects (`CHANGELOG.md`, 0.9).
- align trusts the table, so a reference build (and `check`) also checks every entry's fingerprint against canon, `fingerprint table: src 2 P6 fingerprint mismatch`.
- The table is the cost over build-only: 46 to 48 KB on each *Tower Treasure* cover, 40 and 43 KB on the two *Alongside Night* covers.

The build-only form carries no table: align refuses it, and so does build through a map, which needs per-paragraph fingerprints. Each says to use the full file or the portable one.

Versions. A 0.5 reader would read `P12..P40` as a join of P12 and P40 if it parsed the line, so the version line keeps it from parsing at all. Every reader checks the version line first and refuses a version it doesn't know: `tools/jabbic.py` up to release 0.7 and the attic's 0.1 to 0.4 readers refuse 0.6 and 0.7; release 0.8's (`tools/attic/jabbic06.py`) refuses 0.7. The portable form takes a new number, not 0.6 plus a table, so that a version line says what the file holds: 0.6 means no table. Release 0.8's tools would have built a 0.6 file with a table and then refused to align it as "carrying no signatures", a false message. A compact file without the `compact` line is refused, and a range in a 0.5 file is an unknown operation.

Measured (2026-12-02; the cover as `cover.py` builds it): portable *Alongside Night* 212 KB (78% of its 273 KB cover; 92 KB gzipped), the human-in-the-loop version 174 KB (63%), tardy-boys 71 KB (31%), pardy-boys 93 KB (40%) and bardy-boys 75 KB (32%). Build-only: 172, 131, 25, 47 and 27 KB. The full table is in `CHANGELOG.md`, 0.9.

### Sparse tables (an experiment, not recommended)

`export … --compact --sparse N` writes a 0.7 file whose table lists only the paragraphs outside ranges, the first and last of each range and every Nth inside one; the rest become `+N` gaps. align places a paragraph with no entry only by order, at the level `forced`: both neighbours fixed in its chapter and as many paragraphs between them in both editions, the rule the full file already uses (with two of three signature hashes) for its forced slots. Where the counts differ the paragraph is ambiguous, and a reader asked about it sees no evidence beyond its position.

On the Carol fixture (runs of 2 to 9 kept paragraphs) N = 5 to 20 align every paragraph correctly. On a variant with runs of 20 to 70, N = 5 is still correct; N = 10 and 20 leave 9 and 19 paragraphs ambiguous (the full file: 3); near Gutenberg's split of stave 1 P168, 1 and 5 of them have a wrong top proposal. None is settled wrong. At N = 10 it saves 3 to 5% on *Alongside Night*, whose runs are short, and 23 to 45% on the *Tower Treasure* covers, whose runs are long: there most paragraphs would have no evidence of their own. The portable form stays the default; the flag stays for measurement.

## Vocabulary

The analysis and decision files use typed IDs and labels. 0.5 puts them in one place.

- **The core** (`spec/vocab.toml`):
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
  - You (where, date): "the human's words, verbatim"             required once decided; may repeat
  - Supersedes: CR-n (in part: what)                             optional
  - Superseded by: CR-n (in part: what)                          optional; reciprocal
  - Confirms: CR-n                                               optional; a human CR only
  - Consequences: what breaks or must follow (X impacts)         optional
  - By: LLM | human | reader                                     optional; default: LLM proposed, human decided
```

- **Status lifecycle** (from ADRs): PROPOSED or OPEN, then ACCEPTED or REJECTED. A decided record is never edited to change its meaning. A later CR supersedes it, and both records say so: CR-149 "Supersedes: CR-110 (in part)", and CR-110 "Superseded by: CR-149 (in part)".
  - **Superseded in part:** the old CR stays ACCEPTED and gains "Superseded by: CR-n (in part: what)".
  - **Superseded whole:** the old CR becomes SUPERSEDED, and the new CR restates whatever of the old one still holds (pardy-boys CR-47 restates CR-6's length, chapters and tense).
  - **A held CR the human answers:** OPEN, then SUPERSEDED by the CR that records the answer. It needs no `You` line of its own; the answer's CR quotes the human (pardy-boys CR-46 and CR-50). `records.py` doesn't warn on it.
  - **A human answer that confirms a delegated CR:** the new CR is `By: human` and says "Confirms: CR-n"; the old CR stays ACCEPTED, with no `Superseded by`. If the answer changes part of it, that part is superseded as above.
- **`You` fields:** one per place the human is quoted; a CR may carry several (tardy-boys CR-42 quotes three). When the human answers by picking an option ("(a)"), the `You` field quotes the answer as written, and `Why / source` quotes the words of the option it picks.
- **`By`:** one log may mix rounds: the human's answers (`By: human`) and the CRs the LLM decides under a delegation (`By: LLM (delegated)`), even within one pass.
- **Verbs:** KEEP, CUT, REWORK, ADD, MOVE, MERGE, RESTORE, STYLE, FIX, REWORD, REPLACE, PROTECT, and PROCESS for a decision about the process itself (what a pass does, who runs it, which readers), which changes no text.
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

The prototype's golden builds become the conformance suite. The Rust apply must reproduce all 24 Alongside Night chapters byte for byte from the same canon. That fixture is copyrighted and stays local: a separate script in `~/src/lit-remix` runs this repo's tools over it. The repo's own fixture is public domain: `examples/a-christmas-carol/fixture`, 91 operations over five staves, which `tools/test_applyedits.py` rebuilds byte for byte. The 38 edge-case tests in test_applyedits.py port as unit tests.

## Repo

legendary-taste Rust lane (planned; the Python tools in `tools/` are the reference implementation until then, wired in the Python lane): jj colocated with git, justfile verbs (check, fix, test, run, audit, ship, save), pinned toolchain in .mise.toml, clippy lints from configs/rust-lints.toml, style.md for code and prose. One crate to start (lib plus a `jabbic` bin). Split only if `cargo check` passes 5 seconds.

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

- Q1. Public-domain fixture for the repo: **decided 2026-11-28: *A Christmas Carol*** (Dickens), from Standard Ebooks as the reference edition and Gutenberg as the second edition for align. The transformation is still open (`examples/a-christmas-carol/00-ideas.md`). Ingest for a book with no `work/source` is `tools/ingest.py` (0.4).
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
  - **Remotes, 2026-12-01:** private GitHub repos `wayniacal/JABBIC` and `wayniacal/lit-remix` (the human: "ltes pus hto private repos. i think even lit-remix is okay since it is private").
- Q5. **Consolidation: decided 2026-12-01, done the same day (release 0.7).** The human, earlier: "down the line I think actually JABBIC is the whole process and should have the playbook etc, think about if/how you would consolidated". Then, on the LLM's proposal: "lets consolidate. books research and logs stay in the separate … directory … cc0 spec. dont move lit-remix."
  - The format alone is a file nobody can produce without the process, and the *Alongside Night* rounds showed the process (the playbook, the two modes, the revision loop, the prompts) is where most of the value is. JABBIC is three layers in one repo: the spec, the process, and a reference implementation. `~/src/lit-remix` stays the workshop, holding the books, the research and the logs, and keeps its own history; it was copied from, not moved.
  - The layout, as built:
    - `README.md`; `CLAUDE.md`, the entry for a fresh agent (`AGENTS.md` is a symlink to it).
    - `spec/`: this file, `CHANGELOG.md` (the "Changes from" sections), `vocab.toml` (the core vocabulary), `history/`.
    - `process/`: `PLAYBOOK.md`, `lessons.md`, `literature-remix-process.md` and `templates/`, one template per artifact a cover writes.
    - `tools/`: the Python reference implementation and its tests, stdlib only, under the legendary-taste Python lane (ruff in `just check`). A later Rust crate must pass the same conformance fixtures.
    - `examples/`: *A Christmas Carol* (the align fixture), *The Tower Treasure* (canon from Standard Ebooks and Gutenberg), and its three covers.
  - Licenses: Apache-2.0 for `tools/`; CC0 for `spec/` (including `vocab.toml`) and `process/`, so anyone can adopt the format and the workflow.
  - Left in `lit-remix`: `alongside-night/`, whose source and cover are copyrighted; the process log; the prior-art research; the blog drafts; the book-specific tools (`extract.py`, `paginate.py` and `where`, written for that book's damaged, paginated epub). The playbook cites *Alongside Night* as a private case study, by path, and never as a template.
  - What was left to do, and where it stands:
    1. Split this file: `format.md` (normative: the `.jabbic` file, fingerprints, the tidy rules, determinism hazards, conformance) and `records.md`, with this file keeping the goals, the rationale and the open questions. Open.
    2. A public worked example. Done: the three *Tower Treasure* covers replace *Alongside Night* as the playbook's examples. The Carol cover still waits on the human's answers in `examples/a-christmas-carol/00-ideas.md`.
    3. The test: a fresh agent makes a cover from this repo alone. Done 2026-12-01, three times in parallel, each from a kickoff file in delegate mode. All three finished steps 0 to 11 and graded 6 to 7 against the original's 5 to 6 under the same prompt (`../README.md` §Examples). Each `REPORT.md` lists where the docs failed and the tool bugs; release 0.7 fixed them (`CHANGELOG.md`).
    4. The *Alongside Night* goldens: done, `~/src/lit-remix/alongside-night/tools/check_goldens.py` builds its chapters with this repo's tools.
    5. pyright: dropped by the human's decision (CLAUDE.md, Gotchas); ruff is the oracle.
    6. A remote: done, private (Q4). Whether the repo goes public is the human's call (Q6).
- Q6. **Held for the human** (release 0.7; the LLM decides none of these):
  - **The family name in published covers.** The Tardy and Bardy covers keep the source's "Hardy" in the body text (233 and 243 times in their built chapters) and use the parody name in the title and the town's nickname; the Pardy cover renamed the family throughout (its CR-6). "Hardy Boys" is a live trademark (`../examples/the-tower-treasure/README.md`). Whether a published body text may keep "Hardy" is outward-facing.
  - **pardy-boys CR-46:** merge the three tower searches (Ch17–20), or not. Options in `../examples/pardy-boys/11-pass/review3.md` §3; the cover's lean is (c), keep 24 chapters and cut Ch19's search to a paragraph.
  - **tardy-boys' delegated changes to a setpiece and the ending:** the bomb hoax moved off the fruit seller to the police station door (CR-33), and the book ends on a new line of Joe's (CR-41). Both were decided by the LLM under delegation and flagged for confirmation in `../examples/tardy-boys/REPORT.md` §4.
  - **Step 12 for each cover:** the human's own read, with a reader's log.
