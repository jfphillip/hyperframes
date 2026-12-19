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
"""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
REC = {"x1": "3d74d0b8-2026-12-18_18-07-49.mkv", "code": "5b6af85e-2026-12-18_18-18-49.mkv",
       "x10": "d74e2d69-2026-12-18_18-23-39.mkv", "x100": "5d5c96bb-2026-12-18_18-27-28.mkv"}
W, H, Y = 431, 766, 222
# name: (recording, start, seconds of source, crop centre x, speed)
CLIPS = {
    "g_hook": ("x10", 10.90, 2.15, 900, 1.0),  # side take: "Hoy no me caigo. Lo juré.", charge to ¡MÁXIMO!, cut before the ¡¡KABOOM!! (13.07)
    "g_face": ("x100", 46.0, 1.95, 950, 1.0),  # "Empújame si te atreves": face to face
    "g_x1": ("x1", 26.95, 2.6, 880, 1.0),  # charge, ¡PUM!, Codex slides a few hexagons (28.5)
    "g_code": ("code", 4.4, 0.6, 1245, 1.0),  # "FUERZA ... * MULTIPLICADOR" in the code
    "g_x10": ("x10", 5.68, 2.1, 870, 1.0),  # x10 from behind: 70% to ¡MÁXIMO!, ¡¡KABOOM!! (6.43), Codex flies off in an arc
    "g_x100": ("x10", 9.90, 4.70, 900, 1.0),  # "x100" from the side: "¿Me extrañaron?", charge, ¡¡KABOOM!! ¡AAAAAAH! (13.07), flies off
    "g_x100r": ("x10", 12.95, 0.84, 900, 0.5),  # the same push again at half speed
}


def main():
    src = Path(sys.argv[1])
    for name, (rec, ss, t, cx, speed) in CLIPS.items():
        vf = f"crop={W}:{H}:{cx - W // 2}:{Y},scale=1080:1920:flags=lanczos,setsar=1,setpts=PTS/{speed},fps=30,format=yuv420p"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss}", "-t", f"{t}", "-i", str(src / REC[rec]), "-an", "-vf", vf,
                        "-c:v", "libx264", "-crf", "16", "-preset", "fast", str(HERE / "media" / f"{name}.mp4")], check=True)
        print(name, f"{t / speed:.2f} s")


if __name__ == "__main__":
    main()
