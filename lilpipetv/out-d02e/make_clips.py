#!/usr/bin/env python3
"""Game clips of OUT! Día 2 (out-d02e), cut from Pipe's Roblox Studio recordings of 2026-12-18.

    python3 make_clips.py /path/to/uploads

The recordings are the whole Studio window (1920x1080, 60 fps); the game view is x 198-1566, y 218-991.
Each clip is a 9:16 crop of the full height of the game view (431x766, inset off its blue outline), centred
on the player and Codex, scaled to 1080x1920 (Pipe: the game fills the phone screen, no bars). Which
recording is which push, from Pipe (2026-12-19, after two wrong guesses: "el ×100 es cuando sale a volar fuera de
la pantalla"; he re-sent 18-27-28 as "el ×100" and 18-23-39 as "el ×10", byte-identical to the first uploads):
  18-07-49  x1: ¡PUM!, Codex slides a few hexagons          18-18-49  code: the force multiplier
  18-23-39  from behind (¡¡KABOOM!! 6.43) and from the side ("Hoy no me caigo. Lo juré.", ¡¡KABOOM!! ¡AAAAAAH! 13.07):
            Codex flies off in an arc, in sight. Pipe's x10; the side take also stands in for the x100 (his call,
            2026-12-19), because in his x100 recording Codex never shows in flight:
  18-27-28  x100, three tries: from behind at full charge (¡¡KABOOM!!, Codex stays behind the player and is gone
            a second later), from the side (gone between two frames at 60 fps), at 0% (barely moves)
v6 (Pipe, 2026-12-19: "pon el empujón del primer video del día 1, el que sale a volar Codex, como si fuera el ×100"):
  2026-12-08_22-33-08 (Day 1's raw Studio recording, same window layout): "Vi a Dios. Me dijo que no.", charge
            2% (14.45) to 83%, ¡PUM! "¡Llamaré a mi abogado!" at 16.004, Codex flies straight up and off the top by
            16.45. The x100, its replay and the hook come from it; the flight is slowed so it reads.
"""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
REC = {"x1": "3d74d0b8-2026-12-18_18-07-49.mkv", "code": "5b6af85e-2026-12-18_18-18-49.mkv",
       "x10": "d74e2d69-2026-12-18_18-23-39.mkv", "x100": "5d5c96bb-2026-12-18_18-27-28.mkv",
       "d1": "572eba43-2026-12-08_22-33-08.mkv"}
W, H, Y = 431, 766, 222
PUM_D1 = 16.004  # Day 1's ¡PUM!
SUSPENSE = 3.02  # build.py GONE - X100: "Pero quise multiplicarla por 100" to "¿Pero qué hice?"
# name: (recording, crop centre x, crop width, [(start, seconds of source, speed), ...]): the pieces play in a row
CLIPS = {
    "g_hook": ("d1", 840, W, [(PUM_D1 - 2.17, 2.15, 1.0)]),  # Day 1: "Vi a Dios. Me dijo que no.", charge to 83%, cut before the ¡PUM!
    "g_face": ("x100", 950, W, [(46.0, 1.95, 1.0)]),  # "Empújame si te atreves": face to face
    "g_x1": ("x1", 880, W, [(26.95, 2.6, 1.0)]),  # charge, ¡PUM!, Codex slides a few hexagons (28.5)
    "g_code": ("code", 1245, W, [(4.4, 0.6, 1.0)]),  # "FUERZA ... * MULTIPLICADOR" in the code
    "g_x10": ("x10", 870, W, [(5.68, 2.1, 1.0)]),  # x10 from behind: 70% to ¡MÁXIMO!, ¡¡KABOOM!! (6.43), Codex flies off in an arc
    # x100 = Day 1's push: he walks up, charges, ¡PUM! on "¿Pero qué hice?", then Codex's flight at 0.4x
    "g_x100": ("d1", 840, W, [(PUM_D1 - SUSPENSE, SUSPENSE, 1.0), (PUM_D1, 0.52, 0.4)]),
    "g_x100r": ("d1", 840, 360, [(15.85, 0.6, 0.35)]),  # replay, closer and slower: he leaves through the top
}


def main():
    src = Path(sys.argv[1])
    for name, (rec, cx, w, pieces) in CLIPS.items():
        h = round(w * 16 / 9 / 2) * 2
        parts = []
        for k, (ss, t, speed) in enumerate(pieces):
            o = HERE / "media" / f"{name}_{k}.mp4"
            vf = f"crop={w}:{h}:{cx - w // 2}:{Y},scale=1080:1920:flags=lanczos,setsar=1,setpts=PTS/{speed},fps=30,format=yuv420p"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss}", "-t", f"{t}", "-i", str(src / REC[rec]), "-an", "-vf", vf,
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
