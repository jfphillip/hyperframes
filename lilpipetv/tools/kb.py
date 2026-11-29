#!/usr/bin/env python3
"""LilPipeTv memory: index, search and validate knowledge/ and learning/ entries.

Every entry is a Markdown file with front matter:

    ---
    id: look-brillante
    title: "Los videos tienen que verse brillantes"
    type: preferencia        # hecho | observacion | hipotesis | preferencia (knowledge/)
                             # registro | experimento (learning/ may also use these)
    confidence: alta         # alta | media | baja
    source: "Qué o quién lo dijo, con fecha"
    context: "Cuándo aplica"
    evidence: "Qué lo respalda (datos, citas, mediciones)"
    limitations: "Dónde puede fallar"
    results: "Qué pasó al aplicarlo"
    updated: 2026-11-29
    tags: [look, render]
    summary: "Una línea para el índice"
    ---

Commands:
    kb.py index              rebuild INDEX.md (the central index)
    kb.py search <words>     ranked search; --type --area --tag --min-confidence
    kb.py get <id>           print one entry
    kb.py validate           check every entry; exits 1 on errors (--strict: warnings too)
    kb.py stale              entries that need review (old, or hypotheses without results)
    kb.py new <area> <slug>  create an entry from the template (--type, --title)
"""

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # lilpipetv/
AREAS = ("knowledge", "learning")
KNOWLEDGE_TYPES = {"hecho", "observacion", "hipotesis", "preferencia"}
LEARNING_TYPES = KNOWLEDGE_TYPES | {"registro", "experimento"}
CONFIDENCE = {"alta": 3, "media": 2, "baja": 1}
REQUIRED = (
    "id",
    "title",
    "type",
    "confidence",
    "source",
    "context",
    "evidence",
    "limitations",
    "results",
    "updated",
    "tags",
    "summary",
)
STALE_DAYS = {"hecho": 365, "observacion": 180, "hipotesis": 90, "preferencia": 365, "registro": 9999, "experimento": 60}
TYPE_LABEL = {
    "hecho": "Hecho verificado",
    "observacion": "Observación",
    "hipotesis": "Hipótesis",
    "preferencia": "Preferencia del usuario",
    "registro": "Registro",
    "experimento": "Experimento",
}


def parse_value(v):
    v = v.strip()
    if v.startswith("[") and v.endswith("]"):
        return [x.strip().strip("\"'") for x in v[1:-1].split(",") if x.strip()]
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    return v


def parse(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end < 0:
        return None, text
    meta = {}
    for line in text[4:end].splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            meta.setdefault("_bad", []).append(line)
            continue
        k, v = line.split(":", 1)
        meta[k.strip()] = parse_value(v.split(" #", 1)[0] if not v.strip().startswith(("\"", "'")) else v)
    body = text[end + 4 :].lstrip("\n")
    return meta, body


def entries(root=ROOT):
    out = []
    for area in AREAS:
        base = root / area
        if not base.exists():
            continue
        for p in sorted(base.rglob("*.md")):
            if p.name in ("INDEX.md", "README.md", "LOG.md"):
                continue
            meta, body = parse(p)
            out.append({"path": p, "area": area, "section": p.parent.relative_to(base).as_posix(), "meta": meta, "body": body})
    return out


def as_date(v):
    try:
        return dt.date.fromisoformat(str(v))
    except ValueError:
        return None


def validate(es, today=None):
    today = today or dt.date.today()
    errors, warnings, seen = [], [], {}
    for e in es:
        rel = e["path"].relative_to(ROOT) if e["path"].is_relative_to(ROOT) else e["path"]
        m = e["meta"]
        if m is None:
            errors.append(f"{rel}: no front matter")
            continue
        for line in m.get("_bad", []):
            errors.append(f"{rel}: unparseable front matter line: {line!r}")
        for k in REQUIRED:
            if k not in m or m[k] in ("", []):
                errors.append(f"{rel}: missing '{k}'")
        allowed = KNOWLEDGE_TYPES if e["area"] == "knowledge" else LEARNING_TYPES
        if m.get("type") and m["type"] not in allowed:
            errors.append(f"{rel}: type '{m['type']}' not in {sorted(allowed)}")
        if m.get("confidence") and m["confidence"] not in CONFIDENCE:
            errors.append(f"{rel}: confidence '{m['confidence']}' not in alta|media|baja")
        d = as_date(m.get("updated", ""))
        if m.get("updated") and not d:
            errors.append(f"{rel}: updated '{m['updated']}' is not YYYY-MM-DD")
        if d and d > today:
            errors.append(f"{rel}: updated date is in the future")
        if m.get("id"):
            if m["id"] in seen:
                errors.append(f"{rel}: duplicate id '{m['id']}' (also in {seen[m['id']]})")
            seen[m["id"]] = rel
        if not isinstance(m.get("tags", []), list):
            errors.append(f"{rel}: tags must be a [list]")
        if m.get("type") == "hecho" and m.get("confidence") == "baja":
            warnings.append(f"{rel}: a 'hecho' with low confidence is probably an 'observacion' or 'hipotesis'")
        if m.get("type") == "hecho" and str(m.get("evidence", "")).lower().startswith(("pendiente", "ninguna")):
            errors.append(f"{rel}: a 'hecho' needs evidence")
        if m.get("type") == "experimento" and m.get("status") not in {"abierto", "cerrado", "abandonado"}:
            errors.append(f"{rel}: experiment needs status abierto|cerrado|abandonado")
        if d and m.get("type") in STALE_DAYS and (today - d).days > STALE_DAYS[m["type"]]:
            warnings.append(f"{rel}: not reviewed for {(today - d).days} days")
    return errors, warnings


def tokens(s):
    s = s.lower()
    for a, b in zip("áéíóúüñ", "aeiouun"):
        s = s.replace(a, b)
    return re.findall(r"[a-z0-9]+", s)


def score(e, q):
    m = e["meta"] or {}
    fields = [
        (" ".join(m.get("tags", [])) if isinstance(m.get("tags"), list) else "", 5),
        (str(m.get("title", "")), 4),
        (str(m.get("summary", "")), 3),
        (str(m.get("id", "")), 3),
        (" ".join(str(m.get(k, "")) for k in ("context", "evidence", "results", "limitations")), 2),
        (e["body"], 1),
    ]
    total = 0
    for word in q:
        hit = False
        for text, w in fields:
            n = tokens(text).count(word)
            if n == 0 and len(word) > 4:  # cheap stemming: prefix match
                n = sum(1 for t in tokens(text) if t.startswith(word[:5]))
            if n:
                total += w * min(n, 3)
                hit = True
        if not hit:
            return 0  # every word must appear somewhere
    return total * (1 + 0.15 * CONFIDENCE.get(m.get("confidence"), 1))


def index_matches(current, built):
    """Compare INDEX.md ignoring its date and the table padding oxfmt adds."""
    norm = lambda s: re.sub(r"[\s|-]+", "", re.sub(r"el \d{4}-\d{2}-\d{2}\.", "", s))  # noqa: E731
    return norm(current) == norm(built)


def build_index(es):
    today = dt.date.today().isoformat()
    lines = [
        "# Índice de memoria de LilPipeTv",
        "",
        f"Generado por `python3 tools/kb.py index` el {today}. No editar a mano: edita las entradas y regenera.",
        "",
        "Cómo usarlo: busca con `python3 tools/kb.py search <palabras>` y abre solo las entradas que salen.",
        "Tipos: **H** hecho verificado · **O** observación · **Hi** hipótesis · **P** preferencia del usuario · **R** registro · **E** experimento.",
        "",
    ]
    short = {"hecho": "H", "observacion": "O", "hipotesis": "Hi", "preferencia": "P", "registro": "R", "experimento": "E"}
    for area in AREAS:
        group = [e for e in es if e["area"] == area and e["meta"]]
        if not group:
            continue
        lines += [f"## {area}/", ""]
        for section in sorted({e["section"] for e in group}):
            lines += [f"### {section}", "", "| Tipo | Conf. | Actualizado | Entrada | Resumen |", "| --- | --- | --- | --- | --- |"]
            for e in sorted((x for x in group if x["section"] == section), key=lambda x: x["meta"].get("id", "")):
                m = e["meta"]
                rel = e["path"].relative_to(ROOT / area).as_posix()
                status = f" ({m['status']})" if m.get("status") else ""
                lines.append(
                    f"| {short.get(m.get('type'), '?')} | {m.get('confidence', '?')} | {m.get('updated', '?')} | "
                    f"[{m.get('id', rel)}]({area}/{rel}){status} | {str(m.get('summary', '')).replace('|', '/').replace('*', chr(92) + '*')} |"
                )
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("index")
    s = sub.add_parser("search")
    s.add_argument("words", nargs="+")
    s.add_argument("--type")
    s.add_argument("--area")
    s.add_argument("--tag")
    s.add_argument("--min-confidence", choices=list(CONFIDENCE))
    s.add_argument("-n", type=int, default=10)
    g = sub.add_parser("get")
    g.add_argument("id")
    v = sub.add_parser("validate")
    v.add_argument("--strict", action="store_true")
    v.add_argument("--check-index", action="store_true", help="also fail if INDEX.md is out of date")
    sub.add_parser("stale")
    n = sub.add_parser("new")
    n.add_argument("area", help="e.g. knowledge/hooks or learning/experiments")
    n.add_argument("slug")
    n.add_argument("--type", default="hipotesis")
    n.add_argument("--title", default="")
    a = ap.parse_args()
    es = entries()

    if a.cmd == "index":
        (ROOT / "INDEX.md").write_text(build_index(es), encoding="utf-8")
        print(f"INDEX.md: {sum(1 for e in es if e['meta'])} entries")
    elif a.cmd == "search":
        q = tokens(" ".join(a.words))
        res = []
        for e in es:
            m = e["meta"] or {}
            if a.type and m.get("type") != a.type:
                continue
            if a.area and not f"{e['area']}/{e['section']}".startswith(a.area):
                continue
            if a.tag and a.tag not in (m.get("tags") or []):
                continue
            if a.min_confidence and CONFIDENCE.get(m.get("confidence"), 0) < CONFIDENCE[a.min_confidence]:
                continue
            sc = score(e, q)
            if sc:
                res.append((sc, e))
        res.sort(key=lambda x: -x[0])
        if not res:
            print("sin resultados")
        for sc, e in res[: a.n]:
            m = e["meta"] or {}
            print(f"[{TYPE_LABEL.get(m.get('type'), '?')}, confianza {m.get('confidence', '?')}, {m.get('updated', '?')}] {m.get('id')}")
            print(f"    {m.get('summary', '')}")
            print(f"    {e['path'].relative_to(ROOT)}")
    elif a.cmd == "get":
        for e in es:
            if (e["meta"] or {}).get("id") == a.id:
                print(e["path"].read_text(encoding="utf-8"))
                return
        sys.exit(f"no entry with id {a.id}")
    elif a.cmd == "validate":
        errors, warnings = validate(es)
        if a.check_index:
            idx = ROOT / "INDEX.md"
            current = idx.read_text(encoding="utf-8") if idx.exists() else ""
            if not index_matches(current, build_index(es)):
                errors.append("INDEX.md is out of date: run python3 tools/kb.py index")
        for w in warnings:
            print("warning:", w)
        for err in errors:
            print("error:", err)
        print(f"{len(es)} entries, {len(errors)} errors, {len(warnings)} warnings")
        sys.exit(1 if errors or (a.strict and warnings) else 0)
    elif a.cmd == "stale":
        _, warnings = validate(es)
        old = [w for w in warnings if "not reviewed" in w]
        hyp = [
            e for e in es
            if (e["meta"] or {}).get("type") == "hipotesis" and str(e["meta"].get("results", "")).lower().startswith("pendiente")
        ]
        for w in old:
            print(w)
        for e in hyp:
            print(f"{e['path'].relative_to(ROOT)}: hypothesis still untested")
        print(f"{len(old)} stale, {len(hyp)} untested hypotheses")
    elif a.cmd == "new":
        folder = ROOT / a.area
        if a.area.split("/")[0] not in AREAS:
            sys.exit("area must be under knowledge/ or learning/")
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / f"{a.slug}.md"
        if path.exists():
            sys.exit(f"{path} exists")
        today = dt.date.today().isoformat()
        extra = "status: abierto\n" if a.type == "experimento" else ""
        path.write_text(
            f"""---
id: {a.slug}
title: "{a.title or a.slug}"
type: {a.type}
confidence: baja
source: "Pendiente"
context: "Pendiente"
evidence: "Pendiente"
limitations: "Pendiente"
results: "Pendiente"
updated: {today}
tags: []
summary: "Pendiente"
{extra}---

# {a.title or a.slug}

Qué se aprendió, en detalle.
""",
            encoding="utf-8",
        )
        print(path)


if __name__ == "__main__":
    main()
