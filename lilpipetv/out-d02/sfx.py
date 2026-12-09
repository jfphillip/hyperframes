#!/usr/bin/env python3
"""SFX for OUT! Día 2: ticks on the attempt counter, the fall, the success and the push.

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


TAIL = 0.0
S.start(round(CUTS[-1][2], 3) + TAIL)
# OUT! card (same times as build.py: OUT_T0 = card start + 0.5, one push every 0.18 s)
OA = W(56) - 0.05
S.whoosh(OA, 0.35)  # the island drops in
S.boom(OA + 0.3, 0.55)  # the logo slams
for i in range(7):  # each player pushed off: a hit that climbs in pitch + a swish
    t = OA + 0.5 + i * 0.18
    S.pop(t, 480 + i * 85)
    S.thwip(t + 0.03)
S.sparkle(W(62))  # "el último": the winner
S.chime(W(66), 1046)  # the crown lands
S.tick(W(96))  # INTENTO 1
S.fallwhistle(W(97), 1.2)  # falls through the sky
S.tick(W(103))  # 2
S.tick(W(105))  # 3
S.tick(W(106))  # 4
S.ding(W(107))  # 5, it works
S.boom(W(115) - 0.03, 0.8)  # Codex flies (¡PUM!)
S.save(str(HERE / "media" / "sfx.wav"))
print("media/sfx.wav")
