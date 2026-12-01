# The maps, 01 to 07 (PLAYBOOK step 2)

The maps turn the reading notes into documents the decisions cite by ID. The IDs and what they mean are `spec/vocab.toml` [prefix]; a book adds its own in `BOOK/vocab.toml`. Worked examples, from a 41,000-word novel: `01` to `07` in `examples/tardy-boys/`, `pardy-boys/` and `bardy-boys/`.

## Scale

Write to the book's size. For a short book (about 40,000 words, two dozen chapters), each map except `03` is about 1,000 to 2,500 words; Bardy's, at 850 to 1,800 words each, were enough for the whole cover. *Alongside Night*'s ran to about 4,300 lines for 62,000 words. A map nobody cites in a CR or a spec is too long.

## The seven files

- `01-high-level.md`: arcs (A), major characters (C), premises (P) and themes (T), each scored, with what the brief makes of them. §0 is a one-screen summary for the human (step 3 reads it).
- `02-medium-level.md`: subplots (S), minor characters (M), setpieces (SP), world details (W) and dangling threads (D).
- `03-low-level.md`: generated, never hand-edited: `python3 -I ~/src/JABBIC/tools/compile_low.py BOOK > BOOK/03-low-level.md`. Edit the notes and regenerate.
- `04-dependency-map.md`: setup-to-payoff chains (L) and what each cut would break (X).
- `05-timeline-continuity.md`: the story calendar (TL) and the continuity problems (K).
- `06-pacing-map.md`: one row per chapter (PM), the tension curve, the question ledger (Q), dead zones (DZ), the lecture budget (LB), repetition.
- `07-ideas-vs-expression.md`: what is the book's idea and what is its wording (IX), so the cover knows what it may reuse freely and what it quotes.

## Forms the tools read

`metrics.py` measures how much of each dead zone and lecture survives, from these tables in `06` (a bullet form, `- DZ-1 Ch3 ¶6–¶45, about 710 words: what happens`, works too):

```text
| DZ | Where | Words (%) | What happens | Cut or compress |
|---|---|---|---|---|
| DZ-1 | Ch3 ¶6–¶45 + Ch4 ¶2–¶9 | 713 (1.7) | … | … |

| LB | Ch | Paragraphs | Words | Content | Necessary? |
|---|---|---|---|---|---|
| LB-1 | 1 | 7–9, 14 | 352 | … | No |
```

On canon the numbers are paragraphs; on a paginated source, printed pages (`p.N`). Check every quote in the maps with `checkquotes.py`, and cross-check counts and dates between them.
