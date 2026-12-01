# Chapter specs (step 6)

One contract per chapter, `ch01.md` to `ch24.md`. Step 7 drafts each chapter from its spec, `00-brief.md`, `_style.md`, `_threads.md`, the previous chapter's exit state and the source paragraphs the spec keeps.

**Sources of truth, in order:** `08-decision-log.md` (CR-1 to CR-22), `08-synopsis-gate.md`, `_threads.md`, `08-r1-pass.md` §2 and §6. If a spec disagrees with a CR, the CR wins.

## Global rules (every chapter)

- CR-6: the family is Pardy; the starting edit scripts already rename it.
- CR-4 and B4: the anti-goals; no drink, drugs or tobacco at any party; no party at the Robinsons' expense; at most one party pun a chapter.
- CR-7 and B6: at least 70% of the cover's words are the source's. Each spec gives a word budget and the new words it allows.

## Conventions

- `Ch7 P43` is source chapter 7, canon paragraph 43 (`applyedits.py --list 7`).
- Beat IDs `NN.k` are from `03-low-level.md`.
- Thread names (`VOW`, `TRAIN`, `TOWERS` …) are `_threads.md`'s.
- Quotes to keep are exact, checked with `checkquotes.py`, 25 words or fewer.

## Template

```markdown
# Ch NN · Title

- **Words:** ~N (source N; new about N) · **POV:** … · **Story time:** … · **Places:** …
- **From the source:** Ch N P2–Pn; beats kept: NN.k, …; cut: NN.k (why)
- **Changed by:** CR-n (one line each)

## What happens

Numbered beats, in order. Each says what changes, with the source paragraphs it uses, and marks new text NEW with a word budget.

## Must plant / must pay

- PLANT: … (thread) → paid in Ch N
- PAY: … ← planted in Ch N

## Entry and exit state

- Entry: what the reader and the boys know, where everyone is.
- Exit: the same, at the last line; the open question.

## Cuts

- P-ranges or phrases to cut, with the CR.

## Small fixes

- CR-16 and CR-21 items in this chapter.

## Lines to keep

- Up to five exact quotes the drafter must not lose.

## Spec questions

- SQ-n: only for a genuine conflict (none expected).
```
