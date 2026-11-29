#!/usr/bin/env python3
"""Five-critic self-review (step 5, CRITICAR, of the production cycle).

    python3 tools/critique.py template mama            # writes mama/review/critica-r1.json
    python3 tools/critique.py template mama --round 2
    python3 tools/critique.py score mama/review/critica-r1.json

Fill every criterion with a score (0-20), the evidence it rests on and, when the
score is below 16, the fix. The scorer refuses empty or predictive evidence,
computes each critic out of 100 and applies system/rubrica.json thresholds,
reading the objective gates from <project>/review/review.json when present.

Verdicts: ENTREGAR (all thresholds met), MEJORAR (fix the listed criteria and run
another round), REPENSAR (max rounds reached and still failing: rethink the idea
or ask the user before delivering).
"""

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUBRIC = json.loads((ROOT / "system" / "rubrica.json").read_text(encoding="utf-8"))
PREDICTIVE = re.compile(r"(se har[aá] viral|va a (tener|explotar|funcionar)|seguro que|millones de vistas|garantiz)", re.I)
OBSERVABLE = re.compile(r"(\d|\.png|\.json|\.md|\.mp4|LUFS|luma|t=|«|\"|knowledge/|learning/|review)", re.I)


def template(project, rnd):
    folder = ROOT / project / "review"
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"critica-r{rnd}.json"
    if path.exists():
        sys.exit(f"{path} exists")
    data = {
        "project": project,
        "round": rnd,
        "date": dt.date.today().isoformat(),
        "video": "",
        "critics": {
            name: {c: {"score": None, "evidence": "", "fix": ""} for c in spec["criteria"]}
            for name, spec in RUBRIC["critics"].items()
        },
    }
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(path)


def score(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    th = RUBRIC["thresholds"]
    problems, rows, totals = [], [], {}
    for name, spec in RUBRIC["critics"].items():
        got = data["critics"].get(name, {})
        total = 0
        for crit, desc in spec["criteria"].items():
            item = got.get(crit) or {}
            s, ev, fix = item.get("score"), str(item.get("evidence", "")).strip(), str(item.get("fix", "")).strip()
            if not isinstance(s, (int, float)) or not 0 <= s <= 20:
                problems.append(f"{name}.{crit}: score must be 0-20")
                s = 0
            if len(ev) < 15:
                problems.append(f"{name}.{crit}: evidence missing or too short")
            elif PREDICTIVE.search(ev):
                problems.append(f"{name}.{crit}: evidence is a prediction, not an observation")
            elif not OBSERVABLE.search(ev):
                problems.append(f"{name}.{crit}: evidence cites nothing observable (time, file, metric, quote or entry)")
            if s < 16 and not fix:
                problems.append(f"{name}.{crit}: score below 16 needs a fix")
            total += s
            rows.append((name, crit, s, ev, fix))
        totals[name] = total * 100 // 100  # five criteria x 20 = 100

    review_json = ROOT / data["project"] / "review" / "review.json"
    gates_ok, gate_note = None, "sin review.json (corre tools/review.py)"
    if review_json.exists():
        r = json.loads(review_json.read_text(encoding="utf-8"))
        failed = [g["gate"] for g in r.get("gates", []) if not g["ok"] and g["level"] == "fail"]
        gates_ok = not failed
        gate_note = "todas las puertas fail pasan" if gates_ok else "fallan: " + ", ".join(failed)

    mean = sum(totals.values()) / len(totals)
    low = [n for n, t in totals.items() if t < th["critic_min"]]
    ok = (
        not problems
        and not low
        and mean >= th["mean_min"]
        and totals["tecnico"] >= th["tecnico_min"]
        and gates_ok is True
    )
    rnd = int(data.get("round", 1))
    verdict = "ENTREGAR" if ok else ("REPENSAR" if rnd >= th["max_rounds"] else "MEJORAR")

    lines = [f"## Crítica ronda {rnd}: {data['project']} ({data.get('date', '')})", ""]
    lines += ["| Crítico | Puntos |", "| --- | --- |"]
    lines += [f"| {RUBRIC['critics'][n]['label']} | {t} |" for n, t in totals.items()]
    lines += [f"| Media | {mean:.1f} |", "", f"- Puertas objetivas: {gate_note}"]
    if problems:
        lines += ["- Rúbrica incompleta o inválida:"] + [f"  - {p}" for p in problems]
    weakest = sorted((r for r in rows if r[2] < 16), key=lambda r: r[2])
    if weakest:
        lines += ["", "Arreglos pendientes (de menor a mayor puntuación):"]
        lines += [f"- {n}.{c} ({s}/20): {fix or 'sin arreglo escrito'} (evidencia: {ev})" for n, c, s, ev, fix in weakest]
    lines += ["", f"Veredicto: **{verdict}**"]
    text = "\n".join(lines)
    out = Path(path).with_suffix(".md")
    out.write_text(text + "\n", encoding="utf-8")
    print(text)
    review_md = ROOT / "learning" / "project-reviews" / f"{data['project']}.md"
    if review_md.exists() and f"## Crítica ronda {rnd}:" not in review_md.read_text(encoding="utf-8"):
        with review_md.open("a", encoding="utf-8") as f:
            f.write("\n" + text.replace("## Crítica", "### Crítica") + "\n")
    sys.exit(0 if verdict == "ENTREGAR" else 1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("template")
    t.add_argument("project")
    t.add_argument("--round", type=int, default=1)
    s = sub.add_parser("score")
    s.add_argument("file")
    a = ap.parse_args()
    if a.cmd == "template":
        template(a.project, a.round)
    else:
        score(a.file)


if __name__ == "__main__":
    main()
