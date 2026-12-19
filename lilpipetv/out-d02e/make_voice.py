#!/usr/bin/env python3
"""Voice of OUT! Día 2 "empujón ×1, ×10, ×100" (out-d02e): IMG_7878 cut to its spoken runs, sped to 1.1x.

    python3 make_voice.py

media/guion.mp4 is IMG_7878 as Pipe exported it from the iPhone (SDR, 720x1280, already the iPhone's color: only
re-encoded). One take of the whole script with pauses between lines: every spoken run is kept, minus the false
starts in SKIP (each run was transcribed on its own to find them). v2 (Pipe, 2026-12-19: "que mi voz suene
inmediato al finalizar la oración"): threshold -42 dB, not -48, so breaths and soft noise between -48 and -42 dB
are no longer voice (1.3 s after "por 10", a tail after "¿Pero qué hice?"), and 0.02 s / 0.04 s around each run:
about 0.05 s between lines at 1.1x. Writes media/aroll.mp4 (1.1x), media/aroll_1x.mp4 and cuts.json.
"""

import json
import subprocess
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
SRC = HERE / "media" / "guion.mp4"
SPEED, FPS = 1.1, 30
TH, MINGAP, KEEP_BEFORE, KEEP_AFTER = -42, 0.08, 0.02, 0.04
# false starts in the take, cut whole: (source start, source end, what he said)
SKIP = [
    (0.0, 2.95, "room noise before he starts (about -54 dB)"),
    (11.90, 15.20, '"Esto es día 2 creando un juego en Roblox": he starts over with "videojuego para destruir amistades"'),
    (61.45, 64.40, '"Coméntame ya mismo": the plan ends on the question "¿Lo dejamos así…?" with no sign-off'),
]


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
