#!/usr/bin/env python3
"""SFX and music bed for OUT! Día 2 "empujón ×1, ×10, ×100" (out-d02e): sound as punctuation.

    python3 sfx.py   # writes media/sfx.wav and media/music.wav (times from build.py)

Music: HeyGen library track 109bed7c ("upbeat funny comedy track", the one of out-d01c/out-d01d). Plan: it
drops just before the x100 push (a short pause builds the wait) and comes back with Codex gone.
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "library" / "sound-design"))
sys.path.insert(0, str(HERE))
import sfxlib as S  # noqa: E402
import build as B  # noqa: E402

W = B.W
S.start(B.VOICE + 0.3)
# frame 0: impact (plan: "sonido de impacto desde el primer fotograma")
S.boom(0.0, 0.7)
S.whoosh(0.05, 0.4)
S.pop(B.W(7) - 0.05, 700)  # face to face
# "día 2… hasta ganar mil dólares": counter in, ding on "mil"
S.pop(B.ID0, 900)
S.ding(W(25))
# x1: a normal push
S.thwip(B.PUM1)
S.boom(B.PUM1 + 0.02, 0.45)
S.pop(B.X1 + 0.05, 800)
# code, x10
S.glitch(B.CODE, 0.2)
S.click(B.CODE + 0.05)
S.pop(B.CODE + 0.05, 1000)
S.boom(B.PUM10, 0.9)
S.thwip(B.PUM10 + 0.02)
S.whoosh(B.PUM10 + 0.05, 0.5)
S.pluck(W(47), 1568)  # "¡Nada mal!"
S.pluck(W(47) + 0.07, 2093)
S.whoosh(B.X100 - 0.05, 0.6)
# x100: the wait, then ¡¡KABOOM!! from behind, Codex flies off; the side take repeats it
S.pop(B.X100 + 0.05, 1200)
S.drone(B.X100 + 0.3, B.GONE - B.X100 - 0.3)
S.boom(B.GONE, 1.0)
S.thwip(B.GONE + 0.01)
S.zap(B.GONE + 0.02)
S.whoosh(B.GONE + 0.05, 0.9)
S.rewind(B.X100B - 0.12, 0.12)  # the replay
S.boom(B.PUM_B, 0.9)
S.thwip(B.PUM_B + 0.02)
S.whoosh(B.PUM_B + 0.05, 0.9)
S.boing(B.REAC100 + 0.1)
S.pop(B.BACK, 900)
S.save(str(HERE / "media" / "sfx.wav"))

f0, f1, back = B.GONE - 0.9, B.GONE - 0.6, B.GONE  # out just before the x100 push, back with it
vol = f"if(between(t,{f0:.2f},{f1:.2f}),1-(t-{f0:.2f})/0.3,if(between(t,{f1:.2f},{back:.2f}),0,1))"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(HERE / "media" / "m_109bed7c.wav"), "-af",
                f"volume='{vol}':eval=frame,afade=t=out:st={B.VOICE - 0.5:.2f}:d=0.5", "-t", f"{B.VOICE:.3f}",
                str(HERE / "media" / "music.wav")], check=True)
print(f"sfx.wav and music.wav: {B.VOICE} s")
