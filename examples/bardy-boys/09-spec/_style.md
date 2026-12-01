# The Bardy Boys: style sheet (step 6)

For spec writers and drafters. The cover is Dixon's book with the bard rule laid over it (brief B6: departure 2). Most of every chapter is his text, untouched. New text must read as if he wrote it.

## 1. The voice

- **Dixon's register, 1927:** brisk past tense, short paragraphs, dialogue doing most of the work. Boys say "Gee", "Golly", "I'll say", "Oh boy", "chums", "fellows". Adults are formal ("my dear", "I'll thank you to…"). The narrator calls them "the lads", "the Hardy boys", "his brother".
- **New narration** is plain and quick: one or two sentences, then back to Dixon. No interior monologue longer than a sentence. No similes Dixon wouldn't use. No winks at the reader, no modern idiom ("okay", "focus", "process", "deal with it").
- **New dialogue tags:** "said" mostly, or Dixon's own ("exclaimed", "declared") where the line is an exclamation. No adverb on a new "said".
- **Don't fix Dixon's style in kept text.** Leave his exclamation marks, his "remarked" and his "lads". Edit kept text only where a CR says so: a tone fix (CR-14, CR-16), a continuity fix (CR-28), a trim (CR-17), or a seam next to new text.
- **Verse:** only the seven songs in `_threads.md` §3, word for word, one italic paragraph per line. Other songs are mentioned, never quoted. Songs are sung where boys would sing (the road, a walk, the supper), never in a chase or a climb (CR-4).

## 2. The bad-writing test (for every new sentence)

- Would Dixon have written it? If it's cleverer, sadder or more literary than the text around it, cut it down.
- Does it explain the joke or the feeling? Cut the explanation.
- Does it say what the next line of Dixon's already says? Cut it.
- Does it name a song for a beat that doesn't need one? The bard rule shows best in small touches: a word in a line of talk, a ukulele on a carrier, a boy who stops singing.

## 3. Content limits (absolute)

- Frank (16) and Joe (15), and their chums, are minors. No sexual content involving any minor. No glamorized alcohol or drugs for minors.
- No new ethnic or class tags. Fix the ones CR-14 names; don't add jokes at anyone's accent, origin or poverty.

## 4. Calibration example (Ch1 ¶7)

Source: "These were the Hardy boys, sons of Fenton Hardy, an internationally famous detective who had made a name for himself in the years he had spent on the New York police force…"

Cover: Dixon's paragraph stays whole, then a short added sentence or two in the same register, for example:

> Bayport knew them better as the Bardy boys. Chet Morton had given them the name, for there was hardly a fire at the docks or a ball game at the high school that one or the other of them did not turn into a song within the week.

That's the scale: Dixon's paragraph untouched, two sentences added, no adjectives Dixon wouldn't use.

## 5. Edit scripts (step 7)

- Syntax: the docstring of `~/src/JABBIC/tools/applyedits.py`. Each chapter keeps its heading paragraph (P1, e.g. "I: The Speed Demon") as its first paragraph; the `title` line is `title Ch NN · <Dixon's chapter title>`.
- Every operation carries a reason tag and a CR: `# SPEC: CR-9 the road-hog verse`, `# CUT: CR-17 hayfield trim`, `# FIX: CR-14 Rocco's dialect`, `# FIX: CR-28 K-1 spring`, `# SEAM: after the CR-17 cut`, `# STYLE: …`.
- Anchors: short and unique (3–8 words); `anchors.py rewrite` tidies them at the end.
