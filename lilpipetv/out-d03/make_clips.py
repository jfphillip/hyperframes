#!/usr/bin/env python3
"""Game clips of OUT! Día 3 (out-d03), cut from Pipe's Roblox Studio recording of 2026-12-21 00:40:37.

    python3 make_clips.py /path/to/uploads

The recording is the whole Studio window (1920x1080, 60 fps), same layout as Día 2: the game view is x 198-1566,
y 218-991. Each game clip is a 9:16 crop of the full height of the game view, centred on the player and Codex,
scaled to 1080x1920 (the game fills the phone screen). What is in it (serie-out/dia-03-v3-congelar.md):
  0-16 s   the CONGELAR script (EventoCongelar, COLOR_HIELO, trozosDeHielo)
  A 27-35  Codex comes, ¡CONGELADO! (29.6), "¿Quién apagó la calefacción?", charge 9% (30.6) to ¡MÁXIMO! (32.0),
           ¡MI NARIZ! ¡¡KABOOM!! (32.49); the block is gone between two frames at 32.67: ice shards and a white trail
  B 49-57  "¿Me extrañaron?", ¡CONGELADO! (52.8), "B-b-b-brrrr…" (54.0), a push with no charge: ¡MI NARIZ! ¡PUM!
           (55.20), the block gone at 55.37 with shards and the trail
"""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
REC = "8316fe4c-2026-12-21_00-40-37.mkv"
Y = 222
# name: (crop x, crop y, crop width, crop height, [(start, seconds of source, speed), ...]): the pieces play in a row
CLIPS = {
    "g_hook": (1010 - 215, Y, 431, 766, [(52.5, 2.67, 1.0)]),  # B: ¡CONGELADO!, "B-b-b-brrrr…", cut before the ¡PUM!
    "g_code": (580, 180, 450, 800, [(4.0, 1.2, 1.0)]),  # the CONGELAR script
    "g_frz": (1010 - 215, Y, 431, 766, [(52.2, 1.4, 1.0)]),  # B: ¡CONGELADO! on "congelar"
    # A: he comes, ¡CONGELADO!, charge, ¡MÁXIMO!, ¡¡KABOOM!! at 4.09 s, then the ice blowing up at 0.35x
    "g_a": (960 - 215, Y, 431, 766, [(28.40, 4.09, 1.0), (32.49, 0.61, 0.35)]),
    "g_b": (1010 - 215, Y, 431, 766, [(55.20, 0.50, 0.5)]),  # B's ¡PUM! and the shards, at half speed
}


def main():
    src = Path(sys.argv[1]) / REC
    for name, (x, y, w, h, pieces) in CLIPS.items():
        parts = []
        for k, (ss, t, speed) in enumerate(pieces):
            o = HERE / "media" / f"{name}_{k}.mp4"
            vf = f"crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos,setsar=1,setpts=PTS/{speed},fps=30,format=yuv420p"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss}", "-t", f"{t}", "-i", str(src), "-an", "-vf", vf,
                            "-c:v", "libx264", "-crf", "16", "-preset", "fast", str(o)], check=True)
            parts.append(o)
        out = HERE / "media" / f"{name}.mp4"
        if len(parts) == 1:
            parts[0].replace(out)
        else:
            lst = HERE / "media" / f"{name}.txt"
            lst.write_text("".join(f"file '{p.name}'\n" for p in parts))
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(out)], check=True)
            lst.unlink()
            for p in parts:
                p.unlink()
        print(name, f"{sum(t / sp for _, t, sp in pieces):.2f} s")


if __name__ == "__main__":
    main()
