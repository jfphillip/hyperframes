#!/usr/bin/env python3
"""Channel research and performance memory (public YouTube metadata + Studio numbers).

    channel.py snapshot @LilPipeTv [--tab shorts] [--limit 60]   save a dated snapshot
    channel.py outliers @A @B @C [--tab shorts] [--min 2]         videos that beat their own channel median
    channel.py diff old.json new.json                              growth per video between two snapshots
    channel.py log <project> --video <id> k=v [k=v ...]            record Studio metrics the user shares
    channel.py report                                              performance by format, with sample sizes

Rules this tool enforces (system/investigacion.md):
- Outliers are measured against the channel's own median, never by raw views.
- Every saved file carries its source, date and limitations.
- Public metadata only: view counts rounded by YouTube, no retention, no CTR.
  Private metrics come only from what the user shares (``log``), never estimated.
- ``report`` refuses to call a pattern with fewer than 3 videos per group.

Needs yt-dlp (``pip install --target ~/.cache/lilpipetv/pydeps yt-dlp``); the tool
looks there and on sys.path. It never downloads video files.
"""

import argparse
import datetime as dt
import json
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
METRICS = ROOT / "learning" / "performance-metrics"
HISTORY = ROOT / "learning" / "research-history"
sys.path.append(str(Path.home() / ".cache" / "lilpipetv" / "pydeps"))
LIMITS = (
    "Metadatos públicos de YouTube vía yt-dlp: vistas redondeadas por YouTube, títulos posiblemente "
    "traducidos, sin retención ni CTR, sin fecha de subida en el listado plano; la instantánea refleja "
    "solo el momento de la descarga."
)


def fetch(handle, tab, limit):
    try:
        import yt_dlp
    except ImportError:
        sys.exit("yt-dlp missing: pip install --target ~/.cache/lilpipetv/pydeps yt-dlp")
    handle = handle if handle.startswith("@") else "@" + handle
    url = f"https://www.youtube.com/{handle}/{tab}"
    opts = {"extract_flat": True, "quiet": True, "skip_download": True, "playlistend": limit}
    with yt_dlp.YoutubeDL(opts) as y:
        info = y.extract_info(url, download=False)
    vids = []
    for e in info.get("entries") or []:
        if e.get("view_count") is None:
            continue
        vids.append({"id": e.get("id"), "title": e.get("title"), "views": int(e["view_count"]), "duration": e.get("duration")})
    return {"channel": handle, "tab": tab, "url": url, "fetched": dt.date.today().isoformat(), "limitations": LIMITS, "videos": vids}


def stats(snap):
    views = [v["views"] for v in snap["videos"]]
    if not views:
        return {"n": 0}
    med = statistics.median(views)
    for v in snap["videos"]:
        v["x_median"] = round(v["views"] / med, 2) if med else None
    q = statistics.quantiles(views, n=4) if len(views) >= 4 else [min(views), med, max(views)]
    return {"n": len(views), "median": med, "p25": q[0], "p75": q[-1], "max": max(views)}


def fmt(n):
    return f"{n / 1e6:.1f} M" if n >= 1e6 else f"{n / 1e3:.1f} K" if n >= 1e3 else str(int(n))


def cmd_snapshot(a):
    snap = fetch(a.handle, a.tab, a.limit)
    snap["stats"] = stats(snap)
    METRICS.mkdir(parents=True, exist_ok=True)
    path = METRICS / f"{snap['fetched']}-{snap['channel'].lstrip('@').lower()}-{a.tab}.json"
    path.write_text(json.dumps(snap, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    s = snap["stats"]
    print(f"{snap['channel']} {a.tab}: {s['n']} videos, mediana {fmt(s.get('median', 0))}, p75 {fmt(s.get('p75', 0))}")
    for v in sorted(snap["videos"], key=lambda v: -v["views"])[:10]:
        print(f"  {v['x_median']:>6}x  {fmt(v['views']):>8}  {v['title']}")
    print(path)


def cmd_outliers(a):
    rows, chans = [], []
    for h in a.handles:
        snap = fetch(h, a.tab, a.limit)
        s = stats(snap)
        if not s["n"]:
            continue
        chans.append((snap["channel"], s))
        rows += [(v["x_median"], v, snap["channel"], s["median"]) for v in snap["videos"] if v["x_median"] >= a.min]
    rows.sort(key=lambda r: -r[0])
    today = dt.date.today().isoformat()
    front = {
        "id": f"outliers-{a.tab}-{today}",
        "title": f"Outliers ({a.tab}) del {today}",
        "type": "registro",
        "confidence": "media",
        "source": f"tools/channel.py outliers {' '.join(a.handles)}",
        "context": "Investigación de ideas (system/investigacion.md)",
        "evidence": f"{len(rows)} videos a {a.min}x o más de la mediana de su canal",
        "limitations": LIMITS,
        "results": "Pendiente: desarmar los patrones en knowledge/",
        "updated": today,
        "tags": "[investigacion, outliers]",
        "summary": f"Outliers de {len(chans)} canales medidos contra su propia mediana",
    }
    fm = ["---"] + [f"{k}: {v}" if k in ("type", "confidence", "updated", "tags", "id") else f'{k}: "{v}"' for k, v in front.items()]
    lines = fm + [
        "---",
        "",
        f"# Outliers ({a.tab}), {today}",
        "",
        f"Fuente: `tools/channel.py outliers {' '.join(a.handles)} --tab {a.tab} --limit {a.limit} --min {a.min}`.",
        f"Limitaciones: {LIMITS}",
        "",
        "| Canal | Videos | Mediana |",
        "| --- | --- | --- |",
    ]
    lines += [f"| {c} | {s['n']} | {fmt(s['median'])} |" for c, s in chans]
    lines += ["", "| Veces la mediana | Vistas | Canal | Título | Enlace |", "| --- | --- | --- | --- | --- |"]
    for x, v, c, _ in rows[: a.top]:
        title = str(v["title"]).replace("|", "/")
        lines.append(f"| {x}x | {fmt(v['views'])} | {c} | {title} | https://www.youtube.com/shorts/{v['id']} |")
    text = "\n".join(lines) + "\n"
    HISTORY.mkdir(parents=True, exist_ok=True)
    out = HISTORY / f"{today}-outliers-{a.tab}.md"
    out.write_text(text, encoding="utf-8")
    print(text)
    print(out)


def cmd_diff(a):
    old, new = (json.loads(Path(p).read_text(encoding="utf-8")) for p in (a.old, a.new))
    before = {v["id"]: v for v in old["videos"]}
    print(f"{old['fetched']} -> {new['fetched']} ({new['channel']})")
    rows = []
    for v in new["videos"]:
        b = before.get(v["id"])
        rows.append((v["views"] - (b["views"] if b else 0), v, b is None))
    for d, v, is_new in sorted(rows, key=lambda r: -r[0])[: a.top]:
        print(f"  +{fmt(d):>8}  {'(nuevo) ' if is_new else ''}{v['title']}")


def cmd_log(a):
    folder = METRICS / "projects"
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{a.project}.json"
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"project": a.project, "entries": []}
    metrics = {}
    for kv in a.metrics:
        k, _, v = kv.partition("=")
        try:
            metrics[k] = float(v) if "." in v or v.lstrip("-").isdigit() else v
        except ValueError:
            metrics[k] = v
    data["entries"].append(
        {"date": dt.date.today().isoformat(), "video": a.video, "source": a.source, "metrics": metrics}
    )
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(path)


def read_front(path):
    sys.path.insert(0, str(Path(__file__).parent))
    from kb import parse  # noqa: E402

    return parse(path)[0] or {}


def cmd_report(a):
    groups = {}
    for p in sorted((METRICS / "projects").glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        last = d["entries"][-1]["metrics"] if d["entries"] else {}
        review = ROOT / "learning" / "project-reviews" / f"{d['project']}.md"
        fmt_name = read_front(review).get("format", "sin formato") if review.exists() else "sin formato"
        groups.setdefault(fmt_name, []).append((d["project"], last))
    if not groups:
        print("Sin métricas registradas. Usa: channel.py log <proyecto> --video <id> views=1234 ...")
        return
    print("| Formato | n | Mediana de vistas | Proyectos | Lectura |\n| --- | --- | --- | --- | --- |")
    for g, items in sorted(groups.items()):
        views = [m.get("views") for _, m in items if isinstance(m.get("views"), (int, float))]
        med = fmt(statistics.median(views)) if views else "?"
        reading = "suficiente para comparar" if len(items) >= 3 else "insuficiente (n<3): no sacar reglas"
        print(f"| {g} | {len(items)} | {med} | {', '.join(p for p, _ in items)} | {reading} |")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("snapshot")
    s.add_argument("handle")
    s.add_argument("--tab", default="shorts", choices=["shorts", "videos"])
    s.add_argument("--limit", type=int, default=60)
    o = sub.add_parser("outliers")
    o.add_argument("handles", nargs="+")
    o.add_argument("--tab", default="shorts", choices=["shorts", "videos"])
    o.add_argument("--limit", type=int, default=60)
    o.add_argument("--min", type=float, default=2.0)
    o.add_argument("--top", type=int, default=25)
    d = sub.add_parser("diff")
    d.add_argument("old")
    d.add_argument("new")
    d.add_argument("--top", type=int, default=15)
    lg = sub.add_parser("log")
    lg.add_argument("project")
    lg.add_argument("--video", required=True)
    lg.add_argument("--source", default="YouTube Studio, compartido por el usuario")
    lg.add_argument("metrics", nargs="+", help="e.g. views=1500 avg_view_pct=62 viewed_vs_swiped=55")
    sub.add_parser("report")
    a = ap.parse_args()
    {"snapshot": cmd_snapshot, "outliers": cmd_outliers, "diff": cmd_diff, "log": cmd_log, "report": cmd_report}[a.cmd](a)


if __name__ == "__main__":
    main()
