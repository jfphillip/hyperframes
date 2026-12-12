#!/usr/bin/env python3
"""SFX for OUT! Día 1, versión 3: sound as punctuation, not wallpaper.

    python3 sfx.py [b|c]   # writes media/sfx.wav and media/music.wav of variant A (here), B or C (../out-d01c-b, -c)

The music bed is media/music.wav (HeyGen library track 109bed7c, "upbeat funny comedy track"), cut with
ffmpeg: it stops for "no sé programar" and goes silent before "¡Por fin!", then comes back.
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "library" / "sound-design"))
import sfxlib as S  # noqa: E402

V = sys.argv[1] if len(sys.argv) > 1 else "a"
PROJ = HERE if V == "a" else HERE.parent / f"out-d01c-{V}"
WORDS = json.loads((PROJ / "words.json").read_text(encoding="utf-8"))
CUTS = json.loads((PROJ / "cuts.json").read_text(encoding="utf-8"))
IDX = {w.get("i", k): w for k, w in enumerate(WORDS)}


def W(i):
    return IDX[i]["start"]


def H(j):  # word j of the B or C hook
    return IDX[100 + j]["start"]


VOICE = round(CUTS[-1][2], 3)
S.start(VOICE + 0.3)
# ---- the start (as in build.py) ----
if V == "a":
    # frame 0: the launch, then cash
    S.boom(0.37, 0.8)
    S.thwip(0.38)
    S.pluck(W(2), 1568)
    S.pluck(W(2) + 0.07, 2093)
    S.ding(W(2) + 0.14)
    # "mil": the $1.000 already on screen pulses
    S.ding(W(11))
    CA, C31 = W(15) - 0.03, W(18)
elif V == "b":
    CA, C31 = 0.0, H(3)  # frame 0: the calendar flips to "31"
    P = H(6) - 0.03  # "para ganar": Codex flies off
    S.boom(P + 0.37, 0.8)
    S.thwip(P + 0.38)
    S.ding(H(8))  # "mil"
    S.whoosh(P + 0.9, 0.25)  # "con un videojuego"
    S.glitch(H(15), 0.2)  # "no existe"
else:
    # frame 0: the launch
    S.boom(0.37, 0.8)
    S.thwip(0.38)
    S.whoosh(0.9, 0.25)  # "crear un juego"
    S.sparkle(H(6))  # "viral"
    S.pop(H(9) - 0.05, 800)  # "sin tener ni idea": the phone
    S.glitch(H(13) - 0.05, 0.25)  # "de cómo programar"
    S.scratchrec(H(15) - 0.08)
    CA, C31 = W(15) - 0.03, W(18)
# calendar: whoosh, clock ticks while the pages flip, thunk on "31"
if CA > 0:
    S.whoosh(CA, 0.3)
F0 = CA + 0.1 if CA > 0 else 0.0  # first page (as in build.py)
for k in range(7):
    S.tick(F0 + k * (C31 - F0) / 6, 0.6)
S.thunk(C31)
if V in "ab":
    # "no sé programar": half a second of code glitches, the music stops with a scratch
    S.glitch(W(28) - 0.55, 0.25)
    S.scratchrec(W(28) - 0.08)
# OUT! card
OA = W(31) - 0.05
S.whoosh(OA, 0.35)
S.boom(W(36), 0.55)
OUT_T0, OUT_STEP = W(36) + 0.25, 0.18  # same as build.py: the card is about 3 s now
for i in range(7):
    t = OUT_T0 + i * OUT_STEP
    S.pop(t, 480 + i * 85)
S.sparkle(OUT_T0 + 7 * OUT_STEP + 0.1)
S.chime(OUT_T0 + 7 * OUT_STEP + 0.2, 1046)
# "...gana el último que quede en pie. Uno": a real push in the game
S.boom(W(50), 0.6)
S.thwip(W(50) + 0.02)
# "no funciona": error
S.womp(W(51) + 0.15)
S.glitch(W(51) + 0.15, 0.2)
# attempts: one tick per clip and a rising tone, cut to silence before the result
WIN_A = W(64) - 0.7
MT = [W(60) - 0.05 + k * (WIN_A - W(60) + 0.05) / 4 for k in range(5)]
for t in MT:
    S.tick(t, 0.7)
n = int(S.SR * (MT[-1] - MT[0]))
rise = S.tone(180, 720, MT[-1] - MT[0]) * np.linspace(0.05, 0.35, n)
S.put(MT[0], rise, 0.6)
# "¡Por fin!": the push, celebration
S.boom(W(64), 1.0)
S.thwip(W(64) + 0.02)
S.sparkle(W(64) + 0.15)
S.chime(W(64) + 0.35, 1046)
S.chime(W(64) + 0.5, 1318)
# replay of the push: rewind, then the slow flight
S.rewind(W(64) + 0.3, 0.12)
S.whoosh(W(64) + 0.42, 0.6)
S.thwip(W(64) + 0.75)
# "divertido": another push, action instead of calm gameplay
S.boom(W(74), 0.6)
S.thwip(W(74) + 0.02)
# the two powers
S.whoosh(W(78) - 0.08, 0.3)
S.pop(W(78) - 0.05, 700)
S.pop(W(80), 900)
S.thunk(W(81))
S.save(str(PROJ / "media" / "sfx.wav"))

# music bed: stops for "no sé programar", drops out while the push charges, back on "¡Por fin!"
import subprocess  # noqa: E402

NOCODE = H(15) if V == "c" else W(28)  # "programar" / "¡no sé programar!"
a, b = NOCODE - 0.08, NOCODE + 0.55
f0, f1, back = WIN_A - 0.3, WIN_A, W(64) - 0.02
vol = f"if(between(t,{a:.2f},{b:.2f}),0,if(between(t,{f0:.2f},{f1:.2f}),1-(t-{f0:.2f})/0.3,if(between(t,{f1:.2f},{back:.2f}),0,1)))"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(HERE / "media" / "m_109bed7c.wav"), "-af",
                f"volume='{vol}':eval=frame,afade=t=out:st={VOICE - 0.5:.2f}:d=0.5", "-t", f"{VOICE:.3f}",
                str(PROJ / "media" / "music.wav")], check=True)
