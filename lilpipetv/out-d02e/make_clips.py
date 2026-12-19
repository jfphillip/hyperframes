#!/usr/bin/env python3
"""Game clips of OUT! Día 2 (out-d02e), cut from Pipe's Roblox Studio recordings of 2026-12-18.

    python3 make_clips.py /path/to/uploads

The recordings are the whole Studio window (1920x1080, 60 fps); the game view is x 198-1566, y 218-991.
Each clip is a 9:16 crop of the full height of the game view (431x766, inset off its blue outline), centred
on the player and Codex, scaled to 1080x1920 (Pipe: the game fills the phone screen, no bars). Which
recording is which push is read from the recordings (order of recording, the game's own text):
  18-07-49  normal push x1 (¡PUM!, Codex flies a little and lands)     18-18-49  code: the force multiplier
  18-23-39  x10 (¡¡KABOOM!!, Codex gone upwards in 0.2 s)               18-27-28  x100 (far, side angle where
            Codex disappears in one frame, the search, "Vi a Dios. Me dijo que no.")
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
    "g_hook": ("x100", 51.40, 1.86, 970, 1.0),  # side angle: charging to ¡MÁXIMO!, cut just before Codex disappears
    "g_far": ("x100", 19.5, 5.0, 870, 1.0),  # the x100 from behind: charge, ¡MÁXIMO!, ¡¡KABOOM!! (23.10), Codex flies off and is gone (24.15)
    "g_face": ("x100", 46.0, 1.85, 950, 1.0),  # "Empújame si te atreves": face to face
    "g_x1": ("x1", 26.95, 2.5, 880, 1.0),  # charge, ¡PUM!, Codex flies a little (28.5)
    "g_code": ("code", 4.4, 0.6, 1245, 1.0),  # "FUERZA ... * MULTIPLICADOR" in the code
    "g_x10": ("x10", 4.85, 1.95, 870, 1.0),  # ¡MÁXIMO! then ¡¡KABOOM!! (6.42), Codex gone upwards
    "g_x10slow": ("x10", 6.38, 0.42, 870, 0.4),  # the same at 0.4x
    "g_x100": ("x100", 50.6, 3.4, 970, 1.0),  # side angle: charge, ¡MÁXIMO!, Codex gone in one frame (53.29)
    "g_again": ("x10", 11.95, 2.2, 860, 1.0),  # "Hoy no me caigo. Lo juré." then ¡¡KABOOM!! ¡AAAAAH! (13.0)
    "g_back": ("x100", 40.35, 2.3, 950, 1.0),  # Codex is back: "Vi a Dios. Me dijo que no."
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
