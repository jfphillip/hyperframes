#!/usr/bin/env python3
"""Health check of the LilPipeTv production system.

    python3 tools/audit.py            print the report; exit 1 on errors
    python3 tools/audit.py --write    also save it to learning/skill-evaluations/<date>-audit.md

Checks: memory entries validate and INDEX.md is current; no game textures, renders
or audio are tracked by git; every project has its core files and a review record;
project engine copies vs library/engine (drift is reported, not an error: old
projects keep the engine they were rendered with); the ten project skills exist and
point at real tools; the improvement log is recent; open experiments are not overdue.
"""

import argparse
import datetime as dt
import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT.parent
sys.path.insert(0, str(Path(__file__).parent))
import kb  # noqa: E402

SKILLS = ["research", "ideas", "edit", "critique", "learn", "benchmark", "experiment", "analytics", "evolve", "audit"]
NOT_PROJECTS = {"knowledge", "learning", "library", "system", "tools", "scripts", "serie-out"}


def md5(p):
    return hashlib.md5(p.read_bytes()).hexdigest()


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args(argv)
    errors, warnings, info = [], [], []
    today = dt.date.today()

    # memory
    es = kb.entries()
    e, w = kb.validate(es)
    errors += [f"memoria: {x}" for x in e]
    warnings += [f"memoria: {x}" for x in w]
    idx = ROOT / "INDEX.md"
    if not idx.exists() or not kb.index_matches(idx.read_text(encoding="utf-8"), kb.build_index(es)):
        errors.append("INDEX.md desactualizado: python3 tools/kb.py index")
    by_type = {}
    for x in es:
        t = (x["meta"] or {}).get("type", "?")
        by_type[t] = by_type.get(t, 0) + 1
    info.append(f"memoria: {len(es)} entradas " + ", ".join(f"{k}={v}" for k, v in sorted(by_type.items())))

    # git hygiene
    tracked = subprocess.run(["git", "ls-files", "lilpipetv"], cwd=REPO, capture_output=True, text=True).stdout.split()
    bad = [t for t in tracked if "/assets/mc/" in t or t.endswith((".mp4", ".wav", ".mp3", ".jar"))]
    errors += [f"git: archivo que no debe versionarse: {t}" for t in bad]

    # projects
    lib = ROOT / "library" / "engine"
    projects = sorted(p for p in ROOT.iterdir() if p.is_dir() and p.name not in NOT_PROJECTS and not p.name.startswith("."))
    for p in projects:
        for f in ("index.html", "hyperframes.json", "package.json"):
            if not (p / f).exists():
                errors.append(f"proyecto {p.name}: falta {f}")
        if not (ROOT / "learning" / "project-reviews" / f"{p.name}.md").exists():
            warnings.append(f"proyecto {p.name}: sin registro en learning/project-reviews/")
        if (p / "lib" / "mc.js").exists():
            drift = [f.name for f in lib.glob("*.js") if (p / "lib" / f.name).exists() and md5(p / "lib" / f.name) != md5(f)]
            if drift:
                info.append(f"proyecto {p.name}: motor distinto de library/engine en {', '.join(drift)} (normal si es anterior)")
    info.append(f"proyectos: {len(projects)}")

    # skills
    sk = REPO / ".claude" / "skills"
    for s in SKILLS:
        f = sk / f"lp-{s}" / "SKILL.md"
        if not f.exists():
            errors.append(f"skill lp-{s}: falta {f.relative_to(REPO)}")
            continue
        text = f.read_text(encoding="utf-8")
        if f"name: lp-{s}" not in text or "description:" not in text:
            errors.append(f"skill lp-{s}: frontmatter sin name/description")
        for tool in re.findall(r"tools/([a-z_]+\.py)", text):
            if not (ROOT / "tools" / tool).exists():
                errors.append(f"skill lp-{s}: menciona tools/{tool}, que no existe")

    # learning loop freshness
    log = ROOT / "learning" / "improvement-log" / "LOG.md"
    if log.exists():
        dates = [dt.date.fromisoformat(d) for d in re.findall(r"^## (\d{4}-\d{2}-\d{2})", log.read_text(encoding="utf-8"), re.M)]
        if not dates or (today - max(dates)).days > 30:
            warnings.append("improvement-log: sin entradas en 30 días")
    else:
        errors.append("falta learning/improvement-log/LOG.md")
    for x in es:
        m = x["meta"] or {}
        if m.get("type") == "experimento" and m.get("status") == "abierto":
            d = kb.as_date(m.get("deadline", ""))
            if d and d < today:
                warnings.append(f"experimento {m.get('id')}: abierto y vencido el {d}")

    lines = [f"# Auditoría del sistema, {today.isoformat()}", ""]
    lines += [f"- {x}" for x in info]
    lines += ["", f"Errores: {len(errors)}"] + [f"- {x}" for x in errors]
    lines += ["", f"Avisos: {len(warnings)}"] + [f"- {x}" for x in warnings]
    text = "\n".join(lines) + "\n"
    print(text)
    if a.write:
        out = ROOT / "learning" / "skill-evaluations" / f"{today.isoformat()}-audit.md"
        d = today.isoformat()
        fm = [
            "---",
            f"id: audit-{d}",
            f'title: "Auditoría del sistema {d}"',
            "type: registro",
            "confidence: alta",
            'source: "tools/audit.py --write"',
            'context: "Salud del sistema de producción"',
            f'evidence: "{len(errors)} errores, {len(warnings)} avisos"',
            'limitations: "Solo comprueba estructura y coherencia, no la calidad de los videos"',
            f'results: "{"sin errores" if not errors else "con errores"}"',
            f"updated: {d}",
            "tags: [auditoria, sistema]",
            f'summary: "Auditoría automática: {len(errors)} errores, {len(warnings)} avisos"',
            "---",
            "",
        ]
        out.write_text("\n".join(fm) + text, encoding="utf-8")
        print(out)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
