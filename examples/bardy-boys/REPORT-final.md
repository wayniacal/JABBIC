# The Bardy Boys: report on the final pass

Made 2026-12-02 in one fresh session, from `FINAL-PASS.md` and JABBIC 0.7's docs, after the human answered `../hardy-questions.md`. The first run's report is `REPORT.md`. The working log is `process-log/log.md` §Final pass.

## 1. The result

- Grades, from one cold read by two readers (the same unprimed prompt as rounds 1 and 2, diffed): 6 and 6. These are the published grades (CR-42). The cover has now read 6 and 6 three times; Dixon's original read 6 and 5 under the same prompt.
- Reader a's verdict: "Yes, this is a finished book. The plot is complete and it closes. The ballad device is threaded from the first chapter to the last page, and it earns the climax instead of decorating it."
- Reader b's verdict: "This is a finished book. It reads clean from first page to last, the plot holds, and the song-making that sets the Bardy boys apart is woven through every act rather than pasted on."
- Neither reader found a severity 3. Their paths to a 7 are both Dixon's structure: a would cut the hayfield and the horn prank and show the father's chase; b would fold the three tower searches into one and let Frank explain the water tower.
- Verbatim share (`stats.py`): 39,062 of 41,472 words, 94% of the cover is Dixon's text word for word and in order. 95% of the book's words survive (`metrics.py`). The cover is 41,356 words by `cover.py`'s count. 178 edit operations, about 2,100 new words. TONE problems flagged in the reading notes: 41% gone, up from 38%.
- Sizes: the full `bardy-boys.jabbic` is 141,188 bytes. The compact `bardy-boys.compact.jabbic` is 27,802 bytes (12,713 gzipped), 12% of the 235,664-byte cover it builds. Both quote 561 words of the source in 147 anchors, 1.4% of it.
- Checks, all run after the last change:
  - `jabbic.py check . bardy-boys.jabbic`: "24 chapters rebuilt from bardy-boys.jabbic; all match the output checksums".
  - `jabbic.py check . bardy-boys.compact.jabbic`: the same, for the compact file.
  - All 24 chapters rebuild byte for byte from their scripts (rebuilt to a temp directory and compared).
  - `anchors.py rewrite .`: 0 rewritten, 0 problems. `vocab.py check .`: 0 errors, 0 undeclared.
  - `records.py`: the decision log 46 records, `11-pass/review3.md` 12, each reader's notes 20, all 0 errors.
  - `checkquotes.py` on the new files: every quote found in the source, the cover, the readers' notes or the answered questions, except three in old CRs (CR-31 quotes CR-12's own words; CR-35 quotes two lines it changed).
  - `just test`: ALL PASS, 7 suites. `just check`: passes for the whole repo. `rumdl check examples/bardy-boys`: clean.
- What no reader saw: CR-45's five fixes (about 15 words) came after the read. The heading fix (CR-44) came before it.

## 2. What changed in this pass

- The human's answers became CR-41 to CR-43, marked `By: human` and quoting the `You:` lines word for word. H-1's answer needed no text change: the built chapters say "Hardy" 282 times, and "Bardy" appears only in the title, Ch1's naming sentence, dialogue (Ch4, Ch7, Ch21, Ch23) and the town's jingle (Ch19). CR-41 supersedes CR-5 in part, since the family name is now the human's decision and covers publishing. B-1 was left blank, which accepts the lean: nothing else is held.
- CR-44: every script dropped the canon's chapter heading paragraph (P1). Under `cover.py --titles`, which `FINAL-PASS.md` asks for, every chapter printed its title twice; a round-2 reader had flagged it and CR-40 held it as a tool limit. Each chapter lost exactly that one line, checked by diff against a snapshot (`work/history/edits-before-final.2026-12-02/`).
- CR-45, the clear errors the two readers found (`11-pass/review3.md` §1):
  - Rocco's last broken-English line, "The bomb, it goes tick-tock", which CR-14 should have caught, is now "The bomb goes tick-tock," (Ch15; both readers).
  - The boys now reach "the Junction" by name in Ch21, so Ch23's "down at the Junction" refers to something (Dixon's slip; both readers).
  - One clause says how the confession reached the papers: "for the hospital had given out the news" (Ch19; both readers).
  - Three typos in Dixon's text: "clambered" (Ch6), "dispiritedly" (Ch20), and Fenton's question in Ch19 now ends in a question mark.
- CR-46 kept the rest against the readers: the opening, the hayfield and the horn prank (trimmed already), the father's offstage chase, the three searches, Frank's promise, the $900 debtor, and who speaks at the climax. Each is restructuring or new material, which H-2 ruled out, or the readers asked for opposite things.
- The readers shared 9 topics among their 40 findings, and 3 topics between their top-ten lists (the offstage chase, the horn prank, the $900).

## 3. The test of JABBIC 0.7's docs

### The first run's gaps (`REPORT.md` §2)

- `just check` under OpenCode: fixed. CLAUDE.md now says it inline ("under OpenCode no hook runs, so run it yourself after every step"), and PLAYBOOK §Rules says a book in `examples/` is under it, built chapters and the cover included. I ran it at every step.
- The notes template: fixed. `templates/notes.md` cites `¶N`. Not exercised in this pass.
- Which cold-read prompt, and whether the informed read is required: fixed. Step 9 points to `templates/cold-read-prompt.md` and calls the informed read optional.
- Step 9 needing a `.jabbic` before step 11, and the remix title: fixed. Step 9 says "Build the manuscript first" with step 11's commands, and `cover.py --title` sets the bare title. Used.
- No command for the baseline: fixed (`cover.py --source`, with the advice to run it in round 1). Not exercised.
- How a fully delegated cover answers `You:` lines: fixed (§Two modes, "A fully delegated cover").
- Who answers `You:` lines under delegation: fixed ("Only the coordinator answers `You:` lines").
- The first-draft drafter's brief outside the repo: fixed (`templates/drafter-first.md`). Not exercised.
- When the second compile pass runs: fixed ("the second time after the first pass's fixes are applied, and before the first cold read").
- The second reader's ID prefix: fixed. The docs use FR1a and FR1b, and `records.py` reads them; it read `FRFa-` and `FRFb-` too.
- `checkquotes.py` reading only chapter files: fixed (`--ref FILE`). Used on every file this pass wrote.
- The decision-log template's wrong schema path: fixed.
- No scale for the maps: fixed (`templates/maps.md` §Scale). Not exercised.
- TOML literal strings and apostrophes: fixed (step 10 shows the double-quoted form).

All 14 are fixed. Five weren't exercised in this pass, which ran no drafting, notes or maps.

### New gaps, most important first

- PLAYBOOK step 9: "Add `--titles` when the cover keeps the source's chapter titles." Step 7 now says to leave P1 out of every script, but nothing says a cover made before 0.7 still has P1 in all of them, so `--titles` prints every heading twice. `FINAL-PASS.md` step 4 asks for `--titles` without a word on it. I only caught it by looking at the built manuscript before the read. Step 9 should say: "With `--titles`, the scripts must leave P1 out (step 7). A cover scripted before 0.7 keeps it: replace each `P1` line with a comment, rebuild, and check by diff that each chapter lost only its heading." `cover.py` could also warn when a chapter's first paragraph repeats its title.
- PLAYBOOK §Two modes: "Every decision is still a CR in `08-decision-log.md`, quoting the human's delegating words". Here the delegating words are "(a)". A CR whose `You` field reads "(a)" says nothing on its own. I quoted "(a)" and gave the option's text in the `Why / source` line. The rule should say: "When the human answers with an option letter, quote the letter, and give the option's text in `Why / source`."
- `FINAL-PASS.md` step 2: "mark any CR they supersede as SUPERSEDED". H-1's answer confirms what a delegated CR (CR-5) already decided, and covers only one clause of it. Neither the playbook nor `spec/DESIGN.md` §Records says whether a human answer that confirms an LLM decision supersedes it. I used "Supersedes: CR-5 (in part: the family name)" and left CR-5 ACCEPTED, since its other clauses stand. DESIGN §Records should say: "A human decision that confirms a delegated CR supersedes it in part, so the log shows whose decision it now is; the older CR stays ACCEPTED unless all of it is replaced."
- `templates/decision-log.md` and the verbs: the human's H-2 and H-3 are decisions about the process (what the pass does, who runs it), not changes to the cover, and no verb fits them. I used FIX for H-2 and KEEP for H-3. The template should say where process decisions go, either as CRs with a named verb or in `process-log/log.md` only.
- `FINAL-PASS.md` step 7, "the final grades and verdict lines". The cold-read prompt asks for a verdict paragraph, not a line. Each reader also ended its reply to me with a one-line verdict, and I first quoted those lines in `review3.md`. `checkquotes.py` caught it: those words aren't in the notes. The report template, or the playbook's revision loop step 2, should say: "Quote verdicts from the snapshotted notes, never from a subagent's reply."
- `templates/cold-read-prompt.md`: "Copy it into DIR/prompt.md … and delete this comment". The file begins with `<!-- rumdl-disable MD041 -->` on its own line, above the comment. It isn't clear whether that line goes too. I deleted it, since the prompt sits in `/tmp` where nothing lints it. The comment should say "delete the first eight lines".
- PLAYBOOK §The revision loop 3, "the overlap of the two top-ten lists". It doesn't say what counts as overlap when two readers name the same problem with different fixes or in different chapters (reader a's FRFa-8 and FRFa-10 against reader b's FRFb-7, all about the father's offstage chase). I counted topics. One line would settle it: "Count a topic as shared when both readers name the same problem, whatever fix they suggest."
- PLAYBOOK §Commands: "`tools/agentstats.py ROOT_SESSION_PREFIX`". Nothing says how a session finds its own ID. I looked up the parent of one of my subagents in OpenCode's database. It should say: "The root session's ID is the `parent_id` of any subagent it launched", or `agentstats.py` could list recent root sessions.
- PLAYBOOK §Rules: "Verify every quote with `checkquotes.py`". The decision log quotes several sources across runs (KICKOFF, the answered questions, PLAYBOOK, the cover), and every check has to pass all of them as `--ref`, or old quotes show as missing. The rule could list the references a log's quotes need.

## 4. Tool bugs

- `habits.py`, partly fixed: the ledger no longer counts verse as narration (contractions in new narration fell from 73 per 10,000 words in the first run to 0.0), but the seam list still ranks song stanzas as new paragraphs: 6 of its top 30 are stanzas.
- `stats.py -o FILE` writes the file and also prints all of it to the terminal.
- Four word counts for one cover: `cover.py` 41,356, `stats.py` 41,472; and for the book, `MANIFEST.txt` 41,163 and `stats.py`/`metrics.py` 41,337. The playbook's Known gaps lists the book's counts, not the cover's.
- `sidediff.py`'s mis-pairing is still open (Known gaps). This pass made no side files.
- Fixed in 0.7 and checked here: `checkquotes.py` with a `p.N` cite on canon (no crash); `compile_low.py` (the title from `book.toml`, 6 problems under OTHER instead of 169, no trailing blank line, output identical to the committed `03-low-level.md`); `records.py` with lowercase reader letters; `stats.py`'s *Alongside Night* note and its count of delegated answers (155); `agentstats.py`'s task labels (the two readers are filed under "cold and informed reads").

## 5. Cost and time

- Subagents: 2, the cold readers (general, Opus 5.5). None spawned its own.
- Tokens and price (`process-log/agent-usage-final.md`, `agentstats.py`): about $6 at API list prices, half in this session and half in the two readers ($1.81 and $1.43). The first run cost about $56.
- Time: about 20 minutes, 09:53 to about 10:12. The two readers ran in parallel, 09:55 to 10:02.
