#!/usr/bin/env python3
"""SFX and music bed for OUT! Día 1 "destruir amistades" (out-d01d): sound as punctuation.

    python3 sfx.py   # writes media/sfx.wav and media/music.wav (times from words.json, like build.py)

Music: HeyGen library track 109bed7c ("upbeat funny comedy track", the one of out-d01c). It stops for
"no sé programar", drops out on the failed attempts and comes back with the push on "¡mira esto!".
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "library" / "sound-design"))
import sfxlib as S  # noqa: E402

WORDS = json.loads((HERE / "words.json").read_text(encoding="utf-8"))
CUTS = json.loads((HERE / "cuts.json").read_text(encoding="utf-8"))


def W(i):
    return WORDS[i]["start"]


VOICE = round(CUTS[-1][2], 3)
FAIL0, FAIL1 = W(44) - 0.05, W(52)  # three failed attempts (as in build.py)
WIN = W(53) + 0.05
END_PUSH = W(72) + 0.05

S.start(VOICE + 0.3)
# frame 0: a friend launched into the void
S.boom(0.37, 0.8)
S.thwip(0.38)
S.whoosh(0.9, 0.25)
# the rules: a pop per word, the push on "empuja", the fall on "al vacío"
S.pop(W(11), 700)
S.boom(W(11) + 0.1, 0.55)
S.thwip(W(11) + 0.12)
S.whoosh(W(14) - 0.05, 0.6)
S.pop(W(14), 850)
S.pop(W(21), 1000)
S.sparkle(W(21) + 0.1)
# "no sé programar": half a second of code glitches, the music stops with a scratch
S.glitch(W(31) - 0.3, 0.25)
S.scratchrec(W(33) - 0.08)
# "le pagué 20 dólares a una inteligencia artificial"
S.pluck(W(38), 1568)
S.pluck(W(38) + 0.07, 2093)
S.ding(W(38) + 0.14)
S.pop(W(41) + 0.1, 800)
# "para que me ayudara. Y después de varios intentos": three ERROR stamps
step = (FAIL1 - FAIL0) / 3
for t in (FAIL0 + 0.04, FAIL0 + step + 0.04, FAIL0 + 2 * step + 0.04):
    S.womp(t)
    S.glitch(t, 0.15)
# "¡mira esto!": the push that works, then the slow replay
S.boom(WIN, 1.0)
S.thwip(WIN + 0.02)
S.sparkle(WIN + 0.1)
S.chime(WIN + 0.3, 1046)
S.chime(WIN + 0.45, 1318)
S.rewind(WIN + 0.45, 0.1)
S.whoosh(WIN + 0.55, 0.8)
# goal: money and date
S.ding(W(59))
S.thunk(W(66))
# "¿a qué amigo empujarías primero?": one more push
S.boom(END_PUSH, 0.8)
S.thwip(END_PUSH + 0.02)
S.save(str(HERE / "media" / "sfx.wav"))

a, b = W(31) - 0.08, W(33) + 0.6  # silent for "no sé programar"
f0, f1, back = FAIL0 - 0.3, FAIL0, WIN - 0.02  # out on the failed attempts, back on the push
vol = f"if(between(t,{a:.2f},{b:.2f}),0,if(between(t,{f0:.2f},{f1:.2f}),1-(t-{f0:.2f})/0.3,if(between(t,{f1:.2f},{back:.2f}),0,1)))"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(HERE / "media" / "m_109bed7c.wav"), "-af",
                f"volume='{vol}':eval=frame,afade=t=out:st={VOICE - 0.5:.2f}:d=0.5", "-t", f"{VOICE:.3f}",
                str(HERE / "media" / "music.wav")], check=True)
print(f"sfx.wav and music.wav: {VOICE} s")
