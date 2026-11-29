#!/usr/bin/env python3
"""Objective review of a rendered short (step 4, EVALUAR, of the production cycle).

    python3 tools/review.py video.mp4 [--project mama] [--out dir]
    python3 tools/review.py compare a.json b.json         # benchmark two reviews
    python3 tools/review.py luma frame1.png frame2.png    # mean luma of stills (calibration)

Measures with ffmpeg only: duration, resolution, fps, integrated loudness and true
peak, mean luma (sampled at 2 fps) and the first frame's luma, scene cuts and shot
lengths, frozen-picture spans, black at start, silence at start. Writes review.json,
a contact sheet and the frames at 0 s, 1 s and 3 s (the attention checkpoints), and
applies the gates in system/gates.json. Exit code 1 when a 'fail' gate fails.

These numbers are evidence for the critics, not a verdict on whether a video is good.
"""

import argparse
import json
import re
import statistics
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GATES = json.loads((ROOT / "system" / "gates.json").read_text(encoding="utf-8"))


def run(args):
    p = subprocess.run(args, capture_output=True, text=True)
    return p.stdout + p.stderr


def probe(path):
    out = run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)])
    j = json.loads(out[out.index("{") :])
    v = next((s for s in j["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in j["streams"] if s["codec_type"] == "audio"), None)
    num, den = (v["r_frame_rate"].split("/") + ["1"])[:2] if v else ("0", "1")
    return {
        "duration_s": round(float(j["format"]["duration"]), 3),
        "width": int(v["width"]) if v else 0,
        "height": int(v["height"]) if v else 0,
        "fps": round(float(num) / float(den or 1), 3) if v else 0,
        "has_audio": a is not None,
    }


def loudness(path):
    out = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"])
    summary = out[out.rfind("Summary:") :]
    i = re.search(r"I:\s+(-?[\d.]+) LUFS", summary)
    tp = re.search(r"True peak:\s+Peak:\s+(-?[\d.]+|-inf) dBFS", summary)
    lra = re.search(r"LRA:\s+([\d.]+) LU", summary)
    return {
        "lufs_integrated": float(i.group(1)) if i else None,
        "true_peak_dbtp": float(tp.group(1)) if tp and tp.group(1) != "-inf" else None,
        "lra_lu": float(lra.group(1)) if lra else None,
    }


def luma_series(path, fps=2):
    out = run(
        [
            "ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-vf",
            f"fps={fps},signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-", "-f", "null", "-",
        ]
    )
    return [float(x) for x in re.findall(r"lavfi\.signalstats\.YAVG=([\d.]+)", out)]


def region_stats(path, crop, keys=("YAVG",), fps=1):
    """Per-frame signalstats values for a cropped region (crop='w:h:x:y' or None)."""
    still = Path(path).suffix.lower() in (".png", ".jpg", ".jpeg")
    vf = (f"crop={crop}," if crop else "") + ("" if still else f"fps={fps},") + "signalstats,metadata=print:file=-"
    out = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-vf", vf, "-f", "null", "-"])
    return {k: [float(x) for x in re.findall(rf"lavfi\.signalstats\.{k}=([\d.]+)", out)] for k in keys}


def cuts(path, threshold=0.3):
    out = run(
        [
            "ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-vf",
            f"select='gt(scene,{threshold})',metadata=print:file=-", "-f", "null", "-",
        ]
    )
    return [round(float(x), 3) for x in re.findall(r"pts_time:([\d.]+)", out)]


def spans(out, start_key, end_key):
    starts = [float(x) for x in re.findall(start_key + r":\s*([\d.]+)", out)]
    ends = [float(x) for x in re.findall(end_key + r":\s*([\d.]+)", out)]
    return [(round(s, 3), round(e, 3)) for s, e in zip(starts, ends + [None] * (len(starts) - len(ends))) if e is not None]


def freezes(path):
    out = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-vf", "freezedetect=n=0.003:d=1", "-f", "null", "-"])
    return spans(out, "lavfi.freezedetect.freeze_start", "lavfi.freezedetect.freeze_end")


def blacks(path):
    out = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-vf", "blackdetect=d=0.04:pix_th=0.08", "-f", "null", "-"])
    return [(float(a), float(b)) for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", out)]


def silences(path):
    out = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "silencedetect=noise=-40dB:d=0.3", "-f", "null", "-"])
    return spans(out, "silence_start", "silence_end")


def stills(path, outdir, duration):
    outdir.mkdir(parents=True, exist_ok=True)
    for t in (0, 1, 3):
        if t < duration:
            run(["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", str(path), "-frames:v", "1", str(outdir / f"frame-{t}s.png")])
    n = 12
    run(
        [
            "ffmpeg", "-y", "-v", "error", "-i", str(path), "-vf",
            f"fps={n}/{max(duration, 0.1)},scale=270:480,tile=6x2", "-frames:v", "1", str(outdir / "contact-sheet.png"),
        ]
    )


def gate(results):
    g, out = GATES, []

    def add(name, ok, measured, level=None):
        out.append({"gate": name, "ok": bool(ok), "measured": measured, "level": level or g[name]["level"], "why": g[name]["why"]})

    add("max_duration_s", results["duration_s"] <= g["max_duration_s"]["value"], results["duration_s"])
    add("resolution", [results["width"], results["height"]] == g["resolution"]["value"], [results["width"], results["height"]])
    L = results.get("lufs_integrated")
    if results["has_audio"] and L is not None:
        add("lufs_integrated", abs(L - g["lufs_integrated"]["value"]) <= g["lufs_integrated"]["tolerance"], L)
        tp = results.get("true_peak_dbtp")
        add("true_peak_dbtp_max", tp is None or tp <= g["true_peak_dbtp_max"]["value"], tp)
    else:
        add("lufs_integrated", False, "sin audio")
    add("mean_luma_min", (results["mean_luma"] or 0) >= g["mean_luma_min"]["value"], results["mean_luma"])
    add("first_frame_luma_min", (results["first_frame_luma"] or 0) >= g["first_frame_luma_min"]["value"], results["first_frame_luma"])
    add("edge_center_ratio_min", (results["edge_center_ratio"] or 0) >= g["edge_center_ratio_min"]["value"], results["edge_center_ratio"])
    add("shadow_floor_min", (results["shadow_floor"] or 0) >= g["shadow_floor_min"]["value"], results["shadow_floor"])
    black0 = next((b - a for a, b in results["black_spans"] if a <= 0.05), 0)
    add("black_at_start_max_s", black0 <= g["black_at_start_max_s"]["value"], round(black0, 3))
    sil0 = next((b - a for a, b in results["silence_spans"] if a <= 0.05), 0)
    if results["has_audio"]:
        add("silence_at_start_max_s", sil0 <= g["silence_at_start_max_s"]["value"], round(sil0, 3))
    longest_freeze = max((b - a for a, b in results["freeze_spans"]), default=0)
    add("freeze_max_s", longest_freeze <= g["freeze_max_s"]["value"], round(longest_freeze, 3))
    add("longest_shot_max_s", results["longest_shot_s"] <= g["longest_shot_max_s"]["value"], results["longest_shot_s"])
    return out


def review(path, outdir):
    r = probe(path)
    r.update(loudness(path) if r["has_audio"] else {"lufs_integrated": None, "true_peak_dbtp": None, "lra_lu": None})
    ys = luma_series(path)
    r["mean_luma"] = round(statistics.mean(ys), 1) if ys else None
    r["min_luma"] = round(min(ys), 1) if ys else None
    r["first_frame_luma"] = round(ys[0], 1) if ys else None
    r["luma_by_second"] = [round(statistics.mean(ys[i : i + 2]), 1) for i in range(0, len(ys), 2)]
    w, h = r["width"], r["height"]
    cw, ch = w // 4, h // 4
    corners = [region_stats(path, f"{cw}:{ch}:{x}:{y}")["YAVG"] for x in (0, w - cw) for y in (0, h - ch)]
    center = region_stats(path, f"{w // 2}:{h // 2}:{w // 4}:{h // 4}")["YAVG"]
    low = region_stats(path, None, ("YLOW",))["YLOW"]
    # darkest corner / center, per sampled frame, averaged: a vignette pushes this down
    ratios = [min(cs) / max(1e-6, c) for *cs, c in zip(*corners, center)]
    r["edge_center_ratio"] = round(statistics.mean(ratios), 3) if ratios else None
    r["shadow_floor"] = round(statistics.mean(low), 1) if low else None
    c = cuts(path)
    bounds = [0.0] + c + [r["duration_s"]]
    shots = [round(b - a, 3) for a, b in zip(bounds, bounds[1:]) if b - a > 0.04]
    r["cuts"] = c
    r["shots"] = len(shots)
    r["longest_shot_s"] = max(shots) if shots else r["duration_s"]
    r["mean_shot_s"] = round(statistics.mean(shots), 2) if shots else r["duration_s"]
    r["freeze_spans"] = freezes(path)
    r["black_spans"] = blacks(path)
    r["silence_spans"] = silences(path) if r["has_audio"] else []
    stills(path, outdir, r["duration_s"])
    r["gates"] = gate(r)
    r["verdict"] = "FALLA" if any(not x["ok"] and x["level"] == "fail" for x in r["gates"]) else "PASA"
    return r


def summary(r, name):
    lines = [f"## Revisión objetiva: {name}", ""]
    lines.append(
        f"- {r['duration_s']} s, {r['width']}x{r['height']} a {r['fps']} fps; audio: {'sí' if r['has_audio'] else 'no'}"
    )
    lines.append(f"- Volumen: {r['lufs_integrated']} LUFS, pico real {r['true_peak_dbtp']} dBTP, LRA {r['lra_lu']} LU")
    lines.append(f"- Luminancia media {r['mean_luma']} (mínima {r['min_luma']}, primer fotograma {r['first_frame_luma']})")
    lines.append(f"- Esquina más oscura/centro {r['edge_center_ratio']} (viñeta si < 0,7), suelo de sombras {r['shadow_floor']}")
    lines.append(f"- {r['shots']} planos, plano más largo {r['longest_shot_s']} s, media {r['mean_shot_s']} s")
    lines.append(f"- Congelados: {r['freeze_spans'] or 'ninguno'}; negro: {r['black_spans'] or 'ninguno'}; silencios: {r['silence_spans'] or 'ninguno'}")
    lines += ["", "| Puerta | Nivel | Resultado | Medido |", "| --- | --- | --- | --- |"]
    for g in r["gates"]:
        lines.append(f"| {g['gate']} | {g['level']} | {'ok' if g['ok'] else 'NO'} | {g['measured']} |")
    lines += ["", f"Veredicto técnico: **{r['verdict']}**"]
    return "\n".join(lines)


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "compare":
        a, b = (json.loads(Path(p).read_text()) for p in sys.argv[2:4])
        keys = ["duration_s", "lufs_integrated", "true_peak_dbtp", "mean_luma", "edge_center_ratio", "shadow_floor", "first_frame_luma", "shots", "longest_shot_s", "mean_shot_s"]
        print(f"| Métrica | {Path(sys.argv[2]).parent.name} | {Path(sys.argv[3]).parent.name} |\n| --- | --- | --- |")
        for k in keys:
            print(f"| {k} | {a.get(k)} | {b.get(k)} |")
        return
    if len(sys.argv) > 1 and sys.argv[1] == "luma":
        for p in sys.argv[2:]:
            out = run(["ffmpeg", "-hide_banner", "-nostats", "-i", p, "-vf", "signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-", "-f", "null", "-"])
            m = re.search(r"YAVG=([\d.]+)", out)
            print(f"{p}\t{m.group(1) if m else '?'}")
        return
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("--project", help="lilpipetv project name; output goes to <project>/review/")
    ap.add_argument("--out", help="output folder (default: <video stem>-review next to the video)")
    a = ap.parse_args()
    video = Path(a.video).resolve()
    if not video.exists():
        sys.exit(f"no file {video}")
    outdir = Path(a.out) if a.out else (ROOT / a.project / "review" if a.project else video.with_name(video.stem + "-review"))
    r = review(video, outdir)
    r["video"] = str(video)
    (outdir / "review.json").write_text(json.dumps(r, indent=2, ensure_ascii=False), encoding="utf-8")
    text = summary(r, video.name)
    (outdir / "review.md").write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"\n(archivos en {outdir})")
    sys.exit(1 if r["verdict"] == "FALLA" else 0)


if __name__ == "__main__":
    main()
