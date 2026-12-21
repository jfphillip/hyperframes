#!/usr/bin/env python3
"""Voice of OUT! Día 3 "congelar + megaempujón" (out-d03): IMG_7955 cut to its spoken runs, at normal speed.

    python3 make_voice.py

media/guion.mp4 is IMG_7955 as Pipe sent it (iPhone SDR, 1280x720 with a -90 rotation: upright 720x1280, its
color untouched). One take of the whole script with retakes; each run was transcribed on its own to choose them.
The method of out-d02e v3+ (knowledge/user-preferences/voz-sin-pausas.md): -42 dB finds his voice, only pauses of
PAUSE or longer are cut, every kept run grows outwards while above -52 dB and is rounded outwards to whole frames.
No speed-up (Pipe, 2026-12-19: "déjalo en la velocidad normal"). Writes media/aroll.mp4 and cuts.json.
"""

import json
import math
import subprocess
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
SRC = HERE / "media" / "guion.mp4"
FPS = 30
TH = -42
PAUSE = 0.25
EDGE_TH, EDGE_MAX = -52, 0.12
PAD = 0.02
# retakes and noise, cut whole: (source start, source end, what he said)
SKIP = [
    (0.0, 8.2, '"¿Qué pasa?" and "¿Qué pasa si congelo a mi enemigo antes de…": two false starts of the hook'),
    (27.2, 30.6, 'soft noise (Whisper hears "¡Suscríbete!") and "le pedí a mi": false start'),
    (53.0, 58.5, '"Creo que mis amigos no van a querer volver a jugar conmigo" again: the first one (50.2) is quicker'),
    (63.0, 66.0, '"Y nos vemos en el próximo video, ¡hasta la próxima!": it ends on "déjalo en los comentarios"'),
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
        if merged and r[0] - merged[-1][1] < PAUSE:
            merged[-1][1] = r[1]
        else:
            merged.append(r)
    keep = []
    for a, b in merged:
        if b - a < 0.08:
            continue
        i, j, lo, hi = int(a * 100), int(b * 100), int((a - EDGE_MAX) * 100), int((b + EDGE_MAX) * 100)
        while i > max(0, lo) and e[i - 1] > EDGE_TH:
            i -= 1
        while j < min(len(e), hi) and e[j] > EDGE_TH:
            j += 1
        keep.append([max(0.0, i / 100 - PAD), j / 100 + PAD])
    for k in range(1, len(keep)):  # never overlap the previous run
        keep[k][0] = max(keep[k][0], keep[k - 1][1])
    return [r for r in keep if not any(s0 <= r[0] and r[1] <= s1 for s0, s1, _ in SKIP)]


def main():
    tmp = HERE / "media" / "pcs"
    tmp.mkdir(exist_ok=True)
    files, cuts, t = [], [], 0.0
    for k, (a, b) in enumerate(runs()):
        a = math.floor(a * FPS) / FPS  # whole frames, rounded outwards so no word edge is lost
        nf = max(2, math.ceil((b - a) * FPS - 1e-6))
        d = nf / FPS
        o = tmp / f"p{k:03d}.mov"
        af = f"atrim=0:{d:.6f},apad=whole_dur={d:.6f},afade=t=in:d=0.01,afade=t=out:st={d - 0.015:.4f}:d=0.015"
        ff("-ss", f"{a:.6f}", "-i", str(SRC), "-frames:v", str(nf), "-vf", "scale=1080:1920:flags=lanczos,setsar=1", "-af", af,
           "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(o))
        files.append(o)
        cuts.append([f"r{k:02d}", round(t, 4), round(t + d, 4), a, round(a + d, 4)])
        t += d
    (tmp / "list.txt").write_text("".join(f"file '{f.name}'\n" for f in files))
    ff("-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt"), "-af", "acompressor=threshold=-18dB:ratio=3,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000",
       "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(HERE / "media" / "aroll.mp4"))
    for f in files:
        f.unlink()
    (tmp / "list.txt").unlink()
    tmp.rmdir()
    (HERE / "cuts.json").write_text(json.dumps(cuts))
    print(f"{len(cuts)} runs, voice {t:.2f} s")


if __name__ == "__main__":
    main()
