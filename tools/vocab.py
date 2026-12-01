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

CORE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "spec", "vocab.toml")
TABLES = ("prefix", "type", "habit", "tag", "score")
BASE = "https://jabbic.invalid/vocab/0.5/"


def _read(path):
    with open(path, "rb") as f:
        return tomllib.load(f)


def load(book=None):
    """(voc, errors). voc: {'version', 'prefix', 'type', 'habit', 'alias'}; every term has 'origin'."""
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
                errs.append("%s: unknown table [%s]" % (bpath, t))
        for t in TABLES:
            for k, v in ext.get(t, {}).items():
                if k in voc[t]:
                    errs.append("%s: [%s.%s] redefines a core term" % (bpath, t, k))
                    continue
                voc[t][k] = dict(v, origin=name)
    for t in TABLES:
        for k, v in voc[t].items():
            if not v.get("label"):
                errs.append("[%s.%s] has no label" % (t, k))
    for k, v in voc["type"].items():
        subs = v.get("subtypes", [])
        for a in v.get("aliases", []):
            an, _, sub = a.partition(":")
            if sub and sub not in subs:
                errs.append("[type.%s] alias %r: no subtype %r" % (k, a, sub))
            if an in voc["type"] or an in voc["alias"]:
                errs.append("[type.%s] alias %r collides with another type or alias" % (k, an))
                continue
            voc["alias"][an] = (k, sub)
    for k, v in voc["habit"].items():
        try:
            v["re"] = re.compile(v.get("pattern", ""))
        except re.error as e:
            errs.append("[habit.%s] pattern does not compile: %s" % (k, e))
            v["re"] = None
        if not v.get("pattern"):
            errs.append("[habit.%s] has no pattern" % k)
        if v.get("scope", "all") not in ("all", "narration"):
            errs.append('[habit.%s] scope must be "all" or "narration"' % k)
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
            if (
                g in voc["prefix"]
                or g in voc.get("score", {})
                or any(t.startswith(g) for t in voc.get("tag", {}))
            ):
                continue
            if g not in voc["prefix"]:
                prefixes[m.group(1)] += 1
                ex.setdefault(m.group(1), "%s: %s" % (os.path.relpath(f, book), m.group(0)))
    return types, prefixes, ex


def check(book):
    voc, errs = load(book)
    for e in errs:
        print("ERROR", e)
    n = {t: collections.Counter(v["origin"] for v in voc[t].values()) for t in TABLES}
    print(
        "vocab %s: %s"
        % (
            voc["version"],
            ", ".join(
                "%d %s (%d book)" % (sum(n[t].values()), t, sum(n[t].values()) - n[t]["core"])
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
        print("WARN no definition: %s" % ", ".join(nodef))
    types, prefixes, ex = scan(voc, book)
    for t, c in types.most_common():
        print("WARN undeclared PR type %r: %d uses" % (t, c))
    for p, c in prefixes.most_common():
        print("WARN undeclared ID prefix %s: %d uses (first: %s)" % (p, c, ex[p]))
    print(
        "%d errors, %d undeclared types, %d undeclared prefixes"
        % (len(errs), len(types), len(prefixes))
    )
    return 1 if errs else 0


# --- SKOS ------------------------------------------------------------------------
def lit(s, lang="en"):
    s = s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
    return '"%s"@%s' % (s, lang) if lang else '"%s"' % s


def iri(*parts):
    return "<%s>" % "/".join(
        re.sub(r"[^A-Za-z0-9._~:-]", lambda m: "%%%02X" % ord(m.group()), p) for p in parts
    )


def skos(voc):
    out = [
        "@base <%s> ." % BASE,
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
            "%s a skos:ConceptScheme ;\n  skos:prefLabel %s ;\n  owl:versionInfo %s .\n"
            % (iri(t), lit(names[t]), lit(voc["version"], None))
        )
    for t in TABLES:
        for k, v in voc[t].items():
            c = [
                "%s a skos:Concept" % iri(t, k),
                "skos:inScheme %s" % iri(t),
                "skos:topConceptOf %s" % iri(t),
                "skos:notation %s" % lit(k, None),
                "skos:prefLabel %s" % lit(v["label"]),
            ]
            if v.get("definition"):
                c.append("skos:definition %s" % lit(v["definition"]))
            for a in v.get("aliases", []):
                if ":" not in a:
                    c.append("skos:altLabel %s" % lit(a))
            if v.get("pattern"):
                c.append(
                    "skos:note %s"
                    % lit(
                        "pattern: "
                        + v["pattern"]
                        + ("; scope: " + v["scope"] if "scope" in v else "")
                    )
                )
            if v.get("layer"):
                c.append("skos:note %s" % lit("layer: " + v["layer"]))
            if v["origin"] != "core":
                c.append("skos:editorialNote %s" % lit("extension from " + v["origin"]))
            for s in v.get("subtypes", []):
                c.append("skos:narrower %s" % iri(t, k + ":" + s))
            out.append(" ;\n  ".join(c) + " .\n")
            for s in v.get("subtypes", []):
                c = [
                    "%s a skos:Concept" % iri(t, k + ":" + s),
                    "skos:inScheme %s" % iri(t),
                    "skos:notation %s" % lit(k + ":" + s, None),
                    "skos:prefLabel %s" % lit(s),
                    "skos:broader %s" % iri(t, k),
                ]
                for a in v.get("aliases", []):
                    an, _, sub = a.partition(":")
                    if sub == s:
                        c.append("skos:altLabel %s" % lit(an))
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
