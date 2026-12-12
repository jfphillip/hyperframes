#!/usr/bin/env python3
"""Make the voice of a hook variant (B or C) of OUT! Día 1 v3 for the A/B test (exp-003).

    python3 make_variant.py b <hook audio> [<transcript.json of the tight hook>]

Only the start changes. The hook audio (a phone voice memo, no picture) is cut to its spoken runs with the
same settings as the A take, then joined to the A take's own sentences at normal speed, and the whole voice
is sped to 1.1x like A:

    B: hook B + "Y hay un pequeño problema: ¡no sé programar!" + the rest of A from "Mi videojuego…"
    C: hook C + "Tengo hasta el 31 de marzo para lograrlo." + the rest of A from "Mi videojuego…"

Each keeps the deadline and the "I can't code" line once. The hook has no picture: build.py covers it fully
with b-roll. Writes ../out-d01c-<v>/media/aroll.mp4, words.json and cuts.json. The first run (without the
transcript) writes the tight hook to <variant>/media/hook_tight.wav and stops: transcribe it in its own folder
and run again with the transcript.
"""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
SPEED = 1.1
FPS = 30
TH, MINGAP, KEEP_BEFORE, KEEP_AFTER = -48, 0.08, 0.03, 0.07  # the A take's cut, Pipe: always talking
HOOK_TEXT = {
    "b": "Tengo hasta el 31 de marzo para ganar mil dólares con un videojuego que todavía no existe por completo.",
    "c": "Voy a intentar crear un juego viral de Roblox sin tener ni idea de cómo programar.",
}
# A take sentences kept after the hook (labels of out-d01c/cuts.json; A word indices)
KEEP = {"b": ["problema", "idea", "pero", "despues", "porfin", "ahora", "que"], "c": ["tengo", "idea", "pero", "despues", "porfin", "ahora", "que"]}


def ff(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args], check=True)


def speech_runs(x, sr):
    n = sr // 100
    e = 20 * np.log10(np.sqrt((x[: len(x) // n * n].reshape(-1, n) ** 2).mean(1)) + 1e-9)
    on = e > TH
    runs, i = [], 0
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j]:
                j += 1
            runs.append([i / 100, j / 100])
            i = j
        else:
            i += 1
    merged = []
    for r in runs:
        if merged and r[0] - merged[-1][1] < MINGAP:
            merged[-1][1] = r[1]
        else:
            merged.append(r)
    # clicks before and after the line are not speech: keep runs of 0.15 s or more, and short ones between them
    long_ = [k for k, r in enumerate(merged) if r[1] - r[0] >= 0.15]
    merged = merged[long_[0] : long_[-1] + 1]
    return [[max(0, a - KEEP_BEFORE), b + KEEP_AFTER] for a, b in merged if b - a >= 0.04]


def tight_hook(src, out_wav):
    raw = out_wav.with_suffix(".f32")
    ff("-i", str(src), "-ac", "1", "-ar", "48000", "-f", "f32le", str(raw))
    x = np.fromfile(raw, dtype=np.float32)
    raw.unlink()
    pieces = []
    for a, b in speech_runs(x, 48000):
        seg = x[int(a * 48000) : int(b * 48000)].copy()
        f = int(0.01 * 48000)
        seg[:f] *= np.linspace(0, 1, f)
        seg[-int(0.015 * 48000) :] *= np.linspace(1, 0, int(0.015 * 48000))
        pieces.append(seg)
    y = np.concatenate(pieces)
    n = round(len(y) / 48000 * FPS) * 48000 // FPS  # whole frames
    y = np.pad(y, (0, max(0, n - len(y))))[:n]
    tmp = out_wav.with_suffix(".tmp.wav")
    y.astype(np.float32).tofile(str(raw))
    ff("-f", "f32le", "-ar", "48000", "-ac", "1", "-i", str(raw), str(tmp))
    raw.unlink()
    # same voice chain as the A take, so both sound alike in level
    ff("-i", str(tmp), "-af", "highpass=f=80,acompressor=threshold=-18dB:ratio=3,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000", "-ac", "2", str(out_wav))
    tmp.unlink()
    return len(y) / 48000


def main():
    v, src = sys.argv[1], Path(sys.argv[2])
    vd = HERE.parent / f"out-d01c-{v}"
    (vd / "media").mkdir(parents=True, exist_ok=True)
    hook_wav = vd / "media" / "hook_tight.wav"
    hook_len = tight_hook(src, hook_wav)
    if len(sys.argv) < 4:
        print(f"hook {v}: {hook_len:.2f} s at 1x in {hook_wav}; transcribe it and run again with the transcript")
        return

    # hook words: text from the script, times from the transcript of the tight hook
    tr = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))
    tr = tr if isinstance(tr, list) else tr["words"]
    text = HOOK_TEXT[v].split()
    if len(tr) != len(text):
        sys.exit(f"transcript has {len(tr)} words, the script {len(text)}: check {sys.argv[3]}")
    # breaths and noise after the last word are not speech: end 0.1 s after it (whole frames)
    end = min(hook_len, -(-round((tr[-1]["end"] + 0.1) * FPS * 1000) // 1000) / FPS)
    if end < hook_len - 0.01:
        cut = hook_wav.with_suffix(".cut.wav")
        ff("-i", str(hook_wav), "-af", f"atrim=0:{end:.6f},afade=t=out:st={end - 0.03:.6f}:d=0.03", str(cut))
        cut.replace(hook_wav)
        hook_len = end
    words = [{"text": t, "start": round(w["start"] / SPEED, 3), "end": round(w["end"] / SPEED, 3), "i": 100 + k} for k, (t, w) in enumerate(zip(text, tr))]

    # A take sentences at 1x: cuts.json is on the 1.1x timeline, so times x1.1 are the 1x aroll times
    cuts = json.loads((HERE / "cuts.json").read_text(encoding="utf-8"))
    a_words = json.loads((HERE / "words.json").read_text(encoding="utf-8"))
    spans = []  # (label, a, b) on the A 1.1x timeline, one per sentence
    for lab, a, b, *_ in cuts:
        if spans and spans[-1][0] == lab:
            spans[-1][2] = b
        else:
            spans.append([lab, a, b])
    keep = [s for s in spans if s[0] in KEEP[v]]
    t1 = hook_len  # 1x timeline of the new voice
    new_cuts = [["hook_" + v, 0.0, round(hook_len / SPEED, 4), 0.0, round(hook_len, 4)]]
    seg_files = [vd / "media" / "seg_hook.mp4"]
    ff("-f", "lavfi", "-i", f"color=c=black:s=1080x1920:r={FPS}:d={hook_len:.6f}", "-i", str(hook_wav), "-shortest",
       "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(seg_files[0]))
    for k, (lab, a, b) in enumerate(keep):
        a1, b1 = round(a * SPEED * FPS) / FPS, round(b * SPEED * FPS) / FPS
        o = vd / "media" / f"seg_{k:02d}.mp4"
        ff("-ss", f"{a1:.6f}", "-i", str(HERE / "media" / "aroll_1x.mp4"), "-frames:v", str(round((b1 - a1) * FPS)), "-t", f"{b1 - a1:.6f}",
           "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(o))
        seg_files.append(o)
        shift = t1 / SPEED - a  # A 1.1x time -> new 1.1x time
        for i, w in enumerate(a_words):
            if a - 0.01 <= w["start"] < b - 0.01:
                words.append({"text": w["text"], "start": round(w["start"] + shift, 3), "end": round(w["end"] + shift, 3), "i": i})
        new_cuts.append([lab, round(t1 / SPEED, 4), round((t1 + b1 - a1) / SPEED, 4), a1, b1])
        t1 += b1 - a1
    lst = vd / "media" / "segs.txt"
    lst.write_text("".join(f"file '{f.name}'\n" for f in seg_files))
    joined = vd / "media" / "aroll_1x.mp4"
    ff("-f", "concat", "-safe", "0", "-i", str(lst), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(joined))
    ff("-i", str(joined), "-filter_complex", f"[0:v]setpts=PTS/{SPEED},fps={FPS}[v];[0:a]atempo={SPEED}[a]", "-map", "[v]", "-map", "[a]",
       "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(vd / "media" / "aroll.mp4"))
    for f in seg_files:
        f.unlink()
    lst.unlink()
    (vd / "words.json").write_text(json.dumps(words, ensure_ascii=False, indent=1), encoding="utf-8")
    (vd / "cuts.json").write_text(json.dumps(new_cuts), encoding="utf-8")
    print(f"variant {v}: voice {t1 / SPEED:.2f} s ({len(words)} words) in {vd}")


if __name__ == "__main__":
    main()
