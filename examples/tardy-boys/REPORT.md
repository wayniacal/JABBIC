# The Tardy Boys: report

A cover of *The Tower Treasure* (Franklin W. Dixon, 1927), made 2026-12-01 in delegate mode from `KICKOFF.md`. Everything is in this directory; the process log is `process-log/log.md`.

## 1. The result

- Title: *The Tardy Boys* (`book.toml`: "The Tardy Boys (a cover of The Tower Treasure)").
- Length: 24 chapters, 39,994 words (`cover.py`; `stats.py` counts 40,131), against the source's 41,163.
- Verbatim source text: 96% of the cover is Dixon's words in his order (`process-log/stats.md`: 38,510 of 40,131). About 1,047 new words in 163 edit operations. The `.jabbic` quotes 1.6% of the source in its anchors.
- The idea: Frank and Joe are late to everything. Their lateness costs Chet his roadster (Ch2) and the ticket-office door (Ch4), and it puts them where the evidence was left: the tire tread on the old creek road (Ch6), the wig tuft the scavengers didn't want (Ch9), the wig in the thicket (Ch10). Lateness turns into a skill when they make the police miss a train (Ch14–16). The one time they hurry, to Tower Mansion, they search the wrong tower (Ch17); dawdling over freight trains puts them above the right one (Ch21–22). The town's nickname, "the Tardy boys", runs from Chet at school (Ch1, Ch4) to a sneer (Ch19, Ch21) to Adelia Applegate's compliment (Ch23), and the book ends on Joe: "But we won't promise to be on time!"
- Cold-read grades, two readers per round, the same unprimed prompt (`process/templates/cold-read-prompt.md`):
  - Round 1: 6 and 5.
  - Round 2 (after review 1): 6 and 6.
  - Baseline, Dixon's original built from canon and read the same way: 5 and 5.
  - The final text, after review 2's small round, was not read cold again (see §5).
- The readers' verdicts, one line each, quoted from their notes (`work/history/*-notes.2026-12-01.md`):
  - 1a (6): "It's close to a finished book, but not quite."
  - 1b (5): "It isn't ready for a modern publisher as it stands."
  - 2a (6): "This is a finished book in the sense that it holds together from first page to last."
  - 2b (6): "What it needs is a continuity pass, not a rewrite."
  - Baseline a (5): "It's close to a finished book, but not one you could publish today as it stands."
  - Baseline b (5): "It is not ready to publish today."
- On the motif: 1a says the "Tardy" motif "gives the old formula a spine"; 2b calls it "the book's real wit". Both baseline readers fault the original's solution as luck; baseline b: "the solution arrives by luck on a picnic rather than by deduction".
- Decisions: 41 CRs, all `By: LLM (delegated)` (`08-decision-log.md`, `records.py log`: 0 errors). Reviews: `11-pass/review.md` (compile pass), `review1.md`, `review2.md`.
- `python3 -I ~/src/JABBIC/tools/jabbic.py check . tardy-boys.jabbic` passes: "24 chapters rebuilt from tardy-boys.jabbic; all match the output checksums". `just test`: ALL PASS (6 suites). `just check` flags nothing in this directory.

## 2. Where the docs failed

In the order the run hit them.

- **CLAUDE.md: "After every edit, `just check` must pass; the hook enforces this."** With three covers made in parallel, `just check` was red for most of the run on the other covers' files (bardy-boys, pardy-boys), which the kickoff forbids touching. Every drafter reported it. It should say: when covers run in parallel, check your own directory (`rumdl check examples/BOOK`) and expect the global check to be red.
- **CLAUDE.md: "Whenever the check is green and `just run` behaves: `just save`."** The kickoff says "Don't run jj or git." The kickoff won, but CLAUDE.md should say that a delegated cover run in parallel never saves.
- **PLAYBOOK step 1: "from `~/src/lit-remix/alongside-night/work/notes/_TEMPLATE.md`: beats `NN.k` with page or paragraph cites".** The template is in the private workshop, written for *Alongside Night* (Elliot's POV, a [SEX] tag, the 1999 edition), and its line formats are what `compile_low.py` and `metrics.py` parse: `p.X TYPE — "quote"`. Canon from `ingest.py` has no pages, and `checkquotes.py` crashes on any `p.N` cite against it (§3). Nothing says what a paragraph cite should look like. It should ship a generic template in `process/templates/`, and say: on ingest canon, `p.N` means paragraph N of `applyedits.py --list`.
- **PLAYBOOK rules: "Verify every quote against the source with `checkquotes.py`, including quotes of the human and of the LLM's own notes."** The tool checks only the book. Quotes of the human (the kickoff, the README) and of the cover (every review file quotes the cover) can't be checked with it. I grepped the human's quotes against `KICKOFF.md` by hand, and set planned new text in italics so that every double-quoted string in the analysis is Dixon's. It should say how to check the other two kinds, or the tool should take more than one source.
- **PLAYBOOK step 2 template: the *Alongside Night* files; step 6: "`~/src/lit-remix/alongside-night/09-spec/`"; step 7: "`~/src/lit-remix/alongside-night/10-draft/_drafter-brief.md`".** All are private and book-specific. The repo has `templates/drafter-prompt.md` for revision rounds but nothing for first drafting. I wrote the first-draft brief from `drafter-prompt.md`. A public example would need public templates for notes, specs, the style sheet and the first-draft brief.
- **PLAYBOOK step 3 and the brief template's `> **You:**` lines, in delegate mode.** Step 3 is "(the human)", and the brief is "(the human, about 15 minutes, with LLM suggestions)". The kickoff said to write the brief myself, but nothing says how to mark a `You:` line the LLM fills. I wrote "(LLM, delegated)" on each and logged B1–B7 as CRs. §Two modes should cover steps 0 and 3.
- **literature-remix-process.md 4c: "Only you set `ACCEPTED` or `REJECTED`. The LLM never edits a status."** That contradicts delegate mode, where every CR here is ACCEPTED by the LLM. It should say "in human mode".
- **`templates/decision-log.md`: "Schema: `~/src/JABBIC/DESIGN.md` §Records".** The file is `spec/DESIGN.md`.
- **PLAYBOOK step 7 and the Carol fixture on chapter headings.** Nothing says what to do with P1, the canon's own heading paragraph ("I: The Speed Demon"). The fixture keeps it as a paragraph; I copied that for the model chapter. `cover.py` then adds "## Chapter 1" above it, and cold reader 1a flagged "Doubled chapter headings". The fix (CR-38): leave P1 out of every script, put Dixon's title on the `title` line, and build with `cover.py --titles`. It should say that.
- **PLAYBOOK step 9: "Build the readable cover: `cover.py BOOK BOOK/BOOK.jabbic …`".** The `.jabbic` only exists after step 11's export, so step 9 has to run part of step 11 first. It should say: anchors, export, check, then cover.
- **PLAYBOOK step 9 vs. §The revision loop: two prompts or one.** Step 9 says to "paste a prompt from `~/src/lit-remix/alongside-night/cover/fresh-read-prompts.md`", the cold and the informed, and "Run both". The revision loop and the kickoff use `templates/cold-read-prompt.md` with two cold readers. I ran only cold readers, so no informed read happened. One of the two places should win.
- **§The revision loop step 1: "`manuscript.md`, from `cover.py`, with the title line set to the book's title".** `cover.py` writes `book.toml`'s title, "(a cover of The Tower Treasure)", which tells a cold reader it's a remix, against the prompt's intent. I set it to "# The Tardy Boys". It should say: the cover's title, with no "(a cover of …)".
- **`templates/cold-read-prompt.md`: "replace DIR, TITLE, N, W and n".** It doesn't say what n is when two readers read one round. With n = `1a`, the IDs become `FR1a-1`, which `records.py review` doesn't recognize: it reports "0 records" for both readers' notes. It should say n is the round, and give readers a letter suffix that the tool parses.
- **PLAYBOOK step 8: "The LLM gathers them into `11-pass/review.md`"**, while the revision loop writes `11-pass/reviewN.md`. The compile pass's file and the first cold read's file have no agreed names. I used `review.md` for the compile pass, then `review1.md` and `review2.md`.
- **PLAYBOOK step 10: `metrics.py` "lecture and dead-zone survival if `06` has those tables".** Its LB and DZ sections read printed-page markers, so on ingest canon every span reads "0 words on the pages". Nothing warns that these sections are dead for an ingested book.
- **PLAYBOOK step 2: "`03-low-level.md` (… never hand-edit it)".** `compile_low.py`'s output fails `just check` (MD012, a trailing blank line), and its heading reads "Alongside Night" for every book. So the file can't pass the check without being hand-edited. I regenerated it through a filter that drops the last blank line.
- **PLAYBOOK §When to stop: "Then read the original as the baseline … Then step 12."** It doesn't say how to build "the source … from canon" as one manuscript. I wrote a ten-line script (`process-log/log.md`, the baseline entry). `cover.py` could take canon directly.

## 3. Tool bugs and workarounds

- **`checkquotes.py`** crashes with `TypeError` at `abs(cited - pg)` on any line with one quote and one `p.N` cite, when the source is ingest canon (`pg` is None: no page markers). Workaround: every quote check ran on a copy in `/tmp`, with `p.N` rewritten to `PN` by `sed -E 's/\bp\.([0-9])/P\1/g'`.
- **`compile_low.py`** hardcodes the heading "# Alongside Night — LOW-level inventory", and ends its output with a blank line that rumdl rejects (MD012). Workaround: `compile_low.py . | sed '${/^$/d}' > 03-low-level.md`. The heading is left as generated.
- **`compile_low.py` and `metrics.py`** parse `p.X` cites only. Paragraph cites had to be spelled `p.N` to keep the problem types and beat tags readable by them, which is what triggers the `checkquotes.py` crash above.
- **`metrics.py`** LB and DZ sections need `{p.N}` markers: on canon every span reports 0 words. ST strengths: the notes template has no quote field for strengths, so 0 of 88 are checkable.
- **`stats.py`** doesn't know the STYLE reason tag (`jabbic.py` and the PLAYBOOK do), so CR-17's trims count as OTHER. It also prints *Alongside Night*'s note "Ch1 was scripted before tags existed" for every book.
- **`records.py review`** reads `CP-A1-1` as `CP-A1` and warns "ID used twice in one section" on every item, and doesn't recognize `FR1a-1` at all (0 records).
- **`agentstats.py`** sorts subagents by *Alongside Night*'s title patterns; every title it doesn't know (drafters, readers, maps) lands under "web research".
- **`sidediff.py`** mis-aligned one paragraph in Ch21 (drafter E's report; all paragraphs were verbatim). Not investigated.

No tool was edited (kickoff rule). `just test` passes.

## 4. Decisions held for the human

Nothing blocked the cover. These are outward-facing or reverse the source's own choices, so they're here for the human to confirm:

- **Publishing and the trademark.** `the-tower-treasure/README.md` says titles use the parody names. The title does, and Dixon's series plug naming "The Hardy Boys: The House on the Cliff" is cut (CR-19), so "Hardy Boys" appears 0 times. But the family name "Hardy" stays in the text 233 times (CR-5, CR-13: the nickname lives in dialogue, and IDEA-1 parked renaming the family). Whether that is fine for release is the human's call.
- **The bomb hoax moved (CR-33).** Both cold readers in round 1, and both baseline readers, put Dixon's Ch15 at severity 3: an alarm-clock "bomb" planted on an Italian fruit seller, with Black Hand jokes. The cover moves it to a bench by the police station door, with no Rocco and no Black Hand, and keeps the soaking and the missed train. This changes a Dixon setpiece. CR-17 had first kept the Black Hand, and that was the LLM's call, not the human's.
- **The last line.** The book now ends on new dialogue, Joe's "But we won't promise to be on time!" (CR-41), in place of Dixon's last two lines, "He's a pretty good old scout…" (CR-36). Two readers across two rounds asked for it.
- **One more cold read** of the final text before anything is shared: review 2's changes (about 250 words in 9 chapters) haven't been read cold.

## 5. Cost

- Wall time: about one hour, 08:51 to 09:50, one session.
- Subagents: 31, all `general` on Opus (`agentstats.py`, run at 09:48 after the last one finished):
  - 8 chapter readers (notes);
  - 3 map writers (`05`, `06`, `07`);
  - 5 first drafters and 5 round drafters (F, G, H, I, J);
  - 4 compile-pass readers;
  - 4 cold readers and 2 baseline readers.
- API-price estimate: about $46 ($12 main session, $34 subagents; `process-log/agent-usage.md`). The run itself was on a subscription.
- Steps 3 to 5 took one round each, as the kickoff asked. The specs (step 6) were written by the coordinator, not by subagents by act: the changes were local and the shared facts few, so one pass kept them consistent.
