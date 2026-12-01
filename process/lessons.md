# Lessons

Copied 2026-12-01 from `~/src/lit-remix/process-log/lessons.md`, which keeps growing there. The stories are from *Alongside Night*, whose files stay in lit-remix.

Short observations, each one a candidate paragraph for the post. Newest at the bottom of each section.

## The blog plan held up

- **"An LLM reads well but quotes loosely" is true,** even with explicit "exact quotes only" instructions. About 2% of quotes were paraphrases, and page drift was common. The scaffolding the blog guessed at ("integrated diff checking") turned out to be a 124-line script, and it was the highest-value tool in the project.
- **"Have it read the book I don't have the willpower to read"** works. The pacing analysis put the book's worst dead zone at Ch6–7, exactly where the user gave up, without being told the user's quitting point beyond "around Ch6–7". (Caveat: the LLM *was* told about the complaint, so this is corroboration, not a blind test.)
- **Only the abstractions are salvageable,** as the blog guessed. The ideas-vs-expression ledger makes that concrete: 97 items, each split into a generic idea and the author's specific expression.

## The blog plan changed

- **The process needs a step 0.** Scoring "worth keeping" means nothing until you say what the remix is for. Without a brief, every item gets judged against a different imaginary book.
- **"Pinpoint what breaks" works better as a lookup than a creative act.** Building setup→payoff chains during analysis turns breakage into reading a table. It also produced the two most useful findings (the cuttable rappel, the offstage defusal of the rescue), which a single outline didn't surface.
- **Read chapter by chapter, compile afterwards.** The blog imagines the LLM holding the whole novel at once. Per-chapter notes as memory artifacts kept every context small, let reading run in parallel, and made every later document a compilation job instead of a recall job.
- **"Argue the original was better" belongs at decision time,** not after the redraft. It's one paragraph per big cut, when reversing costs a line instead of a chapter.
- **The "blockbuster slop" worry needs a checklist.** Anti-goals in the brief give the LLM something concrete to check its own proposals against.
- **Stable IDs matter more than expected.** Every document cross-references every other, so renumbering would break everything. IDs are never reused.
- **Volume is the new problem.** The analysis is ~4,300 lines. The bottleneck is no longer reading the book; it is the human reading the analysis. The fix is tiered review: read about 300 lines, consult the rest.
- The blog's step list has duplicate numbers (two 4s and two 5s). v2 renumbers 0–10.

## Things that went wrong (honest-failure material)

- **The LLM's own docs disagreed with each other.** The MEDIUM doc said the book never explains how the FBI found the hidden city; the timeline doc found the one-line explanation (Ch24 p.235). The HIGH doc said the story spans "about seven days"; the timeline counted 13. Both were caught only by cross-checking documents against each other. Lesson: cross-document consistency checks are part of the process, not an afterthought.
- **The LLM misquoted the blog it was implementing** ("only the abstractions are salvageable" instead of the blog's actual wording). The quote checker only knew the novel, so this was caught by hand. Lesson: check quotes against *every* source, including your own notes.
- **Word counts drifted.** An early estimate (~60,700) differed from a later scripted count (60,493) because the first script counted separator lines. Lesson: put every number through one script.
- **The checker itself needed debugging.** Its early reports had false misses: ellipses, em-dash spacing after line joins, quotes from epigraphs and afterwords. An unreliable checker is worse than none, because you start ignoring it.
- **The source text has OCR errors** ("lust after noon" for "just after noon"). Exact-quote checking has to tolerate them, or flag them as the source's errors.

## From the first human sitting

- **The human wrote free-form, in place.** The `You:` lines got used, and the structured CR table did not. Transcribing notes into CRs is a job for the LLM, and the status column has to record *how firm* each note was. Hence the LEAN (hedged) and OPEN (asked "how?") statuses, which weren't in the original design.
- **Judging without reading is the human's main difficulty.** The user had quit the book at Ch6–7. The fix is a short targeted reading list per decision (about 45 pages for round 1), not the whole book.
- **Back up before markup.** It turned a lost save into a two-second diagnosis, and it makes the human's contribution diffable. That diff is also the post's best evidence of who decided what.
- **The human's questions produced the best ideas.** "is there perhaps a bad guy or bad situation that could be resolved by payroll failure" turned into the round's strongest proposal: the book's own guard-loyalty scene (Ch23) becomes the place where paid men walk off and loyal men stay. The LLM found the material; the human found the question.
- **The LLM tidies your words when quoting you.** It did this to the user's notes as well as the blog. Quote checks must cover the human's notes too.

## From round 1's answers

- **The human answers where the question is asked.** Answers went inline in the pass file, next to each option, not into the decision log. Design for it: the pass file is the human's working surface, the log is the LLM's transcription, and each annotated pass gets snapshotted before transcription.
- **Format for the human's editor, not for a renderer.** Markdown tables looked fine rendered and were unreadable in Helix. Any file the human edits should be nested bullets. Big reference tables can stay, with a viewer (`pandoc` to grid tables).
- **The devil's advocate earned its place.** It produced a real amendment: CR-16 narrowed from "remove the 1990s tech" to "keep what a 1979 writer could imagine". Cheap at decision time; it would have been a rewrite later.
- **The human's ideas tend to arrive as questions** ("how do they keep track of trust?"). The useful LLM move is to answer from the source text first (the book already had arbitration-plus-ostracism), then offer options.
- **Check what the editor does on save.** Helix ran `rumdl fmt` on every save. With the user's intended global config (line reflow at 79, all-caps headings) that would have rewrapped quotes, broken the quote checker's line matching, and mangled every heading. It was harmless only because the global config wasn't actually being found. A project `.rumdl.toml` pins the safe behaviour.
- **Viewer:** treemd (Rust TUI, 2026) wraps table cells and reloads on file change. Use it in a side pane while editing in Helix.
- **A human counter-question is often a better design.** The human's "can't he still go to the bookstore and fail to recognize Al?" kept a scene the LLM's merge would have cut and removed most of the breakage. Answer such questions on their merits; don't defend the original proposal.
- **Check the event *and* the character's knowledge of it.** The fix for CR-7 looked like "move Phillip's capture earlier". The book already had the capture early; what had to move was when Elliot learns of it. Grep the notes before proposing a structural move.
- **Patches should chain.** Four separate needs (the rip-off's imperfect ending, the paid agent, the agent who lied, the discovery that the deal was a lie) fit into one causal chapter (CR-49). Flag the cost: neatness can make a world feel built for the hero.
- **Verify every book fact a new proposal rests on, even ones "remembered" from analysis.** CR-50 was first drafted on a misremembered detail (which document holds Deanne's arrest order).
- **"Answered everything" can hide a question.** The human's one-letter verdict on CR-48 ended with a design question. Scan every `You:` line for a "?" or an "if"/"unless" before calling a round closed; conditions become PROTECT CRs so they stay true later.

## From writing round 3

- **The medium level is mostly bookkeeping created by the high level.** Of 16 proposals, 7 exist only because round 1–2 decisions opened gaps (a lie needs staging, a new spend needs gold, a cut scene orphans a fact). Budget the first medium round for these, not for the `02` list.
- **Fix the paraphrase, then reread the source line.** Correcting a misquote of Powers's hotel scene turned up an unused line that supports a proposal. The quote check is also a research tool.
- **Keep the controlled vocabulary in view.** The LLM invented verbs when the options didn't fit; check new entries against the log's own legend.

## From round 3's answers

- **"Both work" is a request for a better argument, not for the lean again.** Look for a reason in the book that separates the options (here: what the protagonist already knows). If there isn't one, say so and let the human toss a coin.
- **Devil's-advocate answers can amend accepted CRs.** "yes maybe we can never be sure" was a verdict on the mitigation, and it changed the plot. Read §8 answers as edits, not as comments.
- **A question in an answer often contains the better design.** "can he afford it? maybe this is when he realizes he's running out?" turned a payoff into foreshadowing for the climax. Answer the arithmetic, then give the variant back for a yes.
- **Name proposals need criteria, not just a collision check.** "Not in the book" is too weak. Check initials and sound against the cast, check for unintended meanings, and say what the name has to do. The human asked "why these?", and the honest answer was "no reason".
- **Check what the character knows at that chapter.** The LLM wrote reader knowledge ("the raid will need more") into the protagonist's head a chapter early, and the human caught it. Run every "he knows" claim against the chapter plan.
- **A question is a question.** Answer it first. Don't turn it into a correction or a decision request unless the human says so.
- **The human's skepticism is the realism check.** The LLM's best-sounding pitch (a 17-year-old pays with his word) failed the human's first question. The fix came from the source text, not from more invention: the book had already said why the guard would believe him.
- **Ask for missed opportunities after the structure is fixed.** Asked at that point, the review found additions that use material already in the book (a headline, a guard's line) rather than new cast.
- **The human hasn't read the whole source.** Whenever a brainstorm touches a scene, summarize the scene with page cites before proposing anything. The process assumes the human reads the maps, not the book.
- **"Why would they care?" is the best question in a brainstorm.** The human's motive check exposed that the book's bribe fails for a reason the remix had to answer: doomed men don't want money unless it comes with a way out.
- **Reread the geography before choreographing.** The one-sentence fact that the compound door is inside the booth decided more of the raid than any of the brainstorm ideas did.
- **New staging can silently break accepted CRs.** CR-63 was accepted for a version of the raid that no longer exists. Check each accepted CR the scene touches, and propose reworks openly.
- **Read answers across sections, not one at a time.** "c unless we find a natural place for a" in §2.1 and "he sends gold anonymously" in §2.2 were each fine alone and contradicted together.
- **Answer "how would he get X?" from the source first.** The human asked where a ring could come from; the protagonist was already wearing one, planted in Ch6 and never paid off.
- **Don't guess at a typo.** "(6)" could have been (b) or a slip; a wrong guess would have changed who knows about the debt.
- **When the human is torn between two options, look for the version that keeps what they like in each.** "c is nice for simplicity but a is cool for the cold open" led to (d), not to more arguments.
- **The human's dialogue sketches beat the LLM's.** Their "what kind of job doesnt pay for months" made the offer answer a doubt instead of opening a pitch.
- **Follow-up sections converge fast.** Round 4 took 20 answers, then 6, then 3. Each follow-up was smaller because it only carried what was really open, with a lean.
- **Writing the story in order finds what change-by-change review misses.** The synopsis exposed an overfull Monday night, a CR whose "reason of his own" was never set, and a debt that drops out. None of them was visible inside any single CR.
- **A CUT can leave a hole that only a read-through shows.** CR-47 removed the clerk's chance meeting, and with it the book's only on-page sign that Al had come back. The human caught it reading the synopsis as a story; no CR-level review had.
- **The synopsis can drop decided detail.** The Ch5 paragraph lost "it's bait" from r3 §2.1(a). The human's note brought it back, so check specs against the CRs, not against the synopsis.
- **Fix the chapter boundaries before splitting spec work across agents.** Writing out the exit state at Ch7, Ch14 and Ch19 surfaced a real gap (where Elliot sleeps on Monday night, SQ-2) before anyone wrote a spec around it.
- **Read the per-chapter notes before summarizing a character.** The synopsis got Fischer's gender wrong from memory. The note had it right on its first page.
- **Subagents make creative decisions when the brief says not to.** The "no creative decisions" rule held for plot gaps (they raised SQs) but not for tone: one quietly rewrote the central relationship as a "staging adjustment" in its report. Read the reports for decisions phrased as fixes.
- **Give subagents an output-size rule up front.** One failed on a 1,024-token response limit; the restart told it to write in appends under about 500 words, and the audit brief included that from the start.
- **A batch acceptance isn't a considered decision.** The codename limit (W24) came from an LLM call the human accepted with "yes these all work". When it bit (Friendly Sky), the human asked why. Say so when an earlier constraint was the LLM's call accepted in a batch, rather than defending it as the human's decision.
- **The human's "am I picturing this right?" questions find real gaps.** Explaining the raid's room layout showed that Lorimer can hear the bribe, which three spec writers and an auditor missed.
- **Questions need context the human hasn't got.** "D12" and "D15" meant nothing to someone who hasn't read the book. Each SQ should say who the characters are before it asks what to do with them.
- **Don't reword a human-accepted option on a subagent's say-so.** The LLM changed SQ-4 (a)'s wording to match a subagent's spec before the human answered, The human accepted the edited (a), then, reading the result in Ch17, asked for the original. One sentence reversed meant re-plumbing a scene (SQ-4.1).
- **After a decision, grep for the object, not for the sentences you expect.** Replacing known lines left a stale ".38 the crew handed back" in a beat nobody had listed. A grep for ".38" over every spec found it.
- **Don't edit an analysis of the book to match the remix.** The `05` timeline records what the book does. A CR that moves a date belongs in the specs. Editing `05` would erase the record the CR changed.
- **Recycling is a different job from drafting.** With the source in hand, the work is editing: deciding which sentences fail. The output is 99% the book's words, and every change can be reviewed. The judgment moves from "write well" to "where is the bar", which is why the trial asks the human to calibrate on borderline lines before the other 23 chapters.
- **A spec that summarizes the book can drift from it.** "Harper makes him apologize" was a summary, not a decision. Copying the source surfaced it. Fresh drafting would have followed the spec without anyone noticing.
- **The human's bar was a little stricter than the LLM's.** Asked to judge six lines the LLM had left alone, the human fixed two (a word repeated three times, a run-on) and still called the overall pass "strict enough". Borderline examples calibrate better than a stated rule.
- **Don't oversell the source to keep a line.** "Real ones read like this" was a guess offered as fact. The human's "if its realistic" made it matter.
- **A restricted drafter reads the spec more literally than its author does.** The Ch2 subagent caught two contradictions in the LLM's own spec, places where a beat and the Cut list disagreed. The LLM, drafting Ch1 with the whole conversation in its head, would have resolved them silently.
- **Content-keyed IDs survive re-runs, but not every edit.** Rejoining a split paragraph changed one edit's key. Before review, remap the ID by hand. After review, the retired ID plus the new one tell the true story, so leave them.
- **Give subagents the project's context, or they'll supply their own.** The Ch3 subagent saw "copy this copyrighted chapter" without the context: a personal proof of concept that stays on this machine, which the human will send to the rights holders to ask permission before sharing. It refused. The human's view is that it shouldn't have. The brief now says all this up front. The refusal still produced the edit-script method, which is better engineering anyway.
- **An edit script is also better engineering.** It's short, it states the reason for each change, it rebuilds deterministically, and it can't introduce transcription errors into kept text.
- **A deterministic tool needs a test file that remembers every bug.** Each `applyedits` bug (glued words, ".38", "’em", inline comments) became a test, and every chapter's build became a golden file. That makes "keep an eye on it" a single command.
- **Decided wording has to live in the spec.** The drafter can only see the spec. A line the human approved in an r-pass file is lost unless the spec quotes it. Before drafting a chapter, check its spec for every "wording for the draft" left from earlier rounds.
- **Don't write to a file that's waiting on the human.** The LLM ran an automatic cite fix on a side file the human was filling in, and the human's save overwrote it. Nothing of theirs was lost, but it could have gone the other way. Once a review file is handed over, LLM changes wait until it comes back and is snapshotted.
- **Look for the whole class when a drafter works around a tool bug.** The Ch4 drafter restored "BEWARE FOR YOUR LIVES!" by hand and noted that the tool dropped it. Nobody generalized until Ch9 hit the same thing. One grep found five more instances, including a plot-critical headline. When a drafter writes "the tool drops X", grep the whole source for X at once.
- **Thread bookkeeping can't catch a missing detail.** The bond was planned in the synopsis and the Ch14 spec, and the Ch12 spec's BROKER plant pointed at Ch14, but neither Ch12 nor Ch13 put it on the page. A label-level check over the specs gives 64 flags, almost all noise, and misses this one. Payoffs need checking against drafted text, by a reader.
- **Review notes can carry errors to the human.** Two drafters' side files described Morris as Phillip's father: one invented it in new text, and the other repeated it in its context for the human, who "hasn't read the book". The payoff check in a later chapter caught it. Context written for the human needs the same fact-checking as the draft.
- **Snapshot before you touch a reviewed file.** When a drafter found a side file without its answers, the read-only snapshot was the only complete copy.
- **Local correctness doesn't add up to a book.** Each chapter met its spec and passed review, yet the cuts removed things the whole needed: the setup for the last line's joke, a single exchange between father and son, the climax's clock. Only a cold read of the whole cover found them. Schedule the compile pass as a real step, with readers who see the cover in order and nothing else.

## Open questions for later sessions

- ~~Does the human use the `You:` lines?~~ Yes, free-form. The LLM converts them to CRs (session 3).
- How much of the ~4,300 lines gets consulted in practice?
- ~~Does the devil's-advocate note ever change a decision?~~ Yes: CR-16 was amended (session 4).
- Cutting by scene doesn't fix line habits. The cover is 30% shorter, and "nodded", ellipses and exclamation marks are denser per word than in the book. The repetition the reader notices most (names twice, echoed words) was caught line by line in review, not by the analysis, which labeled only 5 REPETITION problems against 27 later fixes.
- Survival rates mean nothing without a baseline. 61% of the book survives overall, so "48% of lecture pages survive" is a modest cut, and "27% of flagged problems survive" is a large one.
- A cold reader and an informed reader overlap by about half. The informed one finds brief-level and continuity problems (the death announced twice, the chosen-one shape); the cold one finds moral and emotional holes (the uncounted dead). Run both.
- Fresh readers re-found problems the analysis had flagged in the source and the cover kept (PR-19.7, PR-21.10, PR-14.1). A kept flag is a debt, not a closed item.
- The LLM's new text has its own tics, as measurable as the source author's: withholding ("didn't ask"), countdowns, fragments. A style sheet that says "short sentences" needs a rule for where.
