# Playbook: making a cover

For an agent starting a new book with no memory of earlier sessions. This is the operational layer: what to do at each step, which files to write, the exact commands, and what "done" means. The reasons behind each step are in `literature-remix-process.md` (process v2). The format is JABBIC: `../spec/DESIGN.md`.

`BOOK` is the book's directory. It lives outside this repo: books, their research and their logs belong to the workshop, for example `~/src/lit-remix/BOOK`, with the log in `process-log/` beside it. The public-domain examples in `../examples/` are the only books inside it, and each keeps its log in `BOOK/process-log/`. Every tool runs as `python3 -I ~/src/JABBIC/tools/X.py …`; the templates are in `templates/` next to this file.

The worked examples are the three covers of *The Tower Treasure* (1927) in `../examples/`: `tardy-boys/`, `pardy-boys/` and `bardy-boys/`, each made by a fresh agent in one delegated session on 2026-12-01 from this repo's docs (§Examples). Each step names the template to copy and an example to read. The costs and most lessons come from *Alongside Night* (2026-11-19 to 2026-11-28), a private case study: the novel is copyrighted, so its files stay in `~/src/lit-remix/alongside-night/`, never come into this repo, and are never a template.

A **cover** is a remix that keeps most of a book's own text. It's built from edit scripts against the source, and shared as a `.jabbic` patch that rebuilds the cover from the reader's own copy.

## Rules that hold throughout

These came from mistakes. `lessons.md`, next to this file, has the stories.

- **Only the human decides** (human mode, the default; see §Two modes for delegate mode). The LLM proposes, with a lean, and the human answers on `You:` lines. The LLM transcribes each answer into a CR in `08-decision-log.md`, quoting the human verbatim. Never tidy their words.
- **Answer questions as questions.** Before calling a round closed, scan every `You:` line for "?", "if" and "unless". A question gets an answer, not a decision. A condition ("(a) unless glaring") becomes part of the CR.
  - An answer whose words read two ways: if the option's own words or example settle it, take that reading and say so in the CR (pardy-boys CR-47: "as Tardy and Bardy do" settled which titles keep the parody name). If the readings build different text, ask (tardy-boys T-1).
- **Snapshot before acting.** When the human hands back an answered file, copy it read-only into `BOOK/work/history/NAME.with-your-answers.DATE.md` (`chmod a-w`) before reading it closely or changing anything. A file of instructions is snapshotted as read: `KICKOFF.as-read.DATE.md`, `FINAL-PASS.as-read.DATE.md`.
  - **An answer given in chat** (a question tool, a message) is transcribed verbatim into a file before it's quoted: the question as asked, the options, and the answer, in `BOOK/work/history/NAME.with-your-answer.DATE.md`, read-only. A CR quotes that file, and `checkquotes.py --ref` can check it (tardy-boys `work/history/T-1-question.with-your-answer.2026-12-02.md`).
- **Don't write to a file that's waiting on the human.** Once it's handed over, changes wait until it comes back and is snapshotted.
- **Format for a terminal editor.** Files the human edits use nested bullets, not tables. Every item that names a character says who they are, because the human hasn't read the book.
- **Never hand-edit a built chapter** (`10-draft/chNN.md`). Edit `chNN.edits` and rebuild.
- **Verify every quote** with `checkquotes.py`. LLMs quote loosely, about 2% of the time even when told not to.
  - Quotes of the book: `checkquotes.py BOOK/work/source FILE.md`, which also checks `¶N` and `p.N` cites.
  - Quotes of anything else: add `--ref FILE` for each other source. The human's words: `--ref KICKOFF.md` or the answered file's snapshot. The cover (review files, reader notes, applied reports): `--ref` the built cover.
  - A decision log quotes many sources across rounds: the kickoffs, every answered file, the readers' notes. `--ref-dir BOOK/work/history` reads every snapshot there at once; add `--ref` for the built cover and any live file.
- **After a decision, grep for the object** (".38", "Monday"), not for the sentences you expect to change.
- **Before restoring the source's text, find every CR that touched the passage.** One paragraph can carry a chain: tardy-boys CR-33 moved the Ch15 hoax, but CR-17 had already cut its accents, so undoing CR-33 alone would not have restored the source. List the CRs named on the paragraph's operations and comments (`grep -n -A8 '\bP30\b' 10-draft/ch15.edits | grep -o 'CR-[0-9]*' | sort -u` gives CR-17 and CR-33 on tardy-boys' first-run script; a cut range is named only by its ends, `# P26–P29 cut`, so check those too), read each in the log, and name them all in the restore's CR, saying which of their edits go.
- **Stale side files and specs.** When a later CR reverses a chapter's edits, add a dated note at the top of `chNN.side.md` and `09-spec/chNN.md` (what no longer holds, and which CR says so), and leave the rest as written: it records what was decided at the time.
- **Give subagents the project's context.** That means:
  - personal use only, with the rights holders to be asked before anything is shared;
  - the brief, and the rules above;
  - an output-size rule;
  - "raise a question, don't decide".

  Then read their reports for creative decisions phrased as fixes.
- **Cross-chapter facts are written down before parallel drafters start:** in `09-spec/_threads.md` for drafting (`templates/threads.md`), and in a round's "Shared facts" for revision (`examples/bardy-boys/11-pass/review1.md`).
- **Content limits from the brief are absolute.** For example, no sexual content involving minors. Count such lines in reports; never quote them.
- **`just check` after every step.** A book inside this repo (`examples/`) is under `just check`: rumdl lints every markdown file in it, the built chapters and the cover included. No hook runs it under OpenCode, so run it yourself. When several covers run in parallel, check your own directory (`rumdl check examples/BOOK`) and expect the other books' failures. A book outside the repo copies `.rumdl.toml` (Setup) and runs `rumdl check BOOK`.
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
  - **The LLM decides with its leans.** Every decision is still a CR in `08-decision-log.md`, quoting the human's delegating words, with the line `- By: LLM (delegated)`. When those words are an option letter ("(a)"), the `You` field quotes the letter and `Why / source` quotes the option's words (`templates/decision-log.md`). The round's review file says why, including where the LLM didn't take a reader's fix and why ("Kept against the reader"). `stats.py` counts these CRs: 18 of *Alongside Night*'s 185.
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
  - **Drafters' "Questions for the human"** are answered by the coordinator under delegation, unless one is drastic. Say which lean was taken in the reply to the human.
  - **Only the coordinator answers `You:` lines,** that is, the session the human started. Subagents leave every `You:` line blank and raise questions instead.
  - **Everything else holds unchanged:** snapshots, quote checks, tests, the log. Delegate mode changes who decides, not how carefully.
- **A fully delegated cover.** The human may delegate a whole cover in a kickoff file (`examples/tardy-boys/KICKOFF.md`). The scope is steps 0 to 11; step 12 stays the human's.
  - **Snapshot the kickoff** read-only (`work/history/KICKOFF.as-read.DATE.md`) before step 0. Before the report, check every quote of the human against the live file (`--ref KICKOFF.md`): pardy-boys' kickoff changed during the run, and its CRs quoted the old words until a check caught it.
  - **Steps 0 and 3 are the LLM's.** The LLM answers every `You:` line, marked: `> **Decided (LLM, delegated):**` in the brief, `You: (LLM, delegated) …` elsewhere. It snapshots each answered file as usual. Every CR's `You` field quotes the delegation, or the human's idea it carries out.
  - **Steps 3 and 4 merge:** the LLM's tiered review of the maps is the r1 pass, `08-r1-pass.md`.
  - **The coordinator drafts the model chapter** (step 7), then briefs the drafters.
  - **Hold for the human** what delegate mode holds (above), and list it in the report.
  - **The report,** `BOOK/REPORT.md`: the result, where the docs failed, tool bugs and workarounds, decisions held for the human, cost (`agentstats.py`). The three examples' reports are the model.
  - **In a parallel run** (several covers at once in one repo), never save or commit: no `just save`, jj or git. The human commits.
- **The final pass.** A delegated cover ends with items held for the human. The pass that settles them has one shape (the three examples' `FINAL-PASS.md`, 2026-12-02):
  1. The held items of every cover go to the human in one questions file (`examples/hardy-questions.md`): who's who, then each item with its options, a marked lean and a `You:` line.
  2. A fresh session per cover, from a short kickoff that quotes the answers and names the mode. It snapshots the kickoff (`FINAL-PASS.as-read.DATE.md`) and the answered file (`NAME.with-your-answers.DATE.md`).
  3. The answers become CRs, `By: human`, superseding or confirming earlier ones (`../spec/DESIGN.md` §Records). Apply them.
  4. One cold read, two readers, the earlier rounds' prompt (IDs `FRFa`, `FRFb`), triaged into the next `reviewN.md`.
  5. Fix only clear errors: continuity slips, broken setups, typos, contradictions. No new ideas, no restructuring. Each fix is a CR, `By: LLM (delegated)`, quoting the answer that delegated it.
  6. Export both forms, and write `REPORT-final.md`. This read's grades are the published ones. Fixes made after it are text no reader saw; the report says so.
  - **The mode:** human mode for the human's answers, delegated for "clear errors only", unless the human says otherwise. A final pass doesn't start at step 0, so the kickoff names the mode in words, and the log quotes them. If it doesn't, the session asks the human before applying anything. Anything beyond a clear error is held, as in delegate mode.

## Setup (about 10 minutes)

1. Make the book directory, outside this repo: `mkdir BOOK && cp ~/src/JABBIC/.rumdl.toml BOOK/`.
2. Get a clean, DRM-free epub. Standard Ebooks is the best-specified source. Gutenberg works as a second edition.
3. Ingest it into canon, one file per chapter, one paragraph per line:
   - `python3 -I ~/src/JABBIC/tools/ingest.py BOOK/epub/FILE.epub BOOK`
   - It writes `BOOK/work/source/chNN.txt` (each starting with the `canon 1` marker) and `MANIFEST.txt` (hashes, counts, what it skipped). Read the skip list: front matter such as a preface is skipped by default.
   - *Alongside Night*'s damaged epub needed the book-specific `extract.py` and `paginate.py`, which stayed in `~/src/lit-remix/tools`. A clean epub doesn't.
4. Make `BOOK/work/history/`, `BOOK/work/notes/` and `process-log/` entries. Append to `process-log/log.md` as you work, with `[human]` and `[LLM]` lines.
5. Check: `python3 -I ~/src/JABBIC/tools/applyedits.py BOOK/work/source --list 1` shows chapter 1's numbered paragraphs. These numbers are the `¶N` cites everywhere: canon puts a blank line between paragraphs, so a file's line numbers are not paragraph numbers.

## The steps

Each step gives: who does it, what it writes, the template, how you know it's done, and what it cost on *Alongside Night* (62,000 words, 27 chapters; `process-log/agent-usage.md`). The Tower Treasure covers (41,000 words, 24 chapters) cost $46 to $83 each in all (§Examples).

- **Step 0: Brief** (the human, about 15 minutes, with LLM suggestions; in a delegated cover, the LLM).
  - Writes `00-brief.md`, from `templates/00-brief.md`.
  - B6 may set a floor: the share of the cover that's the source's words. Measure it with `stats.py` ("Verbatim from the book, in order"), the figure the examples report.
  - **Done when:** B1–B6 are answered. Without a brief, every keep or cut is judged against a different imaginary book.
- **Step 1: Read, chapter by chapter, into notes** (LLM subagents, in parallel, about three chapters each).
  - Writes `work/notes/chNN.md`, from `templates/notes.md`: beats `NN.k` with `¶N` cites and function tags, problems with exact quotes of 25 words or fewer, strengths. Example: `examples/bardy-boys/work/notes/`.
  - A cover with an idea adds its own section to the notes (where the chapter already holds the idea's material), so the analysis feeds the idea.
  - **Then:** `python3 -I ~/src/JABBIC/tools/checkquotes.py BOOK/work/source BOOK/work/notes/*.md`, and fix every miss.
  - **Cost:** 9 subagents, about $13.
- **Step 2: Compile the maps** (LLM).
  - Writes `01-high-level.md` to `07-ideas-vs-expression.md`, from `templates/maps.md`, which says what each holds, the scale (compact maps for a short book), and the table forms `metrics.py` reads. `03-low-level.md` is generated: `python3 -I ~/src/JABBIC/tools/compile_low.py BOOK > BOOK/03-low-level.md`; never hand-edit it.
  - Examples: `01` to `07` in each of the three covers.
  - **Done when:** every quote checks, and the documents agree with each other. Cross-check counts and dates between them; they disagreed twice on *Alongside Night*.
  - **Cost:** 3 subagents for 05–07, about $8, plus the main session.
- **Step 3: Tiered review** (the human; in a delegated cover, the LLM, as part of step 4).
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
  - Writes `09-spec/chNN.md`, one per new chapter, from `templates/chapter-spec.md`. Each is a contract: beats kept, beats cut, CRs applied, must-plant, must-pay, entry and exit state, the open question at chapter end, word budget, lines to keep.
  - Also `_threads.md` (`templates/threads.md`: the setup and payoff ledger, the story calendar, decided wording), `_style.md` (`templates/book-style.md`: the bad-writing test and the voice, with a calibration example), and `_questions.md` (spec questions, `SQ-n`, for the human).
  - Examples: `examples/pardy-boys/09-spec/` (with a README of its conventions) and `bardy-boys/09-spec/`; `tardy-boys/09-spec/` is the short form.
  - **Before splitting the work:** fix the chapter boundaries and exit states.
  - **Cost:** 7 subagents, about $23.
- **Step 7: Draft by recycling** (one model chapter first, by the coordinator in delegate mode; then subagents).
  - For each chapter, write `10-draft/chNN.edits`, operations on numbered source paragraphs (`tools/applyedits.py`, whose docstring lists the operations). Then:
    - **build:** `python3 -I ~/src/JABBIC/tools/applyedits.py BOOK/work/source BOOK/10-draft/chNN.edits BOOK/10-draft/chNN.md`;
    - **add one edit:** `python3 -I ~/src/JABBIC/tools/addedit.py BOOK/work/source BOOK/10-draft/chNN.edits 'swap "old" => "new"   # FIX: why (CR-n)'`;
    - **side-by-side report:** `python3 -I ~/src/JABBIC/tools/sidediff.py BOOK/work/source BOOK/10-draft/chNN.md --from N --ids BOOK/10-draft/chNN.pdids.json`, then write `chNN.side.md` from `templates/side-file.md`: the borderline lines and questions for the human. A bold `ID ·` head is a review item and needs exactly one `You:` line.
  - **Chapter headings.** Leave the canon's own heading paragraph (P1, "I: The Speed Demon") out of every script, and put the chapter title on the script's `title` line (`title Ch 01 · The Speed Demon`). `cover.py --titles` then prints "## Chapter 1: The Speed Demon" once. Kept as a paragraph, P1 doubles the heading, and a cold reader flagged it (tardy-boys CR-38).
    - **Covers scripted before release 0.7** (the three examples' first runs) keep P1 in every script, so `--titles` prints each heading twice. To tell: `grep -l '^P1\b' BOOK/10-draft/ch*.edits` lists the scripts that keep it, or a built chapter's first paragraph is the canon heading ("II: The Stolen Roadster"). To fix: replace each `P1` line, and any operation under it, with a comment (`# P1 (the source's chapter heading) left out: the title line carries it (CR-n)`), rebuild, and check by diff that each chapter lost only that paragraph (bardy-boys CR-44).
  - **Reversing a global swap** (a rename made in every chapter, undone by pardy-boys CR-47):
    - snapshot the scripts and built chapters first (`work/history/edits-before-NAME.DATE/`);
    - change the word in the operations' text (anchors and new text), never in comments, which record what was done and why; match the no-break space too (CLAUDE.md Gotchas);
    - drop every swap that becomes an identity (`swap "Hardy" => "Hardy"`);
    - rebuild, and prove each chapter equals its old build with only that word changed, before any new use of the word goes in: `for f in 10-draft/ch*.md; do sed 's/Pardy/Hardy/g' work/history/edits-before-NAME.DATE/${f##*/} | cmp - $f; done` prints nothing.
  - **Verse in built output:** one italic paragraph per stanza, its lines joined by " / " (bardy-boys CR-38). One italic paragraph per line trips rumdl's MD036 when a line ends without punctuation, and `habits.py` reads an italic paragraph as verse, not narration.
  - **Reason tags on every edit:** SPEC, CUT, FIX, SEAM, EPUB or STYLE, plus the CR ID.
  - **Drafter's brief:** `templates/drafter-first.md`. Example: `examples/pardy-boys/10-draft/_drafter-brief.md`.
  - **Payoff check:** every must-pay item has to be found in an earlier *draft*, not an earlier spec.
  - **Done when:** the chapter builds, its side file is answered, and the answers are applied.
  - **Cost:** 23 subagents, about $51, the biggest step.
- **Step 8: Compile pass** (LLM subagents: one reader per act, plus one for continuity).
  - Reads the whole draft for seams between old and new text, setups cut in one chapter but used in another, and dates across chapters.
  - Writes `11-pass/actN.md` and `continuity.md`. The LLM gathers them into `11-pass/review0.md` for the human, then applies the answers. (The three examples call this file `review.md`.) Revision rounds write `review1.md`, `review2.md` and on; a final pass's round takes the next number (tardy-boys `review3.md` after two rounds).
  - Run it twice: the second time after the first pass's fixes are applied, and before the first cold read. On *Alongside Night* the second pass found less; the three examples ran it once.
  - **Cost:** 8 subagents, about $16.
- **Step 9: Cold reads** (subagents with nothing else in context, or new sessions; each in an isolated directory). This is the first read of §The revision loop, and it follows that section; what follows here is only what the first read adds.
  - **Build the manuscript first.** The `.jabbic` is step 11's output, so run those steps now on the draft: write `BOOK/vocab.toml` (step 10), then `anchors.py rewrite`, export, check (step 11). Then `cover.py BOOK BOOK/BOOK.jabbic DIR/manuscript.md --title "TITLE"`, with the bare title: `book.toml`'s says "(a cover of …)" and tells a cold reader it's a remix. Add `--titles` when the cover keeps the source's chapter titles; the scripts must then leave P1 out (step 7, and its note on covers scripted before 0.7).
  - **Run the seam detector on that file** (step 10, `habits.py --cover`) and fix what it finds before the read.
  - **Read it cold, with at least two readers:** `templates/cold-read-prompt.md`, finding IDs `FR<round><letter>` (FR1a-1, FR1b-1).
  - **Read the original beside the first cold read** (the baseline): `cover.py --source BOOK DIR/manuscript.md --title "SOURCE TITLE"` builds the source from canon, every chapter under its own heading, with no `.jabbic`. The same prompt, with only the path, title, length and IDs changed (FR0a, FR0b). Run in round 1, it costs nothing extra and makes the first grades comparable at once.
  - **The informed read is optional:** `templates/informed-read-prompt.md`, with the brief and the style sheet beside the manuscript, IDs `FI<round><letter>`. It checks the cover against the brief; the cold reads judge the book. On *Alongside Night* the two overlapped by only about half. None of the three examples ran one.
  - **A checklist primes what it names.** Every *Alongside Night* cold prompt listed VOICE ("sounds like a different writer") as a kind, and Prompt C asked outright, so all four readers reported two voices. Cold read 5 used Prompt D, which never names voice, and its reader didn't raise it. Its four narrator findings were single sentences, three of them the source author's own (CR-181).
    - Use the unprimed prompt (`templates/cold-read-prompt.md`, Prompt D) for verdicts.
    - Name a defect class only when you want to measure it, and decide in writing before the read what will count as the reader raising it.
  - **A single reader's grade is noisy.** Three readers gave 6, 6, 7. Before acting on a one-point difference, run the same manuscript through two independent sessions.
- **Step 10: Habits, seams and metrics** (LLM, with the tools; no LLM judgment needed for the counts).
  - **Declare the book's own terms** in `BOOK/vocab.toml` (examples: `examples/*-boys/vocab.toml`): extra ID prefixes such as `LB`, and the book's own tics and scans (a character's catchphrase, ethnic tags, period technology). `python3 -I ~/src/JABBIC/tools/vocab.py check BOOK` must show 0 errors and, ideally, 0 undeclared terms. A TOML literal string (`'…'`) can't hold `'`: write a pattern with an apostrophe as a double-quoted string, with doubled backslashes (`pattern = "\\bdidn't\\b"`).
  - **The habit ledger and seam detector:** `python3 -I ~/src/JABBIC/tools/habits.py BOOK --cover COVER.md > process-log/habits.md`.
    - Every habit per 10,000 words, in the source, kept, mixed and new text.
    - The paragraphs whose habits differ most from the kept text's.
    - **Run it before every cold read** and fix what it finds. On *Alongside Night*, run on the version the first cold reader saw, 16 of its top 30 paragraphs fell in passages that reader called "two writers" (a random 30 would give about 7). After the fixes the top score fell from 36.6 to 14.3.
    - It also flags some false alarms: quoted signs and headlines inside narration, and short kept paragraphs touched by a rename, which fall under its 5-word runs and count as new (pardy-boys).
  - **Metrics:** `python3 -I ~/src/JABBIC/tools/metrics.py BOOK [--cover FILE] [--first "phrase"] > process-log/metrics.md`. It reports which flagged problems and strengths survived (against the baseline share of the book that survives), problems by core type and subtype, lecture and dead-zone survival if `06` has those tables (paragraph ranges on canon, printed pages on a paginated source), and every declared habit, book against cover.
  - **The word list:** `python3 -I ~/src/JABBIC/tools/wordlist.py BOOK --cover FILE > process-log/wordlist.md`. Names, coinages, and inconsistent capitals, hyphens and numbers, for the style sheet. It's noisy; read it, don't apply it blindly.
- **Step 11: Export and check** (LLM).
  - The `.jabbic` header's title and author come from `BOOK/book.toml` (`title = "…"`, `author = "…"`), else the directory name.
  - First, `python3 -I ~/src/JABBIC/tools/anchors.py rewrite BOOK`. It shortens every anchor to the shortest unique 3–8 words, so the patch quotes as little of the book as possible, and it refuses any change that alters a chapter's output.
  - `python3 -I ~/src/JABBIC/tools/jabbic.py export BOOK BOOK/BOOK.jabbic`, then `python3 -I ~/src/JABBIC/tools/jabbic.py check BOOK BOOK/BOOK.jabbic` (every chapter must match its checksum), then `python3 -I ~/src/JABBIC/tools/jabbic.py stats BOOK/BOOK.jabbic`.
  - Export two files. The full `.jabbic` is the record: reasons, decision IDs, and the fingerprint table. Keep it with the book. The portable compact one is what you share: `python3 -I ~/src/JABBIC/tools/jabbic.py export BOOK BOOK/BOOK.compact.jabbic --compact`, then `check` it the same way. It builds the same bytes, and a reader who owns another edition can align it to theirs (`align.py`) with the same results as the full file. It is 31 to 40% of the cover's size for the *Tower Treasure* covers. `--compact --build-only` is smaller still (11 to 20%) but builds only from the reference edition; share it only if size matters more than other editions.
  - Rebuild the cover file with `cover.py`. `python3 -I ~/src/JABBIC/tools/stats.py BOOK -o process-log/stats.md` gives the project-side numbers.
- **Step 12: The human reads it** (the human).
  - The human reads the whole cover with a reader's log (`11-reader-log.md`: chapter, a one-line reaction, a tag). Any reaction can become a CR.

## The revision loop

After step 9, the book improves in rounds: read, triage, decide, apply, check, read again. *Alongside Night* ran eight (reviews 1 to 8b). The cold-read grade went 6, 6, then 7 and 6 from two readers of one text. A round with parallel drafters took about an hour of agent time. The Tower Treasure covers ran two or three rounds each.

1. **Build the read.**
   - Run the seam detector first (step 10). It needs `BOOK/vocab.toml` and a cover built from a draft export (step 9).
   - Then, for each reader, make a fresh directory holding exactly two files:
     - `manuscript.md`, from `cover.py … --title "TITLE"` (the bare title). Check it for project markers (`grep -E 'CR-[0-9]|SPEC:|FIX:'`), and `chmod a-w` it.
     - `prompt.md`, from `templates/cold-read-prompt.md`, with only the path, title, length and finding-ID prefix filled in. The prefix is `FR`, the round and the reader's letter: FR2a, FR2b. A book whose earlier rounds used another form (FR3 for both readers) keeps it.
   - **Use at least two readers on the same text,** in separate new sessions or subagents; one may be a different model. A single reader's grade moves by a point on identical text (*Alongside Night*: 7 and 6, cold reads 5 and 5b).
   - **Keep the prompt identical between rounds,** apart from the path, title, length and ID prefix, or the grades stop being comparable. Diff it against the last round's.
   - **Never name a defect class you're testing for.** If you want to measure one, write down before the read what will count as the reader raising it (the voice test, CR-181).
2. **Snapshot** each reader's notes read-only into `BOOK/work/history/cold-read-N<letter>-notes.DATE.md` before reading them closely. Lint them with `python3 -I ~/src/JABBIC/tools/records.py review`. Quote grades and verdicts from the snapshotted notes, never from a subagent's reply to you: its summary words aren't in the notes (bardy-boys `review3.md`, caught by `checkquotes.py`).
3. **Compare the readers:**
   - the grades;
   - which findings two readers share (robust) and which only one has (taste);
   - the overlap of the two top-ten lists;
   - any criterion written before the read.

   Two findings overlap when they name the same problem, whatever fix each suggests and wherever each places it: bardy-boys FRFa-8 (Ch12, a BORED chapter without the boys), FRFa-10 and FRFb-7 (Ch14) are one topic, the father's offstage chase. Count topics, not IDs.

   Fix the robust findings first. *Alongside Night*'s two read-5 readers shared 7 of 17 findings and two of ten top items.
4. **Triage into `11-pass/reviewN.md`,** N from 1, or the next free number (`templates/review.md`):
   - a letter: the grades, and each reader's stated path to the next point;
   - for each finding, one of: fix as suggested, fix differently, keep against the reader, or hold for the human. Say why;
   - **check every finding against the decision log and the last round.** Readers often flag what the last round already fixed, or what the human chose;
   - **check every quote** a finding makes against the cover (`checkquotes.py … --ref COVER.md`), to split the book's text from ours;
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
   - `just test` passes in `~/src/JABBIC`, and `just check` (or `rumdl check BOOK`) is clean;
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
- **The baseline:** if it didn't run in round 1 (step 9), read the original now, with the same prompt and two readers. Then step 12, or for a delegated cover, the final pass (§Two modes).
- **Say what wasn't read.** A small last round applied after the last cold read leaves text no reader saw; the report says so (all three examples did this).

## Review files, in practice

- **One file per review round**, from `templates/review.md`. Each item gets an ID, a quote, the problem, options, a lean and one `You:` line. A blank `You:` means accept.
- **The human gets a short letter at the top:** the overall read and the ranked problems.
- **Gathering questions:** when drafters raise them, gather the questions into one file rather than making the human dig through every report.
- **Lint:** `python3 -I ~/src/JABBIC/tools/records.py review FILE.md`.

## Commands

Each is `python3 -I ~/src/JABBIC/tools/…`, run from the workshop directory that holds `BOOK`.

- `tools/ingest.py BOOK.epub BOOKDIR`: an epub to canon.
- `tools/applyedits.py SRC --list N`, and `tools/applyedits.py SRC chNN.edits chNN.md`: list source paragraphs; build a chapter.
- `tools/addedit.py SRC chNN.edits 'OP   # reason'`: insert one operation under the right paragraph.
- `tools/sidediff.py SRC chNN.md --from N[,M] --ids chNN.pdids.json`: the side-by-side review, with stable edit IDs.
- `tools/checkquotes.py SRC FILE.md [...] [--fix] [--ref FILE ...]`: verify quotes against the source and any reference file, and check `¶N` and `p.N` cites.
- `tools/compile_low.py BOOK > BOOK/03-low-level.md`: compile the reading notes.
- `tools/jabbic.py export|build|check|stats …`: the `.jabbic` file (format 0.5; reads 0.1–0.7 too). `export … --compact` writes the portable patch for sharing (format 0.7: no comments, runs of kept paragraphs as `P12..P40@HASH`, a positional fingerprint table), which align and `build --map` read as the full file; `--compact --build-only` writes the smaller build-only one (format 0.6, no table), which they refuse; `--compact --sparse N` is an experiment (spec/DESIGN.md). `build … --map MAP.txt --source OTHER_CANON` builds against another edition, listing what it can't apply in `REJECTS.txt`. `stats` reports the share of the book the file quotes. Superseded versions are in `tools/attic/`.
- `tools/align.py COVER.jabbic OTHER_CANON -o MAP.txt [--report] [--ask]`: map a cover onto another edition of the book. Check only what `--report` lists; `--ask` walks through it.
- `tools/ingest.py FILE -o CANON [--heading REGEX] [--end REGEX]`: EPUB, plain text (Gutenberg included), markdown or HTML to canon. `--end '^THE END$'` stops before a Gutenberg text's back matter (a publisher's list of the series).
- `tools/anchors.py report|rewrite BOOK [--chapter NN] [--dry-run]`: shorten every quoted anchor to the shortest unique 3–8 words, verified byte for byte.
- `tools/cover.py BOOK IN.jabbic OUT.md [--titles] [--title TEXT]`: the whole cover as one file; `--title` sets the first line. `tools/cover.py --source BOOK OUT.md [--title TEXT]`: the source itself, from canon, for the baseline read.
- `tools/records.py log|review FILE.md [--strict]`: check records against the schema.
- `tools/vocab.py check|skos BOOK`: the vocabulary (core `spec/vocab.toml` plus `BOOK/vocab.toml`): check it, or export it as SKOS.
- `tools/habits.py BOOK [--cover FILE] [--top N]`: the habit ledger and seam detector.
- `tools/wordlist.py BOOK [--cover FILE]`: the copyeditor's word list.
- `tools/stats.py BOOK [-o FILE]` and `tools/metrics.py BOOK [--cover FILE] [--first PHRASE]`: the numbers.
- `tools/agentstats.py ROOT_SESSION_PREFIX`: agent usage and API-price estimate, read from OpenCode's session database, with subagents grouped by keywords in their titles. A session's own root ID is the `parent_id` of any subagent it launched; the last five, with their titles: `sqlite3 -readonly ~/.local/share/opencode/opencode.db "select parent_id, title from session_v2 where parent_id is not null order by time_created desc limit 5"`. A subagent's own root is its parent's root.
- **Tests:** `just test` in `~/src/JABBIC` runs the seven `tools/test_*.py` suites (applyedits, ingest, jabbic and cover, vocab and habits and the numbers, anchors, align, notes and records); each must print ALL PASS. They need nothing outside the repo: the goldens are the Carol fixture. *Alongside Night*'s 24 goldens run from `~/src/lit-remix`.

## Examples

Public domain, in the repo's `examples/`.

- *The Tower Treasure* (`examples/the-tower-treasure/`), the shared source: the Standard Ebooks epub (the 1927 first-edition text), 24 chapters, in `work/source/`; Project Gutenberg #70083, the second edition, in `editions/gutenberg/`. Three covers of it, each made 2026-12-01 by a fresh agent in one delegated session, steps 0 to 11, from this repo's docs and a kickoff file. Each directory holds every artifact the steps name, the log in `process-log/`, and `REPORT.md` (the result, where the docs failed, tool bugs, held decisions, cost). On 2026-12-02 each had a final pass (§Two modes) from its `FINAL-PASS.md`, after the human answered `examples/hardy-questions.md`; `REPORT-final.md` reports it, and its grades are the published ones. Step 12, the human's read, is open for all three.
  - `examples/tardy-boys/`: the Tardy Boys, always late. 96% of the cover is the source's words in order; two cold readers per round graded it 6 and 5, then 6 and 6, and 6 and 6 in the final pass, against 5 and 5 for the original under the same prompt.
  - `examples/pardy-boys/`: the Pardy Boys, party animals. 91% verbatim; grades 6 and 6, 6 and 6, 7 and 7, and 7 and 7 in the final pass, against 5 and 5.
  - `examples/bardy-boys/`: the Bardy Boys, balladeers. 94% verbatim; grades 6 and 6 twice, and 6 and 6 in the final pass, against 6 and 5.
  - Before anything is published, read `examples/the-tower-treasure/README.md`: the text is public domain in the US only, and "Hardy Boys" is a live trademark.
- *A Christmas Carol* (`examples/a-christmas-carol/`), the align fixture.
  - Done: ingest. `work/source/` holds five staves, 28,475 words, from the Standard Ebooks epub in `epub/`. The 2-paragraph preface was skipped.
  - Align: the Gutenberg edition, ingested to `editions/gutenberg/canon/`, is the second edition. `fixture/` is a test cover for it, with no creative intent; see its `align-test.md`. The tests rebuild it.
  - The cover is paused on the human's questions: `00-ideas.md` asks three (which spirits, how evil, Marley's part). Next is step 0, the brief from the human's answers. The book is short, and the transformation is a rule, so steps 3–5 should be one round each.

## Known gaps

The roadmap; the older gaps are also in `~/src/lit-remix/prior-art-pass-02.md` §1.

- **`metrics.py`'s TONE-by-kind and repetition sections** read *Alongside Night*'s free-text notes. New books record `TYPE:subtype` (from the vocabulary) and don't need them.
- **Align can't repair real wording differences.** A spelling or punctuation change under an anchor rejects that operation; the person fixes it by hand, using `REJECTS.txt`.
- **`sidediff.py` mis-pairs short renamed paragraphs.** A three-word paragraph that differs by one name ("Mr. Pardy whistled.") can be lined up with a long stretch of neighbouring text and reported as one big change, and whole-paragraph cuts near a new paragraph can be filed under it (bardy-boys Ch5, pardy-boys Ch5). The edits and the build are right; only the report is. `stats.py`'s verbatim share comes from the same alignment, so the fix waits for a test on all three covers' chapters.
- **Three word counts for one book.** `MANIFEST.txt`, `wc -w` and `stats.py`/`metrics.py` count *The Tower Treasure* as 41,163, 41,211 and 41,337 words: each splits words differently. Quote the tool you used.
