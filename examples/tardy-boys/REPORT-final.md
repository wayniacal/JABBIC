# The Tardy Boys: final-pass report

The final pass on 2026-12-02, run from `FINAL-PASS.md` by a fresh session working from JABBIC 0.7's docs. The first run's report is `REPORT.md`; the log is `process-log/log.md`, under "2026-12-02: the final pass".

## 1. The result

- Grades from the final cold read: 6 and 6. Both readers got the same unprimed prompt as rounds 1 and 2, changed only in path, length and ID prefix (diff-checked against round 2's).
  - Earlier rounds: 6 and 5 (round 1), 6 and 6 (round 2). Dixon's original, read the same way on 2026-12-01: 5 and 5.
- The readers' verdict lines, quoted from their notes (`work/history/cold-read-F{a,b}-notes.2026-12-02.md`):
  - Fa (6): "This is a finished book in the sense that matters most: the plot is closed, the clues are fair, the motif holds from the first page to the last line, and the prose is clean." Then: "It is not yet a book I'd send out without changes."
  - Fb (6): "Nearly, but not yet."
- Both readers' only severity 3 is the restored Ch15 hoax (FRFa-11, FRFb-10), and both rank it first among their fixes. That was expected: all four earlier readers of Dixon's version graded it the same. It stays, by the human's decision (CR-42).
- On the motif: Fa's last protected passage is the final line, "Don't touch it."; Fb calls the nickname "a real spine".
- Verbatim share: 96% of the cover is Dixon's words in his order (`process-log/stats.md`: 39,260 of 40,774 words). The cover is 40,634 words by `cover.py`; `stats.py` counts 40,774 (PLAYBOOK §Known gaps: each tool splits words differently).
- About 1,040 new words in 143 operations. The patch quotes 566 words of the source in 151 anchors, 1.4%.
- Sizes:
  - `tardy-boys.jabbic` (the full patch, the record): 132,008 bytes.
  - `tardy-boys.compact.jabbic` (format 0.6, for sharing): 23,286 bytes, 3,268 words. That is 10% of the built cover (`cover/tardy-boys-cover.md`, 232,133 bytes) and 18% of the full patch.
- Checks, all run after the last edit:
  - `jabbic.py check` on both files: "24 chapters rebuilt …; all match the output checksums".
  - Every chapter rebuilt to `/tmp` and compared byte for byte: none stale.
  - `records.py log 08-decision-log.md`: 47 records, 0 errors, 0 warnings. `records.py review 11-pass/review3.md`: 11 records, 0 errors.
  - `checkquotes.py` with `--ref` on the decision log, `review3.md` and the readers' notes: every quote of the human is found except the six from day 1 that drop the kickoff's bold markup. Three more quote cover text that day-1 rounds cut. All new quotes check.
  - `vocab.py check .`: 0 errors, 0 undeclared.
  - `rumdl check examples/tardy-boys`: no issues in 129 files. `just test`: ALL PASS, 7 suites.
- What no reader saw: CR-46 and CR-47 (eight small edits, about ten new words) went in after the read.

## 2. What changed in this pass

- **The human's answers** (CR-42 to CR-45, `By: human`):
  - T-1: Dixon's bomb hoax is back as he wrote it: Rocco's fruit stand, the Black Hand, the accents and the narrator's asides, kept as period text. Ch15 keeps one change, Chet's "Here come the Tardy boys!" (CR-13). Ch16 drops its seven hoax swaps and keeps Fenton's line about the hurry (CR-11).
    - `FINAL-PASS.md` read two ways here (§3), so the session asked the human, who chose "Dixon as written (Recommended)": CR-17's earlier dialect trims are undone too.
    - CR-17 and CR-33 are SUPERSEDED, and CR-3 is superseded in part.
    - Ch15 is now 1,943 words (`stats.py`).
  - H-1: "Hardy" stays in the body (CR-43). T-2: Joe's last line stays (CR-44). H-2 and H-3: this pass (CR-45).
- **Fixes from the final read** (`11-pass/review3.md`; CR-46 and CR-47, `By: LLM (delegated)`, quoting H-2):
  - Both readers:
    - Ch4: Collig also notifies "the railway police", the setup Ch23's explanation has lacked since round 1 added it (CR-35); round 2's readers flagged it too.
    - Ch18: "the rear tower" is "the new tower".
    - Ch19: "midday sunshine", since the afternoon papers are already out. CR-39 had made that clash.
    - Ch21: Mrs. Hardy's two lines are one paragraph. CR-29 had split them.
  - One reader: "dispiritedly"; "skillful", "defense", "offense"; Ch21's two water towers in two sentences.
- **Kept against the readers:**
  - The hoax (the human's decision).
  - The three tower searches, the Robinsons' relief offstage, the horn, the opening, Callie and Iola: Dixon's shape, and outside a clear-errors round.
  - Twenty smaller items, each with a reason in `review3.md` §3.
- **Not done:** no baseline re-read (the first run's stands), no informed read, no second compile pass.

## 3. The test of JABBIC 0.7's docs

### The first run's gaps (`REPORT.md` §2)

- **`just check` red in a parallel run:** fixed. CLAUDE.md now says each cover checks its own directory and "expects the global check to fail on the others' files"; PLAYBOOK's rules say the same.
- **`just save` against the kickoff:** fixed. CLAUDE.md: "A delegated cover in a parallel run never runs `just save`, jj or git."
- **Private notes template, `p.N` cites, the `checkquotes.py` crash:** fixed. `templates/notes.md` exists, cites are `¶N`, and `checkquotes.py` on the day-1 notes (which use `p.N`) checks 8 quotes without crashing.
- **Quotes of the human and of the cover:** fixed. `--ref FILE` checked the human's words against the snapshots, and the readers' quotes against the manuscript.
- **Private templates for maps, specs, the style sheet and the first-draft brief:** fixed. All five are in `process/templates/`. This pass didn't need them.
- **How to mark a `You:` line in delegate mode:** fixed in §Two modes ("A fully delegated cover"). Not exercised here.
- **literature-remix-process.md 4c:** fixed. It now reads "In human mode, only you set `ACCEPTED` or `REJECTED`".
- **The schema path in `templates/decision-log.md`:** fixed (`spec/DESIGN.md`).
- **Chapter headings:** fixed in step 7.
- **The `.jabbic` needed before step 9:** fixed. Step 9 says to run steps 10 and 11 first.
- **Two prompts or one:** fixed. Step 9 and the revision loop both use `templates/cold-read-prompt.md`; the informed read is optional.
- **The "(a cover of …)" title:** fixed. `cover.py --title`, and the template's comment says to use the bare title.
- **What `n` is in the cold-read IDs:** fixed. The template's comment says the round plus the reader's letter, and `records.py review` reads `FRFa-1` (25 records in Fa's notes, 21 in Fb's).
- **The compile pass's file name:** partly fixed. Step 8 names it `review0.md` and says the examples call it `review.md`. Neither says what a round after the last numbered one is called; this pass used `review3.md`.
- **`metrics.py` lecture and dead-zone sections dead on canon:** fixed. They now read paragraph ranges ("LB-01, book Ch1 7–9, … 358 words in the paragraphs, 339 survive").
- **`compile_low.py`'s heading and trailing blank line:** fixed. Its output now matches the committed `03-low-level.md` byte for byte, with the book's own title.
- **Building the source for the baseline read:** fixed (`cover.py --source`). Not exercised here.

Of the 17, 16 are fixed and one partly.

### New gaps

In the order this pass hit them.

- **`FINAL-PASS.md` T-1 pulls two ways.** It says "put Dixon's scene back as written, accent and all" and, two sentences later, "Restore only what CR-33 changed". The accents were cut by CR-17, before CR-33. This pass asked the human. The kickoff's T-1 should have said: "undo CR-33, and CR-17's dialect trims in the same scene."
  - Behind it is a gap in PLAYBOOK §Rules: "After a decision, grep for the object". A restore is the case it misses: one passage can carry a chain of CRs, and superseding the last one doesn't undo the earlier ones. It should say: before restoring the source, grep the log for every CR that touched the passage's chapter and paragraphs, and list them in the restore's CR.
- **CLAUDE.md: "Before step 0 it asks the human which mode the round runs in … unless the human has already said."** A final pass doesn't start at step 0, and the kickoff never says "delegate". This pass read H-2's "(a)", "fix only clear errors it finds", as the delegation for the fixes, and logged that reading in `process-log/log.md`. A kickoff for any later round should name the mode in words, and CLAUDE.md should say the rule applies to every kickoff, not only step 0.
- **Answers given in chat.** PLAYBOOK assumes the human answers on `You:` lines in a file ("Snapshot before acting"), and `checkquotes.py --ref` needs a file. The T-1 answer came through OpenCode's question tool. This pass wrote a verbatim transcript, `work/history/T-1-question.with-your-answer.2026-12-02.md`, before logging it. PLAYBOOK should say: an answer given in chat is transcribed, read-only, into `work/history/` before it becomes a CR.
- **Several `You` lines in one CR.** CR-42 quotes the human three times from three places. `templates/decision-log.md` shows one `You (where, date)` field; `records.py` accepts several. The template should say so.
- **Stale side files and specs.** When a later CR reverses a chapter's edits, `chNN.side.md` and `09-spec/chNN.md` go on describing edits that are gone. Nothing says whether to regenerate or annotate them. This pass added a dated note at the top of the four files touched. Step 7 should say which.
- **`metrics.py`'s "Beats, by tag" section** prints "402 beats …; 0 are on a spec's cut list" for this cover. Its specs predate `templates/chapter-spec.md`'s "## Cut from the book" section, so the count is empty, not zero. The tool should say when no spec has the section.
- **`FINAL-PASS.md` step 1 names no snapshot files.** It says "Snapshot … into `work/history/`" and gives no names. PLAYBOOK has two patterns, `KICKOFF.as-read.DATE.md` and `NAME.with-your-answers.DATE.md`; this pass used one of each, by analogy.

## 4. Tool bugs

- **None found that changed a result.** Every tool this pass ran worked on the first try: applyedits, addedit, anchors, jabbic (both forms), cover, checkquotes, records, vocab, habits, stats, metrics, wordlist, agentstats, compile_low.
- **The first run's tool bugs (`REPORT.md` §3):**
  - Fixed: `stats.py` counts STYLE and prints the *Alongside Night* note only for that book. `records.py review` reads `CP-A1-1` (8 records, 0 warnings, on `11-pass/act1.md`). `agentstats.py` files "Cold read final a" under "cold and informed reads".
  - Still open: `sidediff.py`'s mis-pairing is listed under PLAYBOOK §Known gaps.
- **Two `jabbic.py stats` lines look like they disagree.** The full file reports "1518 source paragraphs fingerprinted"; the compact one reports "1520 source paragraphs referenced". Both are right: Ch19 P32 and Ch23 P3 are each used twice, split around a new line. A reader comparing the two lines would think a paragraph went missing. The compact stats could say "1520 references to 1518 paragraphs".
- **A rule slip of this session's own:** one read-only `git diff --stat` ran by mistake, against `FINAL-PASS.md`'s "don't run jj or git". It changed nothing.

## 5. Cost and time

- Wall time: about 15 minutes, 09:52 to 10:05, one session, of which the cold read took about 6.
- Subagents: two cold readers, both `general` on Opus. The human answered one question in the session.
- API-price estimate from `agentstats.py` at 10:05, after the report was drafted: about $6 ($3 main session, $3 for the two readers; `process-log/agent-usage-final.md`). The run itself was on a subscription.
- The first run's figure, for comparison: about $46 and an hour, for steps 0 to 11.
