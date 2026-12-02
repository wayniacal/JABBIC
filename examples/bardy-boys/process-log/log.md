# The Bardy Boys: process log

`[human]` lines are the human's words; `[LLM]` lines are the agent's. Dates are 2026-12-01 unless given.

## Setup

- [human] (KICKOFF.md) "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
- [human] Mode, from KICKOFF.md: "The human delegated this cover fully, from the brief to a finished, checked cover." Delegate mode for the whole cover, this session only.
- [LLM] Read KICKOFF.md, PLAYBOOK.md, the templates, lessons.md, and the *Alongside Night* worked example (notes template, brief, a spec, an edit script, the decision log) in `~/src/lit-remix/alongside-night/`, read only.
- [LLM] Setup steps 1 to 3 were done before this session (canon in `work/source/`, 24 chapters). Step 4: `work/history/` and `work/notes/` exist; this log started. Step 5: `applyedits.py work/source --list 1` lists chapter 1's paragraphs (P1 is the heading "I: The Speed Demon").
- [LLM] Tool bug found before step 1: `checkquotes.py` crashes (TypeError at line 118) on any line with one quote and one `p.N` cite, because canon has no page markers. Workaround: the notes cite paragraphs as `¶N`, never `p.N`. Problem lines are written `- TYPE — "quote" — note (¶N)` so `metrics.py` still reads the type; `compile_low.py` files them under OTHER in its by-type list, since it wants a `p.N` first.

## Step 0: brief

- [LLM] Wrote `00-brief.md` B1–B7 myself (delegate mode; no human in the session) and logged CR-1 to CR-6. Departure distance 2. The engine: Frank's rule that a ballad must be true and can't end till the case does. Two bardic turns replace luck or plain questioning: a song brings a witness forward, and the railway trip in Ch21 becomes a purpose. The template's `> **You:**` lines are for the human; I wrote "(LLM, delegated)" answers on them, since the playbook doesn't say where a delegated brief's answers go.

## Step 1: reading notes

- [LLM] Four general subagents in parallel, six chapters each (instructions in `/tmp/bb-notes-brief.md`: the notes template adapted to `¶N` cites, plus a "Bard hooks" section that `compile_low.py` ignores).
- [LLM] Fact slip, mine: the brief called the detective "Oscar Smuff" from memory of later editions; this text never names him. The 07 analyst caught it; fixed. Lesson already in lessons.md ("Read the per-chapter notes before summarizing a character").
- [LLM] All 24 notes in; checkquotes 390 quotes, 0 missing. One instruction of mine was wrong ("line k+1 of the file is paragraph Pk"): the canon has blank lines between paragraphs; readers used `--list` numbering, which is right.
- [LLM] `compile_low.py . > 03-low-level.md`: the header says "Alongside Night — LOW-level inventory" whatever the book (hard-coded), and every problem lands under OTHER because the problem regex wants `p.N TYPE —` first. Left as generated (never hand-edit 03); reported.

## Step 2: maps

- [LLM] Wrote 01, 02, 04 myself; 05, 06, 07 by three subagents (`/tmp/bb-maps-brief.md`). Quotes check (my 01 had one coined term in quotes; made italic). 07's analyst caught my "Oscar Smuff".
- [LLM] 05 found 17 K items; 06 puts the sag in Ch5 and Ch11–13, one peak at Ch22.

## Step 3: tiered review (delegated)

- [LLM] Answered the eight `You:` lines in 01 as "(LLM, delegated)", snapshotted read-only to `work/history/01-high-level.with-your-answers.2026-12-01.md`. My first attempt snapshotted the file before the answers were in (a script assertion failed after the copy); deleted that copy and redid it.

## Step 4: decision round 1

- [LLM] `08-r1-pass.md`; CR-7 to CR-24 logged. records.py: 0 errors. Human quotes checked against KICKOFF.md (by copying it to /tmp/bb-kick/ch01.txt, since checkquotes only reads chNN.txt files); the only quotes matching neither the book nor KICKOFF are deliberate new text.

## Step 5: synopsis gate

- [LLM] `08-synopsis-gate.md`: the story in order, the tension curve, two new questions (QB1 the ballad's ending, QB2 the town's songs), SG-1 to SG-8. CR-25 to CR-28 close them; CR-28 supersedes CR-18 in part (the exact K list). 05's calendar caught my "by Monday the school is singing it": the next morning is Saturday's outing.

## Step 6: specs

- [LLM] Wrote `09-spec/_threads.md` (the shared facts and all seven songs, word for word) and `_style.md`. Four spec subagents by act (`/tmp/bb-spec-brief.md`).
- [LLM] Specs in: 24 files, quotes check (only decided wording MISSING). 17 spec questions, answered under delegation in `09-spec/_questions.md`; CR-29 to CR-31. A cross-chapter fact (Ch14 ¶56 now names the line) was sent to the Ch19–24 spec writer while it worked, by session; it amended Ch21.
- [LLM] Audit: each song is placed once, in its own chapter (S-A Ch2 … S-G Ch24); read Ch21, Ch22, Ch24 in full against CR-7, CR-20, CR-21. Two of my own slips surfaced through the specs: Billers, not Riley, says "I didn't see no car" (synopsis), and CR-22's "two-line" jingle (CR-31).

## Step 7: draft by recycling

- [LLM] Drafted Ch1 myself as the model: 1,705 words, 91% verbatim, 1 edit and 3 new paragraphs; side file answered under delegation. Four drafters for Ch2–6, 7–12, 13–18, 19–24 (`/tmp/bb-drafter-brief.md`).
- [LLM] All 24 drafted; every chapter rebuilds byte for byte (rebuilt to /tmp, cmp). 41,421 words against the source's 41,211 (`cat … | wc -w`), about 95% verbatim by the side files. 33 italic song lines = the seven songs, each in its own chapter. Grep for every CR-14/CR-16/CR-28 object: only Ch15's "gabbled" and "snickered the Italian" were left, both flagged by the drafter; fixed (CR-32).
- [LLM] Side files answered under delegation: §2 keep, §3 the drafter's lean, except Ch15 §2 (CR-32). The Ch2–6 drafter had already written "(LLM, delegated)" answers on its own `You:` lines, all "keep" or "(a)". That's a subagent deciding; I read each and accept them, and note it in the report. Snapshots: `work/history/10-draft-chNN.side.with-your-answers.2026-12-01.md`, read-only.
- [LLM] Two sidediff display quirks reported by drafters: in Ch5 it matches the S-B chorus to Billers' ¶88 and files whole-paragraph cuts under it; in Ch10 it lists "A thousand dollars!" as cut though it's kept. The edits are right; the report is wrong.
- [LLM] The built chapters fail `rumdl check` on MD036 (emphasis used instead of a heading) for verse lines with no closing punctuation. The verse format is CR-5's (one italic paragraph per line); built chapters are tool output, so I left it. Side files and analysis docs pass.

## Step 8: compile pass

- [LLM] Three readers (`/tmp/bb-compile-brief.md`): act 1 (Ch1–12), act 2 (Ch13–24), continuity (all).
- [LLM] Meanwhile step 10's `vocab.toml` (LB prefix, song talk, Bardy, Dixon's tics, the tone scans); `vocab.py check`: 0 errors, 0 undeclared. First draft of it failed to parse: a TOML literal string can't hold `'`.
- [LLM] Trial export to /tmp: 24 chapters, 161 operations, all checksums match; 17 anchors over 8 words, for `anchors.py rewrite` at step 11.
- [LLM] Compile pass: act1 10 findings, act2 13, continuity 9; no severity 3. Snapshotted, then gathered into `11-pass/review.md`: 23 fixed (CR-33), 3 kept against the reader (CR-34). Most robust (two readers each): the $900 "missing line" never sung; the Ch21 trip's leftover ramble. `_threads.md` §4 amended for CP1-9 and CP2-13 (said so in CR-33). Edit scripts and builds snapshotted to `work/history/edits-before-review1.2026-12-01/`.
- [LLM] Two fix drafters (`/tmp/bb-fix-brief.md`, from `templates/drafter-prompt.md`): A Ch1–12, B Ch13–24.
- [LLM] Doc gap: PLAYBOOK step 8 says the compile pass runs "twice", but not whether the second run is before or after the first fixes, or whether it replaces the first cold read. I run it once, then the cold reads, because the cold reads are the stronger test and the book is short.
- [LLM] Fix round applied by both drafters (Ch1–12: 11 items in 9 chapters; Ch13–24: 12 items in 7 chapters); `r1-applied-chNN.md` records in `11-pass/`. My check: 24/24 fresh, 33 verse lines, every fixed object grepped on the page, `just test` ALL PASS: 6 suites.

## Step 10 and 11 before the first cold read

- [LLM] `anchors.py rewrite .`: 37 operations rewritten, 0 problems; 24/24 still fresh. Export, check (all checksums), stats: 175 operations, 1.1% of the source quoted, 0 anchors over 8 words.
- [LLM] `habits.py`: new text's contraction-narration was 73 per 10k against 0.5 in the source, but only one hit is real narration (Ch14 "hadn’t red hair"); the rest are song lines, which the tool counts as narration since they aren't in quotation marks. Fixed the one, and Ch19's third "said nothing" (CR-35). Top seam score 12.9 → 9.9; the new top is decided wording.
- [LLM] `stats.py` and `metrics.py`: 95–96% verbatim; TONE problems 38% gone against a 4% baseline loss. Three different book word counts: MANIFEST 41,163, `wc -w` 41,211, stats/metrics 41,337. stats' review-answer counter reads "(LLM, delegated) keep." as "other", and it prints Alongside Night's "Ch1 was scripted before tags existed" note for every book.

## Step 9: cold read 1

- [LLM] Two cold readers on the cover (`/tmp/bb-coldread-1a`, `1b`), unprimed prompt from `templates/cold-read-prompt.md`, title line "The Bardy Boys" (the export's title, "(a cover of The Tower Treasure)", would tell them it's a remix). Manuscript checked for markers (0), read-only.
- [LLM] At the same time, the baseline: two readers on Dixon's original with the same prompt (`/tmp/bb-baseline-a`, `b`; prompts identical but for path, title and ID prefix, checked by diff). The playbook puts the baseline at the end; running it now costs nothing extra and gives the first round something to compare against.
- [LLM] Cold read 1: 6 and 6. Baseline (Dixon's original, same prompt): 6 and 5. Snapshots in `work/history/`. Lint: `records.py review` finds 0 records in a "FR1b-" file (its ID pattern wants capitals before the dash); linted a copy with the prefix swapped: 24 records, 0 errors.
- [LLM] Comparing: 8 of 49 findings shared, 7 of the two top-tens shared. The shared top item, and the baseline readers' too: the boys reach the water tower by a look, not by reasoning. The cover had made the trip purposeful but left the click to the view.
- [LLM] `11-pass/review1.md`: R1-1 to R1-13; CR-36 (the ballad cracks the case, and the rest), CR-37 (Rocco's remaining tags; supersedes my own CR-34 keep in part, since three readers flag it). Quotes in the review checked against the cover and the readers' notes (copied to /tmp/bb-qc as chNN.txt). Edits snapshotted to `work/history/edits-before-review1b.2026-12-01/`. Two drafters (A Ch1–17, B Ch18–24).
- [LLM] Review 1 applied (A: Ch1, 5, 12, 15, 16, 17; B: Ch18, 19, 21, 23, 24). A raised a cross-chapter conflict it left alone: Ch5's new "Slim Robinson's coming too" against Ch6's "Everybody's here". I fixed Ch6 myself ("Everybody but Slim, and we can't wait all day for him."), which also gives Ch7's "failed to appear" its setup.
- [LLM] Drafter B reported that `just check` in ~/src/JABBIC fails. I hadn't run it: the playbook never says to, and CLAUDE.md's rule ("After every edit, `just check` must pass; the hook enforces this") is enforced by a hook only under Claude Code, as CLAUDE.md's gotchas say; I'm under OpenCode, and the gotcha says run it yourself, which I missed. Causes in this directory: (1) the 24 notes had no blank lines around lists (the Alongside Night notes template has that shape; my brief copied it); `rumdl fmt` fixed 384 issues, quotes still check (390, 0 missing), 03 regenerated; (2) compile_low.py ends 03 with a blank line (MD012): regenerated through a filter that strips trailing newlines, which isn't hand-editing but is a workaround; (3) the verse lines in built chapters: MD036. Not weakening the config (CLAUDE.md), I changed the content: one italic paragraph per stanza, lines joined by " / " (CR-38, supersedes CR-5 in part). Now `just check`'s only failures are three lines in ../pardy-boys, another cover's files, which I must not touch.
- [LLM] Rebuilt 24/24 fresh; anchors rewrite (4); export and check pass; cover 41,394 words; habits top seam 9.9 (decided wording).

## Step 9: cold read 2

- [LLM] Two new readers (`/tmp/bb-coldread-2a`, `2b`), same prompt (diffed against round 1's). Second reader's prefix is FRB2, not FR2b, so `records.py` can lint it.
- [LLM] Cold read 2: 6 and 6. Snapshotted; 14 of 42 findings shared. `11-pass/review2.md`: 9 fixed (CR-39, supersedes CR-34 in part for the title drop), 5 held (CR-40). Applied myself (a small round). I did not snapshot the edit scripts before these fixes: the last snapshot is `edits-before-review1b`.
- [LLM] Stop: two-reader grades 6/6 then 6/6; robust findings fixed or held; what's left is Dixon's shape. No third cold read.

## Step 11: export and check

- [LLM] 24/24 fresh before and after `anchors.py rewrite` (3 rewritten); export; `jabbic.py check . bardy-boys.jabbic`: all 24 match their checksums; stats: 173 operations, 1.3% of the source quoted, 0 anchors over 8 words. Cover 41,373 words; stats 94% verbatim; metrics 95% of the book survives; vocab 0 errors; `just test` ALL PASS; `just check`: 0 failures in this directory (3 in ../pardy-boys).
- [LLM] `process-log/agent-usage.md` from `agentstats.py ses_dcf33534effe0jS9Txk8RiCaK2`: 28 subagents, about $56 at API prices.
- [LLM] Wrote REPORT.md.

## Final pass (2026-12-02)

- [human] Answers in `../hardy-questions.md`: H-1 "(a)", H-2 "(a)", H-3 "(a), set up the folders for me please"; B-1 left blank. `FINAL-PASS.md` gives the order of work.
- [human] Mode: delegate, for this pass only. H-2's option (a), answered "(a)": "Apply your answers, then one cold read per cover (two readers, the same prompt), and fix only clear errors it finds." The scope is this pass; CR-41 to CR-43 are the human's own decisions.
- [LLM] 09:53: snapshotted `FINAL-PASS.md` and `../hardy-questions.md` read-only into `work/history/` before acting.
- [LLM] All 24 chapters rebuilt byte for byte from their scripts before any change.
- [LLM] H-1 (a) needs no text change: 282 "Hardy" in the built chapters; "Bardy" only in Ch1's naming sentence, dialogue (Ch4, Ch7, Ch21, Ch23) and the Ch19 jingle. CR-41 to CR-43 logged as `By: human`, quoting the answers; CR-41 supersedes CR-5 in part (the family name).
- [LLM] `cover.py --titles` (which FINAL-PASS asks for) printed every chapter heading twice, since every script kept the canon heading P1. Snapshotted scripts and builds to `work/history/edits-before-final.2026-12-02/`, then replaced each `P1` line with a comment; each chapter lost exactly its heading line (diffed). CR-44, supersedes CR-40 in part.
- [LLM] Before the read: 24/24 fresh; `anchors.py rewrite .` 0 rewritten; export and check pass; vocab 0 errors; `habits.py` top seam 9.9 (Ch16, the boys paying Rocco, "did not tell him why": CR-15's beat, kept). `just test` ALL PASS: 7 suites. `just check` fails only on `../pardy-boys/08-decision-log.md:263` (MD076), a sibling's file; `rumdl check examples/bardy-boys`: clean.
- [LLM] Cold read F: two general subagents (`/tmp/opencode/bb-coldread-Fa`, `Fb`), each seeing only `manuscript.md` (`cover.py … --titles --title "The Bardy Boys"`, 41,343 words, 0 project markers, read-only) and `prompt.md` (the template, identical to round 2's but for path and ID: diffed). IDs FRFa-, FRFb-.
- [LLM] Cold read F: 6 and 6, as in rounds 1 and 2. Notes snapshotted read-only (`work/history/cold-read-F*-notes.2026-12-02.md`); `records.py`: 20 records each, 0 errors. Readers' quotes checked against the manuscript: the only misses are their proposed rewordings. 9 topics shared among 40 findings; 3 shared in the top-tens; no severity 3.
- [LLM] `11-pass/review3.md`: five clear errors fixed (CR-45: Rocco's last broken-English line, the Junction named in Ch21, the hospital told the papers, three typos), the rest kept (CR-46). My slip: I first quoted the readers' one-line replies to me as their verdicts; `checkquotes.py` found them missing from the notes, and I quoted the notes instead.
- [LLM] Whole-book check: 24/24 fresh; anchors 0 rewritten; full and compact exports both pass `check` (141,188 and 27,802 bytes); cover rebuilt (41,356 words); `stats.md`, `metrics.md`, `habits.md`, `wordlist.md` regenerated: 94% verbatim, TONE 41% gone. `just test` ALL PASS: 7 suites; `just check` green for the whole repo.
- [LLM] `process-log/agent-usage-final.md` from `agentstats.py ses_dc9d42731ffef2` (this session's ID, found as the parent of a reader in OpenCode's database). Wrote `REPORT-final.md`. No jj, git or `just save` (FINAL-PASS rules).
