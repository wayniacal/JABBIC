# Review 1: cold read 1

Written 2026-12-01 from two cold reads of the same manuscript: `work/history/cold-read-1a-notes.2026-12-01.md` and `cold-read-1b-notes.2026-12-01.md`, snapshotted read-only before this file was written. Delegate mode: each item's `You:` line is the LLM's decision, logged as CR-33 to CR-38 with `By: LLM (delegated)`.

Who's who: Frank and Joe Hardy (16, 15); Chet Morton, their chum; Fenton Hardy, their father; Hurd and Adelia Applegate, of Tower Mansion; Henry Robinson, the caretaker, and his son Slim; Chief Collig, Detective Smuff and Con Riley, the police; Rocco, a fruit seller; Red Jackley, the thief.

**The read in a paragraph.** Grades 6 (1a) and 5 (1b). Both call it a finished, fair boys' mystery whose "Tardy" motif "cleverly turns into the solution" (1b) and gives the formula "a spine" (1a). Their paths to the next point agree: (1) Ch15's bomb hoax on an Italian fruit seller, with the Black Hand jokes, is the one passage that would get the book refused (both, severity 3); (2) the mystery leaves its own questions open (why Jackley "couldn't get away", Adelia's night search, the railway briefing Dad never gave) (both); (3) small tripwires: "pretty white", Adelia's hair, Chet stood up a second time without a word, the $900 promise reading as shabby (both). Shared findings: 17 of 30 (1a) and 29 (1b); top-ten overlap 5 (the hoax, "couldn't get away", the railway plant, "pretty white", Adelia's search).

## 1. Robust: both readers (fix first)

- **R1-1 · The hoax on Rocco** (FR1a-18, FR1b-15; severity 3 both)
  - Chapter 15: "He was a simple, genial soul, who believed almost everything he heard and was of an excitable nature."
  - CR-17 kept the Black Hand as the plot's lever; both readers say the caricature and the frightened bystander would stop a modern reader.
  - **Decision:** move the hoax off Rocco and onto the police. Cut the Black Hand talk (keep Joe's "I'd like to put a bomb under his old police station", which now becomes the plan); cut Rocco's stand and his scenes; the package goes under the bench by the police station door; Phil, loitering, "finds" it ticking as Collig and Smuff come out for the train. Ch16: Riley soaks it on the station steps; the crowd gathers there; Rocco's lines go. The alarm clock, the soaking, Riley's sickly smile and the missed train stay (CR-2). Supersedes CR-17 in part.
  - You: fix as suggested (CR-33).
- **R1-2 · "Pretty white"** (FR1a-12, FR1b-10): Ch10 → "pretty decent".
  - You: fix (CR-34).
- **R1-3 · Why Jackley "couldn't get away"** (FR1a-20, FR1b-16): Ch23, in Fenton's explanation, one or two sentences: the railway police were watching the yards for him after the robbery, so he hid the sack where he knew nobody went and rode a freight out empty-handed, meaning to come back.
  - You: fix (CR-35).
- **R1-4 · Dad never told them where Jackley worked** (FR1a-28, FR1b-23; and the distance, FR1a-27, FR1b-22): Ch14, Fenton's "he once worked not many miles from here" gains *on the Bayport and Coast, along the right of way near the State road*. Ch21: the dawdling eats the morning, so the ride itself is shorter: "For more than two hours they rode" becomes about an hour.
  - You: fix (CR-35).
- **R1-5 · Adelia's hair** (FR1a-22, FR1b-17): Ch17 "a faded blonde woman" → a thin-featured woman with hair dyed a dusty black (Ch7's dye).
  - You: fix (CR-34).
- **R1-6 · Adelia's night search goes nowhere** (FR1a-25, FR1b-20): Ch23, Adelia admits she went up the old tower herself one night with a flashlight and found nothing but dust; it sharpens her compliment.
  - You: fix (CR-35).
- **R1-7 · Chet stood up again, silently** (FR1a-26, FR1b-21): Ch24 at the banquet, Chet, one line: they stood him up for lunch the day they found it, and he'll forgive them, since being late lost him a car and found them a fortune.
  - You: fix (CR-36).
- **R1-8 · The $900 promise reads as shabby** (FR1a-30, FR1b-28): Ch24, Slim's explanation: the man was an old friend down on his luck, who would have been sued and ruined if the others had heard he paid Robinson first. Keep the promise.
  - You: fix differently (CR-36).
- **R1-9 · The nickname arrives in Ch4** (FR1a-2, FR1b-4): Ch1, in the new lateness exchange, Joe adds that they don't call them the Tardy boys at school for nothing; Ch4's coinage to Collig then confirms it. Eight uses in all.
  - You: fix (CR-37).
- **R1-10 · Two meeting places for the picnic** (FR1a-8, FR1b-7): Ch6 meets at the crossroads only.
  - You: fix (CR-34).
- **R1-11 · The Ch9 aphorism** (FR1a-10, FR1b-9): cut "When you come late, you find what the first comers left behind…"; keep the two short lines before it; fix the attribution of "I see it now!".
  - You: fix (CR-34).
- **R1-12 · The farmers' argument overstays** (FR1a-5, FR1b-3): Ch3, halve it by deletion; keep the deaf "Eh?" and Joe's "We gave those farmers more than that."
  - You: fix (CR-34).
- **R1-13 · Dad gives the wig back** (FR1a-14, FR1b-12): Ch12, he promises it back once the case is closed.
  - You: fix (CR-34).
- **R1-14 · "The Tower Treasure" capitalized** (FR1a-24, FR1b-19): Ch20 → "the Tower case".
  - You: fix (CR-34).
- **R1-15 · The last two lines** (FR1a §5, FR1b-29): Ch24 ends on Hurd's invitation and the boys' yell; cut Frank's "pretty good old scout" and Joe's reply.
  - You: fix (CR-36).
- **R1-16 · The horn prank** (FR1a-7, FR1b-5): kept against both readers. It's Dixon's comedy, already trimmed (CR-22), and the genre carries plot-free fun.
  - You: stet.
- **R1-17 · The opening exposition** (FR1a-3, FR1b-1): kept: Dixon's first page, and the new lateness lines arrive within it.
  - You: stet.

## 2. One reader, fixed (cheap and right)

- **R1-18 · Doubled chapter headings** (FR1a-1): drop P1 (Dixon's "I: The Speed Demon" line) from every script, and build the cover with `cover.py --titles`, so each chapter has one heading, "Chapter 1: The Speed Demon".
  - You: fix (CR-38).
- **R1-19 · Fenton's reaction offstage** (FR1a-29): Ch23 p.3, one line from Fenton when the boys bring him the sack: he told them to wait until they were through school, and it seems they couldn't wait.
  - You: fix (CR-37).
- **R1-20 · Applegate forgets them** (FR1a-21; compile CP-K-5): Ch17, a gruff recognition instead.
  - You: fix (CR-34).
- **R1-21 · Adelia's wrong tower** (FR1b-26): Ch23 "old tower" → "new tower".
  - You: fix (CR-34).
- **R1-22 · Small slips** (FR1a-6 "met" → "passed" in Ch5; FR1b-11 "the previous evening" → "the day before" in Ch10; FR1b-14 the comma splice in Ch14; FR1b-18 "in weeks" → "in a year" in Ch19).
  - You: fix (CR-34).
- **R1-23 · The refrain is overplayed** (FR1a-13): cut Ch10's "We're late even with our ideas"; the rest stay (1b protects four of them).
  - You: fix in part (CR-34).

## 3. Kept against the reader

- **R1-24 · The solution found by luck** (FR1b-25): the lateness puts them on the road; Dixon's reasoning scene (Ch21) does the rest, now with the railway planted in Ch14 (R1-4) and Joe's "too much of a hurry" (CR-29).
  - You: stet.
- **R1-25 · The big action offstage** (FR1a-17), **the Robinsons' relief offstage** (FR1b-27), **Frank's promise to Mrs. Robinson** (FR1b-13): Dixon's shape; a new scene is beyond B6.
  - You: stet.
- **R1-26 · The wig logic** (FR1a-9): Dixon's order, with CR-21's clause.
  - You: stet.
- **R1-27 · Smaller notes** (FR1a-4, -11, -15, -16, -19, -23; FR1b-2, -6, -8, -24): Dixon's, severity 1, one reader each.
  - You: stet.

## Per drafter

- **Drafter G** · Ch1–10: R1-9 (Ch1), R1-12 (Ch3), R1-22 (Ch5, Ch10), R1-10 (Ch6), R1-11 (Ch9), R1-2, R1-23 (Ch10).
- **Drafter H** · Ch12–17: R1-13 (Ch12), R1-4 (Ch14), R1-22 (Ch14), R1-1 (Ch15–16), R1-5, R1-20 (Ch17).
- **Drafter I** · Ch19–24: R1-22 (Ch19), R1-14 (Ch20), R1-4 (Ch21), R1-3, R1-6, R1-19, R1-21 (Ch23), R1-7, R1-8, R1-15 (Ch24).
- The coordinator does R1-18 (P1 in all 24 scripts) after the drafters finish.
- **Shared facts:** Jackley worked on the Bayport and Coast, along the right of way near the State road (Ch14, Ch21, Ch23 agree). The bomb is under the bench by the police station door (Ch15, Ch16, and any later mention: Ch20 p.29 Jerry's recollection). Eight nickname uses: Ch1, 4, 15, 19, 21, 23, 24 (Chet's line may use it or not; Jerry's toast stays).
