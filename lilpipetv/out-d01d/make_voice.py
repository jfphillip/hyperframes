#!/usr/bin/env python3
"""Voice of OUT! Día 1 "destruir amistades" (out-d01d): IMG_7798 cut to its spoken runs, sped to 1.1x.

    python3 make_voice.py

media/IMG_7798.mp4 is the iPhone take through tools/hdr_to_sdr.py (natural color). One clean take of the
whole script with pauses between lines: every spoken run is kept with the cut settings Pipe approved
(always talking, gaps under 0.1 s). Writes media/aroll.mp4 (1.1x), media/aroll_1x.mp4 and cuts.json.
"""

import json
import subprocess
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
SRC = HERE / "media" / "IMG_7798.mp4"
SPEED, FPS = 1.1, 30
TH, MINGAP, KEEP_BEFORE, KEEP_AFTER = -48, 0.08, 0.03, 0.07
# false starts in the take, cut whole: (source start, source end, what he said)
SKIP = [(40.10, 41.40, '"Mi reto es ganar." said twice: the first one goes (Pipe, 2026-12-14)')]


def ff(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args], check=True)


def runs():
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(SRC), "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.float32)
    n = 480
    e = 20 * np.log10(np.sqrt((x[: len(x) // n * n].reshape(-1, n) ** 2).mean(1)) + 1e-9)
    on = e > TH
    out, i = [], 0
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j]:
                j += 1
            out.append([i / 100, j / 100])
            i = j
        else:
            i += 1
    merged = []
    for r in out:
        if merged and r[0] - merged[-1][1] < MINGAP:
            merged[-1][1] = r[1]
        else:
            merged.append(r)
    keep = [[max(0, a - KEEP_BEFORE), b + KEEP_AFTER] for a, b in merged if b - a >= 0.04]
    return [r for r in keep if not any(s0 <= r[0] and r[1] <= s1 for s0, s1, _ in SKIP)]


def main():
    tmp = HERE / "media" / "pcs"
    tmp.mkdir(exist_ok=True)
    files, cuts, t = [], [], 0.0
    for k, (a, b) in enumerate(runs()):
        a = round(a * FPS) / FPS
        nf = max(2, round((b - a) * FPS))
        d = nf / FPS
        o = tmp / f"p{k:03d}.mov"
        af = f"atrim=0:{d:.6f},apad=whole_dur={d:.6f},afade=t=in:d=0.01,afade=t=out:st={d - 0.015:.4f}:d=0.015"
        ff("-ss", f"{a:.6f}", "-i", str(SRC), "-frames:v", str(nf), "-af", af, "-c:v", "libx264", "-preset", "fast", "-crf", "18",
           "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(o))
        files.append(o)
        cuts.append([f"r{k:02d}", round(t / SPEED, 4), round((t + d) / SPEED, 4), a, round(a + d, 4)])
        t += d
    (tmp / "list.txt").write_text("".join(f"file '{f.name}'\n" for f in files))
    ff("-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt"), "-af", "acompressor=threshold=-18dB:ratio=3,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000",
       "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(HERE / "media" / "aroll_1x.mp4"))
    ff("-i", str(HERE / "media" / "aroll_1x.mp4"), "-filter_complex", f"[0:v]setpts=PTS/{SPEED},fps={FPS}[v];[0:a]atempo={SPEED}[a]", "-map", "[v]", "-map", "[a]",
       "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(HERE / "media" / "aroll.mp4"))
    for f in files:
        f.unlink()
    (tmp / "list.txt").unlink()
    tmp.rmdir()
    (HERE / "cuts.json").write_text(json.dumps(cuts))
    print(f"{len(cuts)} runs, voice {t:.2f} s at 1x, {t / SPEED:.2f} s at 1.1x")


if __name__ == "__main__":
    main()
