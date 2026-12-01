# Standard verbs, identical across all repos. Agents and humans run these
# without discovery.

default: check

# Fast oracle, under 5 s: lint the tools and the docs, compile every tool.
check:
    @uv run --locked ruff check --output-format=concise --quiet
    @rumdl check --quiet --color never .
    @python3 -I -m compileall -q tools examples > /dev/null

# Auto-fixers.
fix:
    uv run --locked ruff check --fix

# Every tools/test_*.py; each must print ALL PASS. Self-contained: temp dirs,
# the Carol fixture, no network. Prints only failures.
test:
    #!/usr/bin/env bash
    set -u
    fail=0
    for t in tools/test_*.py; do
        out=$(python3 -I "$t" 2>&1)
        code=$?
        if [ $code -ne 0 ] || ! grep -qx 'ALL PASS' <<<"$out"; then
            grep -v '^ok ' <<<"$out"
            echo "FAIL $t (exit $code)"
            fail=1
        fi
    done
    [ $fail -eq 0 ] && echo "ALL PASS: $(ls tools/test_*.py | wc -l) suites"
    exit $fail

# End-to-end smoke on the Carol fixture: export (must match the committed
# file byte for byte), check (rebuild against the output checksums), stats.
run:
    #!/usr/bin/env bash
    set -eu
    book=examples/a-christmas-carol/fixture
    d=$(mktemp -d)
    trap 'rm -rf "$d"' EXIT
    python3 -I tools/jabbic.py export "$book" "$d/carol.jabbic"
    cmp "$d/carol.jabbic" "$book/carol-fixture.jabbic"
    python3 -I tools/jabbic.py check "$book" "$d/carol.jabbic"
    python3 -I tools/jabbic.py stats "$d/carol.jabbic"

# Supply-chain and secrets audit: the committed lockfile for known CVEs, the
# history for leaked secrets. --redact keeps a found secret out of the logs.
audit:
    gitleaks git --no-banner --redact .
    osv-scanner scan source -r .

# Nothing publishes yet: the repo is private (CLAUDE.md, Invariants).
ship:
    @echo "nothing to publish: private repo, see CLAUDE.md" >&2; exit 1

# Checkpoint everything, then back it up. jj snapshots the working copy
# automatically; any mistake is reversible with jj undo. The push is allowed
# to fail (offline is fine, backup happens on the next save).
save msg="checkpoint":
    jj commit -m "{{msg}}"
    jj bookmark set main -r @-
    -jj git push --remote origin -b main
