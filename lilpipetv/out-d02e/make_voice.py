#!/usr/bin/env python3
"""Voice of OUT! Día 2 "empujón ×1, ×10, ×100" (out-d02e): IMG_7878 cut to its spoken runs, with the "Día 2" line from IMG_7909.

    python3 make_voice.py

media/guion.mp4 is IMG_7878 as Pipe exported it from the iPhone (SDR, 720x1280, already the iPhone's color: only
re-encoded). One take of the whole script with pauses between lines: every spoken run is kept, minus the false
starts in SKIP (each run was transcribed on its own to find them). Pipe, 2026-12-19: "que mi voz suene inmediato al
finalizar la oración" and then, on v2, "estoy hablando pausado, tiene que sonar los cortes de manera natural".
v2 raised the threshold to -42 dB alone and so split continuous phrases at every short dip, taking 0.03 s out of
the middle of words ("Roblox", "bastante bien", "multiplicarla"…): choppy. v3: -42 dB only finds his voice
(breaths and soft noise sit between -48 and -42 dB); only pauses of PAUSE or longer are cut, every kept run grows
outwards while above -52 dB (soft "s", word tails) and the cut is rounded outwards to whole frames. v4 sped it to 1.27x; Pipe: "déjalo en la velocidad normal", so 1.0x. v5: his new
take of the "Día 2" line (IMG_7909) replaces the old one, matched to IMG_7878's voice level. Writes media/aroll.mp4,
media/aroll_1x.mp4 and cuts.json.
"""

import json
import math
import subprocess
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
GUION = HERE / "media" / "guion.mp4"
DIA2 = HERE / "media" / "take_7909.mp4"  # IMG_7909 through tools/hdr_to_sdr.py (iphone curve)
SPEED, FPS = 1.0, 30  # v5: Pipe, "no me gusta la velocidad, déjalo en la velocidad normal"
TH = -42  # voice; his breaths and soft room noise sit between -48 and -42 dB, the room itself near -54
PAUSE = 0.25  # only a pause this long or longer is cut; shorter dips inside a phrase stay as he said them
EDGE_TH, EDGE_MAX = -52, 0.12  # each kept run grows outwards while above -52 dB, up to 0.12 s: soft "s" and word tails
PAD = 0.02  # then a little more on each side: about 0.07 s between lines at 1.1x
# false starts in the take, cut whole: (source start, source end, what he said)
SKIP = [
    (0.0, 2.95, "room noise before he starts (about -54 dB)"),
    (11.90, 28.80, '"Esto es día 2 creando un juego en Roblox", the false start, and then the whole "Esto es día 2, creando un videojuego… 1.000 dólares": replaced by IMG_7909'),
    (53.10, 53.60, 'soft noise after "¿Pero qué hice?" (Whisper hears "¡Suscríbete!" in it)'),
    (61.45, 64.40, '"Coméntame ya mismo": the plan ends on the question "¿Lo dejamos así…?" with no sign-off'),
]
# v5: Pipe re-recorded the "Día 2" line (IMG_7909 and IMG_7910, same words, same 3.45 s; 7909 looks into the lens in
# every frame and is 0.5 dB louder). It goes where the old line was, after the hook question.
SKIP_DIA2 = [(0.0, 2.45, "silence, a click at 1.88 and a lip noise at 2.25 before he starts")]
# (source, skip list, which of its runs): the order the voice is played in
PARTS = [
    (GUION, SKIP, lambda r: r[1] < 12.0),  # "¿Qué pasa si multiplico por 100 la fuerza de un empujón en Roblox?"
    (DIA2, SKIP_DIA2, lambda r: True),  # "Día 2 creando un videojuego para destruir amistades hasta ganar mil dólares."
    (GUION, SKIP, lambda r: r[0] > 28.0),  # "El empujón normal…" to "¿Lo dejamos así…?"
]
SIZE = "1080:1920"  # the new take is 1080x1920, guion.mp4 720x1280: every piece is scaled to 1080x1920


def ff(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args], check=True)


def runs(src, skip):
    """Kept runs of one source and the mean level of its voice (dB), to match the two takes before loudnorm."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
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
        if b - a < 0.04:
            continue
        i, j, lo, hi = int(a * 100), int(b * 100), int((a - EDGE_MAX) * 100), int((b + EDGE_MAX) * 100)
        while i > max(0, lo) and e[i - 1] > EDGE_TH:
            i -= 1
        while j < min(len(e), hi) and e[j] > EDGE_TH:
            j += 1
        keep.append([max(0.0, i / 100 - PAD), j / 100 + PAD])
    for k in range(1, len(keep)):  # never overlap the previous run
        keep[k][0] = max(keep[k][0], keep[k - 1][1])
    keep = [r for r in keep if not any(s0 <= r[0] and r[1] <= s1 for s0, s1, _ in skip)]
    voiced = np.concatenate([e[int(a * 100) : int(b * 100)] for a, b in keep])
    return keep, float(voiced[voiced > TH].mean())


def main():
    tmp = HERE / "media" / "pcs"
    tmp.mkdir(exist_ok=True)
    files, cuts, t = [], [], 0.0
    ref = runs(GUION, SKIP)[1]
    pieces = []
    for src, skip, which in PARTS:
        keep, level = runs(src, skip)
        pieces += [(src, a, b, ref - level) for a, b in keep if which([a, b])]
    for k, (src, a, b, gain) in enumerate(pieces):
        a = math.floor(a * FPS) / FPS  # whole frames, rounded outwards so no word edge is lost
        nf = max(2, math.ceil((b - a) * FPS - 1e-6))
        d = nf / FPS
        o = tmp / f"p{k:03d}.mov"
        af = f"volume={gain:.2f}dB,atrim=0:{d:.6f},apad=whole_dur={d:.6f},afade=t=in:d=0.01,afade=t=out:st={d - 0.015:.4f}:d=0.015"
        ff("-ss", f"{a:.6f}", "-i", str(src), "-frames:v", str(nf), "-vf", f"scale={SIZE}:flags=lanczos,setsar=1", "-af", af, "-c:v", "libx264", "-preset", "fast", "-crf", "18",
           "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(o))
        files.append(o)
        cuts.append([f"r{k:02d}", round(t / SPEED, 4), round((t + d) / SPEED, 4), a, round(a + d, 4), src.name])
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
    print(f"{len(cuts)} runs, voice {t:.2f} s at 1x, {t / SPEED:.2f} s at {SPEED}x")


if __name__ == "__main__":
    main()
