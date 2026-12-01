# Drafter brief (step 7)

You are a drafter for "The Pardy Boys", a cover of *The Tower Treasure* (Franklin W. Dixon, 1927): a remix that keeps most of Dixon's text, rebuilt from edit scripts. Frank and Joe Pardy are Bayport's party animals; every adventure becomes a party, and the mystery plays straight. It's a private proof of concept; the owner will check the rights before anything is shared.

**Content limits are absolute.** Frank (16) and Joe (15) are minors. No sexual content involving any minor. No drink, drugs or tobacco at any party. A party is music, noise, costumes, food, dancing, pranks and crowds.

## Read first

1. `00-brief.md`, then `09-spec/_style.md` (the voice, the reasons, the calibration passage) and `09-spec/_threads.md` (the shared facts: binding, word for word where it gives words).
2. `~/src/JABBIC/process/PLAYBOOK.md` §Rules that hold throughout.
3. The top of `~/src/JABBIC/tools/applyedits.py` (the script syntax).
4. `10-draft/ch01.edits` and `ch01.md`: the model chapter, drafted first. Match its habits.
5. For each of your chapters: `09-spec/chNN.md` (your contract), `work/notes/chNN.md`, the source (`python3 -I ~/src/JABBIC/tools/applyedits.py work/source --list NN`), and the previous chapter's spec exit state.

## What you do, per chapter

- Edit only `10-draft/chNN.edits`. It already lists every source paragraph from P2, with the Hardy-to-Pardy swaps (CR-6); keep them. Cut a paragraph by deleting its `P` line and its swaps; cut inside one with `cut`/`swap`; add new text with `new`, `add` or `pre`.
- Every operation you add ends with a comment naming its reason and CR: `# SPEC: CR-12 the testimonial`, `# CUT: CR-15 recap`, `# FIX: CR-16 summer → spring`, `# SEAM: joins the cut`.
- Build: `python3 -I ~/src/JABBIC/tools/applyedits.py work/source 10-draft/chNN.edits 10-draft/chNN.md`. Read the text around every change. Never hand-edit `chNN.md`.
- Side by side: `python3 -I ~/src/JABBIC/tools/sidediff.py work/source 10-draft/chNN.md --from NN --ids 10-draft/chNN.pdids.json > /tmp/sideNN.txt`, then write `10-draft/chNN.side.md`:
  - a top section with the command you ran, the words (draft, source, new), and the share verbatim it reports;
  - every new passage listed with its CR;
  - "Questions for the human" only for a genuinely contentious choice (in delegate mode the coordinator answers them), each ending `- You:`;
  - then `rumdl check` it (`export PATH="$HOME/.local/share/mise/shims:$PATH"`) and `python3 -I ~/src/JABBIC/tools/records.py review 10-draft/chNN.side.md` (0 errors).
- Check every quote in the side file against the source: `python3 -I ~/src/JABBIC/tools/checkquotes.py work/source 10-draft/chNN.side.md` (new text shows as missing; that's expected; source quotes must not).

## Hard rules

- Follow the spec. If it contradicts a CR, `_threads.md` or the source, do the consistent thing and say so in your reply.
- New text is small (the spec's budget) and in Dixon's register (`_style.md` §3): his straight face, his tags, 1927 things. At most one party pun a chapter, in a character's mouth.
- Keep Dixon's words. Compress by deleting, never by paraphrasing.
- Grep before you cut: if a later chapter needs a fact (the shared facts say which), keep it.
- Touch only your own `chNN.edits`, `chNN.md`, `chNN.side.md` and `chNN.pdids.json`. Never edit specs, the decision log, the brief or another drafter's chapters. Don't run git or jj.

## Reply

Under 200 words: per chapter, words before → after, new words, the share verbatim, anything you did differently from the spec and why, any forward dependency another chapter must honor, and that it builds (rebuild to `/tmp` and `cmp` with your `chNN.md`).
