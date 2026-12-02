# Archived tools

Superseded versions, kept because `lit-remix` has no version control. Each still runs from here (`python3 -I tools/attic/jabbic02.py …`). The current tool, `tools/jabbic.py`, reads every format these wrote.

- `jabbic01.py`: format 0.1 (2026-11-27), the first exporter.
- `jabbic02.py`, `test_jabbic02.py`: format 0.2 (NFC, output checksums).
- The 0.3 tool became `tools/jabbic.py` on 2026-11-28, with the 0.4 changes (canon marker, `ref epub` from the manifest).
- `jabbic03.py`, `test_jabbic03.py`: format 0.3 (decision IDs in reason tags, `stats`), superseded on 2026-11-28 by format 0.4 (signatures, `ref words`, the swap range).
- `jabbic04.py`, `test_jabbic04.py`: format 0.4 (signatures as plain words), superseded on 2026-11-28 by format 0.5 (hashed signatures, build against another edition through a map).
- `jabbic06.py`: release 0.8's tool, format 0.5 and its build-only compact form 0.6, superseded on 2026-12-02 by release 0.9 (the portable compact form 0.7). Only its `HERE` line changed, to find `applyedits.py` from here. `test_jabbic.py` runs it to check that it refuses 0.7.
