# The Bardy Boys cover: decision log

Delegate mode for the whole cover. The human's delegating words (KICKOFF.md, 2026-12-01): "The human delegated this cover fully, from the brief to a finished, checked cover." The human's idea: "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards". Every CR here was decided by the LLM under that delegation and says `By: LLM (delegated)`; its `You` line quotes the idea it serves, since no human answered it. IDs are never renumbered or reused. Schema: `~/src/JABBIC/spec/DESIGN.md` §Records. Check with `python3 -I ~/src/JABBIC/tools/records.py log 08-decision-log.md`.

Verbs: KEEP, CUT, REWORK, ADD, MOVE, MERGE, RESTORE, STYLE, FIX, REWORD, REPLACE, PROTECT. Status: PROPOSED, OPEN, ACCEPTED, REJECTED, SUPERSEDED, DEPRECATED.

## Still waiting on you

- Nothing. The one held item, the family name, was answered on 2026-12-02 (CR-41). B-1's `You:` line was left blank: nothing else is held. Step 12, your read, is still yours.

## Change requests

### Round 0: the brief (step 0)

- **CR-1 · ACCEPTED** · ADD · B1, A-all
  - Change: Frank and Joe are Bayport's boy balladeers. Joe makes quick comic songs and sings them to a ukulele; Frank writes the long ballads in a notebook. Frank's rule: a ballad has to be true, and you can't sing the last verse till you know how it ends. The unfinished "Ballad of Tower Mansion" drives the investigation.
  - Why / source: `00-brief.md` B1, written by the LLM 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)
- **CR-2 · ACCEPTED** · ADD · B1
  - Change: the songs travel through Bayport and change how the town sees the boys and the case: the lampooned police resent them, the Applegates find them insolent, the Robinsons are grateful. When the case seems lost, the boys go silent.
  - Why / source: `00-brief.md` B1, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "the BARDY BOYS where they are Bards"
  - By: LLM (delegated)
- **CR-3 · ACCEPTED** · PROTECT · B2
  - Change: the mystery spine survives in Dixon's words wherever the bard rule allows: speed demon, stolen roadster, robbery, arrest, red wig, Red Jackley, the deathbed "old tower", the alarm-clock bomb, the towers searched, the water tower, the ending. The mystery is played straight.
  - Why / source: `00-brief.md` B2 and B4, 2026-12-01; KICKOFF.md: "The mystery still has to work."
  - You (KICKOFF.md, 2026-12-01): "The mystery still has to work."
  - By: LLM (delegated)
- **CR-4 · ACCEPTED** · STYLE · B4
  - Change: anti-goals. Not a musical: songs are two to eight lines, never in a chase or a climb. Songs never solve the case by magic. Boys' verse, not genius verse. Lampoons hit the powerful, never the Robinsons or a man's accent, and cost the boys something. No new cast beyond walk-ons.
  - Why / source: `00-brief.md` B4, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "the BARDY BOYS where they are Bards"
  - By: LLM (delegated)
- **CR-5 · ACCEPTED** · STYLE · B5
  - Change: form. About 41,000 words, at most 44,000; Dixon's 24 chapters and POV; 1927. Each line of verse is its own short paragraph in italics. Content limits are absolute: Frank (16) and Joe (15) are minors; no sexual content involving any minor; no glamorized alcohol or drugs for minors. The family stays Hardy; the town calls them "the Bardy boys".
  - Why / source: `00-brief.md` B5, 2026-12-01; the limits are KICKOFF.md's.
  - You (KICKOFF.md, 2026-12-01): "Content limits are absolute."
  - Superseded by: CR-38 (in part: the verse form)
  - Superseded by: CR-41 (in part: the family name)
  - By: LLM (delegated)
- **CR-6 · ACCEPTED** · STYLE · B6
  - Change: departure distance 2: edit scripts over Dixon's paragraphs, short new song paragraphs, a few re-motivated scenes; at least 80% of the cover's words are Dixon's, verbatim.
  - Why / source: `00-brief.md` B6, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "Keep most of Dixon's text."
  - By: LLM (delegated)

### Round 1: decisions (step 4)

- **CR-7 · ACCEPTED** · REWORK · A1, SP17, X6, PR-21, PR-22
  - Change: the Ch21 ride is on purpose: Frank's ballad needs a true verse about Jackley the railwayman, so they ride out along the Bayport and Coast line to see where he worked. Ch21 ¶20–¶26 make the side road a choice; Ch22 ¶59–¶60 ("What a lucky chance", "ten chances to one") are rewritten to say it wasn't luck.
  - Why / source: `08-r1-pass.md` §2, 2026-12-01; 01 §5.1.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - Consequences: Ch14 must plant Jackley's railway past as verse material (it already says he was a railroad man, ¶39, ¶56).
  - By: LLM (delegated)
- **CR-8 · ACCEPTED** · ADD · P4, L6, B-L4
  - Change: Frank copies the dying words, "I hid it in the old tower", into his ballad notebook in Ch16, because a ballad must have a man's words exactly. In Ch21 he reads them again at the water towers.
  - Why / source: `08-r1-pass.md` §2, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)
- **CR-9 · ACCEPTED** · ADD · C5, L10, B-L2, X7, PR-09 (CHEAT ¶46)
  - Change: Joe's road-hog song: first verse in Ch2 puts the red hair in it; its last verse, sung on the Ch6 ride home, says the thief has gone from Bayport. In Ch9 Slim has come to Fenton because of that verse: he saw a man under the Tower Mansion trees two days before the robbery, so the thief hadn't gone. Replaces Dixon's "In the shock of Dad’s arrest I forgot about it".
  - Why / source: `08-r1-pass.md` §2, 2026-12-01; 08-r1-pass §1.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - Consequences: Slim wasn't on the Ch6 outing (Ch7 ¶36): he hears the song from the town, by Ch9.
  - By: LLM (delegated)
- **CR-10 · ACCEPTED** · REWORK · C1, C2, C4, A4
  - Change: Frank is the ballad-maker: slow, careful, a notebook. Joe is quick: comic songs on the spot, a ukulele on his motorcycle's carrier. Chet named them "the Bardy boys"; the town uses it, the narration keeps "the Hardy boys". Ch1's ambition talk keeps Dixon's lines, with swaps: the forgery case was also their song; Mother wants a doctor and a lawyer, not two song-makers.
  - Why / source: `08-r1-pass.md` §2, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)
- **CR-11 · ACCEPTED** · ADD · B-L1, A3
  - Change: Frank's rule: a ballad has to be true, and you can't sing the last verse till you know how it ends. Said in Ch1; Paula asks in Ch13 whether they're making a song about her father ("Not till we can sing the end of it"); in Ch18 the ballad has no ending; in Ch24 it's sung whole.
  - Why / source: `08-r1-pass.md` §2, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)
- **CR-12 · ACCEPTED** · ADD · B-L3, S9, T1
  - Change: The town's songs: Joe's horn song (Ch5–6) spreads; after the alarm-clock bomb the town makes its own jingle, which the boys didn't write and can't sing without confessing, and Collig blames them for it (Ch16); in Ch19 the town's jingle turns on the boys after the empty towers; in Ch24 the town sings their ballad back.
  - Why / source: `08-r1-pass.md` §2, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)
- **CR-13 · ACCEPTED** · ADD · C9, A5
  - Change: Collig's grudge has a reason: an old song of Joe's about the chief's comic papers and badges (Ch4 ¶3). Collig snaps at "the Bardy boys" in Ch4 and minds being sung about in Ch14.
  - Why / source: `08-r1-pass.md` §2, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)
- **CR-14 · ACCEPTED** · FIX · 07 §3, PR-06, PR-10, PR-15, PR-16
  - Change: Ethnic and racial tags: Rocco speaks plain English; "like most of his countrymen", the Black Hand-in-Italy line and the Black Hand whisper go (the whisper becomes talk of a bomb); Tony's accent as a joke goes; Phil's "Oi!" goes; "like wild Indians" (Ch6 ¶15) and "pretty white" (Ch10 ¶36) go. Fix the tag, keep the man.
  - Why / source: `08-r1-pass.md` §2, 2026-12-01; brief B3.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - Consequences: Ch15–16 must still make the panic work: Rocco is scared by a ticking box, not by his nationality.
  - By: LLM (delegated)
- **CR-15 · ACCEPTED** · ADD · SP12, B4
  - Change: The boys pay Rocco for the fruit the water spoiled (Ch16), out of their own pockets: the lampoon costs them something.
  - Why / source: `08-r1-pass.md` §2, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)
- **CR-16 · ACCEPTED** · STYLE · C8, 07 §3
  - Change: Trim the crudest jokes about Adelia's age and dye (Chet's pun, Ch7 ¶7; the South Sea missionary, Ch19 ¶46). Keep her temper, her voice and her yellow gown.
  - Why / source: `08-r1-pass.md` §2, 2026-12-01; brief B3.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)
- **CR-17 · ACCEPTED** · CUT · DZ, LB, X1–X4, X8
  - Change: Trims: the hayfield (Ch3) to its best lines; the horn prank (Ch5) by about a third, keeping Billers' and Riley's lines; case recaps (Ch9 ¶28, Ch18 ¶13, Ch19 ¶3–¶10); the search summaries (Ch18, Ch19 ¶50); Ch12 lightly; the series plug (Ch24 ¶46). No chapter is cut.
  - Why / source: `08-r1-pass.md` §2, 2026-12-01; `06` dead zones and lecture budget.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - Consequences: Keep Ch6 ¶13–¶14, Ch18 ¶24–¶29 and ¶57, Ch19 ¶37–¶45.
  - By: LLM (delegated)
- **CR-18 · ACCEPTED** · FIX · 05 K-items
  - Change: The source's own slips, fixed where a reader would trip: spring vs. "drowsy summer morning" (Ch3); Dad never met Norton vs. met him three times (Ch5); "previous evening" (Ch10 ¶22); speeder vs. handcar (Ch18 ¶13); Collig telling himself (Ch19 ¶38); "this morning" (Ch23 ¶22); Collig's hat (Ch23 ¶6); fishing near the dam (Ch5 ¶46). The exact list is in the specs, checked against `05`.
  - Why / source: `08-r1-pass.md` §2, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - Superseded by: CR-28 (in part: the list)
  - By: LLM (delegated)
- **CR-19 · ACCEPTED** · ADD · C11, M2
  - Change: Callie is the boys' first critic: she knows their songs and says what's wrong with them (Ch3). In Ch13 she notices Frank has stopped making songs, which is how she knows something is wrong.
  - Why / source: `08-r1-pass.md` §2, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)
- **CR-20 · ACCEPTED** · ADD · D4, L9, SP16
  - Change: Adelia's flashlight search (Ch20) pays off: Joe wants a verse about it, Frank says no. At the supper (Ch24) she tells them she knows they saw her and kept it out of their songs. That's why she changed her mind about them.
  - Why / source: `08-r1-pass.md` §2, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)
- **CR-21 · ACCEPTED** · ADD · SP20, S8, B-L1
  - Change: The supper (Ch24) is the ballad's first full singing. Slim's explanation of the $900 is the missing line; Hurd asks to be in it. The ballad's last verse is quoted.
  - Why / source: `08-r1-pass.md` §2, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)
- **CR-22 · ACCEPTED** · ADD · P4, L6, S9
  - Change: Ch19: Frank keeps turning Jackley's exact words over ("the old tower", not "the old tower of Tower Mansion"), after Fenton's question (Ch19 ¶11). The town's mockery, summarized in Dixon (¶33), is staged as a two-line jingle sung at the boys.
  - Why / source: `08-r1-pass.md` §2, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)
- **CR-23 · ACCEPTED** · PROTECT · SP1, SP4, SP12, SP13, SP17, SP18
  - Change: The near miss, the Norton lesson, the alarm-clock bomb, the dying words, the two water towers and the climb stay in Dixon's words except where another CR names a change.
  - Why / source: `08-r1-pass.md` §2, 2026-12-01; brief B2.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)
- **CR-24 · ACCEPTED** · STYLE · CR-4, CR-5
  - Change: Songs: at most eight quoted in the book, two to eight lines each; each line its own italic paragraph; Joe's are comic and quick, Frank's ballad is plainer and slower; boys' verse, never polished. Other songs are mentioned, not quoted.
  - Why / source: `08-r1-pass.md` §2, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)

### Round 2: the synopsis gate (step 5)

- **CR-25 · ACCEPTED** · ADD · SG-1, CR-9
  - Change: Slim hears the road-hog song's "gone from Bayport" verse from boys singing it in the street on Sunday morning (Ch9), on his way to the Hardys'. The Ch9 spec gives his words.
  - Why / source: `08-synopsis-gate.md` §4 SG-1, 2026-12-01; `05` TL-10 (Slim wasn't on the outing).
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)
- **CR-26 · ACCEPTED** · ADD · SG-2, B-L1
  - Change: in Ch14, when Joe reaches for the ukulele after Dad's Jackley story, Dad says not a word of it in any song till it's over. The rule becomes the family's; it also explains why Joe's quick songs stop at the case.
  - Why / source: `08-synopsis-gate.md` §4 SG-2, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)
- **CR-27 · ACCEPTED** · CUT · SG-4, D1, Q14
  - Change: cut Frank's noting of the engine number (Ch9 ¶14); it never pays.
  - Why / source: `08-synopsis-gate.md` §4 SG-4; `06` Q14, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)
- **CR-28 · ACCEPTED** · FIX · CR-18, K-1, K-2, K-3, K-5, K-6, K-7, K-8, K-9, K-10, K-11, K-13
  - Change: CR-18's list, made exact from `05` §3: K-1 "summer" to "spring" (Ch3 ¶39); K-2 "this morning" to "today" (Ch23 ¶22); K-3 Riley for the second Collig (Ch19 ¶38); K-5 "passed" for "met" (Ch5 ¶36); K-6 "previous evening" to "the day before" (Ch10 ¶22); K-7 "handcar" to "speeder" (Ch18 ¶13); K-8 drop the fishing and the dam (Ch5 ¶46); K-9 cut "only a little bit of gas" (Ch2 ¶60); K-10 cut the "now evident" reason for Slim's absence (Ch7 ¶36); K-11 "not ten minutes" to "half an hour" (Ch3 ¶57); K-13 drop "as usual" (Ch23 ¶6). Not fixed: K-4 (weekdays; severity 1, and fixing it moves Fenton's homecoming), K-12, K-14 to K-17.
  - Why / source: `05-timeline-continuity.md` §3, 2026-12-01.
  - Supersedes: CR-18 (in part: the list)
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)

### Round 3: spec questions (step 6)

- **CR-29 · ACCEPTED** · CUT · CR-17, SQ-1, SQ-2, SQ-5
  - Change: the trims the spec writers chose within CR-17's scope: Ch5 ¶73's corned-beef joke and the third horn pass (¶64–¶66); Ch7's house history trimmed; Ch10 ¶65–¶68; Ch11 ¶43 (second sentence), ¶47–¶48, ¶63. The horn trim is a quarter, not a third.
  - Why / source: `09-spec/_questions.md` SQ-1, SQ-2, SQ-5, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)
- **CR-30 · ACCEPTED** · ADD · SQ-9, CR-7, L5
  - Change: Ch14 ¶56: Dad names the Bayport and Coast line and says Jackley worked along the right of way near the State road. Ch21 ¶25–¶28 (the boys learning which railway it is) are cut; the facts move into Frank's reason for the trip.
  - Why / source: `09-spec/_questions.md` SQ-9, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)
- **CR-31 · ACCEPTED** · FIX · CR-12, CR-21, CR-22, SQ-13, SQ-14
  - Change: two wording slips of mine: CR-22's jingle is four lines, as `_threads.md` §3 S-F has it; and CR-12's "the town sings their ballad back" happens at the supper, where the chums roar it back (Ch24), so the supper stays its first singing.
  - Why / source: `09-spec/_questions.md` SQ-13, SQ-14, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)

### Round 4: the drafters' side files (step 7)

- **CR-32 · ACCEPTED** · FIX · CR-14, ch15.side.md §2
  - Change: Ch15 ¶43 "gabbled off prices" becomes "rattled off prices"; ¶48 "snickered the Italian" becomes "snickered Rocco". The narrator's tags on Rocco's speech and origin go, as CR-14 does for his dialect. Dixon's plain statements of fact ("Italian" in ¶11, ¶39, ¶43) stay (SQ-10).
  - Why / source: `10-draft/ch15.side.md` §2, answered 2026-12-01 (snapshot `work/history/10-draft-ch15.side.with-your-answers.2026-12-01.md`).
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)

### Round 5: compile pass 1 (step 8)

- **CR-33 · ACCEPTED** · FIX · CP1-1 to CP1-10, CC-2 to CC-9, CP2-1, CP2-3 to CP2-5, CP2-7 to CP2-13
  - Change: the fixes in `11-pass/review.md`: the rule makes them act in Ch9 (the ballad before "I’m positive") and Ch10; Slim's correction softened to doubt; Billers in on the horn-song joke (Ch6); Frank tries to stop Joe's "last verse" (Ch6); Applegate's grudge named (Ch7); the witness paid off (Ch16, Joe: that was the man Slim saw); the Ch21 trip loses the last of Dixon's ramble (an hour, shade second, "So this is the part of the country"); the $900 releases the last verse instead of supplying a line (Ch24); Adelia hears her house sung; and the seams and clunks listed there.
  - Why / source: `11-pass/review.md`, 2026-12-01, from three compile-pass readers (snapshots `work/history/11-pass-*.2026-12-01.md`).
  - Consequences: `_threads.md` §4's descriptions of Slim's line and Joe's Ch24 line are amended to match (CP1-9, CP2-13); K-14 eased by the shorter ride.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)
- **CR-34 · ACCEPTED** · KEEP · CC-1, CP2-2, CP2-6
  - Change: kept against the readers: the red hair in S-A (it was red: a wig); Rocco's "poor Italian" clause (SQ-10, sympathetic); Frank's "The Tower Treasure" (Dixon's name for the case).
  - Why / source: `11-pass/review.md`, 2026-12-01.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - Superseded by: CR-39 (in part: CP2-6)
  - Superseded by: CR-37 (in part: CP2-2)
  - By: LLM (delegated)

### Round 6: habits before the cold read (step 10)

- **CR-35 · ACCEPTED** · STYLE · process-log/habits.md
  - Change: two seams the habit ledger found in new text: Ch14's narration "who hadn’t red hair" becomes "who had no red hair of his own" (Dixon's narration never contracts); Ch19's "The boys said nothing." becomes "Frank pulled down the blind." (a third "said nothing" in four chapters). The ledger's other high new-text counts are the songs, which it reads as narration.
  - Why / source: `process-log/habits.md`, 2026-12-01, run before the first cold read.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)

### Round 7: review 1, the first cold reads (step 9)

- **CR-36 · ACCEPTED** · REWORK · FR1-20, FR1b-19, SP17, CR-7, CR-8
  - Change: the ballad cracks the case. In Ch21 Frank, trying to write Jackley's verse in Jackley's own words, asks what a railroad man would mean by "the old tower", and the view answers him; in Ch23 Fenton says that's how Frank heard what the rest of them missed. Plus R1-2 to R1-12 in `11-pass/review1.md`: the searches' middles cut, Rocco's remaining tags, "couldn’t get away with it" answered, Applegate's recognition, Callie's verdict, the Robinson women at the end, the first line, one refrain cut, Slim planted, Fenton keeps the wig.
  - Why / source: `11-pass/review1.md`, 2026-12-01, from two cold readers (6, 6) and two baseline readers (6, 5).
  - Consequences: still departure 2; about 200 words new, 300 cut.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)
- **CR-37 · ACCEPTED** · FIX · CP2-2, R1-3
  - Change: Rocco's remaining tags go (Ch15 ¶39, ¶41, ¶43: "excitable nature", the waving arms, "a poor Italian trying to get along in a new country").
  - Why / source: `11-pass/review1.md` R1-3, 2026-12-01: both cold readers and a baseline reader flag Rocco, one at severity 3.
  - Supersedes: CR-34 (in part: CP2-2)
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)

### Round 8: the repo check (step 10)

- **CR-38 · ACCEPTED** · STYLE · CR-5, CR-24, S-A to S-G
  - Change: each song stanza is one italic paragraph with its lines joined by " / ", not one paragraph per line. S-B's chorus loses its quotation marks; S-E's last line becomes "It only said tick-tock!". Same words otherwise.
  - Why / source: `just check` in ~/src/JABBIC failed on the built chapters: rumdl MD036 reads an all-italic paragraph with no closing punctuation as a fake heading. CLAUDE.md forbids weakening the lint config, so the content changes; every stanza now ends in punctuation. 2026-12-01.
  - Supersedes: CR-5 (in part: the verse form)
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)

### Round 9: review 2, the second cold reads (step 9)

- **CR-39 · ACCEPTED** · FIX · R2-1 to R2-9
  - Change: the fixes in `11-pass/review2.md`: the epiphany without "too absurd" (Ch21); Rocco introduced by trade, not origin, and not as gullible (Ch15); Callie's verdict ends the book (Ch24); "the new tower" (Ch23); only Dad is barred from the reward (Ch10); "in the popular phrase of the day" cut (Ch12); one arrival at the lane (Ch6); "the Tower case" (Ch20); Frank remembers his promise to Mrs. Robinson (Ch16).
  - Why / source: `11-pass/review2.md`, 2026-12-01, from two cold readers (6, 6).
  - Supersedes: CR-34 (in part: CP2-6)
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - By: LLM (delegated)
- **CR-40 · ACCEPTED** · KEEP · R2-10 to R2-14
  - Change: held: Dixon's backstory opening, the Ch12–14 waiting, the three searches (trimmed already), the balance between Frank and Joe at the water towers, and the build's doubled chapter headings.
  - Why / source: `11-pass/review2.md` §2, 2026-12-01: the source's own shape, opposed readers, or a tool format.
  - You (KICKOFF.md, 2026-12-01): "cover the first hardy boys book three ways, the BARDY BOYS where they are Bards"
  - Superseded by: CR-44 (in part: the doubled chapter headings)
  - By: LLM (delegated)

### Round 10: the human's answers before the final pass (2026-12-02)

The human answered `../hardy-questions.md` on 2026-12-02 (snapshot `work/history/hardy-questions.with-your-answers.2026-12-02.md`). CR-41 to CR-43 are the human's decisions. B-1 ("Nothing else held") was left blank, which that file says accepts the lean.

- **CR-41 · ACCEPTED** · KEEP · H-1, CR-5
  - Change: the body text keeps Dixon's family name, "Hardy" (282 times in the built chapters). The parody name stays in the title and the nickname: Ch1's sentence where Chet names them, Collig's sneers (Ch4, Ch21), Joe's line about Applegate (Ch7), the town's jingle (Ch19) and Adelia's thanks (Ch23). The cover already did this, so no text changes. The decision is now the human's, and it covers publishing.
  - Why / source: `../hardy-questions.md` H-1, option (a): keep Dixon's "Hardy" in the body, with the parody name in titles and nicknames. Answered 2026-12-02.
  - You (../hardy-questions.md H-1, 2026-12-02): "(a)"
  - Supersedes: CR-5 (in part: the family name)
  - By: human
- **CR-42 · ACCEPTED** · FIX · H-2
  - Change: the final pass applies the human's answers, then one cold read (two readers, the same prompt as rounds 1 and 2), and fixes only clear errors it finds: continuity slips, broken setups, typos, contradictions. No new ideas, no restructuring. This read's grades are the published ones.
  - Why / source: `../hardy-questions.md` H-2, option (a), answered 2026-12-02; `FINAL-PASS.md` (snapshot `work/history/FINAL-PASS.as-read.2026-12-02.md`).
  - You (../hardy-questions.md H-2, 2026-12-02): "(a)"
  - Consequences: the fixes this pass makes are delegated CRs, quoting this answer (CR-44 on).
  - By: human
- **CR-43 · ACCEPTED** · KEEP · H-3
  - Change: the final pass runs in a fresh session working from JABBIC 0.7's docs, one session per cover, as the first run did. Its report says whether 0.7's docs work better than 0.6's did (`REPORT-final.md`).
  - Why / source: `../hardy-questions.md` H-3, option (a), answered 2026-12-02. The folders the human asked for were set up before this session (`FINAL-PASS.md`).
  - You (../hardy-questions.md H-3, 2026-12-02): "(a), set up the folders for me please"
  - By: human

### Round 11: the final pass (2026-12-02)

- **CR-44 · ACCEPTED** · FIX · FRB2-1, R2-14, CR-40
  - Change: every script leaves out the canon's heading paragraph (P1, "I: The Speed Demon"); the `title` line carries the chapter title, and `cover.py --titles` prints it once ("## Chapter 1: The Speed Demon"). Each chapter loses one line, its doubled heading, and nothing else.
  - Why / source: a round-2 cold reader flagged the doubled headings (FRB2-1); CR-40 held them as a tool format. JABBIC 0.7's `cover.py --titles` and PLAYBOOK step 7 ("Leave the canon's own heading paragraph (P1 …) out of every script") now fix it, and `FINAL-PASS.md` builds the read with `--titles`. 2026-12-02.
  - You (../hardy-questions.md H-2, 2026-12-02): "(a)"
  - Supersedes: CR-40 (in part: the doubled chapter headings)
  - By: LLM (delegated)
- **CR-45 · ACCEPTED** · FIX · R3-1 to R3-5, FRFa-11, FRFb-10, FRFa-16, FRFb-19, FRFa-13, FRFb-14, FRFa-15, CR-14
  - Change: the clear errors the final cold read found. Rocco's last broken-English line becomes "The bomb goes tick-tock," (Ch15; CR-14's rule, missed); the boys reach "the Junction" by name in Ch21, so Ch23's "down at the Junction" has a referent; one clause says the hospital gave out the news of the confession (Ch19); three typos in Dixon's text: "clambered" (Ch6), "dispiritedly" (Ch20), and Fenton's question ends in "?" (Ch19).
  - Why / source: `11-pass/review3.md` §1, 2026-12-02, from two cold readers (6, 6), notes snapshotted in `work/history/cold-read-F*-notes.2026-12-02.md`.
  - You (../hardy-questions.md H-2, 2026-12-02): "(a)"
  - Consequences: about 15 new words.
  - By: LLM (delegated)
- **CR-46 · ACCEPTED** · KEEP · R3-6 to R3-12
  - Change: kept against the readers: Dixon's opening, the hayfield and the horn prank (trimmed already, CR-17, CR-29); the father's offstage chase (Ch12, Ch14) and the three searches (CR-40); Frank's promise (CR-39 gave it its beat); the $900 debtor; who speaks at the climax (the two readers ask for opposite things; CR-40); Callie's cakes, the "rear tower", the British spellings and the rest of the single-reader notes.
  - Why / source: `11-pass/review3.md` §2, 2026-12-02: restructuring or new material, which this pass doesn't do (CR-42), or the source's own text with no error in it.
  - You (../hardy-questions.md H-2, 2026-12-02): "(a)"
  - By: LLM (delegated)

---

## Parked ideas

- (none yet)
