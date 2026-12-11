#!/usr/bin/env python3
"""SFX for OUT! Día 1, versión 2: the $20, the OUT! card, the $1.000 card, the Play and "funcionó".

    python3 sfx.py        # writes media/sfx.wav (times come from words.json, like build.py)
"""
import json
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
S.start(VOICE + 0.3)
S.pop(0.02, 700)  # the hook text pops in
S.pluck(W(10), 1568)  # "20 dólares": coin
S.pluck(W(10) + 0.07, 2093)
# OUT! card (same times as build.py: card at W(38) - 0.05, first push 0.6 s later, one every 0.18 s)
OA = W(38) - 0.05
S.whoosh(OA, 0.35)
S.boom(OA + 0.3, 0.55)
for i in range(7):
    t = OA + 0.6 + i * 0.18
    S.pop(t, 480 + i * 85)
    S.thwip(t + 0.03)
WIN = OA + 0.6 + 7 * 0.18 + 0.1
S.sparkle(WIN)
S.chime(WIN + 0.4, 1046)
# $1.000 card: coins while the number counts up
MA = W(52) - 0.05
S.whoosh(MA, 0.3)
for k in range(8):
    S.pluck(MA + 0.1 + k * 0.14, 1400 + k * 90, 0.25)
S.ding(MA + 1.3)
# "le di Play…": the click, then the clock ticks in the pause
S.click(W(86))
for k in range(3):
    S.tick(W(86) + 0.45 + k * 0.28)
S.ding(W(88))  # "funcionó"
S.save(str(HERE / "media" / "sfx.wav"))
