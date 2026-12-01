#!/usr/bin/env python3
"""JABBIC vocabulary: the core (spec/vocab.toml) plus a book's extensions (BOOK/vocab.toml).

  python3 -I tools/vocab.py check BOOK        # errors, then undeclared terms in the analysis
  python3 -I tools/vocab.py skos BOOK > v.ttl # the merged vocabulary as SKOS Turtle

check exits 1 on an error: a book term that redefines a core one, an alias
that collides or points at a missing subtype, a habit pattern that doesn't
compile, a bad scope. Undeclared PR types and ID prefixes are warnings.

Other tools: vocab.load(book) returns (voc, errors); voc['habit'][name]['re']
is the compiled pattern; vocab.resolve_type(voc, 'CLUNKY LINE') -> ('CLUNKY', '').
"""

import collections
import glob
import os
import re
import sys
import tomllib

# realpath: a book repo may reach the tools through a symlink (lit-remix/tools -> JABBIC/tools)
CORE = os.path.join(os.path.dirname(os.path.realpath(__file__)), "..", "spec", "vocab.toml")
TABLES = ("prefix", "type", "habit", "tag", "score")
BASE = "https://jabbic.invalid/vocab/0.5/"


def _read(path):
    with open(path, "rb") as f:
        return tomllib.load(f)


def load(book=None):
    """(voc, errors). voc: {'version', 'prefix', 'type', 'habit', 'alias'}; every term
    has 'origin'."""
    errs = []
    core = _read(CORE)
    voc = {"version": core.get("version", ""), "alias": {}}
    for t in TABLES:
        voc[t] = {k: dict(v, origin="core") for k, v in core.get(t, {}).items()}
    bpath = os.path.join(book, "vocab.toml") if book else None
    if bpath and os.path.exists(bpath):
        name = os.path.basename(os.path.normpath(book))
        ext = _read(bpath)
        for t in ext:
            if t not in TABLES:
                errs.append(f"{bpath}: unknown table [{t}]")
        for t in TABLES:
            for k, v in ext.get(t, {}).items():
                if k in voc[t]:
                    errs.append(f"{bpath}: [{t}.{k}] redefines a core term")
                    continue
                voc[t][k] = dict(v, origin=name)
    for t in TABLES:
        for k, v in voc[t].items():
            if not v.get("label"):
                errs.append(f"[{t}.{k}] has no label")
    for k, v in voc["type"].items():
        subs = v.get("subtypes", [])
        for a in v.get("aliases", []):
            an, _, sub = a.partition(":")
            if sub and sub not in subs:
                errs.append(f"[type.{k}] alias {a!r}: no subtype {sub!r}")
            if an in voc["type"] or an in voc["alias"]:
                errs.append(f"[type.{k}] alias {an!r} collides with another type or alias")
                continue
            voc["alias"][an] = (k, sub)
    for k, v in voc["habit"].items():
        try:
            v["re"] = re.compile(v.get("pattern", ""))
        except re.error as e:
            errs.append(f"[habit.{k}] pattern does not compile: {e}")
            v["re"] = None
        if not v.get("pattern"):
            errs.append(f"[habit.{k}] has no pattern")
        if v.get("scope", "all") not in ("all", "narration"):
            errs.append(f'[habit.{k}] scope must be "all" or "narration"')
    return voc, errs


def resolve_type(voc, name):
    """'TYPE', 'TYPE:sub' or an alias -> (core type, subtype), or None if undeclared."""
    name = name.strip()
    if name in voc["alias"]:
        return voc["alias"][name]
    t, _, sub = name.partition(":")
    if t in voc["alias"]:
        t, sub = voc["alias"][t][0], sub or voc["alias"][t][1]
    if t in voc["type"]:
        return t, sub
    return None


# --- check ---------------------------------------------------------------------
PR_TYPE = re.compile(r"\*\*PR-\d+\.\d+\*\*(?: p\.\S+)? ([A-Z][A-Z :/-]*[A-Z])(?: \(([^)]*)\))? —")
ID = re.compile(r"\b([A-Z]{1,5})-?\d+(?:\.\d+)?[A-Z]?\b")


def analysis_files(book):
    fs = sorted(glob.glob(os.path.join(book, "0[1-7]*.md")))
    fs += sorted(glob.glob(os.path.join(book, "work", "notes", "*.md")))
    return list(dict.fromkeys(fs))


def scan(voc, book):
    """(unknown types, unknown prefixes): Counter of name -> uses, dict of name -> example."""
    types, prefixes, ex = collections.Counter(), collections.Counter(), {}
    for f in analysis_files(book):
        with open(f, encoding="utf-8") as fh:
            s = fh.read()
        for m in PR_TYPE.finditer(s):
            for t in m.group(1).split("/"):
                if resolve_type(voc, t) is None:
                    types[t.strip()] += 1
        for m in ID.finditer(s):
            g = m.group(1)
            # A beat-mix count in a pacing table ("PLO5", "STR1") abbreviates a tag or type.
            short = len(g) >= 3 and "-" not in m.group(0)
            if (
                g in voc["prefix"]
                or g in voc.get("score", {})
                or any(t.startswith(g) for t in voc.get("tag", {}))
                or (short and any(t.startswith(g) for t in voc["type"]))
            ):
                continue
            if g not in voc["prefix"]:
                prefixes[m.group(1)] += 1
                ex.setdefault(m.group(1), f"{os.path.relpath(f, book)}: {m.group(0)}")
    return types, prefixes, ex


def check(book):
    voc, errs = load(book)
    for e in errs:
        print("ERROR", e)
    n = {t: collections.Counter(v["origin"] for v in voc[t].values()) for t in TABLES}
    print(
        "vocab {}: {}".format(
            voc["version"],
            ", ".join(
                "{:d} {} ({:d} book)".format(
                    sum(n[t].values()), t, sum(n[t].values()) - n[t]["core"]
                )
                for t in TABLES
            ),
        )
    )
    nodef = [
        k
        for t in ("prefix", "type", "habit", "tag", "score")
        for k, v in voc.get(t, {}).items()
        if not v.get("definition")
    ]
    if nodef:
        print("WARN no definition: {}".format(", ".join(nodef)))
    types, prefixes, ex = scan(voc, book)
    for t, c in types.most_common():
        print(f"WARN undeclared PR type {t!r}: {c:d} uses")
    for p, c in prefixes.most_common():
        print(f"WARN undeclared ID prefix {p}: {c:d} uses (first: {ex[p]})")
    print(
        f"{len(errs):d} errors, {len(types):d} undeclared types, {len(prefixes):d} "
        f"undeclared prefixes"
    )
    return 1 if errs else 0


# --- SKOS ------------------------------------------------------------------------
def lit(s, lang="en"):
    s = s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
    return f'"{s}"@{lang}' if lang else f'"{s}"'


def iri(*parts):
    return "<{}>".format(
        "/".join(re.sub(r"[^A-Za-z0-9._~:-]", lambda m: f"%{ord(m.group()):02X}", p) for p in parts)
    )


def skos(voc):
    out = [
        f"@base <{BASE}> .",
        "@prefix skos: <http://www.w3.org/2004/02/skos/core#> .",
        "@prefix owl: <http://www.w3.org/2002/07/owl#> .",
        "",
    ]
    names = {
        "prefix": "JABBIC ID prefixes",
        "type": "JABBIC prose-problem types",
        "habit": "JABBIC habits",
        "tag": "JABBIC beat function tags",
        "score": "JABBIC score notation",
    }
    for t in TABLES:
        out.append(
            "{} a skos:ConceptScheme ;\n  skos:prefLabel {} ;\n  owl:versionInfo {} .\n".format(
                iri(t), lit(names[t]), lit(voc["version"], None)
            )
        )
    for t in TABLES:
        for k, v in voc[t].items():
            c = [
                f"{iri(t, k)} a skos:Concept",
                f"skos:inScheme {iri(t)}",
                f"skos:topConceptOf {iri(t)}",
                f"skos:notation {lit(k, None)}",
                "skos:prefLabel {}".format(lit(v["label"])),
            ]
            if v.get("definition"):
                c.append("skos:definition {}".format(lit(v["definition"])))
            for a in v.get("aliases", []):
                if ":" not in a:
                    c.append(f"skos:altLabel {lit(a)}")
            if v.get("pattern"):
                c.append(
                    "skos:note {}".format(
                        lit(
                            "pattern: "
                            + v["pattern"]
                            + ("; scope: " + v["scope"] if "scope" in v else "")
                        )
                    )
                )
            if v.get("layer"):
                c.append("skos:note {}".format(lit("layer: " + v["layer"])))
            if v["origin"] != "core":
                c.append("skos:editorialNote {}".format(lit("extension from " + v["origin"])))
            for s in v.get("subtypes", []):
                c.append("skos:narrower {}".format(iri(t, k + ":" + s)))
            out.append(" ;\n  ".join(c) + " .\n")
            for s in v.get("subtypes", []):
                c = [
                    "{} a skos:Concept".format(iri(t, k + ":" + s)),
                    f"skos:inScheme {iri(t)}",
                    "skos:notation {}".format(lit(k + ":" + s, None)),
                    f"skos:prefLabel {lit(s)}",
                    f"skos:broader {iri(t, k)}",
                ]
                for a in v.get("aliases", []):
                    an, _, sub = a.partition(":")
                    if sub == s:
                        c.append(f"skos:altLabel {lit(an)}")
                out.append(" ;\n  ".join(c) + " .\n")
    return "\n".join(out)


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("check", "skos"):
        sys.exit(__doc__)
    if sys.argv[1] == "check":
        sys.exit(check(sys.argv[2]))
    voc, errs = load(sys.argv[2])
    if errs:
        sys.exit("\n".join("ERROR " + e for e in errs))
    sys.stdout.write(skos(voc))


if __name__ == "__main__":
    main()
