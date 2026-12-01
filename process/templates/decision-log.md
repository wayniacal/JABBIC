# BOOK cover: decision log

In human mode only the human decides: the LLM transcribes each answer into a change request (CR) and quotes the human verbatim. In delegate mode the LLM decides, and every CR it decides says `By: LLM (delegated)` and quotes the delegation (or the human's idea it carries out) in its `You` field, the same words on every CR. IDs are never renumbered or reused. A decided CR is never edited to change its meaning: a later CR supersedes it, and both say so. Schema: `~/src/JABBIC/spec/DESIGN.md` §Records. Check with `python3 -I ~/src/JABBIC/tools/records.py log 08-decision-log.md`. Worked example: `examples/pardy-boys/08-decision-log.md`.

Verbs: KEEP, CUT, REWORK, ADD, MOVE, MERGE, RESTORE, STYLE, FIX, REWORD, REPLACE, PROTECT. Status: PROPOSED, OPEN, ACCEPTED, REJECTED, SUPERSEDED, DEPRECATED.

## Still waiting on you

- (CR-n: what's needed, in one line)

## Change requests

- **CR-1 · PROPOSED** · VERB · target IDs (A1, C2, 03.4, PR-03.1, …)
  - Change: what the cover does differently.
  - Why / source: the file and section the answer came from, snapshotted, with the date.
  - You (where, date): "the human's words, exactly as written"
  - Consequences: what breaks or must follow (from the dependency map's X impacts).
  - By: LLM (delegated), in delegate mode only.

---

## Parked ideas

- **IDEA-1** · a title (related IDs)
  - Your idea, quoted. Status, and what would promote it to a CR.
