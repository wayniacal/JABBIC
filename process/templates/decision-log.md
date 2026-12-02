# BOOK cover: decision log

In human mode only the human decides: the LLM transcribes each answer into a change request (CR) and quotes the human verbatim. In delegate mode the LLM decides, and every CR it decides says `By: LLM (delegated)` and quotes the delegation (or the human's idea it carries out) in its `You` field, the same words on every CR. One log may hold both: a final pass's CRs for the human's answers say `By: human`, and the fixes it then makes under the delegation in those answers say `By: LLM (delegated)`. IDs are never renumbered or reused. A decided CR is never edited to change its meaning: a later CR supersedes it, and both say so. Schema: `~/src/JABBIC/spec/DESIGN.md` §Records. Check with `python3 -I ~/src/JABBIC/tools/records.py log 08-decision-log.md`. Worked example: `examples/pardy-boys/08-decision-log.md`.

- **Superseded in part:** the old CR stays ACCEPTED and gains `Superseded by: CR-n (in part: what)`.
- **Superseded whole:** the old CR becomes SUPERSEDED, and the new CR restates whatever of the old one still holds.
- **A held (OPEN) CR the human answers** becomes SUPERSEDED by the CR that records the answer, and needs no `You` line of its own.
- **A human answer that confirms a delegated CR:** the new CR is `By: human` and has `Confirms: CR-n`; the old CR stays ACCEPTED.
- **Several `You` fields** in one CR are fine, one per place the human is quoted.
- **An answer that picks an option** ("(a)"): the `You` field quotes the answer as written, and `Why / source` quotes the option it picks, word for word.
- **Append a CR with no blank line before it;** rumdl flags a blank line between two bullets of one list (MD076).

Verbs: KEEP, CUT, REWORK, ADD, MOVE, MERGE, RESTORE, STYLE, FIX, REWORD, REPLACE, PROTECT, and PROCESS for a decision about the process (what a pass does, who runs it), which changes no text. Status: PROPOSED, OPEN, ACCEPTED, REJECTED, SUPERSEDED, DEPRECATED.

## Still waiting on you

- (CR-n: what's needed, in one line)

## Change requests

- **CR-1 · PROPOSED** · VERB · target IDs (A1, C2, 03.4, PR-03.1, …)
  - Change: what the cover does differently.
  - Why / source: the file and section the answer came from, snapshotted, with the date. For an option picked by letter, the option's words.
  - You (where, date): "the human's words, exactly as written"
  - Supersedes: CR-n (in part: what), if it replaces an earlier CR.
  - Confirms: CR-n, if the human's answer confirms a delegated CR.
  - Consequences: what breaks or must follow (from the dependency map's X impacts).
  - By: LLM (delegated) in delegate mode; human for the human's answers in a log that mixes both.

---

## Parked ideas

- **IDEA-1** · a title (related IDs)
  - Your idea, quoted. Status, and what would promote it to a CR.
