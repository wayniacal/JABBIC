# The Pardy Boys: timeline and continuity (step 2)

This file gives one clock for *The Tower Treasure*: about fifty story days, from the Saturday of the shore road to the supper at Tower Mansion. It also records where each main character is on each day, and the holes in continuity and plot logic that a cover has to fix or keep on purpose. It records the source as written. Each K item ends on options for the cover; the decision log makes the choices.

The facts come from the reading notes `work/notes/chNN.md`, checked against `work/source/chNN.txt`. Every quote here passes `checkquotes.py`.

## Conventions

| ID | Meaning | Defined in |
|---|---|---|
| `TL-n` | Timeline row | this file |
| `K-n` | Continuity or logic problem | this file |
| `NN.k` | Beat, for example `14.12` | `work/notes/chNN.md`, `03-low-level.md` |

- Cites name a canon paragraph: `Ch7 P43` is paragraph 43 of `work/source/ch07.txt` as `applyedits.py --list 07` numbers it (P1 is the heading). The canon has no pages.
- **OFFSTAGE** marks an event that happens off the page. The cite in brackets is the paragraph that tells it.
- D1 is the Saturday of the shore road (Ch1 P4). The text fixes the weekdays through D11: D7 is a Friday (Ch5 P43), D8 a Saturday ("Next day was Saturday", Ch6 P2), D9 a Sunday, D10 a Monday and D11 a Tuesday.
- From Ch13 on, the source counts in loose weeks, so the day numbers carry a `~`. The working calendar puts Ch14 on Friday ~D28, the only weekday that keeps every school mention off a weekend and keeps the boys at school on school days (K-4). On that reading the find is Saturday ~D43 and the supper ~D50. The season runs from spring (Ch1 P4) to a "bright, sunny spring morning" (Ch21 P20) about six weeks later.
- Severity: HIGH means a reader would notice, or the plot logic fails. MED is a real but smaller hole. LOW is a nitpick or a typo.

## 1. Master timeline

| TL | Day / time | Ch & paragraph | Event (beat IDs) | Where key characters are |
|---|---|---|---|---|
| TL-1 | years before D1 | Ch14 P39, P56; Ch21 P27, P36 | **OFFSTAGE** [Ch14 P56; Ch21 P27]: Jackley works on the Bayport and Coast line near the Junction, steals from freight cars, serves time and turns professional crook (14.17, 21.13, 21.16). | Jackley: the Junction, then jail |
| TL-2 | "a few years" before D1 | Ch7 P6; Ch18 P22, P37 | **OFFSTAGE** [Ch7 P6]: Hurd builds the new tower. The old tower stays shut "for years" (07.5, 18.9, 18.15). | Applegates: Tower Mansion |
| TL-3 | last winter; one day before D8 | Ch7 P43; Ch8 P9 | **OFFSTAGE** [Ch7 P43]: sickness in the Robinson family puts them in debt. [Ch8 P9]: cleaning the library fireplace, Robinson finds the combination slip, reads it and puts it back (07.18, 08.3). | Robinsons: a wing of Tower Mansion |
| TL-4 | ~3 weeks before D1 | Ch12 P22, P43–P46 | **OFFSTAGE** [Ch12 P43]: during a performance, Jackley robs Morley's dressing room of half a dozen red wigs, a watch, money and a diamond ring. Morley reorders the Gobbo wig "about a month ago" (counted from D11) (12.7, 12.14–12.15). | Jackley, Morley: New York |
| TL-5 | before D1 | Ch2 P53–P57; Ch9 P15 | **OFFSTAGE** [Ch9 P15]: Jackley gets the plateless touring car, which Frank guesses is stolen (09.8). | Jackley: on the road to Bayport |
| TL-6 | D1 Sat, morning | Ch1 P2–P41 | The errand to Willowville; the speed demon on the shore road (01.1–01.22). | Frank, Joe: shore road. Fenton: home |
| TL-7 | D1 late morning | Ch2 P2–P15 | Near miss; Frank sees the red hair; papers delivered at Willowville (02.1–02.5). | Frank, Joe: shore road, Willowville |
| TL-8 | D1 late morning | Ch2 P58; Ch9 P42 | **OFFSTAGE** [Ch2 P58]: Jackley wrecks the touring car by the culvert near the Morton farm, tearing his wig, and walks to the farm (02.22, 09.9). | Jackley: Morton farm |
| TL-9 | D1, about 30 min before the boys arrive | Ch2 P38 | **OFFSTAGE** [Ch2 P38]: Jackley takes Chet's yellow roadster from the Morton garage (02.14). | Jackley: Morton lane, then the Bayport road |
| TL-10 | D1 late morning | Ch2 P19–P61 | The wreck; Chet's news; back to the wreck: no plates; three boys on two motorcycles give chase (02.8–02.24). | Frank, Joe, Chet: Morton farm |
| TL-11 | D1 late morning | Ch3 P2–P65 | The hayfield argument; Callie's smashed cakes; the thief passed "not ten minutes ago" (03.3–03.20). | the boys: road into Bayport. Callie: Mrs. Wills' |
| TL-12 | D1 late morning | Ch4 P10–P16, P44; Ch9 P25 | **OFFSTAGE** [Ch4 P16]: Jackley, wig off, tries to hold up Harrity at the steamboat office; Brown walks in; he flees in the roadster with the wig back on (04.9, 09.11). | Jackley: Bayport, then out of town |
| TL-13 | D1 (likely) | Ch6 P45, P51; Ch10 P90–P96 | **OFFSTAGE** [Ch10 P95–P96]: Jackley hides the roadster in a clearing off the old creek road near Willow Grove and dumps the wig, hat and coat (06.18, 10.25). | Jackley: Willow Grove woods, on foot |
| TL-14 | D1 late morning | Ch4 P2–P56 | Collig's office: two witnesses, short dark hair against long red hair (04.1–04.21). | the boys, Chet, Collig, Smuff, Riley: station |
| TL-15 | D1 evening | Ch5 P2–P41 | Fenton in the library: one man, not three; Norton's wig (05.1–05.12). | Frank, Joe, Fenton: home |
| TL-16 | D1 night | Ch4 P58 | No word from other towns; Smuff's search finds nothing (04.22). Order against TL-15 not stated. | police: Bayport |
| TL-17 | D2–D6 | Ch5 P42; Ch16 P37 | A week without clues (05.13). **OFFSTAGE** [Ch16 P37]: Jackley decides "to hang around for a few days". | Chet: hitching rides. Jackley: unknown |
| TL-18 | "last week" before D8 | Ch8 P24 | **OFFSTAGE** [Ch8 P24]: Robinson asks Hurd for an advance on his month's wages (08.7). | Robinson: Tower Mansion |
| TL-19 | D6 Thu, evening | Ch9 P46–P52 | **OFFSTAGE** [Ch9 P46]: Perry sees a stranger in a cap by the wall, "two days before the robbery"; a dog barks (09.18–09.19). | Perry: mansion window. Stranger: grounds |
| TL-20 | between TL-18 and D8 morning | Ch24 P44 | **OFFSTAGE** [Ch24 P44]: a debtor repays Robinson $900 and swears him to silence (24.22). | Robinson: Bayport |
| TL-21 | D7 Fri, after school | Ch5 P43–P93 | Chet's horn on Lem Billers; Con Riley gives up; the fishing plan for tomorrow (05.14–05.26). | Frank, Joe, Chet: Main Street, a hay wagon. Riley: beat |
| TL-22 | D7 night or D8 morning | Ch7 P22–P24; Ch16 P37 | **OFFSTAGE** [Ch7 P22; Ch16 P37]: Jackley opens the library safe and takes about $40,000 in jewels and bonds (07.10–07.11, 16.19). | Jackley: Tower Mansion library |
| TL-23 | D8 Sat, morning | Ch7 P43 | **OFFSTAGE** [Ch7 P43]: Robinson pays off a $900 note at the bank (07.18). | Robinson: bank |
| TL-24 | D8 ~noon, afternoon | Ch7 P9, P22 | **OFFSTAGE** [Ch7 P22]: Hurd finds the safe open near noon, reports to the police, then hires Fenton (07.8). | Hurd: mansion, station, Hardy house |
| TL-25 | D8 morning to late afternoon | Ch6 P2–P54 | Picnic at Willow Grove; Joe's tread; the roadster found; the parade into town; Smuff's news (06.1–06.23). | Frank, Joe, Chet, half a dozen chums: Willow Grove, then Main Street |
| TL-26 | D8 evening | Ch7 P10–P57 | Hurd leaves the Hardy house; the ride up; Robinson accused; Fenton's glass on the safe (07.9–07.23). | Frank, Joe, Fenton, Hurd: Tower Mansion |
| TL-27 | D8 evening | Ch8 P2–P59 | Through the library door; the $900 refused; arrest ordered; the family told (08.1–08.20). Arrest itself off the page. | Robinson: library, then custody. Perry, Mrs. Robinson, twins: their rooms |
| TL-28 | after D8, before the flight to NY (date unknown) | Ch16 P39–P40; Ch23 P19 | **OFFSTAGE** [Ch23 P19]: Jackley hides the gunny sack in the old water tower at the Junction (22.20). | Jackley: the Junction |
| TL-29 | D9 Sun morning | Ch9 P4–P60 | The wreck again; the tuft of wig; Perry in the library; the stranger (09.3–09.22). | Frank, Joe: shore road, home. Perry, Fenton: library |
| TL-30 | D9–D10 | Ch10 P23–P31 | **OFFSTAGE** [Ch10 P23–P31]: charge dropped; Robinson dismissed; the family moves out to a cheap house; he is turned away from jobs on D10 (10.7–10.9). | Robinsons: new house |
| TL-31 | D10 Mon, after school to late afternoon | Ch10 P2–P96 | The reward poster; Slim's news; Dad's pawnshop list; "opposition"; wig, hat and coat in the clearing (10.1–10.25). | Frank, Joe: post office, home, woods |
| TL-32 | D10 evening, night | Ch11 P2–P49 | The wig fits the tuft; the maker's mark; bedtime talk (11.1–11.13). | Frank, Joe, Fenton: home |
| TL-33 | D11 Tue | Ch11 P50–P63 | Fenton gone on the early train; "Red wig" in class; Slim leaves school, starts at the grocery D12; no Dad on the three o'clock (11.14–11.20). | Frank, Joe, Slim: school. Fenton: New York |
| TL-34 | D11, before a matinee | Ch12 P2–P57 | Wig firm, Kauffman, Morley's dressing room; the list with the watch number (12.1–12.19). | Fenton, Morley: New York |
| TL-35 | D11 to ~D19 | Ch12 P58–P63 | Secondhand store; police records; "over a week" later the parolee note (12.20–12.23). | Fenton: New York |
| TL-36 | ~D18, a school afternoon | Ch13 P2–P78 | Callie and Frank ride the street car to the Robinsons (13.1–13.26). | Frank, Callie: Robinsons' cottage. Slim: at work. Joe: not stated |
| TL-37 | ~D19 to ~D27 | Ch14 P28–P41 | **OFFSTAGE** [Ch14 P28–P41]: Fenton finds Morley's loot in Jackley's room and takes a room in the house; Jackley's jewel robbery; freight; New Jersey; the speeder smashup "not many miles from here"; a hospital in "a small city not far distant" (14.9–14.13). | Fenton, Jackley: New York, New Jersey, near Bayport |
| TL-38 | between ~D18 and ~D32 | Ch20 P12 | **OFFSTAGE** [Ch20 P12]: Robinson finds work "in the city" (20.5). | Robinson: the city |
| TL-39 | ~D28 Fri, small hours | Ch14 P2–P8 | Fenton home "by a train from the west"; sleeps through lunch (14.1–14.3). | Fenton: home. Frank, Joe: school |
| TL-40 | ~D28 afternoon | Ch14 P9–P109 | Red Jackley named; Collig and Smuff call; the doctor phones (14.4–14.30). | Frank, Joe, Fenton, Collig, Smuff: library |
| TL-41 | ~D28, after six to 7:00 | Ch15 P2–P78 | The gang; the ticking box at Rocco's stand; Collig and Smuff miss the seven o'clock (15.1–15.27). | Frank, Joe, Chet, Tony, Phil, Biff, Jerry: Rocco's corner. Collig, Smuff: station |
| TL-42 | ~D28, about 7:30 | Ch16 P2–P22 | Riley douses the alarm clock; the crowd laughs; Fenton is on the train (16.1–16.12). | Fenton: the hospital city |
| TL-43 | ~D28, late night | Ch16 P31–P40 | **OFFSTAGE** [Ch16 P35–P40]: Jackley confesses, says "I hid it in the old tower" and dies (16.17–16.20). | Fenton, Jackley: hospital |
| TL-44 | ~D29 Sat, breakfast | Ch16 P23–P56 | Fenton jubilant; the den; the search handed to the boys (16.13–16.28). | Frank, Joe, Fenton: home |
| TL-45 | ~D29 mid-morning to near noon | Ch17 P2–Ch18 P62 | The old tower, five floors of dust; Adelia; the new tower with Hurd; "searching party" (17.1–18.29). | Frank, Joe, Hurd, Adelia: Tower Mansion |
| TL-46 | ~D29 late morning, all day | Ch19 P2–P36 | Fenton dumbfounded; the walk downtown "in the morning sunshine"; Riley laughs; jeers all day (19.1–19.14). | Frank, Joe: Main Street |
| TL-47 | ~D29 later | Ch19 P32, P37–P46 | **OFFSTAGE** [Ch19 P32, P38]: Riley tells Collig, who calls on Hurd; Fenton wins a second search (19.15–19.17). | Fenton, Hurd, Collig: Tower Mansion |
| TL-48 | ~D30 Sun, morning to sundown | Ch19 P47–P62 | Both towers and the grounds searched; nothing; Fenton begins to doubt Robinson (19.18–19.25). | Frank, Joe, Fenton, Hurd, Adelia: Tower Mansion |
| TL-49 | ~D31–D32 | Ch20 P2, P12 | Two quiet days. **OFFSTAGE** [Ch20 P12]: on the second night Smuff fetches Robinson from his job; Callie and Iola visit the Robinson girls (20.1, 20.5). | Robinson: custody. Callie, Iola: Robinsons' |
| TL-50 | ~D33 Wed, morning to lunch | Ch20 P2–P33 | News on the way to school; recess; Fenton calls it a stone wall (20.2–20.12). | Frank, Joe, Callie, Iola, Chet and chums: school. Fenton: home |
| TL-51 | ~D34 or later, ending at dusk | Ch20 P34–P81 | Perry pleads with Fenton; the walk; Adelia's flashlight in the old tower (20.13–20.28). | Perry: Hardy house. Frank, Joe: mansion grounds. Adelia: old tower |
| TL-52 | ~D33 to ~D42 | Ch21 P2–P11 | A week; Robinson "held for trial"; Collig crows (21.1–21.5). | Robinson: custody |
| TL-53 | ~D43 Sat, morning to lunch | Ch21 P12–P53 | The outing west; two hours' ride; the Bayport and Coast; "Two water towers" (21.6–21.25). | Frank, Joe: a grove above the Junction |
| TL-54 | ~D43, lunchtime | Ch22 P2–P61 | The rotten ladder; the gunny sack; the ride home (22.1–22.32). | Frank, Joe: old water tower |
| TL-55 | ~D43 afternoon | Ch23 P3 | **OFFSTAGE** [Ch23 P3]: the boys tell Fenton; he and Hurd set up the surprise; Collig brings Robinson (23.2). | all: to Tower Mansion |
| TL-56 | ~D43 afternoon | Ch23 P2–P60 | The sack on the library table; Robinson cleared and rehired; the $900 still a promise; two checks (23.1–23.29). | Frank, Joe, Fenton, Hurd, Adelia, Collig, Smuff, Robinson: library |
| TL-57 | ~D43–D49 | Ch23 P40; Ch24 P2–P8 | The sensation lasts "almost a week". **OFFSTAGE** [Ch23 P40, P46]: formalities; Robinson freed and back at the mansion (24.1–24.6). | Robinsons: Tower Mansion |
| TL-58 | ~D50, evening | Ch24 P13–P52 | Supper at Tower Mansion; Slim tells the $900; Hurd's welcome (24.8–24.28). | Frank, Joe, Slim, Chet, Biff, Jerry, Phil, Tony, Adelia, Hurd: dining room. Robinson: not mentioned |

## 2. Where is everyone

D1 to D11 (the weekdays here are fixed by the text)

| | D1 Sat | D2–D7 | D8 Sat | D9 Sun | D10 Mon / D11 Tue |
|---|---|---|---|---|---|
| Frank, Joe | shore road, Willowville, Morton farm, station, home | school; D7 the hay wagon | Willow Grove; Main Street; Tower Mansion | the wreck; home | school; woods (D10); school (D11) |
| Fenton | home | home (reports) | home; Tower Mansion | library with Perry; sees Hurd and the police | home (D10); New York (D11) |
| Chet | farm; the chase; station | hitching rides; D7 the wagon | Willow Grove; drives the roadster home | not seen | not seen |
| Slim (Perry) | not seen | at the mansion; D6 sees the stranger | mansion hallway (missed the outing) | Hardy library | street (D10); leaves school (D11) |
| Mr. Robinson | mansion | asks an advance; is repaid $900 | pays the note; accused; arrested | custody | freed, dismissed, moved; job-hunting |
| Applegates | mansion | mansion | mansion; Hurd at the station and Hardy house | mansion | poster up (D10) |
| Jackley | wreck, roadster, holdup, Willow Grove woods | near Bayport; D6 the grounds (if the stranger) | the safe, then the Junction (date unknown) | unknown | New York (by then or soon after) |

~D12 to ~D50 (approximate from here; see K-4)

| | ~D12–D27 | ~D28 Fri | ~D29–D30 | ~D31–D42 | ~D43 Sat | ~D50 |
|---|---|---|---|---|---|---|
| Frank, Joe | school; Frank at the Robinsons ~D18 | school; Rocco's corner | towers; Main Street; towers again | school; mansion grounds at dusk | the Junction; mansion library | supper at the mansion |
| Fenton | New York, New Jersey, the chase | home; hospital city at night | home; second search ~D30 | home, downcast | home; mansion library | not at supper |
| Chet | school | the gang at the prank | not seen | recess ~D33 | not seen | supper |
| Slim (Perry) | grocery job | not seen | not seen | Hardy house (~D34+) | not present | supper; tells the $900 |
| Mr. Robinson | job-hunting; later works "in the city" | working | working | custody, held for trial | library, cleared | presumably the mansion; not at the table |
| Applegates | mansion | mansion | mansion; both searches | Adelia's flashlight | library | Adelia hosts; Hurd joins late |
| Jackley | New York; flight; smashup | hospital; dies that night | dead | dead | dead | dead |

## 3. Continuity and logic problems

### K-1 · HIGH · The dust test that nobody runs on the new tower (TL-45, TL-46, TL-48; 17.17–17.18, 18.15, 19.9)

The old tower's dust is the book's proof that no one has been there: no footprints, and "even dust on the doorknob, when Mr. Applegate let us in" (Ch19 P20). The new tower is dusty too; Hurd is surprised "to find out that the new tower was dusty" (Ch18 P37). Nobody looks at its floors. The same test would have settled the new tower in a minute, and the book searches it twice by hand instead. The dust's age also drifts: "at least a year" (Ch17 P47), then "No one had been there in weeks" (Ch19 P4). And the door of a tower "closed for years" (Ch18 P22) is found "unlocked" (Ch17 P38). A cover could have the boys check the new tower's dust and find it untouched too, which would make the second search a formality forced on them by the adults. It could cut the dust from the new tower, or keep the lapse as the boys' mistake.

### K-2 · HIGH · The water-tower clue is planted off the page (TL-1, TL-43, TL-53; 14.12, 14.17, 21.13, 21.16)

The solution turns on Jackley being a railwayman who knew the Junction. On the page, Ch14 gives only that he once worked "not many miles from here" (Ch14 P39) for "the railroad" (Ch14 P56). In Ch21 Frank names the line and asks "Don’t you remember Dad telling us that?" (Ch21 P27), and Joe adds "He said it was along the right of way near the State road." (Ch21 P36). Neither fact is in Ch14. The water towers appear for the first time in Ch21. A reader can't solve this mystery ahead of the boys, and the brief asks that it work "fairly" (B4). A cover could have Fenton name the Bayport and Coast in Ch14 and give the section-hand detail there, or plant a water tower earlier (on the road to Willow Grove, say). It could also let the long blind spot stand, since the Ch16 notes ask the cover to keep it.

### K-3 · HIGH · The $900 promise (TL-3, TL-18, TL-20, TL-23, TL-56, TL-58; 07.18, 08.6, 21.2, 23.20, 24.22)

Robinson keeps silent through two arrests, a dismissal, his family's move to the poor street and a trial at which "he would be sentenced to imprisonment" (Ch21 P3). He does it to spare a debtor a lawsuit from two other creditors (Ch24 P44). In the library he says "I can in a few days, perhaps; but I’ve promised to keep silent about that money." (Ch23 P43). A week later Slim tells the whole thing at supper, adding "And when my Dad makes a promise he keeps it." (Ch24 P44), while telling it. Robinson isn't at the table, and the narrator admits "few of them had thought of the affair of the nine hundred dollars" (Ch24 P45). Hurd also knows that Robinson "didn’t have more than one hundred dollars to his name a few days ago" (Ch7 P43) and that he paid the note the same Saturday morning; the book doesn't say how. A cover could have Slim say the debtor has now released his father, or have Robinson tell it himself. B1 has the boys promise the Robinsons a party, so the reveal could land there. The cover could also keep the narrated version and let the promise read as stubborn honor.

### K-4 · MED · The weeks don't land on school days (TL-36 to TL-53; 13.1, 14.1, 19.18, 20.1)

The weekdays are fixed through D11 (Tuesday). Then Ch13 comes after "an entire week" (Ch13 P2), and "It was another week before Fenton Hardy returned to Bayport." (Ch14 P2). Ch14 is a school day: "Mr. Hardy was still sleeping when they left for school that morning" (Ch14 P4). Then come the first search, the second search the "following morning" (Ch19 P47), "For two days after the unsuccessful search" nothing happens (Ch20 P2), and on the third day Callie meets the boys on the way to school. If Ch14 falls on a Tuesday, as the plain count of weeks gives (~D25), that walk to school falls on a Sunday. Mondays and Tuesdays fail the same way. Wednesday and Thursday work only if the boys skip one or two school days for the searches, and the text never mentions it. Friday (~D28) is the only reading that works cleanly, with ten days instead of seven between Ch13 and Ch14 and the second search on a Sunday. A cover could state the weekdays (Ch14 a Friday), add a line about cutting school, or leave the calendar loose.

### K-5 · MED · Spring, then a "summer morning" (TL-6, TL-11, TL-25, TL-40, TL-53; 01.3, 03.10, 06.5)

Ch1 sets the story on "a morning in spring" (Ch1 P4), and Ch2 P19 repeats the spring sunlight. The same Saturday, the hayfield sits "in the drowsy summer morning" (Ch3 P39). Willow Grove is empty because it is "somewhat early in the season" (Ch6 P12), yet the boys swim three times in the river. Ch14 is a hot day (Ch14 P58), and the find is on a "bright, sunny spring morning" (Ch21 P20). The brief fixes spring 1927 (B5). A cover could change "summer" to "spring" in Ch3 and let the hot day and the swim stand as a warm late spring.

### K-6 · MED · Gasoline speeder or handcar (TL-37; 14.12, 18.6)

Fenton says Jackley "managed to steal a railway gasoline speeder" (Ch14 P39). Frank, telling the Applegates, says "when he tried to escape on a railroad handcar" (Ch18 P13). A handcar is pumped by hand and can't outrun a chase. A cover could use speeder in both places, or let Frank get it wrong and have Adelia catch him.

### K-7 · MED · Morley's stolen watch is on his table (TL-4, TL-34; 12.14, 12.18)

Morley says the thief "grabbed my watch and money and a diamond ring" (Ch12 P43). Ten paragraphs later "Morley glanced at his watch, lying beside the mirror, face up" (Ch12 P54). He has also just handed Fenton the list with "Number of the watch" on it (Ch12 P53). A cover could call it a new watch or a borrowed one, give him a clock on the wall, or drop the watch from the stolen list.

### K-8 · MED · A combination too simple to forget, which Robinson can't remember (TL-3, TL-27; 08.3, 08.9)

Perry says "The combination was so simple that anyone could remember it if he read it once." (Ch8 P9). Minutes later his father tells Applegate "I don’t think I could remember it accurately right now." (Ch8 P31). Read one way, Robinson is shading the truth to save himself, which works against the honest man the book needs. A cover could make the combination hard, have Perry exaggerate, or have Robinson admit he does remember it.

### K-9 · MED · How Jackley opened the safe (TL-19, TL-22, TL-43; 07.11, 16.19)

Fenton finds the safe was opened by "someone who knew the combination or else by a very clever crook" (Ch7 P24). Jackley's confession gives only "He entered the place and opened the safe." (Ch16 P37). The book never says how. The combination slip on Hurd's desk by an open window (Ch8 P9) and Perry's stranger on the grounds two days before (Ch9 P46) both sit unused. A cover could join them: the stranger reads the slip through the window, which also clears Robinson on the page. It could also leave the method a mystery.

### K-10 · MED · Freed, dismissed and moved in two days (TL-27, TL-29, TL-30; 09.20, 10.7–10.9)

Robinson is arrested on Saturday evening, and on Sunday Fenton still expects his release (Ch9 P55). On Monday afternoon Slim says the charge is dropped, "we’ve had to move out of Tower Mansion", the family has "rented a small house" and "Dad tried two or three places this afternoon" (Ch10 P27–P31). On Monday Perry also "looked much happier than he had been the previous evening" (Ch10 P22), but the boys saw him on Sunday morning. A cover could spread this over a few more days (Ch10 could fall later in the week), or keep the speed as Hurd's spite.

### K-11 · MED · Collig and Smuff miss one train and give up (TL-40 to TL-43; 14.24, 15.27, 16.12)

The whole prank exists to make the police miss the seven o'clock, and "The seven o’clock train had left half an hour before." (Ch16 P22). Jackley lies in "a small city not far distant from Bayport" (Ch14 P53), yet nobody tries a later train or the road. Fenton reaches the dying man first only because the chief stops trying. The book also never says how Collig heard about the chase, though Fenton "had no idea that news of the capture of Jackley had reached Bayport" (Ch14 P84). A cover that keeps the prank (B3 keeps its job and changes its target) could give the delay a reason to last all night, or have Collig decide the "bomb" needs him in Bayport.

### K-12 · MED · Why the loot is two hours away (TL-13, TL-22, TL-28; 16.20, 16.22, 21.12, 23.10)

Jackley abandons the roadster on D1 and has no car for the robbery a week later. The boys ride "For more than two hours" (Ch21 P22) to reach the Junction, yet Fenton places Jackley's old work "not many miles from here" (Ch14 P39). Jackley carries $40,000 there, climbs the water tower's ladder and leaves it, and Fenton admits "Just why he couldn’t get away with the loot and why he hid it in the tower, I don’t know." (Ch16 P40). He also says Jackley would "hang around for a few days" (Ch16 P37), but the robbery comes a week after the holdup. Fenton's circulated jewel list (Ch10, 10.14) could explain why he couldn't sell the jewels, but the bonds and the trip stay unexplained. A cover could have Jackley ride a freight west along his old line, or keep the gap as the book's.

### K-13 · LOW · "They found it this morning" (TL-53 to TL-56; 21.12, 22.1, 22.30, 23.11)

The boys ride two hours, stop in the grove to eat, and run for the tower; they come back "Although they had only partly finished their lunch" (Ch22 P58). Hurd tells Collig "They found it this morning." (Ch23 P22). The scene runs that afternoon after another two-hour ride. A cover could have Hurd say "today" or "at noon".

### K-14 · LOW · Study, library and den (TL-15, TL-31, TL-32, TL-44; 05.1, 10.18, 16.15)

Fenton works in the library (Ch5 P2, Ch9 P30, Ch11 P13, Ch14 P10), but the boys leave "their father’s study" (Ch10 P63), and Ch16 adds "the den off the library" (Ch16 P30). A cover could use one room throughout or keep the den as a second room.

### K-15 · LOW · The fishing trip becomes a picnic (TL-21, TL-25; 05.15, 06.4–06.8)

Joe invites Chet with "A bunch of us are going fishing up near the dam." (Ch5 P46). The next day the gang votes on where to go, picks Willow Grove because "It was an ideal place for a picnic" (Ch6 P12), and swims; nobody fishes. A cover could make the plan a picnic from the start, or let the vote change it on the page. B1's party framing may want the change shown.

### K-16 · LOW · The roadster's low gas (TL-9, TL-12, TL-13, TL-25; 02.23, 06.19)

Chet says "There was only a little bit of gas in the roadster anyway." (Ch2 P60). Jackley then drives into Bayport, out of town and down the creek road. A week later "the roadster was in perfect condition and the engine ran smoothly" (Ch6 P51), and it carries a crowd of boys home without a stop. A cover could make an empty tank Jackley's reason for leaving the car in the woods, and have the boys push or refuel it, or cut Chet's line.

### K-17 · LOW · The wreck's age and the roads (TL-7, TL-8, TL-10, TL-29; 02.9, 02.18, 09.5)

The car passed the boys that morning, yet Frank says "Probably this wreck is a day or so old" (Ch2 P24) and leaves. The wreck sits on a cross-country road near the Morton farm (Ch2 P18–P19), but in Ch9 the boys go back "along the shore road". It lies there a week, stripped of its tires, and no one reports it; Frank notes its engine number (Ch9 P14), which never comes up again. A cover could cut Frank's guess and say which road the wreck is on.

### K-18 · LOW · Where the Robinsons live, and who is where (TL-30, TL-36, TL-38, TL-49; 10.9, 13.7, 13.12, 20.5)

Slim says "We’ve rented a small house just outside the city" (Ch10 P31). Callie calls it "in one of the poorest sections of the city" (Ch13 P19), a long street-car ride away. Robinson "has been working in the city lately" (Ch20 P12) and "Smuff should be back by now", which suggests another town. Joe is absent from the whole Ch13 visit with no reason given. A cover could settle the address, name the city, and give Joe a reason.

### K-19 · LOW · Robinson's legal status (TL-27, TL-30, TL-52, TL-56, TL-57; 21.2, 23.19)

He is held for trial and brought to the library as the chief's prisoner. Fenton says "There will be formalities, of course" (Ch23 P40), and Hurd rehires him on the spot. By Ch24 he is simply free. A cover could add one line of release in Ch24, or leave it.

### K-20 · LOW · Threads that go nowhere (TL-12, TL-14, TL-19, TL-35, TL-47, TL-51; 04.17, 09.18, 12.20, 18.22, 20.25)

Henry J. Brown, given a "prosaic name" (Ch4 P42), never returns. Perry's stranger in a cap is never confirmed as Jackley. The secondhand store's hat and coat lead nowhere. Hurd's accomplice theory (Ch18 P52) and Collig's alert to other towns (Ch4 P56) are dropped. Adelia's own flashlight search (Ch20) earns no later mention. A cover could pay off the stranger (see K-9) and Adelia's search (her compliment in Ch23 is the obvious place), and let the rest go.

### K-21 · LOW · Small slips

- Collig for Riley: Collig calls on Hurd "as soon as Collig had told him" (Ch19 P38); Riley carried the tale to the station (Ch19 P32).
- Ch19 P19 and Ch19 P21 are both tagged Frank with an untagged line between; one is Joe's.
- Con Riley is "Policeman" (Ch4 P4, Ch19 P24) and "Constable" (Ch5 P73).
- Callie says "You needn’t bother to drive me up." (Ch3 P62) to three boys on two motorcycles.
- On the working calendar Morley's "matinee" (Ch12 P56) falls on a Tuesday, an unusual day for a matinee.
- "Once of them leetle trucks" (Ch3 P29) is the source's typo for "One".
