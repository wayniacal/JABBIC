# The Tardy Boys: decision log

Delegate mode for the whole cover (`KICKOFF.md`, 2026-12-01). The LLM decides with its leans; every decision is a CR with `By: LLM (delegated)` and the human's delegating words. IDs are never renumbered or reused. A decided CR is never edited to change its meaning: a later CR supersedes it, and both say so. Schema: `~/src/JABBIC/spec/DESIGN.md` §Records. Check with `python3 -I ~/src/JABBIC/tools/records.py log 08-decision-log.md`.

The human's words, quoted in every CR below as "the idea": "cover the first hardy boys book three ways, the TARDY BOYS, where they are always late". The delegation (`KICKOFF.md`): "The human delegated this cover fully, from the brief to a finished, checked cover."

## Still waiting on you

- Nothing. The human answered every held item on 2026-12-02 (CR-42 to CR-45); the final cold read's fixes are CR-46 and CR-47.

## Change requests

### Round 0: the brief (`00-brief.md`, 2026-12-01)

- **CR-1 · ACCEPTED** · REWORK · B1
  - Change: the cover is a comedy whose joke is its method. The boys are late to every event, so they arrive in the aftermath, where the evidence is; the punctual police see what the thief meant them to see. Lateness costs them something each time. *The Tardy boys* goes from a sneer to a compliment.
  - Why / source: `00-brief.md` B1, written 2026-12-01 from the idea and the kickoff's gloss ("the lateness has to do work, not just be a joke repeated").
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the TARDY BOYS, where they are always late"
  - By: LLM (delegated)
- **CR-2 · ACCEPTED** · PROTECT · B2
  - Change: the plot line and its order survive (speed demon, roadster, robbery, Robinson's arrest and the $900, red hair, Jackley's capture and deathbed words, the Mansion towers, the water tower, the return, the banquet and Slim's speech), with Collig and Smuff's alarm-clock bomb, Dixon's voice, the boys' ages, decency and friendship.
  - Why / source: `00-brief.md` B2, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the TARDY BOYS, where they are always late"
  - By: LLM (delegated)
- **CR-3 · ACCEPTED** · CUT · B3
  - Change: every scene where the boys arrive in time for the event itself becomes a late arrival with a cost, unless someone else's lateness is the point. Recaps a late arrival makes redundant go. Casual ethnic dialect is trimmed where cutting costs nothing.
  - Why / source: `00-brief.md` B3, 2026-12-01.
  - Superseded by: CR-42 (in part: the dialect of Ch15–16, the only dialect this cover had trimmed)
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the TARDY BOYS, where they are always late"
  - By: LLM (delegated)
- **CR-4 · ACCEPTED** · PROTECT · B4
  - Change: anti-goals. Not one joke repeated (each late arrival changes what they find or what it costs); not luck; not incompetence; no sneering at Dixon and no puns in narration; nothing supernatural; no new villains or love interests.
  - Why / source: `00-brief.md` B4, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "The mystery still gets solved, which means the lateness has to do work, not just be a joke repeated."
  - By: LLM (delegated)
- **CR-5 · ACCEPTED** · PROTECT · B5
  - Change: 24 chapters, at most 41,163 words; third person past, Dixon's narrator, 1920s Bayport, all ages. Content limits absolute: no sexual content involving minors, no glamorized alcohol or drugs for minors, violence no worse than the source's. Family name stays Hardy; *the Tardy boys* is Bayport's nickname for them.
  - Why / source: `00-brief.md` B5, 2026-12-01; the content limits are the kickoff's ("Content limits are absolute").
  - You (KICKOFF.md, 2026-12-01): "Frank and Joe are teenagers (16 and 15 in the source). No sexual content involving them or any other minor, and no glamorized alcohol or drugs for minors."
  - By: LLM (delegated)
- **CR-6 · ACCEPTED** · KEEP · B6
  - Change: departure distance 2. Recycling mode, edit scripts only; at least 80% of the cover's words verbatim Dixon (`stats.py`).
  - Why / source: `00-brief.md` B6, 2026-12-01. The kickoff: "Keep most of Dixon's text. That's what a cover is."
  - You (KICKOFF.md, 2026-12-01): "Keep most of Dixon's text. That's what a cover is. How far each cover departs is the brief's B6 (departure distance). Decide it, and say in the brief why."
  - By: LLM (delegated)
- **CR-7 · ACCEPTED** · KEEP · B7
  - Change: no human review this run; steps 3–5 one round each; two cold readers per fresh-read round.
  - Why / source: `00-brief.md` B7, 2026-12-01; the kickoff's "steps 3 to 5 should each be one round" and "Use at least two readers per round".
  - You (KICKOFF.md, 2026-12-01): "The book is short and the transformation is a rule, so steps 3 to 5 should each be one round."
  - By: LLM (delegated)

### Round 1 (`08-r1-pass.md`, 2026-12-01)

All round-1 CRs quote the delegation and the idea; the pass file has the reasoning, the breakage report and the devil's advocate.

- **CR-8 · ACCEPTED** · REWORK · A1, P5, T4
  - Change: the boys reach every event of the clue chain after it has happened; each late arrival costs them something, puts them in the aftermath where the evidence is, or is a skill they use. The per-chapter plan is `08-r1-pass.md` §2 (LA-1 to LA-7).
  - Why / source: `08-r1-pass.md` §1–2, 2026-12-01; `01` §5 lever 1.
  - You (KICKOFF.md, 2026-12-01): "Frank and Joe are always late: to every clue, chase and confrontation. The mystery still gets solved, which means the lateness has to do work, not just be a joke repeated."
  - By: LLM (delegated)
- **CR-9 · ACCEPTED** · KEEP · A2, S10
  - Change: the Robinsons' fall and rise stays whole; it is the price of every delay.
  - Why / source: `01` A2, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the TARDY BOYS, where they are always late"
  - By: LLM (delegated)
- **CR-10 · ACCEPTED** · REWORK · A3, C3
  - Change: Fenton Hardy is the punctual, methodical standard; the boys win by arriving after him and seeing what's left. No line of his is rewritten to make him foolish.
  - Why / source: `01` A3, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the TARDY BOYS, where they are always late"
  - By: LLM (delegated)
- **CR-11 · ACCEPTED** · REWORK · A4, Ch16 p.53, Ch17 p.3
  - Change: the rush to Tower Mansion is the boys' one early arrival, and it fails. Ch17's "at this hour of day" stays; one line in Ch16 has Fenton notice the hurry.
  - Why / source: `01` §5 lever 2; `08-r1-pass.md` §1.
  - You (KICKOFF.md, 2026-12-01): "The mystery still gets solved, which means the lateness has to do work, not just be a joke repeated."
  - By: LLM (delegated)
- **CR-12 · ACCEPTED** · KEEP · A5, C9
  - Change: Collig and Smuff are the punctual foil: on time, looking at the obvious. Trims only where they repeat (CR-22).
  - Why / source: `01` A5.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the TARDY BOYS, where they are always late"
  - By: LLM (delegated)
- **CR-13 · ACCEPTED** · ADD · B1, B5
  - Change: the nickname *the Tardy boys*, in dialogue only, six to eight uses: Collig (Ch4), Chet (Ch15), the town (Ch19), Collig (Ch21), Adelia turns it (Ch23), Hurd's welcome (Ch24). Narration keeps "the Hardy boys".
  - Why / source: `08-r1-pass.md` §1; B5 (CR-5).
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the TARDY BOYS, where they are always late"
  - Consequences: "Hardy" stays in the text hundreds of times; noted for the human (`REPORT.md` §4).
  - By: LLM (delegated)
- **CR-14 · ACCEPTED** · REWORK · Ch1 p.4, p.15, p.30 (LA-1)
  - Change: the errand is due by ten and the boys are behind it (a lost glove, papers checked twice); they're on the shore road at the speeder's hour because they're late.
  - Why / source: `08-r1-pass.md` §2 Ch1.
  - You (KICKOFF.md, 2026-12-01): "Frank and Joe are always late: to every clue, chase and confrontation."
  - By: LLM (delegated)
- **CR-15 · ACCEPTED** · REWORK · Ch2 p.16–17, p.28–29, p.33, p.38 (LA-2)
  - Change: they promised Chet they'd come by eleven for a ride in his roadster and they're late; Chet waited at the gate; "You're just in time" becomes "You're late"; had they come on time, the roadster would have been out on the road with them and the garage empty.
  - Why / source: `08-r1-pass.md` §2 Ch2.
  - You (KICKOFF.md, 2026-12-01): "Frank and Joe are always late: to every clue, chase and confrontation."
  - By: LLM (delegated)
- **CR-16 · ACCEPTED** · REWORK · Ch6 p.5–6, p.13–24, p.31 (LA-3)
  - Change: the Hardys are late to the crossroads and Chet, carless, is on time and says so; cutting through by the disused old creek road to catch the others, Joe sees the strange tread in the mud. The rest of the roadster find follows as in the book; they reach town the last to hear of the robbery.
  - Why / source: `08-r1-pass.md` §2 Ch6, §4, §5.
  - You (KICKOFF.md, 2026-12-01): "The mystery still gets solved, which means the lateness has to do work"
  - By: LLM (delegated)
- **CR-17 · SUPERSEDED** · STYLE · Ch15 p.11–63, Ch16 p.8–9 (`07` dated material)
  - Change: Tony's and Rocco's dialect lines are cut or turned into narration where nothing depends on the wording; the narrator's ethnic asides go; the Black Hand stays as the hoax's lever.
  - Why / source: `00-brief.md` B3; `07`; `08-r1-pass.md` §3.
  - You (KICKOFF.md, 2026-12-01): "Keep most of Dixon's text. That's what a cover is."
  - Consequences: noted for the human in `REPORT.md` §4.
  - Superseded by: CR-33 (in part: the Black Hand and Rocco as the hoax's target); CR-42 (the human restored Dixon's scene as written, dialect included)
  - By: LLM (delegated)
- **CR-18 · ACCEPTED** · REWORK · Ch9 p.11–25, Ch10 p.85–90 (LA-4, LA-5)
  - Change: Ch9: the scavengers came first and took everything worth money; Frank says, once, that what nobody wanted is what's left. Ch10: Frank answers Joe's "too late" before he finds the wig.
  - Why / source: `08-r1-pass.md` §2 Ch9–10.
  - You (KICKOFF.md, 2026-12-01): "the lateness has to do work, not just be a joke repeated"
  - By: LLM (delegated)
- **CR-19 · ACCEPTED** · CUT · Ch24 p.46
  - Change: cut Dixon's series plug, which names the next volume under the trademarked series title, and which sits mid-scene.
  - Why / source: `the-tower-treasure/README.md` (titles use the parody names); the ch24 note's open thread.
  - You (the-tower-treasure/README.md, 2026-12-01): "i think we will publish the hardy boys examples regardless"
  - By: LLM (delegated)
- **CR-20 · ACCEPTED** · REWORK · Ch21 p.17–24, Ch22 p.59, Ch23 p.2–3, p.22 (LA-6)
  - Change: the boys dawdle watching the freights, so they're far too late for Chet's and eat where they are, above Jackley's old line; Frank's "lucky chance" becomes *if we had been on time*; they get home long after supper, and the library scene is the next afternoon.
  - Why / source: `08-r1-pass.md` §2 Ch21–23, §4.
  - You (KICKOFF.md, 2026-12-01): "The mystery still gets solved, which means the lateness has to do work"
  - Superseded by: CR-30 (in part: the reveal's day and the hour they get home)
  - By: LLM (delegated)
- **CR-21 · ACCEPTED** · FIX · K-items, Ch3 p.29, Ch6 p.50, Ch7 p.11, Ch9 p.25, Ch19 p.38, Ch23 p.22
  - Change: fix the source's slips where the cover's text touches them: "Once of them", "clamored", the evening "Good day!", the torn wig worn into Bayport, Collig told by Collig, "this morning" after CR-20; the fishing plan settles as the Willow Grove picnic. Others listed in `05` are fixed only if a chapter's edits reach them.
  - Why / source: `08-r1-pass.md` §3; `05-timeline-continuity.md`.
  - You (KICKOFF.md, 2026-12-01): "Keep most of Dixon's text. That's what a cover is."
  - By: LLM (delegated)
- **CR-22 · ACCEPTED** · CUT · X1 (part), X3, X4 (part), X5 (compress), X7
  - Change: trim the horn prank by about a third, the hair shouting match, the wig-trade lecture in Ch12, the grown-ups' second search in Ch19 (keep the torn-up floors, the hoax line, and Collig turning Applegate), and the recaps at Ch9 p.28, Ch18 p.11–15 (keep Jackley's name), Ch21 p.3–11.
  - Why / source: `04` §2; `06` dead zones; `08-r1-pass.md` §5.
  - You (KICKOFF.md, 2026-12-01): "Keep most of Dixon's text. That's what a cover is."
  - By: LLM (delegated)
- **CR-23 · ACCEPTED** · ADD · Ch14 p.104–109
  - Change: Frank turns lateness into a skill: nobody knows better than he and Joe how a person misses a train.
  - Why / source: `08-r1-pass.md` §1.
  - You (KICKOFF.md, 2026-12-01): "the lateness has to do work, not just be a joke repeated"
  - By: LLM (delegated)
- **CR-24 · ACCEPTED** · REWORK · Ch24 p.15–16, p.48–52 (LA-7)
  - Change: the boys arrive last at their own banquet (Dixon's); Hurd Applegate's closing welcome says Tower Mansion is open to them at any hour, answering Ch17's "at this hour of day".
  - Why / source: `08-r1-pass.md` §2 Ch24.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the TARDY BOYS, where they are always late"
  - By: LLM (delegated)
- **CR-25 · ACCEPTED** · REWORK · Ch23 p.25
  - Change: Adelia's compliment takes up the nickname and turns it: they got there in the end, which is more than the police did.
  - Why / source: `08-r1-pass.md` §2 Ch23; CR-13.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the TARDY BOYS, where they are always late"
  - By: LLM (delegated)
- **CR-26 · ACCEPTED** · REWORK · Ch7 p.10–11
  - Change: late home for supper, the boys meet Hurd Applegate on the steps; his growl is about boys who can't keep time, the first mark against them that Ch17 cashes.
  - Why / source: `08-r1-pass.md` §2 Ch7, §6.
  - You (KICKOFF.md, 2026-12-01): "Frank and Joe are always late: to every clue, chase and confrontation."
  - By: LLM (delegated)
- **CR-27 · ACCEPTED** · KEEP · chapter titles
  - Change: Dixon's 24 chapter titles stay; the book title is `book.toml`'s.
  - Why / source: B6 (CR-6).
  - You (KICKOFF.md, 2026-12-01): "Keep most of Dixon's text. That's what a cover is."
  - By: LLM (delegated)

### Compile pass (`11-pass/review.md`, 2026-12-01)

- **CR-28 · ACCEPTED** · FIX · R0-7 to R0-17
  - Change: the compile pass's seam fixes: Ch1 no throttle on the cliff road; Ch2 "asked Joe"; Ch4 Chet shares the lateness; Ch6 Frank owns up to the orioles; Ch7 "grudging" cut; Ch9 the country road; Ch11 "What luck!" cut; Ch14 "People do, you know." cut; Ch16 Fenton's line narrowed to somebody else's doorstep; Ch19 Riley's "got there first for once"; Ch22 "late for supper again" cut.
  - Why / source: `11-pass/review.md` §2, 2026-12-01; compile-pass notes snapshotted in `work/history/compile-pass.2026-12-01/`.
  - You (KICKOFF.md, 2026-12-01): "The human delegated this cover fully, from the brief to a finished, checked cover."
  - By: LLM (delegated)
- **CR-29 · ACCEPTED** · REWORK · R0-1, R0-2, Ch21 p.17, p.53
  - Change: Chet expects them for lunch at noon (Ch21 p.17), and Mrs. Hardy packs a lunch anyway; at the insight, Joe says they were in too much of a hurry to think, the first time. The hurry missed it; the dawdle found it.
  - Why / source: `11-pass/review.md` §1, 2026-12-01 (three readers: CP-A3-5, CP-A3-6, CP-K-6; CP-A3-2).
  - You (KICKOFF.md, 2026-12-01): "the lateness has to do work, not just be a joke repeated"
  - By: LLM (delegated)
- **CR-30 · ACCEPTED** · REWORK · R0-18, Ch23 p.2–3, p.22
  - Change: the boys get home in the late afternoon; the library scene is the same evening; Hurd says the loot was found today.
  - Why / source: `11-pass/review.md` §3, 2026-12-01 (CP-K-7, CP-A3-8).
  - Supersedes: CR-20 (in part: the reveal's day and the hour they get home)
  - You (KICKOFF.md, 2026-12-01): "The human delegated this cover fully, from the brief to a finished, checked cover."
  - By: LLM (delegated)
- **CR-31 · ACCEPTED** · REWORK · R0-3 to R0-6
  - Change: the method lines claim only what the scenes show: Ch9 the scavengers took what would sell; Ch10 Frank owns that the one time they got somewhere first they tramped it flat; Ch6 Joe is distracted from telling the tread until afternoon; Ch3–4 the ten minutes cost them the ticket office door.
  - Why / source: `11-pass/review.md` §1, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "the lateness has to do work, not just be a joke repeated"
  - By: LLM (delegated)
- **CR-32 · ACCEPTED** · FIX · R0-19, Ch14
  - Change: Ch14 is a Friday, in one phrase, so the tower search is a Saturday morning.
  - Why / source: `11-pass/review.md` §3 (CP-K-4).
  - You (KICKOFF.md, 2026-12-01): "The human delegated this cover fully, from the brief to a finished, checked cover."
  - By: LLM (delegated)

### Cold read 1 (`11-pass/review1.md`, 2026-12-01)

- **CR-33 · SUPERSEDED** · REWORK · R1-1, Ch15 p.23–60, Ch16 p.2–22
  - Change: the bomb hoax moves off Rocco's fruit stand onto the police: the Black Hand talk and Rocco's scenes are cut; the package goes under the bench by the police station door, where Phil "finds" it ticking as Collig and Smuff come out for the train; Riley soaks it on the station steps. The alarm clock, the soaking and the missed train stay.
  - Why / source: `11-pass/review1.md`, 2026-12-01; cold reads 1a and 1b snapshotted in `work/history/` (both readers, severity 3).
  - Supersedes: CR-17 (in part: the Black Hand and Rocco as the hoax's target)
  - Superseded by: CR-42 (the human chose to restore Dixon's scene)
  - You (KICKOFF.md, 2026-12-01): "The human delegated this cover fully, from the brief to a finished, checked cover."
  - By: LLM (delegated)
- **CR-34 · ACCEPTED** · FIX · R1-2, R1-5, R1-10 to R1-14, R1-20 to R1-23
  - Change: small fixes from both readers or one: "pretty white" → "pretty decent"; Adelia's dyed hair in Ch17; one meeting place in Ch6; the Ch9 aphorism cut; the farmers' argument halved; Fenton keeps the wig; "the Tower case" in Ch20; Applegate's gruff recognition in Ch17; "new tower" in Ch23; four slips (Ch5, Ch10, Ch14, Ch19); Ch10's "late even with our ideas" cut.
  - Why / source: `11-pass/review1.md`, 2026-12-01; cold reads 1a and 1b snapshotted in `work/history/`.
  - You (KICKOFF.md, 2026-12-01): "The human delegated this cover fully, from the brief to a finished, checked cover."
  - By: LLM (delegated)
- **CR-35 · ACCEPTED** · ADD · R1-3, R1-4, R1-6, Ch14, Ch21, Ch23
  - Change: the mystery answers its own questions: Fenton names the Bayport and Coast and the stretch near the State road in Ch14 (and the ride in Ch21 is shorter); in Ch23 he explains that the railway police were watching the yards, so Jackley hid the sack and rode out empty-handed; Adelia admits her own night search of the old tower.
  - Why / source: `11-pass/review1.md`, 2026-12-01; cold reads 1a and 1b snapshotted in `work/history/` (both readers).
  - You (KICKOFF.md, 2026-12-01): "The human delegated this cover fully, from the brief to a finished, checked cover."
  - By: LLM (delegated)
- **CR-36 · ACCEPTED** · REWORK · R1-7, R1-8, R1-15, Ch24
  - Change: Chet, at the banquet, forgives them for standing him up on the find day; the $900 debtor is an old friend who would have been ruined; the book ends on Hurd's invitation and the boys' yell (the last two lines cut).
  - Why / source: `11-pass/review1.md`, 2026-12-01; cold reads 1a and 1b snapshotted in `work/history/` (both readers).
  - You (KICKOFF.md, 2026-12-01): "The human delegated this cover fully, from the brief to a finished, checked cover."
  - By: LLM (delegated)
- **CR-37 · ACCEPTED** · ADD · R1-9, R1-19, Ch1, Ch23
  - Change: Joe names the nickname in Ch1 (eight uses in all); Fenton, handed the sack, says he told them to wait until they were through school, and it seems they couldn't wait.
  - Why / source: `11-pass/review1.md`, 2026-12-01; cold reads 1a and 1b snapshotted in `work/history/`.
  - You (KICKOFF.md, 2026-12-01): "The human delegated this cover fully, from the brief to a finished, checked cover."
  - By: LLM (delegated)
- **CR-38 · ACCEPTED** · FIX · R1-18, all chapters
  - Change: drop P1 (Dixon's chapter-heading line) from every edit script and build the cover with `cover.py --titles`, so each chapter has one heading.
  - Why / source: `11-pass/review1.md`, 2026-12-01; cold reads 1a and 1b snapshotted in `work/history/` (FR1a-1).
  - You (KICKOFF.md, 2026-12-01): "The human delegated this cover fully, from the brief to a finished, checked cover."
  - By: LLM (delegated)

### Cold read 2 (`11-pass/review2.md`, 2026-12-01)

- **CR-39 · ACCEPTED** · FIX · R2-1 to R2-4, Ch7, Ch14, Ch19, Ch23
  - Change: logic slips both readers caught: the railway police watched the yards for the steamboat-office gunman (Ch23); Slim was kept home to help about the grounds (Ch7); the confession reached the afternoon paper from the hospital (Ch19); Jackley's wig habit is in an old police record (Ch14).
  - Why / source: `11-pass/review2.md`, 2026-12-01; cold reads 2a, 2b and baseline reads snapshotted in `work/history/` (both readers).
  - You (KICKOFF.md, 2026-12-01): "The human delegated this cover fully, from the brief to a finished, checked cover."
  - By: LLM (delegated)
- **CR-40 · ACCEPTED** · REWORK · R2-5, R2-7 to R2-10, Ch8, Ch9, Ch14, Ch18, Ch20
  - Change: the new tower's search compressed by deletion; the Bayport and Coast plant moved to Fenton's offhand recital of Jackley's record; the wig's order explained as the trick (two men for the police to hunt); Frank's "only person" line made a jury's view; Robinson's "couldn't remember" line cut.
  - Why / source: `11-pass/review2.md`, 2026-12-01; cold reads 2a, 2b and baseline reads snapshotted in `work/history/`.
  - You (KICKOFF.md, 2026-12-01): "The human delegated this cover fully, from the brief to a finished, checked cover."
  - By: LLM (delegated)
- **CR-41 · ACCEPTED** · REWORK · R2-11, Ch24
  - Change: the book ends on a spoken line: one of the boys accepts Hurd's invitation and won't promise to be on time.
  - Why / source: `11-pass/review2.md`, 2026-12-01; cold reads 2a, 2b and baseline reads snapshotted in `work/history/` (FR2a-24; FR1b-29).
  - You (KICKOFF.md, 2026-12-01): "The human delegated this cover fully, from the brief to a finished, checked cover."
  - By: LLM (delegated)

### The human's answers (`../hardy-questions.md`, 2026-12-02)

The final pass (`FINAL-PASS.md`). These are the human's decisions, not delegated ones. Snapshots: `work/history/hardy-questions.with-your-answers.2026-12-02.md` and `work/history/FINAL-PASS.as-read.2026-12-02.md`.

- **CR-42 · ACCEPTED** · RESTORE · T-1, Ch15 p.11–78, Ch16 p.2–21
  - Change: Dixon's bomb hoax goes back as he wrote it: Rocco's fruit stand, the Black Hand, Tony's and Rocco's accents and the narrator's asides, kept as period text. Only the lateness hooks stay: Chet's "Tardy boys" (CR-13); the soaking and the missed train are Dixon's own.
  - Why / source: `../hardy-questions.md` T-1, 2026-12-02. The human asked a question there; the coordinator answered it (the Black Hand was a real extortion racket among Italian immigrants, and Dixon's scene ties it to Italy) and offered options; the human chose "Restore Dixon" (`FINAL-PASS.md` T-1). The final-pass session then asked whether that included CR-17's dialect trims, made before CR-33, and the human chose the whole scene as written.
  - Supersedes: CR-33; CR-17; CR-3 (in part: the dialect of Ch15–16)
  - You (`../hardy-questions.md`, 2026-12-02): "i think black hand is like a generic evil organization name not a race comment?"
  - You (`FINAL-PASS.md`, 2026-12-02): "Restore Dixon"
  - You (`work/history/T-1-question.with-your-answer.2026-12-02.md`): "Dixon as written (Recommended)"
  - By: human
- **CR-43 · ACCEPTED** · KEEP · H-1, B5
  - Change: the family name stays "Hardy" in the body text; the parody name stays in the title and the nickname. Confirms CR-5 and CR-13; IDEA-1 stays parked.
  - Why / source: `../hardy-questions.md` H-1, 2026-12-02 (option a).
  - You (`../hardy-questions.md`, 2026-12-02): "(a)"
  - By: human
- **CR-44 · ACCEPTED** · KEEP · T-2, Ch24
  - Change: the book still ends on Joe's "But we won't promise to be on time!" (CR-41).
  - Why / source: `../hardy-questions.md` T-2, 2026-12-02 (option a).
  - You (`../hardy-questions.md`, 2026-12-02): "(a)"
  - By: human
- **CR-45 · ACCEPTED** · FIX · H-2, H-3, the final pass
  - Change: after these answers, one cold read (two readers, the same prompt), and fixes of clear errors only; its grades are the published ones. A fresh session runs it from JABBIC 0.7's docs. The fixes are delegated: each is a CR with `By: LLM (delegated)` quoting H-2.
  - Why / source: `../hardy-questions.md` H-2 and H-3, 2026-12-02 (option a for both).
  - You (`../hardy-questions.md`, 2026-12-02): "(a)"
  - You (`../hardy-questions.md` H-3, 2026-12-02): "(a), set up the folders for me please"
  - By: human

### Final cold read (`11-pass/review3.md`, 2026-12-02)

- **CR-46 · ACCEPTED** · FIX · R3-2 to R3-5, Ch4, Ch18, Ch19, Ch21
  - Change: slips both final readers caught: Ch4 Collig also notifies the railway police (the setup for Ch23's line, CR-35, CR-39); Ch18 "the rear tower" is "the new tower"; Ch19 "midday sunshine" beside the afternoon papers (CR-39; K-13); Ch21 Mrs. Hardy's two lines are one paragraph (CR-29).
  - Why / source: `11-pass/review3.md`, 2026-12-02; final cold reads Fa and Fb snapshotted in `work/history/` (both readers).
  - You (`../hardy-questions.md` H-2, 2026-12-02): "(a)"
  - By: LLM (delegated)
- **CR-47 · ACCEPTED** · FIX · R3-9 to R3-11, Ch14, Ch20, Ch21
  - Change: one-reader slips: "disspiritedly" spelled right; "skilful", "defence" and "offence" in American spelling, as the rest of the book; Ch21's two water towers split into two sentences, punctuation only.
  - Why / source: `11-pass/review3.md`, 2026-12-02; final cold reads Fa and Fb snapshotted in `work/history/`.
  - You (`../hardy-questions.md` H-2, 2026-12-02): "(a)"
  - By: LLM (delegated)

---

## Parked ideas

- **IDEA-1** · Rename the family Tardy throughout (B5)
  - Not taken: it fights Dixon's text in hundreds of places for one joke, and the nickname does the same work inside the story. Would be promoted if a reader finds the nickname too faint.
