# Literature remix: process, v2

The rationale behind `PLAYBOOK.md`, written 2026-11-27 in `~/src/lit-remix` and copied 2026-12-01. Paths are lit-remix's: `alongside-night/`, `process-log/`, and the book-specific `tools/extract.py`, `tools/paginate.py` and `tools/where`, which stayed there.

This is a revision of the process in the blog post "literature remixing" (`hw-ax/content/glossa/literature-remixing.md`). Running the analysis half of it on *Alongside Night* tested it (see `alongside-night/`). The goal is unchanged: **an LLM does the reading and the labor; a human makes every creative decision.** What changes is how the feedback loop is structured, so that human decisions are cheap to make, cheap to check, and hard for the LLM to quietly override.

The core principle of v2: **every artifact is addressable, verifiable, and diffable.** Everything has a stable ID, every claim about the source has a page cite that a tool has checked, and every human decision is a one-line record that a tool can check against a dependency map.

---

## What changed, and why

| Blog step | Problem found in practice | v2 fix |
|---|---|---|
| (none) | Keep/cut verdicts on a high-level outline are incoherent unless you know what the remix is *for*. Each item gets judged against a different imagined book. | **Step 0: Brief.** Purpose, must-survive, must-go, anti-goals, form, departure distance, review budget |
| 1. High-level pass | The LLM must read the whole book before outlining, and a single context window loses detail and invents quotes. | **Step 1: Chapter notes** as memory artifacts first; outlines are *compiled* from notes |
| 1. "chapter numbers, page numbers" | Epubs have no pages. LLM page cites drift by ±1–5 pages, and "quotes" are often paraphrases. | **Step 1a: Pagination recovery and a quote checker.** Every quote is verified mechanically. |
| 1. Number the items | Numbering that changes between drafts breaks every cross-reference. | **Stable IDs** with typed prefixes, never renumbered |
| 1. Human critique | Free-text critique ("make A a cockroach") is hard to apply consistently and impossible to audit. | **Structured change requests** in a decision log |
| 3. "Pinpoint what breaks" | Asking the LLM to imagine breakage after the fact is unreliable. It misses distant setups. | **Dependency map** built *during analysis*. Breakage becomes a lookup. |
| 5. "Argue the original was better" | Happens after the redraft, when acting on it is expensive. | **A devil's-advocate note for every big cut, at decision time** |
| "Blockbuster slop" worry | Stated, but nothing checks for it. | **Anti-goals** in the brief. Every LLM proposal is checked against them. |
| 4. Medium-level pass | Fine, but it doesn't capture the *reader's* experience, which is where the original book failed ("slow", "quit at Ch6–7"). | **Reference maps:** pacing / reader experience, timeline and continuity, ideas vs. expression |
| "Legality" section | A worry with no procedure. | **An idea-vs-expression ledger**, plus a departure-distance setting in the brief and an overlap check on the draft |
| 4. Re-draft chapter by chapter | "Noting how the plot of any given chapter interacts with others" is left to the LLM's memory. | **Step 6: Chapter specs** (a contract per chapter) before any prose |
| 7–8. Weakest prose; "Crichton" rewrite | A batch style rewrite produces a uniform voice that you didn't choose. | **Style calibration:** pick from samples on one passage, then batch |
| 4, 8. Re-draft, then fix the prose | Drafting fresh loses the source's sentences even where nothing was wrong with them. | **Recycling mode** for low departure distances: copy kept beats, fix only what fails a written bad-writing test, review the edits side by side |
| 9. Consistency check | "Read it again" is the same unreliable whole-book read. | **Re-run the step 1 reading pipeline on the draft** and diff the new maps against the specs |
| 10. Read it myself | No structure for capturing the reaction. | **A reader's log** that feeds back as CRs |
| (none) | Volume. The analysis is about 4,300 lines; nobody reviews that. | **A review budget and tiered review**: read the minimum, consult the rest |

---

## The artifacts

One folder per book. These are the *Alongside Night* names; reuse them.

```text
<book>/
  README.md                 review order, ID legend, tools
  00-brief.md               step 0 — human
  01-high-level.md          A arcs, C characters, P premises, T themes
  02-medium-level.md        S subplots, M minor cast, SP setpieces, W world details, D dangling threads
  03-low-level.md           beats NN.k, prose problems PR-NN.k, strengths ST-NN.k (GENERATED)
  04-dependency-map.md      L chains (setup→payoff), X cut impacts
  05-timeline-continuity.md TL timeline, K continuity problems
  06-pacing-map.md          PM rows, tension curve, question ledger, dead zones, lecture budget
  07-ideas-vs-expression.md IX ledger, coinages to replace, in-jokes, structural shapes
  08-decision-log.md        CR change requests, IDEA parked ideas — THE REMIX
  09-spec/chNN.md           (step 6) per-chapter contract for the redraft
  10-draft/chNN.md          (step 7) the remix text
  11-reader-log.md          (step 10) your reactions while reading
  work/source/              paginated source text
  work/notes/               per-chapter memory notes (+ _TEMPLATE.md, _book-synopsis.md)
tools/                      shared across books
```

**The rule that keeps this manageable:** files 01–07 are *analysis of the source*. They are written once and only corrected, never "updated to the remix". File 08 is the *remix*. Specs and drafts are generated from 08 plus the analysis. When you change your mind, you change 08, never the analysis.

---

## Step 0: Brief (human, about 15 minutes)

Answer seven questions before reading any outline. The LLM prefills options from a quick skim of the book. You choose.

1. **Purpose:** what should the reader feel or think at the end? Pick one or two. This decides centrality: a premise that is central to the *source* may be peripheral to *your* book.
2. **Must survive:** non-negotiable IDs. These become `PROTECT` CRs.
3. **Must go:** your known dislikes. For *Alongside Night*: the slow opening, the rappel, dead-end monologues, aimless wandering, lectures.
4. **Anti-goals:** concrete failure modes the remix must not fall into. This is the "blockbuster slop" guard made checkable. Examples: "no chosen one", "no unearned last-second rescue", "no villain monologue".
5. **Form:** target length, POV, era, tone, prose model.
6. **Departure distance (1–5):** from "same plot, better prose" to "same ideas, new everything". It determines how much the idea-vs-expression ledger matters, and how hard the overlap check in step 9 is.
7. **Review budget:** how many review rounds per level you will really do. The default is 2 high, 2 medium and 1 low. The LLM sizes its outputs to fit.

The brief can change. When it does, log the change in 08 as a CR against `B<n>`.

---

## Step 1: Read, chapter by chapter, into memory notes (LLM)

Don't outline from a single whole-book read. Instead:

**1a. Prepare the source.**

- Extract the text (`tools/extract.py`).
- Recover real page numbers (`tools/paginate.py`). Converted epubs often keep printed page numbers as stray digits ("headmas-16"). For *Alongside Night*, all 96 surviving markers were recovered exactly, which is better than interpolating.
- Split into `work/source/chNN.txt` with `{p.N}` markers.
- If no page numbers survive, use a stable pseudo-pagination (e.g. 250 words per page) and say so in the README. Stable cites matter more than true ones.

**1b. Read one chapter per note.** Each chapter is read once by one LLM (a subagent, which keeps context small and allows several chapters in parallel). It writes `work/notes/chNN.md` in a fixed template:

- day/time, POV, location, word count
- **beats**, numbered `NN.k`, each with a page and a function tag: `[PLOT] [WORLD] [LECTURE] [CHAR] [ACTION] [SEX] [HUMOR] [MONOLOGUE]`
- characters present, flagging first appearances
- setups planted and payoffs delivered, with pages
- ideas introduced, each split into *abstraction* and *the author's expression*
- prose and pacing problems, each with a type and an **exact quote of 25 words or fewer**
- strongest material
- open threads and continuity notes

These notes are the LLM's long-term memory. Every later document is compiled from them, not from a re-read. When a later step needs detail, it opens one chapter note or one source file, never the whole book.

**1c. Verify quotes mechanically.** "An LLM reads well but quotes loosely" turned out to be true even with explicit instructions. Across 1,208 quotes in the *Alongside Night* notes:

- About 20 (under 2%) were paraphrases presented as quotes.
- A larger number had page cites off by one or more.

`tools/checkquotes.py` handles this:

- It finds every quoted string of 3+ words and searches for it, case- and punctuation-leniently, with ellipses treated as ordered fragments.
- It reports MISSING quotes, and MOVED page cites with the correct page.
- `--fix` rewrites single-page cites automatically.
- Remaining MISSING lines are either fixed, or left as listed known paraphrases (`work/quote-check.txt`).

**Run it on every document that quotes the book.** It is the cheapest high-value step in the process.

**1d. Synopsis.** `_book-synopsis.md` gives chapter start pages, a story-time timeline, and one paragraph per chapter.

`tools/where 'regex'` locates any phrase as `chNN p.N`, which is how every later doc gets its cites.

---

## Step 2: Compile the maps (LLM)

Compile these from the notes, each with stable IDs, chapter and page cites on every item, LLM scores, and a `> **You:**` line per item.

| Doc | Contents | Scoring |
|---|---|---|
| 01 HIGH | Arcs, major characters, premises, themes; for each: path through the book with cites, which other IDs it involves ("A1 involves C1, C2, C12"), strengths, weaknesses. Ends with a **structural diagnosis**: where it works, where it sags, the 3 biggest levers. | N/C/E (novelty, centrality, execution), 1–5, plus a verdict: KEEP / KEEP-IDEA / REWORK / MERGE→ / CUT / ? |
| 02 MEDIUM | Secondary plots, full minor cast (first/last page, function), setpieces, world details (load: plot / color / in-joke), dangling threads | Same |
| 03 LOW | Generated by `tools/compile_low.py` from the notes. Every beat, prose problem and strength, by chapter, with a word-count index. | (no scores; types) |
| 04 DEPENDENCY | **Setup→payoff chains** (`Ln.k`), each link with page and beat ID; marks for weak payoffs (⇢) and orphans (✗); **cut-impact table** for every CUT the outlines suggest (what breaks, cheapest patch, words saved); chapter cuttability | – |
| 05 TIMELINE | Story-time table including offstage events revealed later; where-is-everyone grid per day; continuity/logic problems (`K-n`) with severity and one-line fixes | Severity |
| 06 PACING | Per chapter: words, cumulative %, beat-function mix (computed from tags), **open question at chapter end**, tension/novelty/drag scores; ASCII tension curve; **question ledger** (raised → answered, duration, flagged if too fast or dormant); dead zones; **lecture budget**; repetition and coincidence lists | Subjective 0–5, labeled as such |
| 07 IDEAS vs EXPRESSION | Per item: generic abstraction / author's expression / page / prior art / novelty / remix note (keep idea, new expression, drop); a list of every coinage to replace; in-jokes; content-independent plot shapes | N |

**Why 04–07 are new:**

- **04** turns "pinpoint what breaks" from a creative act into a lookup.
- **05** catches the plot-logic holes a remix would otherwise inherit.
- **06** is the closest an LLM can get to *your* experience of the book. The book failed as a reading experience, so the remix must be judged as one.
- **07** makes the legality worry, and the observation that "the only salvageable parts are the abstractions", into a concrete per-item ledger.

**Scores are for disagreeing with.** The blog says to "choose whether any of the LLM's 'worth keeping' was tasteful". Scores only help if you can see why each was given, so every score sits next to its evidence.

---

## Step 3: Tiered human review (human)

You will not read 4,300 lines, and you shouldn't. Read in this order and stop when the budget runs out:

1. `00-brief.md`.
2. `01` §0 (the book in one breath) and the structural diagnosis.
3. The rest of `01`, writing on the `You:` lines.
4. Everything else is **consulted, not read**. When a decision touches it, open `04` for breakage, `06` for pace, `05` for logic and `07` for originality.

Write critique as freely as you like on the `You:` lines. The blog's "make character A a cockroach" is exactly the right level of specificity. Then turn it into CRs (step 4), or ask the LLM to draft CRs from your notes for you to confirm.

---

## Step 4: Decision log and restructure loop (human ⇄ LLM)

The core of the loop, replacing blog steps 2–5.

**4a. Change requests.** One nested-bullet entry each, in `08-decision-log.md`. Bullets, not tables: tables don't render in plain-text editors such as Helix, and the human has to read and edit this file.

```text
- **CR-<n> · <STATUS>** · <VERB> · <target IDs>
  - Change: what, concretely
  - Why / source: where it came from
  - You: (optional) the human's words, verbatim
```

In practice the human writes free-form notes (under `You:` lines, or inline in the pass file next to the question) and the LLM transcribes them into CRs, citing where each came from. Statuses record how firm the note was: `ACCEPTED`, `LEAN` (hedged), `OPEN` (asked how or why), `PROPOSED` (the LLM's), `REJECTED`. Each round's section starts with a short "still waiting on you" list. Snapshot the annotated pass file before transcribing (`work/history/`).

Verbs: `KEEP`, `CUT`, `MERGE→id`, `MOVE→ch`, `REWORK`, `REPLACE`, `ADD`, `PROTECT`. Ideas that don't fit yet go in **parked ideas** (`IDEA-n`) so they aren't lost.

**4b. The restructure pass.** For each round, the LLM must return:

1. **A restructured outline** at the same level and in the same format, with new items given new IDs. Old IDs are never reused.
2. **A breakage report.** For each CR, the chain links in 04 it orphans (downstream) or leaves without a payoff (upstream), plus K-problems in 05 it creates or fixes, and question-ledger entries in 06 it opens or closes. Each break comes with a *proposed* patch as a new `PROPOSED` CR. The blog says the human should fix breaks, so the LLM proposes and you choose or write your own.
3. **Devil's advocate.** For each CUT, REPLACE or REWORK of an item with centrality C ≥ 4, the strongest one-paragraph case that the original was better. This moves blog step 5's "argue the original was better" to the point where reversing a decision costs one line instead of a redraft.
4. **Anti-goal check.** Each proposal is checked against the brief's anti-goals. The LLM names the proposals that come closest to violating one. *LLM-proposed patches are the main source of blockbuster slop*, so they get the hardest scrutiny.
5. **Pacing delta.** The new word count, the new tension curve, and which dead zones remain.

**4c. Human decision.** In human mode, only you set `ACCEPTED` or `REJECTED`, and the LLM never edits a status. In delegate mode the LLM decides within the scope you delegated, and marks each such CR `By: LLM (delegated)` (PLAYBOOK §Two modes).

**4d. Iterate.** High level for as many rounds as the budget allows, then medium level (02) in the same loop. Medium-level CRs may not contradict accepted high-level CRs without an explicit CR that reopens them.

**Why this is a better feedback loop:**

- Decisions are *small, addressable and checkable*.
- Breakage is computed, not guessed.
- The cost of reversing a decision is visible before you commit.
- The log is the single source of truth. A future session, or a different LLM, can rebuild the remix outline from 08 plus the analysis without your chat history.

---

## Step 5: Synopsis gate (human)

Before any chapter work, the LLM writes the remix synopsis (one paragraph per chapter) from the accepted CRs, plus a new tension curve and question ledger in 06 format.

You judge it (blog step 5). This is the cheapest place to discover that the new book doesn't work. If it fails, go back to step 4. Don't patch it in prose.

---

## Step 6: Chapter specs (LLM, human skim)

For each new chapter, write `09-spec/chNN.md`. It is a contract the draft must satisfy:

- source material reused (beat IDs) and source material replaced (CR IDs)
- **must-plant**: setups this chapter owes later chapters (chain links)
- **must-pay**: setups from earlier chapters it must resolve
- character states on entry and on exit (where everyone is, and what they know)
- the open question at chapter end (from the new question ledger)
- word budget, POV, story time
- lines or images to keep from the source, with exact quotes, only if the departure distance allows
- coinages that need new names (from 07)

The specs replace the blog's "noting how the plot of any given chapter interacts with the others". The interactions are written down, not remembered. Skim them; don't review them line by line.

---

## Step 7: Redraft, chapter by chapter (LLM)

Draft each chapter from the spec, the brief, the style sheet and the previous chapter's exit state. How the source text is used depends on the departure distance (B6):

- **Far from the source (4–5): fresh drafting.** The LLM does **not** see the source text. That keeps the expression distance honest and the context small.
- **Close to the source (1–3): recycling.** The LLM also gets the source pages for the beats the spec keeps. It doesn't write the source out: it writes an **edit script** (`chNN.edits`), meaning operations on numbered source paragraphs with short anchors, plus any new text. `tools/applyedits.py` builds the chapter from the human's own copy. Kept paragraphs stay word for word. A sentence changes only if the spec requires it, if the spec compresses the beat (by deleting sentences, not rewording them), or if it fails the **bad-writing test** in the style sheet. Replacement lines and new scenes are written in the calibrated voice. `tools/sidediff.py` lines each draft paragraph up against the source and gives each edit an ID, so the human can reject any edit. *Alongside Night* switched to this mode at CR-113, because the human wanted a side-by-side reading to show the same book wherever the plot hadn't changed. The edit-script form came from the Ch3 drafter, which refused to write out a copyrighted chapter near-verbatim. The book is "All rights reserved". Using an edit script keeps the source text out of model output, and the result stays the human's personal copy.

**Calibrate the voice before drafting, not after.** The style sheet has to exist before step 7, so pick a voice on one passage first (see step 8.2). *Alongside Night* did this in round 5 on the booth exchange.

After each chapter, the LLM writes a short **draft note** in the same template as step 1b, covering the new chapter. That way the draft gets the same memory artifacts the source did.

**Payoff check, per chapter.** Before writing its review file, the drafter finds every "must pay" item of its spec on the page in an earlier *draft*, not in an earlier spec. A setup can be planned in the specs and never written. In *Alongside Night*, the broker's bond (CR-93) was in the synopsis and in the Ch14 spec's must-pay list. The Ch12 spec's plant line for the broker thread pointed at Ch14 but didn't mention the bond, so no draft ever set it up, and the Ch14 drafter found the payoff landing cold. A mechanical label match over the specs ran at that point: 64 flags, almost all noise, and it missed the bond. This check needs a reader with the earlier drafts in hand. The drafter reports a missing setup as **blocking** if it would have to go into a chapter the human has already closed. Otherwise it's a question in the review file. Drafting is sequential so that a blocker stops the line before later chapters build on it.

---

## Step 8: Prose pass with style calibration (human ⇄ LLM)

1. The LLM lists the weakest prose in the draft (blog step 7), using the same problem types as the source analysis: SLOW, DEAD-END MONOLOGUE, INFODUMP, TELL-NOT-SHOW, CLUNKY LINE, and so on. `03` shows which failure types the *source* had, which tells you what to look for.
2. **Calibrate before you batch.** Pick one representative weak passage. The LLM rewrites it 3–4 ways (e.g. "Crichton-tight", "le Carré-oblique", "plain", "your own sample"). You pick one or combine them, and the choice becomes a **style sheet** with one or two before/after examples. Only then does the batch rewrite run. A batch "rewrite like X" without calibration gives a voice you didn't choose and an LLM's imitation of X.
3. Track rewrites as `PR-draft` IDs, so you can reject them individually.

In recycling mode most of this step happens during step 7: the bad-writing test *is* the prose pass, and the `sidediff` report *is* the list of rewrites. Step 8 then covers what a single chapter can't show: **seams**, where the source's voice meets new text, found by reading the compiled draft across chapters.

---

## Step 9: Consistency and distance checks (tools + LLM)

Blog step 9, made mechanical:

1. **Re-map the draft.** Run step 1's reading pipeline on the draft, then compile 04, 05 and 06 for the *remix*. Then diff:
   - Every chain link and question in the spec should appear in the draft's map.
   - New orphans (✗) or new K-problems are bugs.
   - The draft's tension curve should match the curve approved at step 5.
2. **Quote check in reverse.** Lines the specs said to keep must be exact (`checkquotes.py` against the source). In fresh-drafting mode everything else should *not* match the source: an n-gram overlap check of the draft against the source (8+ word shared sequences), with thresholds set by the departure distance. In recycling mode the check inverts. Kept beats *should* match, and `sidediff.py` reports how much of each chapter is the source word for word and lists every edit.
3. **Coinage check.** None of the 07 "replace" names appear in the draft (a simple grep).

---

## Step 10: Read it yourself, with a reader's log (human)

Read the whole thing (blog step 10). Keep `11-reader-log.md` as you go: chapter, page, a one-line reaction, and a reaction tag (`bored`, `confused`, `didn't buy it`, `loved it`). The log is the *real* pacing map. Any reaction can become a CR in 08, in a new round, and the loop restarts from step 4 or step 8 depending on its level.

---

## Rules that hold throughout

- **Stable IDs.** Never renumber; new items get the next free number. Cut items keep their ID with a CUT status. Cross-references survive every revision.
- **Cite everything.** Every claim about the source has a chapter and page. Every quote is exact, 25 words or fewer, and has passed `checkquotes.py`.
- **Analysis is not edited into the remix.** 01–07 describe the source; 08 is the remix.
- **Human-owned status.** The LLM proposes and the human disposes. The LLM never marks its own proposals accepted.
- **Generated docs are regenerated, not edited.** 03 comes from the notes; fix the notes.
- **Small contexts.** One chapter per read, one level per review round. If a task needs the whole book in context, it needs a better artifact instead.
- **Review budget.** Every document says up front which part to *read* and which to *consult*.
- **Log the process.** At the end of each session, append to `process-log/log.md`: what was done, tagged human / LLM / tool, plus what broke. Record new numbers and lessons in `numbers.md` and `lessons.md`.

---

## Tools (`tools/`)

| Tool | Status | Purpose |
|---|---|---|
| `extract.py` | done | epub HTML → text |
| `paginate.py` | done | Recover printed page numbers; split by chapter with `{p.N}` markers. Tuned for *Alongside Night*; for other books, check `CHAPTER_RE` and `TITLE`. |
| `where` | done | regex → `chNN p.N excerpt` |
| `checkquotes.py` | done | Quote and page verification with `--fix` |
| `compile_low.py` | done | Notes → 03 low-level inventory |
| `applyedits.py` | done | Build a draft from an edit script and the source (step 7 recycling); `--list N` numbers a chapter's paragraphs |
| `test_applyedits.py` | done | Regression tests for `applyedits.py`: edge cases from every bug found so far, lint and mend reports, and a byte-for-byte rebuild of every chapter. Run after any change to the tool |
| `sidediff.py` | done | Draft vs. source, paragraph by paragraph: how much is verbatim, and every edit with an ID (step 7 recycling, step 9.2) |
| overlap check | to build | Draft vs. source n-gram overlap, for fresh drafting (step 9.2) |
| map diff | to build | Compare chains and question ledgers between spec and draft (step 9.1). Until it exists, the LLM compares the two by hand. |

---

## Costs and lessons from the *Alongside Night* run (analysis only, steps 0–2)

- **Chapter-by-chapter notes were essential.** They kept every context small, allowed parallel reading, and made every later document a compilation job rather than a recall job.
- **Quote checking found real errors**: about 2% fabricated or paraphrased "quotes" and frequent page drift, all despite explicit instructions. Treat any LLM quote that hasn't passed a checker as unverified.
- **Page recovery beat interpolation.** Look for surviving printed page numbers before estimating.
- **The dependency map paid off immediately.** For example, it showed that the blog's most-hated scene, the Ch5 clothesline rappel, can be cut with no structural consequence (`04` §3). It also showed that the book's main tension line, the family rescue, is defused offstage in one sentence (`04` L14.8). A whole-book outline doesn't surface either finding.
- **The analysis is too big to read** (about 4,300 lines across 8 files). That is why tiered review and the brief exist. If you only do one thing, read `01` §0 and §5, fill in `00`, and write five CRs.
