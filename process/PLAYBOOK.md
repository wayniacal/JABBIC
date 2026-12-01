# Playbook: making a cover

For an agent starting a new book with no memory of earlier sessions. This is the operational layer: what to do at each step, which files to write, the exact commands, and what "done" means. The reasons behind each step are in `literature-remix-process.md` (process v2). The format is JABBIC: `../spec/DESIGN.md`.

`BOOK` is the book's directory. It lives outside this repo: books, their research and their logs belong to the workshop, for example `~/src/lit-remix/BOOK`. The public-domain examples in `../examples/` are the only books inside it. `process-log/` is the workshop's log directory beside it. Every tool runs as `python3 -I ~/src/JABBIC/tools/X.py …`; the templates are in `templates/` next to this file.

Every step cites *Alongside Night*, made 2026-11-19 to 2026-11-28. It's a private case study: the novel is copyrighted, so its files stay in `~/src/lit-remix/alongside-night/` and never come into this repo. Read them there for the worked example; the public examples are in §Examples.

A **cover** is a remix that keeps most of a book's own text. It's built from edit scripts against the source, and shared as a `.jabbic` patch that rebuilds the cover from the reader's own copy.

## Rules that hold throughout

These came from mistakes. `lessons.md`, next to this file, has the stories.

- **Only the human decides** (human mode, the default; see §Two modes for delegate mode). The LLM proposes, with a lean, and the human answers on `You:` lines. The LLM transcribes each answer into a CR in `08-decision-log.md`, quoting the human verbatim. Never tidy their words.
- **Answer questions as questions.** Before calling a round closed, scan every `You:` line for "?", "if" and "unless". A question gets an answer, not a decision. A condition ("(a) unless glaring") becomes part of the CR.
- **Snapshot before acting.** When the human hands back an answered file, copy it read-only into `BOOK/work/history/NAME.with-your-answers.DATE.md` (`chmod a-w`) before reading it closely or changing anything.
- **Don't write to a file that's waiting on the human.** Once it's handed over, changes wait until it comes back and is snapshotted.
- **Format for a terminal editor.** Files the human edits use nested bullets, not tables. Every item that names a character says who they are, because the human hasn't read the book.
- **Never hand-edit a built chapter** (`10-draft/chNN.md`). Edit `chNN.edits` and rebuild.
- **Verify every quote** against the source with `checkquotes.py`, including quotes of the human and of the LLM's own notes. LLMs quote loosely, about 2% of the time even when told not to.
- **After a decision, grep for the object** (".38", "Monday"), not for the sentences you expect to change.
- **Give subagents the project's context.** That means:
  - personal use only, with the rights holders to be asked before anything is shared;
  - the brief, and the rules above;
  - an output-size rule;
  - "raise a question, don't decide".

  Then read their reports for creative decisions phrased as fixes.
- **Cross-chapter facts go in a work order's "Shared facts"** before parallel drafters start (`~/src/lit-remix/alongside-night/11-pass/r3-workorder.md`).
- **Content limits from the brief are absolute.** For example, no sexual content involving minors. Count such lines in reports; never quote them.
- **Run the tests after any tool change** (`just test` in `~/src/JABBIC`), and add a test for every bug.

## Two modes

Every round runs in one of two modes. The mode is the human's choice, made in words, and it's recorded in `process-log/log.md` with the words quoted.

- **Human mode (the default).**
  - The LLM proposes, with a lean, and the human answers every item on a `You:` line.
  - Steps 0 to 8 ran this way on *Alongside Night*. So did review rounds 2 to 5: the human answered each drafter question, and the LLM applied the answers.
- **Delegate mode.**
  - **Entered only when the human says so, for a scope.** Example: "can you do your best to fix what the cold read found? … go with your leans … unless theres anything really drastic." The scope is that round.
  - **It doesn't carry over.** On *Alongside Night* the human re-delegated each round (reviews 6, 7, 8 and 8b). Delegation for one round is not permission for the next.
  - **Any answer from the human ends it for that item.** If the human answers a question, their answer is a human decision, logged as theirs.
  - **The LLM decides with its leans.** Every decision is still a CR in `08-decision-log.md`, quoting the human's delegating words, with the line `- By: LLM (delegated)`. The round's review file says why, including where the LLM didn't take a reader's fix and why ("Kept against the reader"). `stats.py` counts these CRs: 18 of *Alongside Night*'s 185.
  - **The LLM still never reverses a human decision silently.** For every finding, grep the decision log for the object it touches (the hotel, the ring, the bomb) before deciding.
    - **A fix compatible with an earlier human decision:** apply it, citing that CR. Example: CR-42 had already cut the Hilton coincidence, so its return was a slip to fix.
    - **A fix that would reverse or supersede a human decision:** hold it for the human. Examples: the full Aurora tour (CR-124, CR-132) and the bomb (CR-51) went back to the human, who chose to cut both (CR-182, CR-185). The ring arriving alone (CR-73) was kept against a reader.
  - **Hold for the human** anything drastic:
    - reversing or superseding a human CR;
    - changing the premise, the ending, or a major character's fate;
    - rewriting the source's kept text wholesale (FR3-19, the "one voice" rewrite, was held, then closed by a test, CR-181);
    - anything touching the brief's content limits;
    - anything outward-facing: sharing, publishing, sending.

    Ask with options, the lean first and marked, the human's earlier words, and what changed since. Ask once, batched; don't stop the round for it. Apply everything else and queue the held item.
  - **Drafters' "Questions for the human"** are answered by the LLM under delegation, unless one is drastic. Say which lean was taken in the reply to the human.
  - **Everything else holds unchanged:** snapshots, quote checks, tests, the log. Delegate mode changes who decides, not how carefully.

## Setup (about 10 minutes)

1. Make the book directory, outside this repo: `mkdir BOOK && cp ~/src/JABBIC/.rumdl.toml BOOK/`.
2. Get a clean, DRM-free epub. Standard Ebooks is the best-specified source. Gutenberg works as a second edition.
3. Ingest it into canon, one file per chapter, one paragraph per line:
   - `python3 -I ~/src/JABBIC/tools/ingest.py BOOK/epub/FILE.epub BOOK`
   - It writes `BOOK/work/source/chNN.txt` (each starting with the `canon 1` marker) and `MANIFEST.txt` (hashes, counts, what it skipped). Read the skip list: front matter such as a preface is skipped by default.
   - *Alongside Night*'s damaged epub needed the book-specific `extract.py` and `paginate.py`, which stayed in `~/src/lit-remix/tools`. A clean epub doesn't.
4. Make `BOOK/work/history/`, `BOOK/work/notes/` and `process-log/` entries. Append to `process-log/log.md` as you work, with `[human]` and `[LLM]` lines.
5. Check: `python3 -I ~/src/JABBIC/tools/applyedits.py BOOK/work/source --list 1` shows chapter 1's numbered paragraphs.

## The steps

Each step gives: who does it, what it writes, the template, how you know it's done, and what it cost on *Alongside Night* (62,000 words, 27 chapters; `process-log/agent-usage.md`).

- **Step 0: Brief** (the human, about 15 minutes, with LLM suggestions).
  - Writes `00-brief.md`, from `templates/00-brief.md`.
  - **Done when:** B1–B6 are answered. Without a brief, every keep or cut is judged against a different imaginary book.
- **Step 1: Read, chapter by chapter, into notes** (LLM subagents, in parallel, about three chapters each).
  - Writes `work/notes/chNN.md`, from `~/src/lit-remix/alongside-night/work/notes/_TEMPLATE.md`: beats `NN.k` with page or paragraph cites and function tags, problems `PR-NN.k` with exact quotes of 25 words or fewer, strengths `ST-NN.k`.
  - **Then:** `python3 -I ~/src/JABBIC/tools/checkquotes.py BOOK/work/source BOOK/work/notes/*.md`, and fix every miss.
  - **Cost:** 9 subagents, about $13.
- **Step 2: Compile the maps** (LLM).
  - Writes `01-high-level.md` (arcs, characters, premises, themes, scored), `02-medium-level.md` (subplots, minor cast, setpieces, world details, dangling threads), `03-low-level.md` (`python3 -I ~/src/JABBIC/tools/compile_low.py BOOK > BOOK/03-low-level.md`; never hand-edit it), `04-dependency-map.md` (setup→payoff chains, cut impacts), `05-timeline-continuity.md`, `06-pacing-map.md` (tension, the question ledger, dead zones, the lecture budget) and `07-ideas-vs-expression.md`.
  - **Template:** the *Alongside Night* files, and the ID legend in `~/src/lit-remix/alongside-night/README.md`.
  - **Done when:** every quote checks, and the documents agree with each other. Cross-check counts and dates between them; they disagreed twice on *Alongside Night*.
  - **Cost:** 3 subagents for 05–07, about $8, plus the main session.
- **Step 3: Tiered review** (the human).
  - Reads about 300 lines: `00`, `01` §0 and §5, and the arcs. Everything else is reference.
  - Writes answers on the `> **You:**` lines. Snapshot them before transcribing.
- **Step 4: Decision rounds** (human and LLM, as many rounds as the budget allows).
  - The LLM transcribes answers into CRs (`templates/decision-log.md`). It then writes `08-rN-pass.md`:
    - answers to every question;
    - options for OPEN items;
    - a breakage report from `04`;
    - a devil's-advocate paragraph for every cut of a central item;
    - an anti-goal check;
    - a restructured outline;
    - a "what's left for you" section.
  - The human answers inline. Answers usually arrive as questions; answer them from the source first.
  - **Check:** `python3 -I ~/src/JABBIC/tools/records.py log BOOK/08-decision-log.md`.
  - **Done when:** nothing is OPEN that the synopsis needs.
- **Step 5: Synopsis gate** (LLM writes, the human reads it as a story).
  - Writes `08-synopsis-gate.md`: the new book chapter by chapter, with a tension curve, a question ledger and the gaps found (`SG-n`).
  - Reading it as a story finds what change-by-change review misses.
- **Step 6: Chapter specs** (LLM subagents by act, then an audit).
  - Writes `09-spec/chNN.md`, one per new chapter. Each is a contract: beats kept, beats cut, CRs applied, must-plant, must-pay, entry and exit state, the open question at chapter end, word budget, lines to keep.
  - Also `_threads.md` (the setup and payoff ledger and the story calendar), `_style.md` (the bad-writing test and the voice, with a calibration example), and `_questions.md` (spec questions, `SQ-n`, for the human).
  - **Template:** `~/src/lit-remix/alongside-night/09-spec/`.
  - **Before splitting the work:** fix the chapter boundaries and exit states.
  - **Cost:** 7 subagents, about $23.
- **Step 7: Draft by recycling** (LLM: one model chapter first, then subagents).
  - For each chapter, write `10-draft/chNN.edits`, operations on numbered source paragraphs (`tools/applyedits.py`, whose docstring lists the operations). Then:
    - **build:** `python3 -I ~/src/JABBIC/tools/applyedits.py BOOK/work/source BOOK/10-draft/chNN.edits BOOK/10-draft/chNN.md`;
    - **add one edit:** `python3 -I ~/src/JABBIC/tools/addedit.py BOOK/work/source BOOK/10-draft/chNN.edits 'swap "old" => "new"   # FIX: why (CR-n)'`;
    - **side-by-side report:** `python3 -I ~/src/JABBIC/tools/sidediff.py BOOK/work/source BOOK/10-draft/chNN.md --from N --ids BOOK/10-draft/chNN.pdids.json`, then write `chNN.side.md` with the borderline lines and questions for the human.
  - **Reason tags on every edit:** SPEC, CUT, FIX, SEAM, EPUB or STYLE, plus the CR ID.
  - **Drafter's brief:** `~/src/lit-remix/alongside-night/10-draft/_drafter-brief.md`.
  - **Payoff check:** every must-pay item has to be found in an earlier *draft*, not an earlier spec.
  - **Done when:** the chapter builds, its side file is answered, and the answers are applied.
  - **Cost:** 23 subagents, about $51, the biggest step.
- **Step 8: Compile pass** (LLM subagents: one reader per act, plus one for continuity).
  - Reads the whole draft for seams between old and new text, setups cut in one chapter but used in another, and dates across chapters.
  - Writes `11-pass/actN.md` and `continuity.md`. The LLM gathers them into `11-pass/review.md` for the human, then applies the answers.
  - Run it twice; the second pass found less.
  - **Cost:** 8 subagents, about $16.
- **Step 9: Fresh reads** (new sessions, in an isolated directory).
  - **Build the readable cover:** `python3 -I ~/src/JABBIC/tools/cover.py BOOK BOOK/BOOK.jabbic ~/cold-read/manuscript.md`. The directory should hold nothing else.
  - **Open a new session there** and paste a prompt from `~/src/lit-remix/alongside-night/cover/fresh-read-prompts.md`:
    - the **cold** prompt: no brief, and no hint it's a remix;
    - the **informed** prompt: with the brief and style sheet.
  - **Run both.** They overlap by only about half. The cold reader finds moral and emotional holes, and the informed one finds brief and continuity problems.
  - **Triage:**
    - check every quote against the source, to split our new text from the book's;
    - merge duplicates;
    - note what earlier decisions each finding touches;
    - write `11-pass/reviewN.md` (`templates/review.md`).
  - After the first fresh reads, rounds follow §The revision loop.
  - Run another cold read after any big round. The second one on *Alongside Night* mostly reviewed our own fixes.
  - **A checklist primes what it names.** Every *Alongside Night* cold prompt listed VOICE ("sounds like a different writer") as a kind, and Prompt C asked outright, so all four readers reported two voices. Cold read 5 used Prompt D, which never names voice, and its reader didn't raise it. Its four narrator findings were single sentences, three of them the source author's own (CR-181).
    - Use an unprimed prompt (Prompt D) for verdicts.
    - Name a defect class only when you want to measure it, and decide in writing before the read what will count as the reader raising it.
  - **A single reader's grade is noisy.** Three readers gave 6, 6, 7. Before acting on a one-point difference, run the same manuscript through two independent sessions.
- **Step 10: Habits, seams and metrics** (LLM, with the tools; no LLM judgment needed for the counts).
  - **Declare the book's own terms** in `BOOK/vocab.toml` (template: `~/src/lit-remix/alongside-night/vocab.toml`): extra ID prefixes such as `LB`, and the book's own tics and scans (a character's catchphrase, ethnic tags, period technology). `python3 -I ~/src/JABBIC/tools/vocab.py check BOOK` must show 0 errors and, ideally, 0 undeclared terms.
  - **The habit ledger and seam detector:** `python3 -I ~/src/JABBIC/tools/habits.py BOOK --cover COVER.md > process-log/habits.md`.
    - Every habit per 10,000 words, in the source, kept, mixed and new text.
    - The paragraphs whose habits differ most from the kept text's.
    - **Run it before every fresh read** and fix what it finds. On *Alongside Night*, run on the version the first cold reader saw, 16 of its top 30 paragraphs fell in passages that reader called "two writers" (a random 30 would give about 7). After the fixes the top score fell from 36.6 to 14.3.
    - It also flags some false alarms: quoted signs and headlines inside narration.
  - **Metrics:** `python3 -I ~/src/JABBIC/tools/metrics.py BOOK [--cover FILE] [--first "phrase"] > process-log/metrics.md`. It reports which flagged problems and strengths survived (against the baseline share of the book that survives), problems by core type and subtype, lecture and dead-zone survival if `06` has those tables, and every declared habit, book against cover.
  - **The word list:** `python3 -I ~/src/JABBIC/tools/wordlist.py BOOK --cover FILE > process-log/wordlist.md`. Names, coinages, and inconsistent capitals, hyphens and numbers, for the style sheet. It's noisy; read it, don't apply it blindly.
- **Step 11: Export and check** (LLM).
  - The `.jabbic` header's title and author come from `BOOK/book.toml` (`title = "…"`, `author = "…"`), else the directory name.
  - First, `python3 -I ~/src/JABBIC/tools/anchors.py rewrite BOOK`. It shortens every anchor to the shortest unique 3–8 words, so the patch quotes as little of the book as possible, and it refuses any change that alters a chapter's output.
  - `python3 -I ~/src/JABBIC/tools/jabbic.py export BOOK BOOK/BOOK.jabbic`, then `python3 -I ~/src/JABBIC/tools/jabbic.py check BOOK BOOK/BOOK.jabbic` (every chapter must match its checksum), then `python3 -I ~/src/JABBIC/tools/jabbic.py stats BOOK/BOOK.jabbic`.
  - Rebuild the cover file with `cover.py`. `python3 -I ~/src/JABBIC/tools/stats.py BOOK -o process-log/stats.md` gives the project-side numbers.
- **Step 12: The human reads it** (the human).
  - The human reads the whole cover with a reader's log (`11-reader-log.md`: chapter, a one-line reaction, a tag). Any reaction can become a CR.

## The revision loop

After step 9, the book improves in rounds: read, triage, decide, apply, check, read again. *Alongside Night* ran eight (reviews 1 to 8b). The cold-read grade went 6, 6, then 7 and 6 from two readers of one text. A round with parallel drafters took about an hour of agent time.

1. **Build the read.**
   - Run the seam detector first (step 10).
   - Then, for each reader, make a fresh directory holding exactly two files:
     - `manuscript.md`, from `cover.py`, with the title line set to the book's title. Check it for project markers (`grep -E 'CR-[0-9]|SPEC:|FIX:'`), and `chmod a-w` it.
     - `prompt.md`, from `templates/cold-read-prompt.md`, with only the path, title, length and finding-ID prefix filled in.
   - **Use at least two readers on the same text,** in separate new sessions; one may be a different model. A single reader's grade moves by a point on identical text (*Alongside Night*: 7 and 6, cold reads 5 and 5b).
   - **Keep the prompt identical between rounds,** or the grades stop being comparable.
   - **Never name a defect class you're testing for.** If you want to measure one, write down before the read what will count as the reader raising it (the voice test, CR-181).
2. **Snapshot** each reader's notes read-only into `BOOK/work/history/cold-read-N-notes.DATE.md` before reading them closely. Lint them with `python3 -I ~/src/JABBIC/tools/records.py review`.
3. **Compare the readers:**
   - the grades;
   - which findings two readers share (robust) and which only one has (taste);
   - the overlap of the two top-ten lists;
   - any criterion written before the read.

   Fix the robust findings first. *Alongside Night*'s two read-5 readers shared 7 of 17 findings and two of ten top items.
4. **Triage into `11-pass/reviewN.md`** (`templates/review.md`):
   - a letter: the grades, and each reader's stated path to the next point;
   - for each finding, one of: fix as suggested, fix differently, keep against the reader, or hold for the human. Say why;
   - **check every finding against the decision log and the last round.** Readers often flag what the last round already fixed, or what the human chose;
   - **design clusters; don't patch items.** When several findings are one problem, write one account of it (*Alongside Night* review 8: who saw the booth, what Guerdon chose, and why Elliot keeps silent answered three severity-3s at once);
   - **Shared facts:** every fact more than one chapter touches, in the words the chapters must use. For each cut, the keep list of what later chapters use, grep-checked;
   - **cuts:** from the readers' cut lists. Targets are guides; stop at protected text;
   - **per drafter:** a line each;
   - **log the CRs** (with `By: LLM (delegated)` in delegate mode), and lint the log.
5. **Snapshot the edit scripts and built chapters** read-only (`work/history/edits-before-reviewN.DATE/`).
6. **Apply with drafters** (`templates/drafter-prompt.md`):
   - Use five drafters of 3 to 7 contiguous chapters each, in parallel, or one drafter alone for a small round (review 8b).
   - Each edits only its own `.edits` files and writes `rN-applied-chNN.md`.
7. **Coordinate while they run:**
   - **Forward dependencies.** When a drafter reports one ("Ch23 assumes Ch22 has Cathryn ask…"), send it to the drafter who owns that chapter, by session, while that drafter is still working.
   - **Correct the work order when a drafter finds it wrong.** Drafters caught five coordinator errors in three *Alongside Night* rounds (7, 8, 8b):
     - a letter that CR-73 forbids;
     - a school named before its reveal;
     - a hotel the coordinator's grep missed;
     - a witness who wasn't in the room;
     - a guard counted among the prisoners.

     Fix `reviewN.md` with a dated note, and tell the drafters still running.
   - **Never let two drafters edit one chapter.** Queue late work for the drafter who owns it.
8. **Check the whole book** (the coordinator, never a drafter):
   - every chapter builds and none is stale (rebuild to `/tmp` and `cmp`);
   - `just test` passes in `~/src/JABBIC`;
   - grep every shared fact, and every callback to something cut, across all chapters;
   - read each seam a drafter flagged;
   - the seam detector;
   - `anchors.py rewrite`, then export, check and stats;
   - rebuild the cover, and regenerate `stats.md`, `metrics.md` and `habits.md`;
   - append to the log.
9. **Read again** (1).

**When to stop.**

- **Judge a round by two or more readers, never by one grade.**
- **Stop when the readers' robust findings are fixed or held,** and what's left is one reader's taste, the source's own shape, or the human's keeps. Also stop when two-reader grades don't rise across two rounds.
- **Then read the original as the baseline:** the source, built from canon with the same prompt (only the path, the length and the ID prefix differ) and two readers if possible. Then step 12.

## Review files, in practice

- **One file per review round**, from `templates/review.md`. Each item gets an ID, a quote, the problem, options, a lean and one `You:` line. A blank `You:` means accept.
- **The human gets a short letter at the top:** the overall read and the ranked problems.
- **Gathering questions:** when drafters raise them, gather the questions into one file (`11-pass/r3-questions.md` is the example) rather than making the human dig through every report.
- **Lint:** `python3 -I ~/src/JABBIC/tools/records.py review FILE.md`.

## Commands

Each is `python3 -I ~/src/JABBIC/tools/…`, run from the workshop directory that holds `BOOK`.

- `tools/ingest.py BOOK.epub BOOKDIR`: an epub to canon.
- `tools/applyedits.py SRC --list N`, and `tools/applyedits.py SRC chNN.edits chNN.md`: list source paragraphs; build a chapter.
- `tools/addedit.py SRC chNN.edits 'OP   # reason'`: insert one operation under the right paragraph.
- `tools/sidediff.py SRC chNN.md --from N[,M] --ids chNN.pdids.json`: the side-by-side review, with stable edit IDs.
- `tools/checkquotes.py SRC FILE.md [...] [--fix]`: verify quotes and page cites.
- `tools/compile_low.py BOOK > BOOK/03-low-level.md`: compile the reading notes.
- `tools/jabbic.py export|build|check|stats …`: the `.jabbic` file (format 0.5; reads 0.1–0.4 too). `build … --map MAP.txt --source OTHER_CANON` builds against another edition, listing what it can't apply in `REJECTS.txt`. `stats` reports the share of the book the file quotes. Superseded versions are in `tools/attic/`.
- `tools/align.py COVER.jabbic OTHER_CANON -o MAP.txt [--report] [--ask]`: map a cover onto another edition of the book. Check only what `--report` lists; `--ask` walks through it.
- `tools/ingest.py FILE -o CANON [--heading REGEX] [--end REGEX]`: EPUB, plain text (Gutenberg included), markdown or HTML to canon. `--end '^THE END$'` stops before a Gutenberg text's back matter (a publisher's list of the series).
- `tools/anchors.py report|rewrite BOOK [--chapter NN] [--dry-run]`: shorten every quoted anchor to the shortest unique 3–8 words, verified byte for byte.
- `tools/cover.py BOOK IN.jabbic OUT.md [--titles]`: the whole cover as one file.
- `tools/records.py log|review FILE.md [--strict]`: check records against the schema.
- `tools/vocab.py check|skos BOOK`: the vocabulary (core `spec/vocab.toml` plus `BOOK/vocab.toml`): check it, or export it as SKOS.
- `tools/habits.py BOOK [--cover FILE] [--top N]`: the habit ledger and seam detector.
- `tools/wordlist.py BOOK [--cover FILE]`: the copyeditor's word list.
- `tools/stats.py BOOK [-o FILE]` and `tools/metrics.py BOOK [--cover FILE] [--first PHRASE]`: the numbers.
- `tools/agentstats.py ROOT_SESSION_PREFIX`: agent usage and API-price estimate, read from OpenCode's session database.
- **Tests:** `just test` in `~/src/JABBIC` runs `tools/test_applyedits.py`, `test_ingest.py`, `test_jabbic.py`, `test_vocab_habits.py`, `test_anchors.py` and `test_align.py`; each must print ALL PASS. They need nothing outside the repo: the goldens are the Carol fixture. *Alongside Night*'s 24 goldens run from `~/src/lit-remix`.

## Examples

Public domain, in the repo's `examples/`. Neither has a finished cover yet, so *Alongside Night* stays the worked example until one does.

- *A Christmas Carol* (`examples/a-christmas-carol/`), the align fixture.
  - Done: ingest. `work/source/` holds five staves, 28,475 words, from the Standard Ebooks epub in `epub/`. The 2-paragraph preface was skipped.
  - Align: the Gutenberg edition, ingested to `editions/gutenberg/canon/`, is the second edition. `fixture/` is a test cover for it, with no creative intent; see its `align-test.md`. The tests rebuild it.
  - The cover is paused on the human's questions: `00-ideas.md` asks three (which spirits, how evil, Marley's part). Next is step 0, the brief from the human's answers. The book is short, and the transformation is a rule, so steps 3–5 should be one round each.
- *The Tower Treasure* (`examples/the-tower-treasure/`), the shared source for three covers.
  - Done: ingest. `work/source/` is the Standard Ebooks epub (the 1927 first-edition text), 24 chapters; `editions/gutenberg/` is Project Gutenberg #70083, the second edition.
  - Three covers to be made, each in its own book directory with a copy of the canon and no brief yet. Each keeps its log in `BOOK/process-log/`, since there's no workshop around it:
    - `examples/tardy-boys/`: the Tardy Boys, always late;
    - `examples/pardy-boys/`: the Pardy Boys, party animals;
    - `examples/bardy-boys/`: the Bardy Boys, bards.
  - Before anything is published, read `examples/the-tower-treasure/README.md`: the text is public domain in the US only, and "Hardy Boys" is a live trademark.

## Known gaps

The roadmap; each gap is also in `~/src/lit-remix/prior-art-pass-02.md` §1.

- **`metrics.py`'s TONE-by-kind and repetition sections** read *Alongside Night*'s free-text notes. New books record `TYPE:subtype` (from the vocabulary) and don't need them.
- **Align can't repair real wording differences.** A spelling or punctuation change under an anchor rejects that operation; the person fixes it by hand, using `REJECTS.txt`.
