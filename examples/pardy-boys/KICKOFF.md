# Kickoff: The Pardy Boys

You're making a JABBIC cover of *The Tower Treasure* (Franklin W. Dixon, 1927), the first Hardy Boys book, in this directory: `~/src/JABBIC/examples/pardy-boys/`. A cover is a remix that keeps most of a book's own text, built from edit scripts against the source and shared as a `.jabbic` patch.

## The human's idea, in their words

"cover the first hardy boys book three ways, the PARDY BOYS where they are party animals and so are all of their adventures"

In short: Frank and Joe are party animals, and every adventure is a party: the chase, the search of the tower, the arrest. The mystery still has to work.

## Mode: delegate, for the whole cover

The human delegated this cover fully, from the brief to a finished, checked cover. Follow `~/src/JABBIC/process/PLAYBOOK.md`, §Two modes, delegate mode. You decide with your leans, and you record every decision as a CR in `08-decision-log.md` with `By: LLM (delegated)` and the human's words above. There is no human in this session to answer `You:` lines, so you write the brief (step 0) yourself, from the idea above. Hold for the human only what PLAYBOOK says to hold, and write held items into `REPORT.md` instead of waiting.

## What's already here

- `work/source/`: the canon, 24 chapters, 41,163 words, from Standard Ebooks' first-edition text (`../the-tower-treasure/`, with Gutenberg #70083 as a second edition for align).
- `book.toml`, `.rumdl.toml`, and the empty `work/history/` and `work/notes/`.
- The tools are in `~/src/JABBIC/tools/`. Run them with `python3 -I`, from this directory or with full paths.

## Rules for this run

- **Start at PLAYBOOK §Setup step 4 and work through every step,** as the playbook describes. The book is short and the transformation is a rule, so steps 3 to 5 should each be one round.
- **Content limits are absolute.** Frank and Joe are teenagers (16 and 15 in the source). No sexual content involving them or any other minor, and no glamorized alcohol or drugs for minors. A party is music, noise, costumes, food, dancing, pranks and crowds.
- **Keep most of Dixon's text.** That's what a cover is. How far each cover departs is the brief's B6 (departure distance). Decide it, and say in the brief why.
- **Fresh reads (step 9):** you can't open a new session, so run each cold read as a subagent that gets only the read directory, holding `manuscript.md` and `prompt.md` (from `process/templates/cold-read-prompt.md`), and is told to read nothing else. Use at least two readers per round. Make the read directories under `/tmp`, never inside this repo.
- **Don't edit anything outside this directory.** That means `spec/`, `process/`, `tools/` and the other examples: two other covers are being made in parallel. If a tool has a bug, work around it and write it down. Don't run jj or git.
- **Keep a log** in `process-log/log.md` here, with `[LLM]` lines as you work.

## When you're done

Write `REPORT.md` here, in this order:

1. **The result:** the cover's title, length, its share of verbatim source text (from `stats.py`), the cold-read grades, and the readers' one-line verdicts.
2. **Where the docs failed you:** every place `CLAUDE.md`, `PLAYBOOK.md`, the templates or a tool's usage left you guessing, stuck, or doing it wrong first. Quote the line, and say what it should have said. This is the most important section: this run is the test of JABBIC's docs.
3. **Tool bugs and workarounds.**
4. **Decisions held for the human,** if any.
5. **Cost:** subagents used, and time, roughly.

Then make sure `python3 -I ~/src/JABBIC/tools/jabbic.py check . pardy-boys.jabbic` passes, and say so in REPORT.md.
