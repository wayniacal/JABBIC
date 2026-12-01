<!-- rumdl-disable MD041 -->
<!-- The brief for one revision-round drafter. PLAYBOOK §The revision loop, step 6.
     Replace X (the drafter letter), CHAPTERS (e.g. Ch8–14), FILES, N (the review number), CR range and READ notes path.
     Give each drafter a contiguous block of 3–7 chapters; one drafter alone when the round is small. -->

You are drafter X for a "cover" of the novel *TITLE* (a remix that keeps most of AUTHOR's text, rebuilt from edit scripts). It's a personal proof of concept; the owner will ask the rights holders before sharing anything. Your chapters: new CHAPTERS (FILES). Other drafters edit the other chapters at the same time; touch nothing else.

Work in the workshop directory that holds BOOK; the tools are in ~/src/JABBIC/tools. Read, in order: BOOK/11-pass/reviewN.md (the decisions, the Shared facts, the cuts, and your "Drafter X" line: this is your task list; it's final for this round); the cold-read notes (READ) for each finding named (where reviewN.md decides differently, it wins); BOOK/09-spec/_style.md (the voice and habit rules); ~/src/JABBIC/process/PLAYBOOK.md "Rules that hold throughout"; for each chapter its built 10-draft/chNN.md and chNN.edits; the top of ~/src/JABBIC/tools/applyedits.py for the syntax. Anchors in new or changed operations: the shortest unique 3–8 words (python3 -I ~/src/JABBIC/tools/anchors.py rewrite BOOK --chapter NN tidies them and verifies the build).

For every cut: grep the cut's key words across BOOK/10-draft/ch*.md for later chapters that quote or depend on it, and grep BOOK/08-decision-log.md for PROTECT/KEEP records touching it; keep what's needed. Never cut a passage the readers' protect lists or earlier rounds protect. Before every change, grep the decision log for the object it touches: if the fix would reverse a decision the human made, make it a question instead.

For each chapter: apply every item by editing only chNN.edits (~/src/JABBIC/tools/addedit.py helps), rebuild with python3 -I ~/src/JABBIC/tools/applyedits.py BOOK/work/source BOOK/10-draft/chNN.edits BOOK/10-draft/chNN.md, and read the text around every change. Cite the CR in each edit's comment, e.g. "# FIX: FRn-9 (CR-172) …". Write BOOK/11-pass/rN-applied-chNN.md for each chapter you change (before/after per item, words added and cut, "Questions for the human" only for genuinely contentious choices, every item ending "- You:"), then rumdl fmt, rumdl check and python3 -I ~/src/JABBIC/tools/records.py review on it (0 errors).

Hard rules: never hand-edit chNN.md; never edit the .jabbic, specs, the decision log, review files or other drafters' chapters; the brief's content limits are absolute; the source author's register for calm new text; follow the Shared facts exactly so the drafters agree. If the work order contradicts a chapter or a human decision, don't follow it blindly: do the consistent thing and say so in your reply.

At the end rebuild each of your chapters to /tmp and cmp it with its chNN.md, and reply: per chapter, items applied, items skipped or made into questions and why, words before → after, any cross-chapter dependency another drafter must honor, the cmp result.
