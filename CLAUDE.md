# JABBIC: the spec, the process and the reference tools for book covers

## Working rules

- After every edit, `just check` must pass. Under Claude Code the hook in
  `.claude/settings.json` runs it; under OpenCode no hook runs, so run it
  yourself after every step. It lints `examples/*` too. Never bypass it and
  never weaken a config to make it pass. Fix the code.
- Whenever the check is green and `just run` behaves: `just save "<plain words>"`.
- Covers made in parallel (several delegated sessions, one per book in
  `examples/`): each checks its own directory with `rumdl check examples/BOOK`
  and expects the global check to fail on the others' files, which it never
  touches. A delegated cover in a parallel run never runs `just save`, jj or
  git; the human commits.
- The user may not read code. Explain what changed in ordinary language;
  never paste raw error output at them.
- Recovery is `jj undo` (and `jj op log` to see history). Nothing is ever
  lost. Prefer rewinding to a good state over patching a broken one.
- Secrets never go in code, chat, or saves. They live in `.env.local`
  (untracked), loaded via the `[env]` section of .mise.toml.
- Small steps: one working feature per save, not one big bang.
- All code, comments, docs, and commit messages follow style.md. Its
  "Machine tells" section is a hard rule: none of those patterns ship.
- style.md's "Before writing code" ladder is a hard rule: take the lowest
  rung that holds before writing anything, and never add an abstraction,
  dependency, or file nobody asked for. Non-trivial logic ships with one
  runnable check; the not-lazy list (validation, error handling, security,
  accessibility, real-hardware calibration) is never skipped.

## Making a cover

A fresh agent asked to make a cover starts at `process/PLAYBOOK.md`. Before step 0, and before the first step of any later kickoff (a final pass, a revision round), it asks the human which mode the round runs in, human or delegate (PLAYBOOK §Two modes), unless the human or the kickoff has already said so in words. Delegation covers the scope the human names (one round, or a whole cover in a kickoff file) and never carries over. The worked examples are the three covers in `examples/tardy-boys/`, `pardy-boys/` and `bardy-boys/`; each ends with a `REPORT.md`, and `REPORT-final.md` for its final pass.

## Commands

- `just check`: the fast oracle, under 1 s: ruff on the Python, rumdl on the markdown, every tool compiled
- `just fix`: `ruff check --fix`
- `just test`: the seven `tools/test_*.py` suites; each must print ALL PASS. No network, temp dirs only
- `just run`: end-to-end smoke on the Carol fixture: export (must equal the committed `.jabbic` byte for byte), check, stats
- `just audit`: gitleaks over the history, osv-scanner over `uv.lock`
- `just ship`: exits 1; nothing publishes from a private repo
- `just save "msg"`: checkpoint (jj commit, move `main`), push to the private remote; offline is fine

Setup: `mise install`, then `uv sync --locked`. The tools themselves need only `python3 -I tools/X.py`; their usage is each file's docstring and `process/PLAYBOOK.md` §Commands.

If `just` is not found: it lives in the mise shims, which non-interactive
shells don't load. bash/zsh: `export PATH="$HOME/.local/share/mise/shims:$PATH"`.
fish: `fish_add_path ~/.local/share/mise/shims`. Any shell, one command:
`env PATH="$HOME/.local/share/mise/shims:$PATH" just <verb>`.

## Invariants

- Books live outside this repo, with their research and logs (`~/src/lit-remix/BOOK`). The only books here are public-domain examples in `examples/`.
- Nothing copyrighted enters the repo or its history. *Alongside Night* is the private case study: cite it by path in `~/src/lit-remix/alongside-night`, never copy its text, notes or built chapters. Its goldens run from lit-remix.
- Never edit `~/src/lit-remix` from here. It's the workshop and keeps its own history; the human: "dont move lit-remix".
- Never hand-edit a built chapter (`10-draft/chNN.md`) or canon (`work/source/`). Edit the `.edits` script and rebuild; re-ingest the source.
- Build output is the format. A tool change that alters any built byte is a spec change: a new format version or fingerprint method name, and an entry in `spec/CHANGELOG.md`. Otherwise every output stays byte for byte; `just test` and `just run` rebuild the Carol fixture to prove it.
- The tools are Python stdlib only and must also run under Python 3.11.
- `tools/attic/` is frozen: superseded tools, kept as they shipped, outside ruff.
- Licenses: `tools/` Apache-2.0 (`LICENSE`); `spec/`, `process/` and `spec/vocab.toml` CC0 (`LICENSE-CC0`). Moving a file between them changes its license; say so.
- Nothing published until the human approves. The remote is a private GitHub repo (spec/DESIGN.md Q4).

## Gotchas

- Book workshops reach these tools through a symlink (`~/src/lit-remix/tools -> ../JABBIC/tools`). Any path that leaves `tools/` (to `spec/`, `examples/`) must start from `os.path.realpath(__file__)`, not `abspath`; `test_vocab_habits.py` checks one such path through a symlink.
- pyright isn't used, by the human's decision (2026-12-01): legendary-taste's strict pyright assumes a pure-code repo, and this one is mostly prose and process around a reference prototype. ruff is the oracle.
- Books call the tools with the system `python3` (3.11 on this machine), not mise's 3.12. ruff's `target-version` is `py311` so its fixes stay 3.11-safe: inside an f-string's braces, use the other quote character.
- String literals spell `’`, `‘`, `–` and the no-break space as `\u2019`, `\u2018`, `\u2013` and `\u00a0` (ruff RUF001). In raw strings that escape is read by `re`, not by Python, so those raw strings work only as regular expressions.
- `ingest.py` keeps a Gutenberg text's "THE END" and the publisher's series list inside the last chapter unless given `--end '^THE END$'`.
- `examples/a-christmas-carol/fixture/compare.py` stops at chapter 1 (`anchor 'nephew gaily. “What' found 0 times`), with lit-remix's original tools too, so it predates the move. Cause not investigated.
- Canon keeps the epub's no-break spaces, including inside names ("Mr.\u00a0Hardy" in *The Tower Treasure*). A replacement made outside the tools (`sed` or `str.replace` over scripts, titles or built text) must match `\u00a0` too, or it misses those names (pardy-boys' Ch11 title). Anchors already match: a typed space finds a no-break one.
