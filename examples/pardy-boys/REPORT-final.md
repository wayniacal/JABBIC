# Final pass: The Pardy Boys

A fresh session on 2026-12-02 ran `FINAL-PASS.md` (snapshotted as `work/history/FINAL-PASS.as-read.2026-12-02.md`) from JABBIC 0.7's docs. It applied the human's answers to `../hardy-questions.md`, then ran one cold read with two readers and fixed the clear errors they found. `REPORT.md` is the first run's report (2026-12-01) and stays as written.

## 1. The result

- Title: *The Pardy Boys* (`book.toml`: "The Pardy Boys (a cover of The Tower Treasure)").
- Length: 41,279 words in 24 chapters, 100% of the source's 41,337 by the same count (`stats.py`).
- Verbatim: 37,704 words, 91% of the cover, are Dixon's words in his order (`stats.py`, `process-log/stats.md`). By chapter, 72–100%, except Ch15 (57%), where the prank is rebuilt. The first run's figure was also 91%.
- Cold-read grades, from the unprimed prompt with two subagent readers a round and the same prompt every round:
  - Round 1, the first full draft: 6 and 6.
  - Round 2: 6 and 6.
  - Round 3: 7 and 7.
  - The final read, this pass: **7 and 7.** These are the published grades (H-2).
  - The baseline, the original book under the same prompt: 5 and 5.
- The final readers' verdict lines:
  - A (7): "This is a finished book … the mystery's logic is tighter than the genre usually bothers with." To reach 8: a reasoned route to the water tower, and one active thread for the boys while their father is away.
  - B (7): "Yes, this is a finished book … Its own idea, that the Hardys are the town's party boys and that every party in the book is promised, postponed and finally thrown, gives it a spine and an ending most books in its genre lack." To reach 8: make the dust the thing that sends the boys looking elsewhere.
- The patch, in two forms:
  - Full: `pardy-boys.jabbic`, 147,796 bytes, 235 operations. Its anchors quote 718 source words, 1.7% of the book (the first run: 162,727 bytes, 457 operations, 927 words, 2.3%; the rename's swaps made the difference).
  - Compact: `pardy-boys.compact.jabbic`, 37,097 bytes (format 0.6), 16% of the built cover's 234,686 bytes.
- Checks, all run at the end:
  - `jabbic.py check` on both files: "24 chapters rebuilt …; all match the output checksums".
  - Every chapter rebuilt to `/tmp` matches its `10-draft/chNN.md` byte for byte. `anchors.py rewrite`: 0 operations to rewrite, 0 problems.
  - `records.py log`: 54 records, 0 errors, 1 warning (CR-46, see §4). `records.py review` on `11-pass/review4.md` and both readers' notes: 0 errors.
  - `checkquotes.py`: every quote of the human in CR-47 to CR-54 matches the snapshotted answers; every quote of the cover in `review4.md` and the readers' notes matches the manuscript.
  - `vocab.py check`: 0 errors, 0 undeclared terms. `rumdl check` on this directory: clean. `just check` in `~/src/JABBIC`: passes.
  - `stats.py`, `metrics.py`, `habits.py` and `wordlist.py` regenerated into `process-log/`.
- To read it: `python3 -I ~/src/JABBIC/tools/cover.py . pardy-boys.jabbic /tmp/pardy-boys.md --titles --title "The Pardy Boys"`.

## 2. What changed in this pass

- H-1, CR-47: the family is Hardy in the body again.
  - CR-6's 229 one-word swaps left the edit scripts. Fifteen other operations had "Pardy" in an anchor or in new text, and say "Hardy" now; Ch11's title is "Mr. Hardy Investigates" again.
  - The proof: after the change, each of the 24 rebuilt chapters equalled its old text with "Pardy" replaced by "Hardy", byte for byte.
  - The parody name had nowhere left to live, so CR-52 (mine) makes it the school's nickname. Ch1's party-animal sentence ends "At school they had long since been nicknamed the Pardy boys." In Ch24, Jerry's toast (Dixon's line) says "We have the Pardy boys to thank for this spread," as tardy-boys' toast does. Nowhere else.
- P-1, CR-50 and CR-53: Ch19 no longer searches the towers in full.
  - Kept: Fenton's talk with the boys and the dust.
  - The town's ridicule gets back Dixon's text that an earlier round cut (Riley's run-up, the rumour making Fenton ridiculous, Frank's "far-distant future").
  - New, about 230 words: the gang faces down two loafers repeating Riley's joke and volunteers for the next search. Chet: "And I'll bring the sandwiches … Somebody has to think of these things."
  - The search itself is one paragraph built from five of Dixon's.
  - Reader A still lists the three searches (severity 2) and now wants Ch18 folded into Ch17. Reader B no longer raises them. Both readers put a line of the new Ch19 among the passages to protect.
- P-2, CR-51: CR-21 and CR-12 stand as they were. Nothing changed.
- H-2 and H-3 (CR-48, CR-49) define this pass.
- The cold read's clear errors (CR-54, `11-pass/review4.md`):
  - Ch24: Mrs. Robinson thanked Callie for the coffee Frank bought in Ch13.
  - Ch21: Joe asked "What railroad is this, anyway?" on a ride Frank planned to see that railroad.
  - Ch24: both readers stumbled on the sentence about why the lanterns waited.
  - Everything else is kept, with a reason per finding: structure (the waiting in Ch11–13, the water tower, where the two readers ask for opposite fixes), Dixon's own text, or one reader's taste. These three fixes were applied after the read, so no reader has seen them. Each is a sentence or less.
- The decision log: 54 CRs. CR-47 to CR-51 are the human's (`By: human`); CR-6, CR-22 and CR-46 are SUPERSEDED, CR-34 in part.

## 3. The test of JABBIC 0.7's docs

### The first run's gaps (`REPORT.md` §2)

1. Notes citing pages the canon doesn't have: fixed. PLAYBOOK step 1 now says "beats `NN.k` with `¶N` cites", `templates/notes.md` exists, and `checkquotes.py` reads a `p.5` cite against canon without crashing.
2. Templates only in the private workspace: fixed. `process/templates/` now holds the notes, maps, chapter spec, threads, book style, side file, first drafter, review, decision log, brief and both read prompts, and the playbook's steps point to them and to these examples.
3. A delegate form for the brief: fixed (`templates/00-brief.md` line 5, "`> **Decided (LLM, delegated):**`").
4. The `You` line in delegate mode, and the wrong DESIGN path: fixed (`templates/decision-log.md`: "quotes the delegation … the same words on every CR"; "`~/src/JABBIC/spec/DESIGN.md` §Records").
5. Two contradictory fresh-read instructions: fixed. Step 9 now defers to §The revision loop and `templates/cold-read-prompt.md`; `templates/informed-read-prompt.md` exists and is marked optional.
6. The cold reader's title line: fixed. `cover.py --title`, and step 9 says when to add `--titles`.
7. The seam detector before the first export: fixed (step 9, "Build the manuscript first", and loop step 1).
8. Side files and the linter's rule: fixed (`templates/side-file.md`; PLAYBOOK step 7 states the `ID ·` rule).
9. The first-drafting prompt, and who drafts the model chapter: fixed (`templates/drafter-first.md`; "The coordinator drafts the model chapter").
10. Step 3 in delegate mode: fixed ("Steps 3 and 4 merge").
11. `just check` linting the book's own files: fixed (PLAYBOOK "`just check` after every step", CLAUDE.md's parallel-run rule). It caught two slips of mine this time (§4 item 4).
12. The kickoff changing mid-run: fixed (§Two modes, "Snapshot the kickoff … check every quote of the human against the live file"). I snapshotted `FINAL-PASS.md` and the answered questions first, and both were unchanged at the end.
13. Which measure the verbatim floor uses: fixed (step 0: "Measure it with `stats.py`").

All thirteen are fixed. Two tool problems from the first run's §3 are documented but not fixed: `sidediff.py`'s mis-pairing (Known gaps) and `habits.py` reading short renamed lines as new (step 10). The second no longer affects this cover, since the rename is gone.

### New places the docs left me guessing

1. What happens to a CR that's superseded only in part.
   - `FINAL-PASS.md` step 2: "mark any CR they supersede as SUPERSEDED". `spec/DESIGN.md` §Records allows "Supersedes: CR-n (in part: what)" but never says whether the older CR's status changes.
   - CR-6 was mostly form (length, chapters, tense) and partly the name. I marked it SUPERSEDED and restated its form in CR-47. CR-34 (in part, Ch19's compression) I left ACCEPTED. I first did CR-22 the other way, then made it match CR-6.
   - It should say: "Superseded in part: the old CR stays ACCEPTED and gains 'Superseded by: CR-n (in part: what)'. Superseded whole: SUPERSEDED, and the new CR restates whatever of the old one still holds."
2. A held CR that the human then answers.
   - CR-46 was OPEN, held for the human. Their answer came as a new CR (CR-50), as `FINAL-PASS.md` asked. `records.py log` now warns that CR-46 is "decided" with no `You` line, and the lifecycle ("PROPOSED or OPEN, then ACCEPTED or REJECTED") has no path from OPEN to SUPERSEDED.
   - It should say, in DESIGN §Records: "A held (OPEN) CR the human answers is SUPERSEDED by the CR that records their answer, and needs no `You` line of its own." `records.py` should skip the warning for such a CR.
3. Which words a delegated CR quotes when the delegation arrives as an answer.
   - `templates/decision-log.md`: "quotes the delegation (or the human's idea it carries out) in its `You` field, the same words on every CR".
   - Here the delegation is H-2's answer, "(a)", which means nothing without the option it picks. I quoted "(a)" and named the option's words in the `Why / source` line.
   - It should say: "When the human delegates by picking an option, the `You` line quotes their answer, and the `Why / source` line quotes the option they picked."
4. A log that mixes human and delegated decisions.
   - The template's first paragraph describes a log that is all human mode or all delegate mode. This one is both: CR-47 to CR-51 are the human's, CR-52 to CR-54 are mine. I added a paragraph to the log's head and used `By: human`, which DESIGN allows ("By: LLM | human | reader") but no template or example shows.
   - It should say, in the template: "A round can hold both: the human's answers (`By: human`) and the CRs the LLM decides under a delegation given in the same answers (`By: LLM (delegated)`)."
5. A decision that reverses a global swap.
   - Nothing in PLAYBOOK covers undoing a change made by a script across every chapter. "After a decision, grep for the object" helps you find the uses; it doesn't tell you how to prove the reversal is clean.
   - What worked: change the text inside each operation (never the comments), drop the swaps that become identities, then check that every rebuilt chapter equals its old build with the one word replaced. It should be a paragraph in PLAYBOOK step 7, beside the rename advice, or in `lessons.md`.
6. What "titles" meant in the human's answer.
   - H-1's option (a): "The parody name stays in titles and nicknames." The book's title, or the chapter titles too? Ch11 was "Mr. Pardy Investigates".
   - The option also said "as Tardy and Bardy do", and both siblings' Ch11 is "Mr. Hardy Investigates", so I followed them (CR-47). This is a questions-file wording issue, not a docs one, but PLAYBOOK's "Answer questions as questions" covers only the human's questions. It could add: "If an answer's words could mean two things, take the reading the option's own example supports, and say so in the CR."
7. The cold-read template's comment.
   - "replace DIR, TITLE, N, W and n, and delete this comment". Deleting the 7-line comment leaves a blank first line; I removed it.
   - The template now gives each reader a letter (FR3a), where read 3's prompt used one prefix for both readers (FR3). That's the only word of the prompt that differs from read 3, apart from the folder and the length. It's harmless here, but "Keep the prompt identical between rounds" should name the ID as one of the allowed changes.
8. The final pass itself.
   - PLAYBOOK §When to stop ends at "Then step 12". It has no shape for what this pass was: the human answers the held items, one read checks the result, and only clear errors are fixed. `FINAL-PASS.md` supplied it.
   - If this happens on every delegated cover, §Two modes could name it: "After a delegated cover, the held items go to the human in one questions file. Their answers are human CRs; then one cold read with two readers, clear errors only, and its grades are the published ones."

## 4. Tool bugs

1. `records.py log` warns on a held CR that a human CR supersedes (§3 item 2). The warning is harmless, but it never clears.
2. `jabbic.py stats` and `stats.py` count each operation under its first reason tag only. Ch1's nickname edit is tagged "SPEC … ; FIX … ; STYLE: H-1", so the two nickname edits show as "STYLE 1".
3. `stats.py -o FILE` also prints the whole report to stdout. The docstring and PLAYBOOK suggest it writes only the file.
4. My own slip, a second time: scripted inserts into the decision log left a blank line between two CR bullets (rumdl MD076). `rumdl check` caught it both times. It could be prevented if `records.py log` flagged blank lines between CRs, or if the template said "append CRs with no blank line before them".
5. Not a bug: `checkquotes.py` reports the readers' proposed wording (for example "Is this it?") as missing quotes. Those are fix suggestions, not quotes of the book. The `--ref` flag handled everything that was a real quote.

## 5. Cost and time

- Time: 09:52 to 10:10 on 2026-12-02, about twenty minutes of wall-clock time. About six of those minutes were the two readers working in parallel.
- Subagents: 2, both Opus, both cold readers.
- Tokens and price, from `process-log/agent-usage-final.md` (`agentstats.py ses_dc9d48ea1ffe`, run before this report's last edits): about 13.3M tokens read or written, about $8 at API list prices: $4 for the main session and $3 for the two readers (the totals are rounded separately). The subscription records $0.
- The first run, for comparison: 41 subagents, about $83, about an hour and three quarters.
