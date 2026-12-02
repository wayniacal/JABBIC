#!/usr/bin/env python3
"""Self-contained checks for tools/vocab.py, habits.py, wordlist.py, metrics.py and
stats.py on a temp book.

python3 -I tools/test_vocab_habits.py
"""

import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import habits  # noqa: E402
import vocab  # noqa: E402

fails = []

S = [
    "Marley was dead to begin with, and there was no doubt whatever about that, for the "
    "register of his burial was signed by the clergyman, the clerk, the undertaker and the "
    "chief mourner, quietly and solemnly.",
    "Scrooge knew he was dead, of course he did, for Scrooge and he were partners for many "
    "years, and Scrooge was his sole executor, his sole administrator, his sole friend and "
    "his only mourner.",
    "Oh, but he was a tight-fisted hand at the grindstone, Scrooge, a squeezing, wrenching, "
    "grasping, scraping, clutching, covetous old sinner, hard and sharp as flint, from "
    "which no steel had ever struck out generous fire, sadly and coldly.",
    "External heat and cold had little influence on Scrooge, for no warmth could warm him "
    "and no wintry weather could chill him, and no wind that blew was bitterer than he was, "
    "and he didn\u2019t care.",
    "Nobody ever stopped him in the street to say, with gladsome looks, my dear Scrooge, "
    "how are you, and when will you come to see me.",
    "It was the very thing he liked, to edge his way along the crowded paths of life, "
    "warning all human sympathy to keep its distance.",
]
N1 = (
    "He didn\u2019t say it. She didn\u2019t ask. It wasn\u2019t cold. He\u2019d gone. "
    "They\u2019d stayed. Nobody spoke. Then the bell rang and he didn\u2019t answer it, and "
    "she wouldn\u2019t either."
)
N2 = (
    "The counting-house stood in a narrow court off the main street, where the fog came "
    "pouring in at every chink and keyhole, and the houses opposite were mere phantoms, "
    "quietly fading."
)
M1 = (
    S[4] + " The beggars on the corner knew better than to try, and the dogs pulled their owners "
    "into doorways when they saw him."
)
N3 = "“I don\u2019t know about the bell,” said the clerk."
N4 = "He didn\u2019t ask."
N5 = (
    "He paid in new dollars at the twenty-four-hour shop, then in New Dollars at the "
    "twenty four hour bank, with 5 coins and five notes in a cold hand."
)
DRAFT = "# Ch 01 · Test\n\n" + "\n\n".join([*S[:4], N1, N2, M1, N3, N4, N5]) + "\n"
LOW = (
    '- **PR-01.1** p.1 CLUNKY LINE — "Nobody ever stopped him in the street" — test.\n'
    '- **PR-01.2** p.1 DEAD-END MONOLOGUE — "to edge his way along the crowded paths of '
    'life" — test.\n'
    '- **PR-01.3** p.1 WOBBLY — "Marley was dead to begin with" — an undeclared type; see '
    "ZZ-3 and LB-2.\n"
)
GOOD = (
    '[prefix.LB]\nlabel = "lecture budget"\ndefinition = "test"\n\n'
    "[habit.marley]\nlabel = \"Marley\"\npattern = '\\bMarley\\b'\n\n"
    '[habit.bell]\nlabel = "bell"\npattern = \'\\bbell\\b\'\nscope = "narration"\n'
)
BAD = (
    '[prefix.PR]\nlabel = "mine"\ndefinition = "x"\n\n[habit.broken]\nlabel = '
    "\"broken\"\npattern = '('\n"
)


def run(tool, *args):
    r = subprocess.run(
        [sys.executable, "-I", os.path.join(HERE, tool), *args],
        capture_output=True,
        text=True,
    )
    return r.returncode, r.stdout + r.stderr


def check(name, ok, detail=""):
    if not ok:
        fails.append(name)
        print("FAIL", name, str(detail).strip()[:400])


def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(s)


def book(d, voc):
    write(
        os.path.join(d, "work", "source", "ch01.txt"),
        "canon 1\n\nStave One\n\n" + "\n\n".join(S) + "\n",
    )
    write(os.path.join(d, "10-draft", "ch01.md"), DRAFT)
    write(
        os.path.join(d, "10-draft", "ch01.edits"), "src 1\nP1\n"
    )  # only its src line is read (stats)
    write(os.path.join(d, "03-low-level.md"), LOW)
    write(os.path.join(d, "vocab.toml"), voc)


with tempfile.TemporaryDirectory() as t:
    good, bad = os.path.join(t, "good"), os.path.join(t, "bad")
    book(good, GOOD)
    book(bad, BAD)

    # vocab check
    rc, out = run("vocab.py", "check", good)
    check("check good: exit 0", rc == 0, out)
    check("check good: undeclared type WOBBLY", "undeclared PR type 'WOBBLY': 1 uses" in out, out)
    check("check good: undeclared prefix ZZ", "undeclared ID prefix ZZ: 1 uses" in out, out)
    check("check good: book prefix LB declared", "prefix LB" not in out, out)
    check(
        "check good: aliases are declared", "CLUNKY LINE" not in out and "DEAD-END" not in out, out
    )
    rc, out = run("vocab.py", "check", bad)
    check("check bad: exit 1", rc == 1, out)
    check("check bad: redefinition", "[prefix.PR] redefines a core term" in out, out)
    check("check bad: pattern", "[habit.broken] pattern does not compile" in out, out)
    voc, errs = vocab.load(good)
    check("load: no errors", not errs, errs)
    check(
        "resolve: alias with subtype",
        vocab.resolve_type(voc, "DEAD-END MONOLOGUE") == ("SLOW", "monologue"),
    )
    check("resolve: alias", vocab.resolve_type(voc, "CLUNKY LINE") == ("CLUNKY", ""))
    check("resolve: TYPE:sub", vocab.resolve_type(voc, "TONE:leering") == ("TONE", "leering"))
    check("resolve: unknown", vocab.resolve_type(voc, "WOBBLY") is None)

    # SKOS shape
    rc, ttl = run("vocab.py", "skos", good)
    check("skos: exit 0", rc == 0, ttl)
    check("skos: base IRI", ttl.startswith("@base <https://jabbic.invalid/vocab/0.5/> ."), ttl[:80])
    check(
        "skos: one scheme per table",
        ttl.count("a skos:ConceptScheme") == 5,
        ttl.count("a skos:ConceptScheme"),
    )
    check(
        "skos: subtype broader",
        "<type/SLOW:monologue> a skos:Concept" in ttl and "skos:broader <type/SLOW>" in ttl,
    )
    check("skos: narrower", "skos:narrower <type/SLOW:monologue>" in ttl)
    check(
        "skos: alias as altLabel",
        'skos:altLabel "DEAD-END MONOLOGUE"@en' in ttl and 'skos:altLabel "CLUNKY LINE"@en' in ttl,
    )
    check(
        "skos: book term marked",
        "<habit/marley> a skos:Concept" in ttl and "extension from good" in ttl,
    )
    stanzas = [x for x in ttl.split("\n\n") if x.strip() and not x.startswith("@")]
    check('skos: every stanza ends with " ."', all(x.rstrip().endswith(" .") for x in stanzas))
    n = sum(len(voc[t]) for t in vocab.TABLES) + sum(
        len(v.get("subtypes", [])) for v in voc["type"].values()
    )
    check(
        "skos: one concept per term and subtype",
        ttl.count("a skos:Concept ;") == n,
        (ttl.count("a skos:Concept ;"), n),
    )

    # classes, ledger, narration scope
    sp = habits.source_paras(good)
    cls = habits.classify(habits.Source(sp), habits.cover_paras(DRAFT))
    got = [x["cls"] for x in cls]
    check("classify", got == ["kept"] * 4 + ["new", "new", "mixed", "new", "new", "new"], got)
    check("chapter from heading", {x["ch"] for x in cls} == {1})
    g = {
        "source": sp,
        "kept": [x["text"] for x in cls if x["cls"] == "kept"],
        "new": [x["text"] for x in cls if x["cls"] == "new"],
    }
    led = habits.ledger(voc, g)
    check(
        "ledger: book habit in source and kept",
        led["marley"]["source"][0] == 1
        and led["marley"]["kept"][0] == 1
        and led["marley"]["new"][0] == 0,
        led["marley"],
    )
    check("ledger: narration scope skips quoted bell", led["bell"]["new"][0] == 1, led["bell"])
    check(
        "ledger: contractions kept 1, new 8 (N1 7, N4 1, N3 quoted 0)",
        led["contraction-narration"]["kept"][0] == 1
        and led["contraction-narration"]["new"][0] == 8,
        led["contraction-narration"],
    )
    check(
        "ledger: withholding new 4 (N1 3, N4 1)",
        led["withholding"]["new"][0] == 4,
        led["withholding"],
    )
    h = voc["habit"]["contraction-narration"]
    check(
        "narration: quoted contraction not counted",
        habits.count(h, "“I don\u2019t know,” he said. He didn\u2019t.")[0] == 1,
    )
    check(
        "narration: unclosed quote runs to the end",
        habits.count(h, "“I don\u2019t know, and I won\u2019t")[0] == 0,
    )

    # seam ranking
    top = habits.seams(voc, cls, 30)
    check("seams: N1 first", top and top[0][1]["text"] == N1, [x["text"][:30] for _, x, _ in top])
    check(
        "seams: no kept, none under 25 words",
        all(x["cls"] != "kept" and x["words"] >= 25 for _, x, _ in top),
    )
    check("seams: N4 left out", all(x["text"] != N4 for _, x, _ in top))
    check(
        "seams: N1 driven by contractions",
        top and top[0][2][0][0] in ("contraction-narration", "withholding", "short-sentence"),
        top and top[0][2],
    )
    rc, out = run("habits.py", good)
    check("habits.py: exit 0", rc == 0, out)
    check(
        "habits.py: first seam",
        "1. Ch1 new" in out and '"He didn\u2019t say it. She didn\u2019t ask.' in out,
        out,
    )
    check(
        "habits.py: counts", "- kept: 4 paragraphs" in out and "- mixed: 1 paragraphs" in out, out
    )

    # metrics.py on a book with no cover file and no pacing map
    rc, out = run("metrics.py", good, "--first", "Scrooge knew")
    check("metrics: exit 0", rc == 0, out)
    check(
        "metrics: alias grouped",
        "  - CLUNKY: 1 / 0 / 0" in out
        and "  - SLOW: 0 / 0 / 1" in out
        and "    - SLOW:monologue: 0 / 0 / 1" in out,
        out,
    )
    check("metrics: no LB/DZ section", "Lectures and dead zones" not in out, out)
    check("metrics: first event", 'Words before "Scrooge knew"' in out, out)

    # stats.py on a book with no decision log and no side reports: verbatim comes from
    # the scripts' src lines
    rc, out = run("stats.py", good)
    check("stats: exit 0 without a decision log", rc == 0, out)
    m = re.search(r"Verbatim from the book, in order: (\d+) words", out)
    check(
        "stats: verbatim measured without side reports", m is not None and int(m.group(1)) > 0, out
    )
    check("stats: no decisions section without a log", "## Decisions" not in out, out)
    so = os.path.join(t, "stats.md")
    rc, out2 = run("stats.py", good, "-o", so)
    check(
        "stats -o: the file only",
        rc == 0 and out2 == "" and Path(so).read_text(encoding="utf-8") == out[:-1],
        out2,
    )

    # wordlist.py
    rc, out = run("wordlist.py", good)
    check("wordlist: exit 0", rc == 0, out)
    check("wordlist: capitals", "New Dollars (1), new dollars (1)" in out, out)
    check("wordlist: hyphens", "twenty four hour (1)" in out and "twenty-four-hour (1)" in out, out)
    check("wordlist: numbers", "- 5: five (1); 5 (1)" in out, out)
    check(
        "wordlist: coinage from the source",
        "- tight-fisted: 1; source 1" in out and "- counting-house: 1\n" in out,
        out,
    )


# Canon without pages: paragraph cites (¶N) in the notes and the pacing map, verse, the
# STYLE tag and delegated answers. P1 is "Stave One"; P2-P7 are S[0]-S[5]; S[5] is cut.
PACE = (
    "| LB-1 | 1 | 2\u20133 | 60 | Marley | No |\n"
    "| DZ-1 | Ch1 ¶4\u2013¶5 | 50 | the cold | x |\n\n"
    "| PM-01 | 1 | P1\u2013P7 | 200 | PLO2 STR1 (3) |\n\n"
    "- DZ-2 Ch1 ¶7, about 20 words: the sympathy line.\n"
)
LOW2 = (
    "- 01.1 ¶2 [PLOT] Marley is dead.\n"
    "- 01.2 ¶3\u2013¶4 [CHAR] Scrooge.\n"
    '- **PR-01.1** ¶3 CLUNKY — "Scrooge knew he was dead" — test.\n'
    '- **PR-01.2** SLOW — "to edge his way along the crowded paths of life" — test (¶7).\n'
)
SIDE = (
    "- **2.1 · a line**\n  - You (keep / fix): (LLM, delegated) keep.\n\n"
    "- **3.1 · a question**\n  - (a) cut it **LLM lean**\n  - (b) keep it\n"
    "  - You: (LLM, delegated) (a).\n"
)
with tempfile.TemporaryDirectory() as t:
    b = os.path.join(t, "canon-book")
    book(b, GOOD)
    write(os.path.join(b, "06-pacing-map.md"), PACE)
    write(os.path.join(b, "03-low-level.md"), LOW2)
    write(
        os.path.join(b, "10-draft", "ch01.edits"),
        'src 1\nP2\n  swap "dead" => "gone"   # STYLE: test\n',
    )
    write(
        os.path.join(b, "work", "history", "10-draft-ch01.side.with-your-answers.2026-12-01.md"),
        SIDE,
    )
    rc, out = run("metrics.py", b)
    check("metrics ¶: exit 0", rc == 0, out)
    check("metrics ¶: by paragraph", "## Lectures and dead zones, by paragraph" in out, out)
    m = re.search(r"LB-1, book Ch1 2\u20133, Marley: (\d+) words in the paragraphs, (\d+)", out)
    check(
        "metrics ¶: LB words in P2-P3, all kept", m and int(m.group(1)) == int(m.group(2)) > 30, out
    )
    m = re.search(r"DZ-1, Ch1 ¶4\u2013¶5 \(the cold\): (\d+) words, (\d+) survive", out)
    check(
        "metrics ¶: DZ table, P4-P5 kept", m and int(m.group(2)) > 0.9 * int(m.group(1)) > 30, out
    )
    check(
        "metrics ¶: DZ list form, P7 cut",
        re.search(
            r"DZ-2, Ch1 ¶7, about 20 words \(the sympathy line\.\): 2\d words, 0 survive", out
        ),
        out,
    )
    check(
        "metrics ¶: PR cite before or after the type",
        "  - CLUNKY: 1 / 0 / 0" in out and "  - SLOW: 0 / 0 / 1" in out,
        out,
    )
    check("metrics ¶: beats with ¶ cites", "2 beats in the reading notes" in out, out)
    check(
        "metrics ¶: no spec has a cut list",
        "no spec records cuts" in out and "- PLOT: 1 beats.\n" in out,
        out,
    )
    write(os.path.join(b, "09-spec", "ch01.md"), "# Ch1\n\n## Cut from the book\n\n- 01.2: x\n")
    rc, out = run("metrics.py", b)
    check(
        "metrics ¶: a cut list as the spec's last section",
        "1 are on a spec's cut list" in out and "- CHAR: 1 beats, 1 cut (100%)." in out,
        out,
    )
    rc, out = run("vocab.py", "check", b)
    check("vocab: a beat-mix count (STR1) is no ID prefix", "prefix STR" not in out, out)
    rc, out = run("stats.py", b)
    check("stats: STYLE tag", "By reason tag: STYLE 1." in out, out)
    check("stats: no Alongside Night note", "Ch1 was scripted" not in out, out)
    check("stats: delegated keep", "fix 0, keep 1, other 0" in out, out)
    check("stats: delegated letter", "answered; a 1." in out and "followed 1," in out, out)
    check("stats: delegated answers counted", "under the human's delegation: 2." in out, out)
    voc, _ = vocab.load(b)
    h = voc["habit"]["contraction-narration"]
    check(
        "narration: an italic verse paragraph is not narration",
        habits.count(h, "*Oh, he didn\u2019t stop / And he won\u2019t come back!*") == (0, 0),
    )
    check(
        "narration: italics inside a paragraph are",
        habits.count(h, "*Oh*, he didn\u2019t, and *no*.")[0] == 1,
    )

# The core vocabulary is found through a symlinked tools dir (a book repo's tools -> JABBIC/tools).
with tempfile.TemporaryDirectory() as t:
    os.symlink(HERE, os.path.join(t, "tools"))
    r = subprocess.run(
        [
            sys.executable,
            "-I",
            os.path.join(t, "tools", "vocab.py"),
            "check",
            os.path.join(t, "nobook"),
        ],
        capture_output=True,
        text=True,
    )
    check(
        "vocab: core found through a symlinked tools dir",
        "No such file" not in r.stderr,
        r.stderr[-300:],
    )

print("ALL PASS" if not fails else f"{len(fails):d} FAILED")
sys.exit(1 if fails else 0)
