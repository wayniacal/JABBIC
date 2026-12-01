# Chapter NN — a short title you invent (¶1–¶N)

Reading notes on one source chapter (PLAYBOOK step 1). Cites are paragraphs: `¶N` is paragraph N of `work/source/chNN.txt` as `python3 -I ~/src/JABBIC/tools/applyedits.py work/source --list NN` numbers it, and ¶1 is the chapter's heading. A paginated source cites printed pages, `p.N`, instead. Quotes are exact and 25 words or fewer; `checkquotes.py` checks quotes and cites. Leave a blank line before and after every list. Worked example: `examples/bardy-boys/work/notes/ch03.md` (the other two covers cite `p.N` and `p.~N` for paragraphs; the tools read all three forms).

**Day / time:** story day and time of day, as far as the text says
**POV:** whose head, or omniscient
**Location(s):** …
**Words (approx):** …

## Beats

One line each: the ID, the cite, the function tags from `spec/vocab.toml` [tag] ([PLOT] [CHAR] [ACTION] [HUMOR] [WORLD] [LECTURE] [MONOLOGUE] …), what happens. No double quotes on beat lines.

- NN.1 ¶2 [PLOT] …
- NN.2 ¶3–¶7 [CHAR] …

## Characters present

- Name (first appearance? y/n): who they are, and their role here

## Setups planted / payoffs delivered

- SETUP: thing ¶N → the expected payoff, if known
- PAYOFF: thing ¶N ← the setup's chapter, if known

## Worldbuilding / ideas introduced

- idea ¶N: the abstraction vs. the book's own expression of it

## Prose & pacing problems

One line each, in the form `compile_low.py` and `metrics.py` read: the cite, a type from `spec/vocab.toml` [type] with an optional subtype, the quote, a note. The cite may also come last, as `(¶N)`.

- ¶N CLUNKY (syntax) — "the exact quote" — one-line note

## Strongest material

A quote lets `metrics.py` check that the passage survived.

- ¶N — "the exact quote, if any" — what works, and why

## Open threads / continuity notes

- …

## The cover's own heading

Optional, named for the cover's idea ("Timing and arrivals", "Party potential", "Bard hooks"): where this chapter already holds the idea's raw material. Facts only; don't draft.

- ¶N: …
