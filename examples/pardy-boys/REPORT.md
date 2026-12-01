# Report: The Pardy Boys

A JABBIC cover of *The Tower Treasure* (Franklin W. Dixon, 1927), made 2026-12-01 in delegate mode, steps 0 to 11. Step 12 (the human reads it) is the human's.

## 1. The result

- **Title:** *The Pardy Boys* (book.toml: "The Pardy Boys (a cover of The Tower Treasure)").
- **Length:** 41,200 words in 24 chapters (the source: 41,337 by the same count, 100%).
- **Verbatim source text:** 37,332 words, **91% of the cover**, Dixon's words in his order (`stats.py`, `process-log/stats.md`). By chapter, 71–98%, except Ch15, where the prank was rebuilt (56%). The brief's floor was 70% (B6).
- **The patch:** `pardy-boys.jabbic`, 457 operations; it quotes 927 source words (2.3%) in anchors of 8 words or fewer.
- **What changed:**
  - The family is Pardy throughout.
  - Frank and Joe are Bayport's party animals, and every adventure is a party: Chet's barn party and the chase with the lanterns, the Willow Grove picnic and the roadster's parade, the chief's surprise testimonial that makes him miss the train, the housewarming on the poor street, the search party, the surprise in the library, and the last party at Tower Mansion with the band on the lawn.
  - The arrest is played straight. The boys take off their paper hats and swear the Robinsons a party, and the book pays the vow at the end.
  - The ethnic comedy is gone: Rocco, the "Black Hand", the accent notes, "wild Indians", "pretty white".
  - The mystery now plants Jackley's railroad in Ch14, and the boys go looking on his ground on purpose.
- **Cold-read grades** (unprimed prompt, two subagent readers a round, the same prompt every round):

  | Read | What was read | Reader A | Reader B |
  |---|---|---|---|
  | 1 | the first full draft | 6 | 6 |
  | 2 | after review 1 | 6 | 6 |
  | 3 | after review 2 | **7** | **7** |
  | Baseline | the original book, same prompt | 5 | 5 |

  Review 3, a small round of shared slips, was applied after read 3 and not re-read.
- **The readers' verdicts, one line each:**
  - Read 3, A (7): "a sound, warm juvenile mystery in the 1920s boys'-series manner … for anyone who likes the old style with a kinder heart."
  - Read 3, B (7): "a finished book. It needs a tightening pass, not a rewrite … The party layer gives the book what its plot alone lacks."
  - Read 2, A (6): the party idea "gives the story a heart and an ending the plain mystery never had."
  - Read 2, B (6): the party thread "is the best-built thing in the book."
  - Read 1, A (6): "nearly finished … the party thread … gives it a warmth and identity the bare mystery wouldn't have."
  - Read 1, B (6): "a finished, coherent draft … not ready to publish. The boys find the treasure by luck."
  - Baselines (5 and 5): the original "isn't ready for today's readers"; Ch15's ethnic caricature is its one severity 3, and the boys "stumble onto the solution by luck."
- **Check:** `python3 -I ~/src/JABBIC/tools/jabbic.py check . pardy-boys.jabbic` passes: "24 chapters rebuilt from pardy-boys.jabbic; all match the output checksums". `just check` in `~/src/JABBIC` passes. `records.py`: the decision log has 46 records and 0 errors, and every review file has 0 errors.
- **To read it:** `python3 -I ~/src/JABBIC/tools/cover.py . pardy-boys.jabbic /tmp/pardy-boys.md --titles`. I kept no built copy of the whole book in the repo.

## 2. Where the docs failed me

Each entry gives the line, what went wrong, and what it should say.

1. **Notes cite pages the canon doesn't have.**
   - PLAYBOOK step 1: "beats `NN.k` with page or paragraph cites".
   - The notes template (`~/src/lit-remix/alongside-night/work/notes/_TEMPLATE.md`) says "Page numbers come from `work/source/chNN.txt`". `checkquotes.py`, `compile_low.py` and `metrics.py` all parse `p.N`. Ingested canon has no pages, and `checkquotes.py` crashes on a `p.N` cite against it (§3.1).
   - **Should say:** "Ingested canon has no pages. Cite paragraphs as `p.~N` (N as `applyedits.py --list` numbers them): the tools accept that form, and `checkquotes.py` won't treat it as a page." Better still, ship a notes template in `process/templates/` that says so.
2. **Every format template is in a private, copyrighted workspace.**
   - PLAYBOOK step 1 points at "`~/src/lit-remix/alongside-night/work/notes/_TEMPLATE.md`".
   - Step 2: "**Template:** the *Alongside Night* files".
   - Step 6: "**Template:** `~/src/lit-remix/alongside-night/09-spec/`".
   - Step 7: "**Drafter's brief:** `~/src/lit-remix/alongside-night/10-draft/_drafter-brief.md`".
   - A fresh agent has to read a copyrighted book's working files to learn the notes, maps, specs, `_style.md`, `_threads.md`, side-file and drafter-brief formats. I told every subagent "for structure only, copy none of its text". I wrote this book's own `work/notes/_TEMPLATE.md`, `09-spec/README.md` (with a spec template) and `10-draft/_drafter-brief.md`.
   - **Should say:** a template per artifact in `process/templates/`. `templates/` holds only the brief, decision log, review, cold-read and drafter (revision) prompts.
3. **The brief template has no delegate form.**
   - `templates/00-brief.md`: "Answer on the `> **You:**` lines … The LLM drafts suggestions under each heading."
   - In delegate mode there is no human to answer. I used `> **Decided (LLM, delegated):**`.
   - **Should say:** "In delegate mode, the LLM answers on `> **Decided (LLM, delegated):**` lines and logs each section as a CR."
4. **The decision log's `You` line in delegate mode.**
   - `templates/decision-log.md`: "You (where, date): \"the human's words, exactly as written\"". `records.py` requires it on every ACCEPTED CR.
   - PLAYBOOK §Two modes says to quote "the human's delegating words", but not that every CR repeats the same quote. Mine do, 46 times.
   - **Should say:** "In delegate mode, the `You` line quotes the delegation (or the human's idea) on every CR."
   - The same template points to "`~/src/JABBIC/DESIGN.md` §Records". That file doesn't exist; the schema is in `spec/DESIGN.md`.
5. **Two contradictory fresh-read instructions.**
   - PLAYBOOK step 9: "paste a prompt from `~/src/lit-remix/alongside-night/cover/fresh-read-prompts.md` … the **cold** prompt … the **informed** prompt … **Run both.**"
   - §The revision loop: "`prompt.md`, from `templates/cold-read-prompt.md`".
   - There's no informed-prompt template in the repo, and the step 9 file is private. I followed the kickoff and the loop: cold prompt only, two readers.
   - **Should say:** one source of truth for step 9 and the loop, in `templates/`, plus an informed-prompt template if the informed read is still wanted.
6. **The cold reader's title line.**
   - Loop step 1: "`manuscript.md`, from `cover.py`, with the title line set to the book's title."
   - `cover.py` writes `book.toml`'s title. Here that's "The Pardy Boys (a cover of The Tower Treasure)", which tells a cold reader it's a remix. The playbook doesn't say how to set the line. I replaced it with `sed`.
   - **Should say:** "`cover.py` writes `book.toml`'s title; replace line 1 with the bare title (or give `cover.py` a `--title`)."
   - Also: "Working titles from the specs are left out unless `--titles`." It never says when to use `--titles`. A cover that keeps the source's chapter titles needs it.
7. **The seam detector needs a cover file, and the loop doesn't say where one comes from before the first export.**
   - Loop step 1: "Run the seam detector first (step 10)."
   - `habits.py --cover FILE` needs a built cover, which needs a `.jabbic`, which is step 11. Step 10 also needs `vocab.toml` first.
   - **Should say:** "Before each read: write or update `BOOK/vocab.toml`, export a draft `.jabbic` outside the repo, build the cover from it, then run `habits.py`."
8. **Side files have no template, and the linter's rule surprised me.**
   - PLAYBOOK step 7: "write `chNN.side.md` with the borderline lines and questions for the human."
   - No template exists. `records.py review` demands a `You:` line under any bold ID head, including a bold `PD-` edit, which I hit on the model chapter.
   - **Should say:** a side-file template, and "a bold `ID ·` head is a review item and needs one `You:` line".
9. **No initial-drafting prompt.**
   - `templates/drafter-prompt.md` is "The brief for one revision-round drafter". Step 7's first drafting has only the private brief (entry 2).
   - Also: "one model chapter first, then subagents" doesn't say who drafts the model chapter in delegate mode. I did.
10. **Step 3 in delegate mode.**
    - "Step 3: Tiered review (the human). Reads about 300 lines".
    - §Two modes doesn't say whether the LLM does step 3 or skips it under delegation. I did it and wrote the answers into `08-r1-pass.md`.
    - **Should say:** "In delegate mode, steps 3 and 4 merge: the LLM's review is the r1 pass."
11. **`just check` lints the book's own documents.**
    - CLAUDE.md: "After every edit, `just check` must pass." The playbook never says that a book directory under `examples/` is inside that check.
    - It failed twice on markdown nits in my files. One came from a trailing blank line that `compile_low.py` itself writes (§3.2). The other was blank lines from my scripted inserts into the decision log.
    - With three covers being made in parallel, one cover's nit fails the check for all three, and the kickoff forbids fixing a sibling's file.
    - **Should say:** "`just check` covers `examples/*`; run `rumdl check` on every file you write before handing back, and expect to see other books' failures."
12. **The kickoff changed during the run.**
    - KICKOFF.md line 7 read "cover the first hardy boys book three ways, the PARDY BOYS …" when I started. By the decision round it read "… book as the PARDY BOYS …".
    - My CRs quoted the old wording until a hand check against the file caught it.
    - "Snapshot before acting" covers files the human hands back, not a kickoff edited mid-run.
    - **Should say:** "Snapshot the kickoff read-only before step 0, and check every quote of the human against the live file before the report."
13. **The 70% verbatim floor and `stats.py`'s measure.**
    - B6's guide: "1–3 means recycling the source text through edit scripts". It gives no number, and no tool says which measure to set a target against.
    - `stats.py` (sidediff, the source's words in order) and `metrics.py` (words inside 5-word runs) measure it differently. They agree on the whole book here (91%) but can differ by chapter.
    - **Should say:** which measure the brief's floor uses.

## 3. Tool bugs and workarounds

1. **`checkquotes.py` crashes on canon.** It raises `TypeError` at `abs(cited - pg)` when a line cites one `p.N` and the source has no page markers, so `pg` is None. Workaround: cite `p.~N`.
2. **`compile_low.py` assumes the other book.**
   - Its header is hard-coded: "# Alongside Night — LOW-level inventory". This book's `03-low-level.md` says so (left as generated).
   - It ends its output with a blank line, which fails `just check` (MD012). Workaround: pipe the output through a strip of trailing newlines when regenerating.
3. **`checkquotes.py` checks only against the source.** Review files quote the *built draft*: the compile-pass items, the cold-read findings and the r-applied reports. Nothing checks those quotes. Drafters checked by hand or with throwaway scripts.
4. **`habits.py` counts Dixon's short lines as new text.** Short paragraphs touched by one rename ("Mr. Pardy nodded.") fall below the 5-word run, so they're classified "new". That inflated "nod" and "head-shake" in new text from about 1.5 to 15–29 per 10,000 words. I fixed three real ones; the rest were Dixon's.
5. **`stats.py` gets the tags wrong.**
   - It has no STYLE tag, so the 230 rename swaps count as "OTHER". `jabbic.py stats` knows STYLE.
   - Its note "Ch1 was scripted before tags existed" is about the other book.
6. **`agentstats.py` labels by the other book's titles.** Its kind regexes are *Alongside Night*'s subagent titles, so 24 of my 41 subagents (maps, cold reads, compile pass, revision drafters) are filed as "web research". None did web research.
7. **`metrics.py` needs printed pages.** Its dead-zone and lecture tables read "Ch6 p.53–62". Paragraph ranges match nothing, so those sections are empty for ingested canon.
8. **`vocab.py check` false alarm.** It reads "STR1" (a beat-tag count in `06`'s table) as an undeclared ID prefix.
9. **`sidediff.py` mis-pairs short renamed paragraphs.** "Mr. Pardy whistled." comes out as a long CHANGE from neighbouring text. Several drafters noted it in their side files.
10. **A name with a no-break space.** The canon's "Mr. Hardy" has a no-break space, so a plain `sed` on the Ch11 title missed it. Fixed in Python. Not a bug, but worth a line in CLAUDE.md's gotchas next to the `\u00a0` note.
11. **My own error, not the docs':** my step 1 prompt said "file line L is paragraph L-1". The canon puts a blank line between paragraphs. All eight readers caught it and used `--list` numbers.

## 4. Decisions held for the human

- **CR-46 / H-1 (`11-pass/review3.md` §3): merge the three tower searches, or not.**
  - Both readers of every round, and both baseline readers of the original, name Ch17–20 as the sag: the towers are searched three times while the reader, and the father, already have the answer.
  - Options:
    - (a) keep the source's 24 chapters and shape, as now;
    - (b) merge Ch17–19 into two chapters, which breaks B5 and cuts about 1,500 of Dixon's words;
    - (c) keep 24 chapters but cut Ch19's full search to a paragraph and give the chapter to the town's ridicule and the gang.
  - **Lean: (c)** if you want the point; (a) is where the cover stands.
- **Step 12:** your read of the whole cover, with a reader's log.
- **Publishing:** nothing has left this machine. `examples/the-tower-treasure/README.md` records your decision to publish these examples, and the cover uses only the parody name. The trademark and the life-plus-70 term outside the US are still on record there.
- **Every other decision** is a delegated CR (CR-1 to CR-45), and none reverses a human decision. Two calls you may want to check:
  - CR-21 keeps Con Riley's "corned beef and cabbage" line and Kauffman's dialect as period comedy.
  - CR-12 replaced the Ch15 prank with the chief's testimonial.

## 5. Cost

- **Subagents:** 41, all Opus, none nested:
  - 8 reading notes;
  - 3 maps (`05`–`07`);
  - 3 spec writers;
  - 6 first-draft drafters;
  - 4 compile-pass readers;
  - 9 revision drafters (3 + 3 + 2 + 1);
  - 6 cold readers (3 rounds of 2);
  - 2 baseline readers.
- **Tokens:** about 152.6M read or written. The subscription records $0. At API list prices that's about **$83**: $18 for the main session, $64 for the subagents (`process-log/agent-usage.md`).
- **Time:** 08:51 to about 10:30 on 2026-12-01, about an hour and three quarters of wall-clock time, much of it subagents running in parallel.
