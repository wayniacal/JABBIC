# JABBIC

JABBIC (Judge A Book By Its Cover): a format and a process for covers, remixes that keep most of a book's own text. A cover is a set of edit scripts against the source, shared as a `.jabbic` patch that rebuilds it from the reader's own copy of the book.

Three layers:

- `spec/`: the format. `DESIGN.md` (goals, the `.jabbic` file, records, open questions), `CHANGELOG.md`, `vocab.toml` (the core vocabulary), `history/` (each release's spec).
- `process/`: how a cover is made. `PLAYBOOK.md` (the steps, the two modes, the revision loop), `lessons.md`, `literature-remix-process.md` (the rationale), `templates/`.
- `tools/`: the reference implementation in Python, stdlib only, with its tests. A Rust engine is planned (`spec/DESIGN.md` §Repo).

`examples/` holds public-domain books: *A Christmas Carol*, with the align test fixture, and *The Tower Treasure*, the source for three covers in `tardy-boys/`, `pardy-boys/` and `bardy-boys/`.

## Licenses

- `tools/`: Apache-2.0, in `LICENSE`.
- `spec/` (including `spec/vocab.toml`) and `process/`: CC0 1.0, in `LICENSE-CC0`.
- `examples/`: the source texts are public domain in the US. *The Tower Treasure* isn't public domain everywhere, and "Hardy Boys" is a trademark: see its README before publishing anything. The Gutenberg files keep Project Gutenberg's license text; Standard Ebooks dedicates its editions to the public domain.
- `style.md` is the legendary-taste style guide, copied unchanged.

## Start

Agents: `CLAUDE.md` (`AGENTS.md` is the same file). Making a cover: `process/PLAYBOOK.md`. Toolchain: `mise install`, `uv sync --locked`, then `just check`, `just test`, `just run`.
