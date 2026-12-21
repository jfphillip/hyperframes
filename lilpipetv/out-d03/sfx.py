#!/usr/bin/env python3
"""Sound for OUT! Día 3 (out-d03): music and his voice, and only the hits of the game.

    python3 sfx.py   # writes media/sfx.wav and media/music.wav (times from build.py)

Pipe, 2026-12-21: "más que todo música y mi voz, que sea un video entretenido". The music (HeyGen library track
109bed7c, the series' track) plays under the whole video with no drops; the only effects are the freezes and the
two pushes.
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "library" / "sound-design"))
sys.path.insert(0, str(HERE))
import sfxlib as S  # noqa: E402
import build as B  # noqa: E402

S.start(B.VOICE + 0.3)
S.shatter(0.3)  # hook: ¡CONGELADO! in B (raw 52.8, clip from 52.5)
S.boom(B.KAB, 1.0)  # A: ¡¡KABOOM!!
S.shatter(B.SHATTER_A)  # the block blows up
S.whoosh(B.SHATTER_A + 0.02, 0.8)
S.boom(B.A1, 0.6)  # B: ¡PUM!
S.shatter(B.SHATTER_B)
S.save(str(HERE / "media" / "sfx.wav"))

subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(HERE / "media" / "m_109bed7c.wav"), "-af",
                f"afade=t=out:st={B.VOICE - 0.5:.2f}:d=0.5", "-t", f"{B.VOICE:.3f}", str(HERE / "media" / "music.wav")], check=True)
print(f"sfx.wav and music.wav: {B.VOICE} s")
