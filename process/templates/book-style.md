# BOOK: style sheet and bad-writing test

<!-- 09-spec/_style.md (PLAYBOOK step 6): every drafter reads it with the chapter spec and _threads.md.
     Short: one screen per section. Worked examples: examples/tardy-boys/09-spec/_style.md,
     pardy-boys/09-spec/_style.md, bardy-boys/09-spec/_style.md. Delete this comment. -->

## 1. The default: copy the book

- Where a spec keeps a beat, the author's paragraphs stay word for word. The drafter never types them out: it writes `10-draft/chNN.edits`, and `applyedits.py` copies the text from canon.
- A sentence changes for one of these reasons, named with its CR in the edit's comment:
  - SPEC: the spec or a CR changes it;
  - CUT: the spec compresses the beat; delete words, don't paraphrase what's left;
  - FIX: a continuity slip or typo the spec lists;
  - SEAM: a few words joining kept text to a cut or to new text;
  - STYLE: a trim the brief names (dated material, a tic), and nothing else;
  - EPUB: the source's own damage.
- The author's habits stay in kept text. Name the ones a drafter might be tempted to "fix" (tags, adverbs, exclamation marks).

## 2. The bad-writing test

Leave a kept sentence alone unless it is one of a short list, for example: a slip `05` lists (K-n), a recap the spec cuts, a line the cover's idea contradicts, a passage the brief removes (B3). Everything else stays.

## 3. The voice for new text

- The author's register: tense, distance, paragraph length, how characters talk.
- How long new text may run (a line of dialogue, a sentence or two; a paragraph over N words needs the spec's reason).
- What never appears: modern idiom, irony aimed at the book, winks at the reader.
- The cover's own word or device, and where it may appear (dialogue only, once a chapter).
- Punctuation: the source's quotes and dashes.

## 4. Content limits

From the brief (B5), absolute. Reports count such lines and never quote them.

## 5. Calibration

One source paragraph (cited), then the same paragraph as the cover changes it, then a line on why the change passes the test.

## 6. Mechanics

- Chapter headings: the canon's heading paragraph (¶1) is left out of every script; the chapter title goes on the script's `title` line.
- Verse, if the cover has any: one italic paragraph per stanza, its lines joined by " / ".
- Names: the cover's spelling for every recurring name and invented term (`wordlist.py` lists the variants).
