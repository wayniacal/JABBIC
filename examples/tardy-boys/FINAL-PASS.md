# Final pass: The Tardy Boys

You are a fresh session finishing the cover in this directory, `~/src/JABBIC/examples/tardy-boys/`. A delegated session made it on 2026-12-01 from `KICKOFF.md`, and its `REPORT.md` says what it did and what it held for the human. The human has now answered (`../hardy-questions.md`, answered 2026-12-02). Work from JABBIC 0.7's docs: `~/src/JABBIC/CLAUDE.md`, then `process/PLAYBOOK.md`, especially §Two modes ("A fully delegated cover") and §The revision loop.

## The human's answers, word for word

- **H-1, the family name:** keep "Hardy" in the body text; the parody name stays in titles and nicknames. You: "(a)"
- **H-2, what this pass does:** apply the human's answers, then one cold read (two readers, the same prompt), and fix only clear errors it finds. Its grades become the published ones. You: "(a)"
- **H-3, who runs it:** fresh sessions working from JABBIC 0.7's docs, so this pass also tests them. You: "(a), set up the folders for me please"
- **T-1, the bomb hoax (Dixon's Ch15; your CR-33 moved it to a bench by the police station door, with no Rocco and no Black Hand).** The human asked: "i think black hand is like a generic evil organization name not a race comment?" The coordinator answered: it was a real extortion racket among Italian immigrants around 1900–1920, and Dixon's scene ties it to Italy (Tony Prito's accent, Rocco introduced as "an Italian … like many of his countrymen, he was of an excitable nature"). Options were offered: a middle way, keep the move, or restore Dixon. **The human chose "Restore Dixon"**: put Dixon's scene back as written, accent and all, as period text. That supersedes CR-33. Restore only what CR-33 changed, and keep the lateness motif's own hooks into the scene (the soaking, the missed train) consistent with it.
- **T-2, the last line (CR-41):** keep Joe's "But we won't promise to be on time!". You: "(a)"

## What to do, in order

1. **Snapshot** this file and `../hardy-questions.md` read-only into `work/history/` before acting.
2. **Transcribe the answers** into `08-decision-log.md` as new CRs. These are the human's decisions, not delegated ones: quote their words, and mark any CR they supersede as SUPERSEDED.
3. **Apply them,** with the same tools and rules as before (edit scripts only, rebuild, read around every change).
4. **One cold read:** two readers, each a subagent that sees only a read directory under `/tmp/opencode/` holding `manuscript.md` (built with `cover.py … --titles --title "The Tardy Boys"`) and `prompt.md` (from `process/templates/cold-read-prompt.md`, finding IDs `FRFa-` and `FRFb-`). Snapshot their notes into `work/history/`.
5. **Fix only clear errors** the readers find: continuity slips, broken setups, typos, a contradiction. No new ideas, no restructuring. Log each fix as a delegated CR.
6. **Export both forms:**
   - the full patch, `python3 -I ~/src/JABBIC/tools/jabbic.py export . tardy-boys.jabbic` (after `anchors.py rewrite .`);
   - the compact one, `… export . tardy-boys.compact.jabbic --compact`.

   Both must pass `jabbic.py check`. Then run `stats.py`, `metrics.py` and `habits.py` into `process-log/`, as before.
7. **Write `REPORT-final.md`:**
   - **The result:** the final grades and verdict lines, the verbatim share, the full and compact sizes, and each check.
   - **What changed in this pass.**
   - **The test of JABBIC 0.7's docs,** the most important part. For each gap in `REPORT.md` §2 (the first run's), say whether 0.7 fixed it, fixed it partly, or not. Then list every new place where `CLAUDE.md`, `PLAYBOOK.md`, a template or a tool left you guessing or doing it wrong first. Quote the line, and say what it should have said.
   - **Tool bugs.**
   - **Cost and time.**

## Rules for this run

- Content limits as before: Frank and Joe are teenagers. No sexual content involving minors, and no glamorized alcohol or drugs for minors.
- Don't edit anything outside this directory (the other two covers are being finished in parallel). Write workarounds and gaps into the report instead.
- Don't run jj or git, and don't run `just save`. Run `rumdl check` on files you write. `just check` may be red from a sibling's files; check your own.
