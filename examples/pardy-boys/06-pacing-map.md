# The Pardy Boys: PACING MAP (reader experience)

**Purpose.** Where *The Tower Treasure* holds a reader and where it loses one, measured so the cover can judge where a party carries the pace (brief B1, B3). It raises questions; it decides nothing.

**How to read.**

- Rows `PM-NN` are chapters. Beat IDs `NN.k` and problems `PR-NN.k` refer to `03-low-level.md`, compiled from `work/notes/chNN.md`. Paragraphs `Pn` are the numbering of `applyedits.py --list NN` (P1 is the heading).
- **Measured columns:** words, %, cumulative %, the beat mix, and every word count below. Words are the sum of the `--list` paragraph counts, headings included; the book total is **41,163**, as in the brief. The mix counts the tags on the beat lines of the notes, a compound tag once per part. Tags: PLO plot, WOR world, LEC lecture, CHA character, ACT action, HUM humor, MON monologue, STR structure.
- **Judgment columns (the LLM's opinion):** tension T, novelty N and drag D (1 to 5), the open question, the main drag, the flags and every dead-zone call. Overrule them freely.
- **Dead zone:** a stretch where no question in the §3 ledger changes state. Stretches under 250 words are not listed.

## 1. Per-chapter table

| PM | Ch | paragraphs | words | % (cum) | beat mix (n beats) | open question at chapter end | T | N | D | main drag |
|---|---|---|---|---|---|---|---|---|---|---|
| PM-01 | 1 | P1–P41 | 1,550 | 3.8 (3.8) | PLO2 WOR2 LEC3 CHA8 ACT7 (22) | Will the speeding car hit them? (Q1) | 3 | 3 | 2 | PR-01.2, PR-01.7 |
| PM-02 | 2 | P1–P61 | 1,736 | 4.2 (8.0) | PLO14 WOR1 LEC1 CHA2 ACT6 (24) | Where has the thief taken the roadster? (Q3) | 3 | 3 | 2 | PR-02.7 |
| PM-03 | 3 | P1–P66 | 1,466 | 3.6 (11.5) | PLO7 CHA3 ACT4 HUM7 (21) | What surprise waits at the station? | 2 | 3 | 3 | PR-03.5 |
| PM-04 | 4 | P1–P58 | 1,319 | 3.2 (14.7) | PLO12 WOR1 CHA3 HUM7 (22) | Why is his hair dark to one witness and red to the other? (Q4) | 3 | 4 | 2 | PR-04.8 |
| PM-05 | 5 | P1–P93 | 2,413 | 5.9 (20.6) | PLO8 WOR1 LEC3 CHA5 ACT2 HUM11 (26) | Same as Ch4; a week has passed with nothing (Q3, Q4) | 1 | 3 | 3 | PR-05.9, PR-05.2 |
| PM-06 | 6 | P1–P54 | 1,664 | 4.0 (24.7) | PLO10 WOR3 CHA3 ACT5 HUM3 MON1 (23) | Who robbed Tower Mansion? (Q5) | 3 | 3 | 2 | PR-06.3 |
| PM-07 | 7 | P1–P57 | 1,673 | 4.1 (28.7) | PLO10 WOR4 CHA8 ACT1 HUM1 (23) | Is Slim's father a thief? (Q7) | 3 | 3 | 3 | PR-07.6, PR-07.3 |
| PM-08 | 8 | P1–P59 | 1,244 | 3.0 (31.7) | PLO7 WOR1 CHA10 ACT2 (20) | Arrested: where did the $900 come from? (Q6, Q7) | 4 | 3 | 1 | PR-08.6 |
| PM-09 | 9 | P1–P60 | 1,565 | 3.8 (35.5) | PLO14 WOR2 CHA6 (22) | Who wore the wig; who was the stranger? (Q9, Q10) | 3 | 4 | 2 | PR-09.2, PR-09.3 |
| PM-10 | 10 | P1–P96 | 2,088 | 5.1 (40.6) | PLO12 WOR2 LEC1 CHA7 ACT2 HUM1 (25) | Whose wig is it? (Q9) | 3 | 3 | 2 | PR-10.2, PR-10.6 |
| PM-11 | 11 | P1–P63 | 1,904 | 4.6 (45.2) | PLO9 WOR1 LEC1 CHA6 ACT1 HUM2 (20) | What will Dad find in New York? (Q9) | 2 | 3 | 3 | PR-11.3, PR-11.5 |
| PM-12 | 12 | P1–P63 | 1,979 | 4.8 (50.0) | PLO14 WOR2 CHA4 ACT1 HUM1 MON1 (23) | What did the parole record show? (Q9) | 2 | 4 | 2 | PR-12.8, PR-12.4 |
| PM-13 | 13 | P1–P78 | 1,738 | 4.2 (54.3) | PLO9 WOR4 CHA11 HUM2 (26) | Still no word from Dad (Q7, Q9) | 1 | 2 | 4 | PR-13.3, PR-13.7 |
| PM-14 | 14 | P1–P109 | 2,458 | 6.0 (60.2) | PLO15 WOR2 LEC1 CHA3 ACT4 HUM4 MON1 (30) | Will the police reach Jackley first? (Q11, Q12) | 4 | 4 | 2 | PR-14.2, PR-14.4 |
| PM-15 | 15 | P1–P78 | 1,926 | 4.7 (64.9) | PLO9 WOR2 CHA3 ACT6 HUM7 (27) | Will Jackley talk before he dies? (Q11) | 4 | 3 | 2 | PR-15.1 |
| PM-16 | 16 | P1–P56 | 1,512 | 3.7 (68.6) | PLO11 WOR1 LEC1 CHA7 ACT1 HUM10 (28) | Where in the old tower? (Q13) | 4 | 4 | 2 | PR-16.6, PR-16.7 |
| PM-17 | 17 | P1–P73 | 1,793 | 4.4 (72.9) | PLO11 WOR4 CHA9 ACT2 HUM4 (30) | Did Jackley mean the new tower? (Q13) | 3 | 3 | 3 | PR-17.4, PR-17.6 |
| PM-18 | 18 | P1–P62 | 1,516 | 3.7 (76.6) | PLO13 WOR2 CHA9 ACT3 HUM2 (29) | Was Robinson in league with Jackley? (Q15) | 2 | 2 | 3 | PR-18.4 |
| PM-19 | 19 | P1–P62 | 1,909 | 4.6 (81.3) | PLO11 WOR2 CHA6 ACT3 HUM2 MON1 (25) | Where is it, if not in either tower? (Q8, Q13) | 2 | 2 | 4 | PR-19.1, PR-19.8 |
| PM-20 | 20 | P1–P83 | 1,838 | 4.5 (85.7) | PLO9 WOR1 LEC1 CHA10 ACT3 HUM4 (28) | Same as Ch19; Robinson in jail again (Q7, Q8) | 3 | 3 | 4 | PR-20.4, PR-20.6 |
| PM-21 | 21 | P1–P53 | 1,622 | 3.9 (89.7) | PLO12 WOR3 CHA6 ACT2 HUM2 (25) | Is the loot in the old water tower? (Q13) | 4 | 4 | 3 | PR-21.4, PR-21.5 |
| PM-22 | 22 | P1–P61 | 1,583 | 3.8 (93.5) | PLO6 WOR4 CHA7 ACT14 HUM1 (32) | Will finding it clear Robinson? (Q7) | 5 | 4 | 1 | PR-22.8 |
| PM-23 | 23 | P1–P60 | 1,416 | 3.4 (97.0) | PLO15 WOR1 CHA7 ACT1 HUM5 (29) | Where did the $900 come from? (Q6) | 3 | 3 | 2 | PR-23.2, PR-23.8 |
| PM-24 | 24 | P1–P52 | 1,251 | 3.0 (100.0) | PLO5 WOR5 LEC1 CHA8 ACT5 HUM3 STR1 (28) | none (end) | 1 | 2 | 2 | PR-24.7, PR-24.8 |

Thirds (measured): Ch1–8 13,065 words (31.7%), Ch9–16 15,170 (36.9%), Ch17–24 12,928 (31.4%).

## 2. Tension curve (judgment; T column above)

```text
T   3  3  2  3  1  3  3  4  3  3  2  2  1  4  4  4  3  2  2  3  4  5  3  1
    ▄  ▄  ▂  ▄  ▁  ▄  ▄  ▆  ▄  ▄  ▂  ▂  ▁  ▆  ▆  ▆  ▄  ▂  ▂  ▄  ▆  █  ▄  ▁
Ch  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24
```

**Shape.** Three troughs and one run. The opening (Ch1–4) holds a steady 3 on the chase and the witnesses, then drops to the book's first low in Ch5, where a week passes and the horn prank fills the gap. The robbery and arrest (Ch7–8) lift it again. The middle sags twice: Ch11–13, while Fenton works offstage in New York and the boys wait (Ch13 is the second 1), then Ch18–19, where both towers come up empty and the search is told again and done again. The one sustained run is Ch14–16 (Jackley named, the train missed, the dying words), the only three chapters in a row at 4. The climb to the peak is short: Ch21 spends most of its length on a week's wait and a ride before the water towers appear, and Ch22 is the book's only 5. Ch23–24 are payoff, low by design.

## 3. Question ledger

"Open" is the chapter span from raise to answer. **FAST** = answered before it can build tension. **DORMANT** = unmentioned for 4+ chapters while open.

| Q | Question | Raised | Answered | Open (chapters) | Flag |
|---|---|---|---|---|---|
| Q1 | Who is the red-haired speed demon? | Ch1 P31 (car); Ch2 P6 (hair) | Ch14 P24, Red Jackley | Ch1–14 | OK; carried by the wig from Ch9 on |
| Q2 | Who stole Chet's roadster? | Ch2 P32 | Ch2 P58 (Frank's theory: the speeder); confirmed Ch14 P27–P28 | Ch2 | **FAST**: folded into Q1 within the chapter |
| Q3 | Where is the roadster? | Ch2 P32; into Bayport Ch3 P55 | Ch6 P45 | Ch2–6 | OK |
| Q4 | Why do the witnesses disagree on his hair? | Ch4 P31–P44 | Ch9 P24–P25, a wig; seeded by Norton's wig, Ch5 P29 | Ch4–9 | Silent Ch6–8, one short of DORMANT |
| Q5 | Who robbed Tower Mansion? | Ch6 P54 | False answer Robinson, Ch7 P29–P34; Jackley named Ch14 P24; confession Ch16 P37 | Ch6–16 | OK |
| Q6 | Where did Robinson get $900? | Ch7 P42 | Ch24 P44, a debtor's secret | Ch7–24 | **DORMANT** Ch9–17; answered by an offstage stranger with no clue planted (PR-24.6) |
| Q7 | Will Mr. Robinson be cleared? | Ch7 P29 | Arrested Ch8 P36; freed and sacked Ch10 P22–P27; rearrested Ch20 P9; cleared Ch23 P36 | Ch7–23 | OK; the book's spine |
| Q8 | Where is the loot? | Ch7 P9 | Not pawned Ch10 P56–P62; "old tower" Ch16 P39; found Ch22 P34–P35 | Ch7–22 | Silent Ch11–13; held under Q5 |
| Q9 | Whose wig is it, and who wore it? | Ch9 P21 | Maker's mark Ch11 P25; Morley Ch12 P39–P45; parole record Ch12 P62; Jackley Ch14 P24 | Ch9–14 | OK, but the decisive clue is withheld from the reader (PR-12.4) |
| Q10 | Who was the stranger on the grounds? | Ch9 P46–P52 | Only implied: Jackley meant to "hang around for a few days" (Ch16 P37) | Ch9–24 | **DORMANT** Ch10–24; never closed on the page |
| Q11 | Will Jackley live to confess? | Ch14 P41 | Ch16 P31–P40, in Fenton's report | Ch14–16 | OK; the tightest burst, but answered offstage |
| Q12 | Will Collig and Smuff catch the seven o'clock train? | Ch14 P93 | Ch15 P78 | Ch14–15 | OK |
| Q13 | Which "old tower"? | Ch16 P39–P41 | Doubt Ch17 P58–P61; dust reasoning Ch19 P19–P21; water tower Ch21 P45–P51 | Ch16–21 | OK; planted by the two towers (Ch7 P3, P6) and Jackley's railroad past (Ch14 P56) |
| Q14 | Why couldn't Jackley get away with the loot? | Ch16 P40 | Never | Ch16–24 | **DORMANT** Ch17–24; never closed |
| Q15 | Was the confession a hoax; was Robinson in league? | Ch18 P52–P56 | Collig's theory Ch19 P39–P43; disproved Ch22 P48, Ch23 P15–P19 | Ch18–23 | OK |
| Q16 | Will the boys win the reward? | Ch10 P4–P21 | Ch23 P58, two checks | Ch10–23 | **DORMANT** Ch17–21 (last named Ch16 P53, next Ch22 P11) |
| Q17 | Will Slim get back to school? | Ch10 P29–P31; leaves Ch11 P52 | Ch23 P47 | Ch10–23 | **DORMANT** Ch14–22 |
| Q18 | Can the boys prove themselves detectives? | Ch1 P2 | "Opposition" pact Ch10 P57–P61; Adelia's "real detectives" Ch23 P25; Ch24 P6 | Ch1–24 | Background; never stalls |

**Pattern.** The case questions (Q1, Q4, Q5, Q9, Q11–Q13) move often and well. The human questions go quiet: the $900 (Q6), Slim's schooling (Q17) and the reward (Q16) each vanish for five to nine chapters, and two small threads (Q10, Q14) are never closed. Tension peaks where a question is short (Q11, Q12, Q13).

## 4. Dead zones

Total: **14,040 words, 34.1% of the book** (measured). Of that, 3,861 words (9.4%) is comedy or payoff the brief names in B2 (the hayfield argument, Lem Billers and the horn, the alarm clock, Adelia, her flash in the tower, the banquet); the other 10,179 words (24.7%) is unprotected. The lecture budget in §5 overlaps DZ-1, DZ-2 and DZ-5; don't add the two totals.

| DZ | Where | Words (%) | What happens | Cut / compress (beats) |
|---|---|---|---|---|
| DZ-1 | Ch1 P7–P23 | 693 (1.7) | Fenton's biography, Bayport's census, the forgery case retold, the third wish for a mystery | Compress 01.6–01.7 and 01.12; keep one wish (01.13) |
| DZ-2 | Ch2 P8–P18 | 410 (1.0) | The boys fume; papers delivered; Chet introduced in narration | Compress 02.4 to one line; 02.7 overlaps 02.12 (PR-02.5) |
| DZ-3 | Ch3 P6–P45 | 713 (1.7) | The farmhands argue over cars; no clue comes of it | B2 keeps the argument; compress 03.7–03.9 |
| DZ-4 | Ch5 P41–P93 + Ch6 P2–P16 | 1,975 (4.8) | A week with no clues; Lem Billers and the auto horn; the walk to Willow Grove; the horn prank retold; a day of swimming summarised | B2 keeps the horn (05.16–05.26); cut the retelling 06.6; 06.8 is a day told in one line ("The day passed in the usual fashion of such days.") |
| DZ-5 | Ch7 P2–P8 | 506 (1.2) | Tower Mansion's history; Hurd and Adelia sketched | Keep the two towers (07.2, 07.5) and the "dyed" line (07.6); compress 07.3–07.4, 07.7 |
| DZ-6 | Ch11 P29–P49 | 689 (1.7) | Hat and coat handed over; Fenton's method; the packed club bag; bedtime talk | Compress 11.9–11.10, 11.13; 11.11 is one line |
| DZ-7 | Ch13 P2–P78 | 1,734 (4.2) | A week of waiting; Callie and Frank visit the Robinsons' new street | Brief B3 names it; the visit (13.14–13.22) shows Q7's cost, the walk there (13.12–13.13) and back (13.23–13.26) carry none |
| DZ-8 | Ch14 P2–P23 | 546 (1.3) | Fenton home, asleep; the boys go back to school; he teases them | Compress 14.2–14.6 to the teasing |
| DZ-9 | Ch16 P2–P21 | 442 (1.1) | The alarm-clock farce after the train has already gone | B2 keeps it; 16.5–16.6 (pails) can shrink |
| DZ-10 | Ch17 P2–P45 | 905 (2.2) | Permission to search; Hurd suspicious; Adelia; the walk to the tower door | B2 keeps Adelia (17.7–17.11); compress 17.12–17.16 |
| DZ-11 | Ch18 P2–P35 | 602 (1.5) | The boys tell the Applegates what the reader already knows | Cut 18.5–18.8 to one line; keep Adelia's "All nonsense!" (18.13) |
| DZ-12 | Ch19 P2–P18 + P23–P36 + P47–P62 | 1,472 (3.6) | The search retold to Fenton; Con Riley laughs, the town jeers; both towers searched again, then the grounds | Cut 19.1–19.4; keep Riley (19.12) and the sundown tableau (19.24); compress the second search 19.18–19.23 |
| DZ-13 | Ch20 P22–P83 | 1,388 (3.4) | Chums told; Fenton's stone wall; Perry pleads; the boys vow; Adelia's flashlight in the old tower | B2 keeps the flash (20.24–20.26); compress 20.12–20.17 to the low point (20.16) |
| DZ-14 | Ch21 P4–P38 | 1,129 (2.7) | Collig crows; Saturday ride; railway musing; lunch and a review of the case | Brief B3 names it; compress 21.4, 21.11–21.12, 21.14–21.15; keep Jackley's railway (21.13, 21.16) |
| DZ-15 | Ch24 P2–P40 | 836 (2.0) | The town's praise; the banquet and its cheers | B1's payoff; compress 24.3–24.4 and the cheers (24.16, 24.19) |

## 5. Lecture budget

Lecture paragraphs (measured): **2,034 words, 4.9%** of the book. Fenton's observation lesson (LB-4) is the only long one.

| LB | Ch | Paragraphs | Words | Content | Necessary? |
|---|---|---|---|---|---|
| LB-1 | 1 | P7–P8 | 168 | Fenton's career, Bayport's size, the boys' ambition restated (01.6–01.7) | No; one line of each |
| LB-2 | 1 | P18–P20 | 148 | The forgery case recapped between brothers (01.12) | No |
| LB-3 | 2 | P18 | 134 | Chet and his roadster in narration (02.7) | Partly: the roadster |
| LB-4 | 5 | P29–P38 | 438 | Norton's chestnut wig and the lesson in observation (05.8–05.11) | **Yes** for P29–P36: it plants the wig and Joe's tread study (06.10); P38 repeats it (PR-05.2) |
| LB-5 | 7 | P2–P8 | 506 | Tower Mansion's history and its owners (07.1–07.7) | Partly: the two towers and the new one's age |
| LB-6 | 10 | P56 | 32 | Jewel thieves are caught when they sell (10.15) | Partly: explains why the loot never surfaces |
| LB-7 | 11 | P38–P40 | 202 | Tracing a hat band, a coat and a wig (11.10) | Partly: sends Fenton to New York |
| LB-8 | 14 | P54–P56 | 201 | The chain recapped; Jackley's record (14.16–14.17) | Partly: P56 plants his railroad past for Q13 |
| LB-9 | 16 | P42 | 77 | Fenton's theory of the hiding (16.22) | Partly: points the reader at the mansion |
| LB-10 | 20 | P47 | 52 | "A detective is not a miracle man" (20.16) | Yes: the low point, in one paragraph |
| LB-11 | 24 | P4 | 76 | The public is fickle (24.3) | No |

Not counted as lecture: Fenton tells the whole Jackley chase in speeches (Ch14 P28–P53, PR-14.2), the book's best action told offstage.

## 6. Repetition

### 6a. Recaps of the clue chain

- Ch2 P49 and P55–P59: the wreck told to Chet, then four speeches reach one conclusion (02.18–02.22, PR-02.6, PR-02.7).
- Ch4 P6 and P16: the holdup told twice, by Harrity and by Collig (04.5, 04.9, PR-04.2).
- Ch9 P4–P5, P28 and P42: the chain three times in one chapter, by Joe, the narrator and Fenton (09.3, 09.12, 09.16, PR-09.2, PR-09.3).
- Ch10 P69 and P78: what they know, then the setback recapped (10.19, PR-10.6).
- Ch11 P11–P12: the hunch and the theory again (11.3–11.4, PR-11.1).
- Ch14 P54 and P56: Fenton's chain and the red-wig habit again (14.16, PR-14.4, PR-14.5).
- Ch16 P44: the dying words a second time, three paragraphs after the first (PR-16.6).
- Ch18 P5–P17: the whole Jackley story told to the Applegates (18.5–18.8).
- Ch19 P2–P11: the tower searches told to Fenton, the dying words again; the dust three times (19.1–19.5, PR-19.1, PR-19.2).
- Ch20 P8 and P25: the case against Robinson; that only the loot can clear him, eight times in the chapter (20.8, 20.10, PR-20.4).
- Ch21 P29–P36: the whole case reviewed over lunch (21.14–21.16).

### 6b. Other repeated beats

- **Searches of the mansion towers:** four (17.17–17.22, 18.16–18.20, 19.18–19.23, 20.24). Each finds nothing; only the first adds a clue (the dust).
- **A week skipped with nothing:** Ch5 P42 (05.13), Ch12 P62 (12.23), Ch13 P2 (13.1), Ch14 P2 (14.1), Ch21 P2 (21.1).
- **The boys' vow to find the loot:** 11.19, 19.14, 20.21, 20.28.
- **Collig and Smuff's echo act:** 04.8, 14.21, 21.4, 23.14 (PR-21.2).
- **"Eyes and ears open":** Ch5 P40, Ch9 P59, Ch20 P56, Ch24 P6.
- **Applegate's "as plain as the nose on your face":** PR-07.7, PR-08.6. **"I told you so":** 17.30, 21.4.
- **Cheers at the banquet:** five rounds (24.13, 24.16, 24.17, 24.19, 24.25; PR-24.8). **"Real detectives":** three times (PR-23.8).

## 7. Summary for the cover

- **More than half the dead-zone weight (7,698 words) sits in five places:** the week and picnic (DZ-4, 4.8%), Ch13 (DZ-7, 4.2%), the second search (DZ-12, 3.6%), Ch20 after the arrest (DZ-13, 3.4%) and Ch21's ride (DZ-14, 2.7%). Four of the five are the brief's waiting chapters (B3).
- **Some sags already hold a gathering.** DZ-4 is a picnic with swimming, games and a "triumphal procession" home on Chet's car (06.21); Ch13 crosses town to the Robinsons' poor street (13.12–13.14); Ch21 is a day out because "we’ve forgotten how to play" (Ch21 P13). Ch18 P58 already calls the boys a "searching party". Whether a party frames these, or the wait is cut, is open.
- **B4 limits the Ch13 and Ch20 options:** both sags are the Robinsons' trouble, which the brief says is never the joke.
- **Recaps cost little each but recur in 11 chapters (§6a).** Ch9, Ch18 and Ch19 carry three tellings apiece; B3 asks for one telling where a scene needs it.
- **Four tower searches find nothing.** The second (Ch19 P47–P62) repeats the first; the fourth is Adelia's flash, which B2 keeps.
- **The human questions go dormant** (Q6 for nine chapters, Q17 for nine, Q16 for five), and Q10 and Q14 never close. A thread that keeps one of them audible per chapter in Ch12–21 is an option; so is a closing line for Q14.
- **The tightest stretch, Ch14–16, is already party-shaped:** a gang, a prank, a crowd, a laugh. The brief's B3 changes the prank's target, so the burst's energy depends on the new target carrying the same timing (Q12).
- **The climb to the peak is late and short:** Ch21's turn comes at P39 of 53, after 1,129 words of ride and recap; Ch22 is the only 5.
