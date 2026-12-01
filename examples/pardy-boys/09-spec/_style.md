# Style sheet and bad-writing test (CR-18)

Every drafter gets this file with the chapter spec, the brief, `_threads.md` and the source paragraphs for the beats the spec keeps.

## 1. The default: copy the book

- Where the spec keeps a source beat, Dixon's paragraphs stay word for word. The drafter doesn't type them out: it edits `10-draft/chNN.edits` (the format is the docstring of `~/src/JABBIC/tools/applyedits.py`), and the tool builds `chNN.md` from the canon.
- Every chapter's script already lists every source paragraph, with the Hardy-to-Pardy swaps (CR-6). Keep those swaps. To cut a paragraph, delete its `P` line (and its swaps). To cut part of one, add `cut` or `swap` under it.
- A sentence changes for one of these reasons only, and every edit's comment names it with the CR: **SPEC** (the spec or a CR changes it), **CUT** (the spec compresses the beat: delete sentences, clauses or words; don't paraphrase what's left), **FIX** (it fails the bad-writing test, §2), **SEAM** (a few words joining kept text to a cut or to new text), **STYLE** (the rename, CR-6).
- Where the spec has a new beat (a party), write new text in the voice of §3, as `new "…"`, `add "…"` or `pre "…"` operations.

## 2. The bad-writing test

- **The question:** would a good line editor mark this *must fix*? "Could be better" isn't enough. When in doubt, leave it.
- **Fix:**
  - the ethnic and racial lines CR-21 lists, by the smallest cut;
  - plain errors and typos (CR-16): "clamored" for "clambered", "Once of them", "disspiritedly";
  - continuity slips the spec names (CR-16);
  - a recap the spec cuts (CR-15).
- **Leave alone:**
  - Dixon's said-bookisms and adverbs ("exclaimed Frank", "Joe said hastily"): they're his voice, and the cover's comedy needs his straight face;
  - period slang ("I’ll say!", "Gosh", "One thousand iron men!");
  - his exclamation marks;
  - the farmhands' and Kauffman's dialect (CR-21);
  - anything in `03`'s strengths (`ST-NN.k`) unless the spec changes it.
- **Make the smallest fix that works:** delete a word, delete a sentence, change a phrase, rewrite the sentence. Never rewrite a paragraph to fix one line.

## 3. Voice for new text

- **Dixon's register, not a modern one.** Past tense; plain, brisk sentences; the boys talk in short exchanges with tags ("declared Joe", "chuckled Frank"); the narrator explains a little more than it needs to and approves of the boys. No modern idiom ("okay" is fine in 1927 dialogue only if the source uses it; it doesn't, so don't).
- **The parties are 1927:** a portable phonograph and records, a ukulele, kazoos, paper hats, streamers, confetti, Japanese lanterns, lemonade, ice cream, cake, sandwiches, the Charleston, three cheers, a brass band (or the gang's kazoo version), a banner. **Never** beer, cider, wine, liquor, cigarettes or cigars at the boys' parties (B4).
- **The comedy comes from the straight face.** The narrator reports a party the way it reports a clue: soberly, in full. The boys are serious about their parties. No winks at the reader, no jokes about the series.
- **One party pun a chapter at most** (B4, CR-18), and it's a character's, not the narrator's.
- **Length:** a new beat is usually one to three paragraphs. The spec gives each a word budget.
- **Calibration** (the end of Ch8, CR-9; the drafter may use it):
  - Outside, the shadows of the two towers lay long across the lawn. Joe pulled a crumpled paper hat out of his pocket, looked at it, and put it back again.
  - “That’s the first party I ever saw go flat all at once,” he said.
  - “It isn’t over,” said Frank. “It’s only put off. The day Mr. Robinson is cleared, Slim and his mother and the twins are going to have the biggest party Bayport ever saw.”
  - “That’s a promise,” declared Joe.
  - They shook hands on it, solemnly, there on the driveway of Tower Mansion.

## 4. Mechanics

- Keep the source's typography: curly quotes (“ ” ‘ ’) and em dashes without spaces, in new text too. "Mr." in the canon is followed by a no-break space; anchors may type a plain space (the tool matches either).
- In a quoted argument, write `\"` for a straight double quote; curly quotes need no escape.
- Anchors: the shortest unique 3–8 words. `anchors.py rewrite` tidies them later.
- No markdown inside the text.

## 5. Build and review

- Build: `python3 -I ~/src/JABBIC/tools/applyedits.py work/source 10-draft/chNN.edits 10-draft/chNN.md` (from the book directory).
- Side by side: `python3 -I ~/src/JABBIC/tools/sidediff.py work/source 10-draft/chNN.md --from N --ids 10-draft/chNN.pdids.json`, then write `10-draft/chNN.side.md` (the command, the counts, and every new passage listed with its CR).
