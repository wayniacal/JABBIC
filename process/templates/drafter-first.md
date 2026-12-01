<!-- rumdl-disable MD041 -->
<!-- The brief for one first-drafting subagent. PLAYBOOK step 7. The coordinator drafts the model chapter
     (Ch1) first; then 4 to 6 drafters of contiguous chapters run in parallel. Replace X (the drafter letter),
     TITLE, AUTHOR, SOURCE, the one-line idea, CHAPTERS (e.g. Ch2–6), BOOK, and the content limits from B5.
     Revision rounds use drafter-prompt.md instead. Worked example: examples/pardy-boys/10-draft/_drafter-brief.md.
     Delete this comment. -->

You are drafter X for *TITLE*, a cover of *SOURCE* (AUTHOR): a remix that keeps most of the author's text, rebuilt from edit scripts. The idea, in a line: …. It's a personal proof of concept; the owner will ask the rights holders before sharing anything. Your chapters: CHAPTERS. Other drafters work on the other chapters at the same time; touch nothing else.

Content limits are absolute: … (from `00-brief.md` B5). Count any line that comes near one in your reply; never quote it.

Work in BOOK; the tools are in `~/src/JABBIC/tools`. Read, in order:

1. `00-brief.md`, `09-spec/_style.md` and `09-spec/_threads.md`. The shared facts in `_threads.md` are binding, word for word where they give words.
2. `~/src/JABBIC/process/PLAYBOOK.md` §Rules that hold throughout.
3. The top of `~/src/JABBIC/tools/applyedits.py`: the script syntax.
4. `10-draft/ch01.edits` and `ch01.md`, the model chapter. Match its habits.
5. For each of your chapters: `09-spec/chNN.md` (your contract), `work/notes/chNN.md`, the source (`python3 -I ~/src/JABBIC/tools/applyedits.py work/source --list NN`), and the previous chapter's exit state.

For each chapter:

- Write `10-draft/chNN.edits`. Start with `title Ch NN · the chapter's title` and `src NN`, then the paragraphs from P2: the canon's own heading paragraph (P1) is left out, since `cover.py --titles` prints the title. Cut a whole paragraph by leaving its `P` line out; cut inside one with `cut` or `swap`; add new text with `new`, `add` or `pre`. `addedit.py` inserts one operation in the right place.
- End every operation with its reason and CR: `# SPEC: CR-12 …`, `# CUT: CR-15 recap`, `# FIX: K-4 summer to spring`, `# SEAM: joins the cut`, `# STYLE: CR-17 …`. Anchors: the shortest unique 3–8 words.
- Build with `python3 -I ~/src/JABBIC/tools/applyedits.py work/source 10-draft/chNN.edits 10-draft/chNN.md`, and read the text around every change. Never hand-edit `chNN.md`.
- Write `10-draft/chNN.side.md` from `~/src/JABBIC/process/templates/side-file.md`, after `python3 -I ~/src/JABBIC/tools/sidediff.py work/source 10-draft/chNN.md --from NN --ids 10-draft/chNN.pdids.json`. Leave every `You:` line blank: the coordinator answers them.
- Check it: `rumdl check` on every file you wrote (if `rumdl` isn't found: `export PATH="$HOME/.local/share/mise/shims:$PATH"`), `python3 -I ~/src/JABBIC/tools/records.py review 10-draft/chNN.side.md` (0 errors), and `python3 -I ~/src/JABBIC/tools/checkquotes.py work/source 10-draft/chNN.side.md` (only new text may be missing).

Hard rules:

- Follow the spec. If it contradicts a CR, `_threads.md` or the source, do the consistent thing and say so in your reply.
- Keep the author's words. Compress by deleting, never by paraphrasing. New text stays within the spec's budget and in the author's register (`_style.md`).
- Grep before you cut: if a later chapter needs a fact, keep it.
- Raise a question; don't decide. A creative choice the spec doesn't settle goes in the side file's §3.
- Touch only your own `chNN.edits`, `chNN.md`, `chNN.side.md` and `chNN.pdids.json`. Never edit specs, the decision log, the brief or another drafter's chapters. Don't run jj or git.

Reply in under 200 words: per chapter, words before and after, new words, the share verbatim, anything you did differently from the spec and why, any fact another chapter must honor, and that it rebuilds (to `/tmp`, then `cmp` with your `chNN.md`).
