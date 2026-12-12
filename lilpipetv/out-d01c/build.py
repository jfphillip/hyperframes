#!/usr/bin/env python3
"""Build index.html for OUT! Día 1, versión 3 (formato nuevo de Pipe, gancho A: dinero).

    python3 sfx.py && python3 build.py

media/aroll.mp4 is the voice take IMG_7769 (HDR tone-mapped, no color filters), cut to the spoken runs and
sped to 1.1x. The b-roll is Pipe's own footage: the $20 bill, the computer, reactions, and the Day 1 and
Day 2 screen recordings of OUT!. Every event is tied to a spoken word with W(i) or @i.
Storyboard: serie-out/dia-01-v3.md.
"""

import html
import json
import math
import re
from pathlib import Path

HERE = Path(__file__).parent
WORDS = json.loads((HERE / "words.json").read_text(encoding="utf-8"))
CUTS = json.loads((HERE / "cuts.json").read_text(encoding="utf-8"))  # [label, start, end, src_in, src_out] per piece
VOICE = round(CUTS[-1][2], 3)
DUR = VOICE  # the video ends with his voice


def W(i):
    """Start of word i on the aroll timeline."""
    return WORDS[i]["start"]


# key moments
PUM_HOOK = 0.37  # dummy launched in media/hook_pum.mp4 (d02_play 11.08 s slowed 1.6x from 10.85 s)
PUM_WIN = W(64)  # "¡Por fin!": the push that works (d02_play 20.10 s)
CAL = (W(15) - 0.03, W(21) - 0.03)  # "Tengo hasta el 31 de marzo": calendar card
OUTC = (W(31) - 0.05, 14.3)  # "Mi idea es crear un videojuego…": OUT! card, 3 s
MID = (OUTC[1], W(51) - 0.05)  # "…empujar a tus amigos de una isla hasta que solo quede uno": real game, push on "uno"
POW = (W(78) - 0.08, VOICE)  # "¿Qué debería poder agregar primero?": two powers
WIN_A = PUM_WIN - 0.7  # attempt 5: the push charges for 0.7 s, PUM on "¡Por fin!"
MONT = [W(60) - 0.05 + k * (WIN_A - W(60) + 0.05) / 4 for k in range(4)]  # "Después de varios intentos…": attempts 1-4
REPLAY = (PUM_WIN + 0.3, PUM_WIN + 0.3 + 0.86)  # slow close replay of the push (raw Studio recording, another framing)
YAY = REPLAY[1]
ACT = YAY + 0.8  # "ahora necesito…": the other strong push lands on "divertido"

# B-roll over the take: (id, src, start, end, media_start, object-position)
BROLL = [
    ("b_hook", "hook_pum.mp4", 0.0, 0.95, 0.0, "center"),  # frame 0: Codex flies off the island
    ("b_billete", "billete.mp4", 0.95, W(6) + 0.5, 1.0, "center 35%"),  # "20 dólares": the bill, eyes wide
    ("b_ia", "pantalla_celular.mp4", W(6) + 0.5, W(8) - 0.05, 14.0, "center 10%"),  # "inteligencia artificial"
    ("b_compu", "compu.mp4", W(23) - 0.03, W(28) - 0.55, 4.0, "center 40%"),  # "y hay un pequeño problema"
    ("b_code", "d02_codigo.mp4", W(28) - 0.55, W(28) - 0.04, 10.0, "center"),  # half a second of code
    ("b_mid", "d02_play.mp4", MID[0], MID[1], round(3.9 - (W(50) - MID[0]), 2), "center"),  # Codex drops in, pushed on "uno"
    ("b_fail", "d02_intento1.mp4", MID[1], W(56) - 0.05, 6.0, "center"),  # "ni siquiera podía": falls, no island
    ("b_frus", "reacciones.mp4", W(56) - 0.05, MONT[0], 0.3, "center 30%"),  # hands on his head
    ("b_m1", "d02_intento1.mp4", MONT[0], MONT[1], 13.2, "center"),
    ("b_m2", "d02_prompt.mp4", MONT[1], MONT[2], 30.0, "center 85%"),
    ("b_m3", "d02_studio_codigo.mp4", MONT[2], MONT[3], 1.0, "center"),
    ("b_m4", "compu.mp4", MONT[3], WIN_A, 6.6, "center 40%"),
    ("b_win", "d02_play.mp4", WIN_A, REPLAY[0], round(20.10 - (PUM_WIN - WIN_A), 2), "center"),  # charges, PUM on "¡Por fin!"
    ("b_replay", "replay.mp4", REPLAY[0], REPLAY[1], 0.0, "center"),
    ("b_yay", "reacciones.mp4", YAY, ACT, 4.4, "center 30%"),  # celebrates
    ("b_act", "d02_play.mp4", ACT, VOICE, round(11.08 - (W(74) - ACT), 2), "center"),  # charge, PUM on "divertido", then the powers
]
BADGE = (W(23) - 0.03, W(31) - 0.05)  # "y hay un pequeño problema: ¡no sé programar!": nothing else on top
GAME = ["b_hook", "b_mid", "b_fail", "b_m1", "b_win", "b_act"]  # Day 2 game clips: zoomed past their blurred bands
# the face is the aroll itself between the inserts; quick punch on "no sé programar"
NOSE = W(28) - 0.04
ZOOM = [(0.0, 1.0), (W(8) - 0.05, 1.0), (CAL[1], 1.08), (NOSE, 1.0)]

# on-screen text on top: one element at a time
TOP = [
    ("t_money", 0.0, CAL[0]),  # $20 → $1.000 from frame 0
    ("t_last", MID[0], MID[1]),  # EL ÚLTIMO SOBREVIVE, over the real game
    ("t_fail", W(51) + 0.15, PUM_WIN),  # NO FUNCIONA → INTENTO #1 … #5
    ("t_ok", PUM_WIN, PUM_WIN + 3.0),  # ¡FUNCIONA!
    ("t_pow", W(74) - 0.1, VOICE),  # ¿QUÉ PODER AGREGAMOS?
]


def groups(words, max_words=4, gap=0.3):
    out, cur = [], []
    for i, w in enumerate(words):
        if cur and (cur[-1]["text"][-1] in ".,!?:" or len(cur) >= max_words or w["start"] - cur[-1]["end"] > gap):
            out.append(cur)
            cur = []
        cur.append({**w, "i": i})
    if cur:
        out.append(cur)
    return out


OUT_T0 = W(36) + 0.25  # first player pushed right after the logo
OUT_STEP = 0.18
OUT_ORDER = [(1, -1), (6, 1), (3, -1), (0, 1), (5, -1), (2, 1), (7, -1)]  # (player, direction it flies)


def island25():
    """OUT! island in 2.5D: squashed hex tops with a darker side, drawn back to front (one <g> per tile)."""
    s, k, depth = 102, 0.6, 44
    h = s * math.sqrt(3) / 2
    tiles = []
    for q in range(-2, 3):
        for r in range(-2, 3):
            if abs(q + r) <= 2:
                tiles.append((q, r, 540 + s * 1.5 * q, 900 + (s * math.sqrt(3) * (r + q / 2)) * k))
    tiles.sort(key=lambda t: (t[3], t[2]))
    d = 0.93
    top = [(s * d, 0), (s * d / 2, h * d * k), (-s * d / 2, h * d * k), (-s * d, 0), (-s * d / 2, -h * d * k), (s * d / 2, -h * d * k)]
    side = [top[0], top[1], top[2], top[3], (-s * d, depth), (-s * d / 2, h * d * k + depth), (s * d / 2, h * d * k + depth), (s * d, depth)]

    def pts(poly, x, y):
        return " ".join(f"{x + a:.0f},{y + b:.0f}" for a, b in poly)

    gs = []
    for n, (q, r, x, y) in enumerate(tiles):
        light = (q - r) % 2 == 0
        gs.append(
            f'<g id="h{n}" class="tile">'
            f'<polygon points="{pts(side, x, y)}" fill="{"#9fb4c4" if light else "#1784b8"}" />'
            f'<polygon points="{pts(top, x, y)}" fill="{"#f4fbff" if light else "#3fd0ff"}" stroke="#ffffff" stroke-width="3" />'
            f'<polygon class="hot" points="{pts(top, x, y)}" fill="#ff3b3b" opacity="0" />'
            "</g>"
        )
    return f'<svg class="hexes" width="1080" height="1920" viewBox="0 0 1080 1920">{"".join(gs)}</svg>', tiles


def out_card():
    colors = ["#ff4d4d", "#ffb020", "#ffe14d", "#4dd36b", "#38c6ff", "#5d7bff", "#c45dff", "#ff6fc8"]
    ohex, otiles = island25()
    centre = next(n for n, t in enumerate(otiles) if t[0] == 0 and t[1] == 0)
    ring = {(-2, 0), (2, -2), (0, -2), (-1, 2), (2, 0), (-2, 2), (1, 1)}
    seats = [n for n, t in enumerate(otiles) if (t[0], t[1]) in ring]
    seats = seats[:4] + [centre] + seats[4:]  # player 4 (centre) wins
    players = "".join(
        f'<div class="shd" id="os{k}" style="left:{otiles[n][2] - 40:.0f}px;top:{otiles[n][3] - 14:.0f}px"></div>'
        f'<div class="p3" id="op{k}" style="left:{otiles[n][2] - 33:.0f}px;top:{otiles[n][3] - 96:.0f}px;z-index:{int(otiles[n][3])};'
        f'background:linear-gradient(90deg,{c} 0%,{c} 55%,rgba(0,0,0,.28) 100%),{c}"><i></i></div>'
        f'<div class="burst" id="ob{k}" style="left:{otiles[n][2] - 90:.0f}px;top:{otiles[n][3] - 140:.0f}px"></div>'
        for k, (n, c) in enumerate(zip(seats, colors))
    )
    tile_of = dict(enumerate(seats))
    ring_order = sorted(range(len(otiles)), key=lambda n: math.hypot(otiles[n][2] - 540, (otiles[n][3] - 900) / 0.6))
    js = [f'tl.from("#h{n}", {{ y: -520, opacity: 0, duration: 0.32, ease: "back.out(1.4)" }}, OA + {0.02 + i * 0.02:.3f});' for i, n in enumerate(ring_order)]
    js.append('tl.from("#outc .p3, #outc .shd", { y: -420, opacity: 0, duration: 0.28, ease: "back.out(1.6)", stagger: 0.03 }, OA + 0.3);')
    for i, (k, dx) in enumerate(OUT_ORDER):
        t = OUT_T0 + i * OUT_STEP
        n = tile_of[k]
        js += [
            f'tl.fromTo("#ob{k}", {{ scale: 0.2, opacity: 1 }}, {{ scale: 1.6, opacity: 0, duration: 0.3, ease: "power2.out", immediateRender: false }}, {t:.2f});',
            f'tl.to("#op{k}", {{ scaleX: 1.25, scaleY: 0.7, duration: 0.05 }}, {t:.2f});',
            f'tl.to("#op{k}", {{ x: {dx * 820}, rotation: {dx * 600}, scale: 0.55, duration: 0.6, ease: "power1.out" }}, {t + 0.05:.2f});',
            f'tl.to("#op{k}", {{ y: -230, duration: 0.2, ease: "power2.out" }}, {t + 0.05:.2f});',
            f'tl.to("#op{k}", {{ y: 900, duration: 0.45, ease: "power2.in" }}, {t + 0.25:.2f});',
            f'tl.to("#os{k}", {{ opacity: 0, duration: 0.1 }}, {t + 0.05:.2f});',
            f'tl.to("#h{n} .hot", {{ opacity: 0.85, duration: 0.06 }}, {t + 0.04:.2f});',
            f'tl.to("#h{n}", {{ y: 620, opacity: 0, duration: 0.5, ease: "power2.in" }}, {t + 0.16:.2f});',
            f'tl.fromTo("#ostage", {{ x: {dx * -18} }}, {{ x: 0, duration: 0.16, ease: "power2.out", immediateRender: false }}, {t:.2f});',
        ]
    cn = tile_of[4]
    win = OUT_T0 + len(OUT_ORDER) * OUT_STEP + 0.2  # crown before the cut to the game
    js.append(f'tl.to("#h{cn} .hot", {{ fill: "#ffd23f", opacity: 0.9, duration: 0.15 }}, {win - 0.3:.2f});')
    js.append(f'tl.fromTo("#op4", {{ scale: 1 }}, {{ scale: 1.45, duration: 0.35, ease: "back.out(3)", immediateRender: false }}, {win - 0.3:.2f});')
    js.append(f'tl.fromTo("#crown", {{ opacity: 0, y: -260 }}, {{ opacity: 1, y: -40, duration: 0.4, ease: "bounce.out", immediateRender: false }}, {win:.2f});')
    crown = f"left:{otiles[cn][2] - 55:.0f}px;top:{otiles[cn][3] - 200:.0f}px"
    return ohex, players, "\n      ".join(js), crown


CAL_PAGES = [("DICIEMBRE", "12"), ("DICIEMBRE", "31"), ("ENERO", "15"), ("FEBRERO", "1"), ("FEBRERO", "28"), ("MARZO", "15"), ("MARZO", "31")]


def main():
    gs = groups(WORDS)
    cap_html, cap_js = [], []
    for k, g in enumerate(gs):
        a = max(g[0]["start"] - 0.05, 0.0)
        nxt = gs[k + 1][0]["start"] - 0.05 if k + 1 < len(gs) else VOICE
        b = min(max(g[-1]["end"] + 0.25, a + 0.5), nxt)
        ids = {w["i"] for w in g}
        tone = " neg" if ids & {28, 29, 30} else " pos" if ids & {64, 65} else ""
        spans = "".join(f'<span class="w" id="w{w["i"]}">{html.escape(w["text"].upper().rstrip(".,:"))}</span> ' for w in g)
        cap_html.append(f'<div class="cg{tone}" id="cg{k}">{spans.strip()}</div>')
        cap_js.append(f'cap("#cg{k}",{a:.2f},{b:.2f},[{",".join(f"[{w["i"]},{w["start"]:.2f}]" for w in g)}]);')

    broll = "\n".join(
        f'<div class="br" id="{i}w"><video class="clip" id="{i}" src="media/{s}" muted playsinline '
        f'data-start="{a:.2f}" data-duration="{b - a:.2f}" data-media-start="{m}" data-track-index="1" '
        f'style="object-position:{p}"></video></div>'
        for i, s, a, b, m, p in BROLL
    )
    zoom_js = "".join(f'tl.set("#carw",{{scale:{s}}},{t:.2f});' for t, s in ZOOM)
    top_html = {
        "t_money": '<div class="big green"><span id="tm_20">$20</span>'
        '<span id="tm_arrow"><svg width="150" height="96" viewBox="0 0 110 70"><path d="M8 35 H78 M58 12 L84 35 L58 58" fill="none" stroke="#000" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/><path d="M8 35 H78 M58 12 L84 35 L58 58" fill="none" stroke="#3dff6e" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/></svg></span><span id="tm_k">$<b id="tm_num">1.000</b></span></div>',
        "t_last": '<div class="big">EL ÚLTIMO<br />SOBREVIVE</div>',
        "t_fail": '<div class="big red" id="tf_no">NO FUNCIONA</div>'
        + "".join(f'<div class="big" id="tf_i{n}">INTENTO <span class="hash">#{n}</span></div>' for n in range(1, 6)),
        "t_ok": '<div class="big green">¡FUNCIONA!</div>',
        "t_pow": '<div class="big">¿QUÉ PODER<br />AGREGAMOS?</div>',
    }
    tops = "\n".join(
        f'<div class="clip top" id="{i}" data-start="{a:.2f}" data-duration="{b - a:.2f}" data-track-index="{8 + k % 2}">{top_html[i]}</div>'
        for k, (i, a, b) in enumerate(TOP)
    )
    pages = "".join(f'<div class="page" id="pg{k}"><div class="mon">{m}</div><div class="day">{d}</div></div>' for k, (m, d) in enumerate(CAL_PAGES))
    ohex, oplayers, out_js, crown = out_card()

    page = TEMPLATE
    for key, val in {
        "{{DUR}}": f"{DUR}",
        "{{VOICE}}": f"{VOICE}",
        "{{BROLL}}": broll,
        "{{TOPS}}": tops,
        "{{CAPS}}": "\n".join(cap_html),
        "{{CAPJS}}": "\n".join(cap_js),
        "{{ZOOMJS}}": zoom_js,
        "{{OHEX}}": ohex,
        "{{OPLAYERS}}": oplayers,
        "{{OUTJS}}": out_js,
        "{{CROWN}}": crown,
        "{{PAGES}}": pages,
        "{{CAL_A}}": f"{CAL[0]:.2f}",
        "{{CAL_D}}": f"{CAL[1] - CAL[0]:.2f}",
        "{{OUT_A}}": f"{OUTC[0]:.2f}",
        "{{OUT_D}}": f"{OUTC[1] - OUTC[0]:.2f}",
        "{{POW_A}}": f"{POW[0]:.2f}",
        "{{POW_D}}": f"{POW[1] - POW[0]:.2f}",
        "{{NOSE}}": f"{NOSE:.2f}",
        "{{PUM_HOOK}}": f"{PUM_HOOK:.2f}",
        "{{PUM_WIN}}": f"{PUM_WIN:.2f}",
        "{{BADGE_A}}": f"{BADGE[0]:.2f}",
        "{{BADGE_B}}": f"{BADGE[1]:.2f}",
        "{{BADGE_D}}": f"{BADGE[1] - BADGE[0]:.2f}",
        "{{REPLAY_A}}": f"{REPLAY[0]:.2f}",
        "{{REPLAY_D}}": f"{REPLAY[1] - REPLAY[0]:.2f}",
        "{{GAMECSS}}": ", ".join(f"#{g}" for g in GAME),
        "{{MONT}}": json.dumps([round(t, 2) for t in MONT + [WIN_A]]),
    }.items():
        page = page.replace(key, val)
    page = re.sub(r"@(\d+)", lambda m: f"{W(int(m.group(1))):.2f}", page)
    (HERE / "index.html").write_text(page, encoding="utf-8")
    print(f"index.html: {len(gs)} caption groups, {len(BROLL)} b-roll clips, {DUR} s")


TEMPLATE = """<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <!-- OUT! Día 1, versión 3 (TikTok, gancho A). Generated by build.py: edit build.py, not this file. -->
    <script src="lib/gsap.min.js"></script>
    <style>
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: #111; }
      #root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #111;
        font-family: "Montserrat", sans-serif; font-weight: 900; }
      .full { position: absolute; inset: 0; width: 1080px; height: 1920px; }
      #carw { position: absolute; inset: 0; transform-origin: 540px 640px; }
      #carw video, .br video { width: 1080px; height: 1920px; object-fit: cover; display: block; }
      .br { position: absolute; inset: 0; z-index: 2; }
      /* the Day 2 game clips have blurred bands above and below the game: zoom past them */
      {{GAMECSS}} { transform: scale(1.2); transform-origin: 700px 760px; }
      /* replay: the close shot in its own frame, not stretched */
      #replayc .rlab { position: absolute; left: 60px; top: 1480px; z-index: 5; font-size: 50px; color: #fff; padding: 10px 24px; border-radius: 16px; background: rgba(0,0,0,.7); }
      #replayc { z-index: 5; background: transparent; }
      #replaybg { z-index: 3; background: #0d1b2a; }
      #replayc .rlab i { display: inline-block; width: 34px; height: 34px; border-radius: 50%; background: #ff3b3b; margin-right: 16px; }
      #b_replayw { z-index: 4; }
      #b_replayw video { object-fit: contain; }
      /* series counter */
      #badge { position: absolute; left: 60px; top: 130px; z-index: 22; padding: 14px 28px; border-radius: 20px;
        background: rgba(0,0,0,.72); color: #fff; font-size: 46px; opacity: 0; }
      #badge span { color: #3dff6e; }
      /* top text: white, green for money and wins, red for problems; black outline so it reads on anything */
      .top { position: absolute; left: 0; right: 0; top: 150px; z-index: 21; text-align: center; opacity: 0; }
      .top .big { font-size: 104px; line-height: 1.02; color: #fff; letter-spacing: -1px;
        text-shadow: 0 0 8px #000, 0 6px 0 #000, 0 -4px 0 #000, 4px 0 0 #000, -4px 0 0 #000, 0 10px 24px rgba(0,0,0,.6); }
      .top .lab { font-size: 58px; color: #fff; margin-bottom: 4px;
        text-shadow: 0 0 6px #000, 0 4px 0 #000, 0 -3px 0 #000, 3px 0 0 #000, -3px 0 0 #000; }
      .top .green { color: #3dff6e; }
      .top .red { color: #ff3b3b; }
      .top .hash { color: #ffd23f; }
      #t_fail .big { position: absolute; left: 0; right: 0; top: 0; }
      #t_money .big span, #t_money .big b { display: inline-block; }
      #tm_arrow { margin: 0 10px; vertical-align: 10px; }
      /* captions: one group visible at a time */
      #caps { position: absolute; left: 0; right: 0; top: 1220px; height: 220px; z-index: 30; }
      .cg { position: absolute; left: 70px; right: 70px; top: 0; text-align: center; font-size: 78px; line-height: 1.05;
        color: #fff; opacity: 0; visibility: hidden;
        text-shadow: 0 0 6px #000, 0 4px 0 #000, 0 -3px 0 #000, 3px 0 0 #000, -3px 0 0 #000, 0 8px 18px rgba(0,0,0,.6); }
      .cg .w { display: inline-block; }
      .cg .w.on { color: #ffd23f; }
      .cg.neg, .cg.neg .w.on { color: #ff3b3b; font-size: 96px; }
      .cg.pos, .cg.pos .w.on { color: #3dff6e; font-size: 110px; }
      /* calendar card */
      #cal { z-index: 10; background: linear-gradient(#ffe9e9, #ffd0d0); }
      #cal .head { position: absolute; left: 0; right: 0; top: 200px; text-align: center; font-size: 84px; color: #111; }
      #cal .sheet { position: absolute; left: 240px; top: 360px; width: 600px; height: 640px; border-radius: 40px; background: #fff;
        box-shadow: 0 18px 0 #c9b6b6, 0 30px 50px rgba(0,0,0,.25); overflow: hidden; }
      #cal .page { position: absolute; inset: 0; opacity: 0; }
      #cal .mon { height: 170px; background: #e8232f; color: #fff; font-size: 74px; line-height: 170px; text-align: center; }
      #cal .day { text-align: center; font-size: 360px; line-height: 450px; color: #111; letter-spacing: -10px; }
      #cal .year { position: absolute; left: 0; right: 0; top: 1040px; text-align: center; font-size: 96px; color: #e8232f; opacity: 0; }
      /* OUT! card */
      .card { z-index: 10; }
      .card .sky { position: absolute; inset: 0; background: linear-gradient(#5fb8ff, #bfe6ff 60%, #e8f6ff); }
      .hexes { position: absolute; left: 0; top: 0; }
      #outc .logo { position: absolute; left: 0; right: 0; top: 200px; text-align: center; font-size: 250px; color: #fff;
        transform: rotate(-4deg);
        text-shadow: 0 3px 0 #c9d8e6, 0 6px 0 #9fb4c4, 0 9px 0 #7f97ab, 0 12px 0 #5f7a92, 0 15px 0 #45607a, 0 18px 0 #2d4863,
          0 22px 0 #1b3a6b, 0 30px 30px rgba(0,0,0,.35); }
      #ostage { position: absolute; inset: 0; transform-origin: 540px 900px; }
      #ostage .tile { transform-box: fill-box; transform-origin: 50% 50%; }
      .p3 { position: absolute; width: 66px; height: 100px; border-radius: 30px 30px 20px 20px; border: 6px solid #1b1b1b;
        box-shadow: inset 0 -12px 0 rgba(0,0,0,.18); transform-origin: 50% 100%; }
      .p3 i { position: absolute; left: 12px; top: 22px; width: 30px; height: 12px;
        background: radial-gradient(circle at 5px 6px, #111 4px, transparent 5px), radial-gradient(circle at 25px 6px, #111 4px, transparent 5px); }
      .shd { position: absolute; width: 80px; height: 24px; border-radius: 50%; background: rgba(0,0,0,.22); }
      .burst { position: absolute; width: 180px; height: 180px; border-radius: 50%; opacity: 0; z-index: 2000;
        background: radial-gradient(circle, #fff 0 22%, #ffe14d 23% 40%, rgba(255,120,40,.7) 41% 58%, transparent 60%); }
      #crown { position: absolute; z-index: 3000; width: 110px; height: 80px; background: #ffd23f; opacity: 0;
        clip-path: polygon(0 100%, 0 20%, 25% 55%, 50% 0, 75% 55%, 100% 20%, 100% 100%); }
      /* powers */
      #pow { z-index: 12; }
      #pow .dim { position: absolute; inset: 0; background: rgba(10,20,40,.55); }
      .pcard { position: absolute; top: 560px; width: 420px; height: 560px; border-radius: 40px; border: 10px solid #fff;
        box-shadow: 0 16px 0 rgba(0,0,0,.35); text-align: center; color: #fff; }
      #pc1 { left: 60px; background: linear-gradient(#ff9a1f, #ff4d1f); transform: rotate(-4deg); }
      #pc2 { right: 60px; background: linear-gradient(#5fd6ff, #1f7bff); transform: rotate(4deg); }
      .pcard svg { position: absolute; left: 70px; top: 50px; }
      .pcard .pn { position: absolute; left: 0; right: 0; top: 360px; font-size: 64px; line-height: 1.0;
        text-shadow: 0 5px 0 rgba(0,0,0,.35); }
      #vs { position: absolute; left: 440px; top: 760px; width: 200px; height: 200px; border-radius: 50%; background: #111;
        border: 10px solid #fff; color: #ffd23f; font-size: 96px; line-height: 180px; text-align: center; z-index: 2; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{{DUR}}" data-width="1080" data-height="1920">
      <div id="carw">
        <video class="clip" id="aroll" src="media/aroll.mp4" playsinline data-has-audio="true" data-volume="1"
          data-start="0" data-duration="{{VOICE}}" data-track-index="0"></video>
      </div>
      <audio class="clip" id="music" src="media/music.wav" data-start="0" data-duration="{{DUR}}" data-volume="0.15" data-track-index="6"></audio>
      <audio class="clip" id="sfx" src="media/sfx.wav" data-start="0" data-duration="{{DUR}}" data-volume="0.35" data-track-index="7"></audio>
{{BROLL}}
      <div class="clip full" id="cal" data-start="{{CAL_A}}" data-duration="{{CAL_D}}" data-track-index="2">
        <div class="head">FECHA LÍMITE</div>
        <div class="sheet">{{PAGES}}</div>
        <div class="year" id="cyear">2027</div>
      </div>
      <div class="clip full card" id="outc" data-start="{{OUT_A}}" data-duration="{{OUT_D}}" data-track-index="2">
        <div class="sky"></div>
        <div id="ostage">{{OHEX}}{{OPLAYERS}}<div id="crown" style="{{CROWN}}"></div></div>
        <div class="logo" id="ologo">OUT!</div>
      </div>
      <div class="clip full" id="pow" data-start="{{POW_A}}" data-duration="{{POW_D}}" data-track-index="3">
        <div class="dim"></div>
        <div class="pcard" id="pc1">
          <svg width="260" height="260" viewBox="0 0 260 260"><polygon fill="#fff36b" stroke="#fff" stroke-width="8"
            points="130,6 156,86 236,52 184,120 254,160 170,166 186,250 130,190 74,250 90,166 6,160 76,120 24,52 104,86" /></svg>
          <div class="pn">MEGA<br />EMPUJÓN</div>
        </div>
        <div class="pcard" id="pc2">
          <svg width="260" height="260" viewBox="0 0 260 260"><g stroke="#fff" stroke-width="22" stroke-linecap="round">
            <line x1="130" y1="16" x2="130" y2="244" /><line x1="31" y1="73" x2="229" y2="187" /><line x1="31" y1="187" x2="229" y2="73" /></g>
            <circle cx="130" cy="130" r="26" fill="#fff" /></svg>
          <div class="pn">CONGELAR</div>
        </div>
        <div id="vs">VS</div>
      </div>
      <div class="clip full" id="replaybg" data-start="{{REPLAY_A}}" data-duration="{{REPLAY_D}}" data-track-index="11"></div>
      <div class="clip full" id="replayc" data-start="{{REPLAY_A}}" data-duration="{{REPLAY_D}}" data-track-index="3"><div class="rlab"><i></i>REPETICIÓN</div></div>
      <div class="clip" id="badge" data-start="{{BADGE_A}}" data-duration="{{BADGE_D}}" data-track-index="10">DÍA 01 · <span>$0</span> / $1.000</div>
{{TOPS}}
      <div id="caps" class="clip" data-start="0" data-duration="{{VOICE}}" data-track-index="5" data-track-kind="captions">
{{CAPS}}
      </div>
    </div>
    <script>
      const tl = gsap.timeline({ paused: true });
      {{ZOOMJS}}
      // over the $20 bill the captions drop below it so the bill stays visible
      tl.set("#caps", { y: 200 }, 0.95);
      tl.set("#caps", { y: 0 }, @6 + 0.5);
      // "no sé programar": fast punch-in on his face
      tl.fromTo("#carw", { scale: 1.0 }, { scale: 1.22, duration: 0.18, ease: "power3.out", immediateRender: false }, {{NOSE}});
      // b-roll: slow push-in so nothing sits still
      document.querySelectorAll(".br").forEach((el) => {
        const v = el.querySelector("video");
        const a = +v.dataset.start, d = +v.dataset.duration;
        tl.fromTo(el, { scale: 1.0 }, { scale: 1.06, duration: d, ease: "none" }, a);
      });
      // frame 0: the launch shakes the frame
      tl.fromTo("#b_hookw", { x: 0, y: 0 }, { x: 14, y: -10, duration: 0.05, yoyo: true, repeat: 3, ease: "power1.inOut", immediateRender: false }, {{PUM_HOOK}});
      // top texts pop in and out
      document.querySelectorAll(".top").forEach((el) => {
        const a = +el.dataset.start, d = +el.dataset.duration;
        if (a === 0) tl.set(el, { opacity: 1 }, 0);  // the mission is on screen from frame 0
        else tl.fromTo(el, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.2, ease: "back.out(2)" }, a);
        tl.to(el, { opacity: 0, duration: 0.12 }, a + d - 0.12);
      });
      // $20 → $1.000 from frame 0: $20 pulses on "20", $1.000 on "mil"
      tl.fromTo("#tm_20", { scale: 1 }, { scale: 1.25, duration: 0.12, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, @2);
      tl.fromTo("#tm_k", { scale: 1 }, { scale: 1.25, duration: 0.15, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, @11);
      // series counter, small, while nothing else is on top
      tl.fromTo("#badge", { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.2, ease: "back.out(2)" }, {{BADGE_A}});
      tl.to("#badge", { opacity: 0, duration: 0.15 }, {{BADGE_B}} - 0.15);
      // the push that works: slow close replay
      tl.fromTo("#b_replayw video", { scale: 1.0 }, { scale: 1.15, duration: {{REPLAY_D}}, ease: "none" }, {{REPLAY_A}});
      // calendar flips to the deadline, lands on "31"
      const CA = {{CAL_A}}, CN = document.querySelectorAll("#cal .page").length;
      tl.from("#cal .sheet", { y: 700, rotation: -8, duration: 0.25, ease: "back.out(1.4)" }, CA);
      document.querySelectorAll("#cal .page").forEach((p, i) => {
        const t = CA + 0.1 + i * ((@18 - CA - 0.1) / (CN - 1));
        tl.set(p, { opacity: 1 }, t);
        if (i < CN - 1) tl.set(p, { opacity: 0 }, CA + 0.1 + (i + 1) * ((@18 - CA - 0.1) / (CN - 1)));
      });
      tl.fromTo("#cal .sheet", { scale: 1 }, { scale: 1.1, duration: 0.12, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, @18);
      tl.fromTo("#cyear", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.2, ease: "back.out(2)" }, @18 + 0.25);
      // OUT! card: tiles land, logo slams on "videojuego", players pushed off, the last one is crowned
      const OA = {{OUT_A}};
      tl.from("#outc .sky", { opacity: 0, duration: 0.15 }, OA);
      tl.fromTo("#ostage", { scale: 1 }, { scale: 1.1, duration: {{OUT_D}}, ease: "none" }, OA);
      {{OUTJS}}
      tl.fromTo("#ologo", { scale: 3.2, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.2, ease: "power3.in" }, @36 - 0.2);
      tl.fromTo("#outc", { y: 22 }, { y: 0, duration: 0.25, ease: "elastic.out(1, 0.3)", immediateRender: false }, @36);
      tl.to("#ologo", { opacity: 0, scale: 0.7, duration: 0.15 }, @39 - 0.2);
      // NO FUNCIONA, then the attempt counter: one number per clip, #5 is the one that works
      const MT = {{MONT}};
      tl.fromTo("#t_fail", { x: -16 }, { x: 0, duration: 0.3, ease: "elastic.out(1, 0.25)", immediateRender: false }, @51 + 0.2);
      tl.set("#tf_i1, #tf_i2, #tf_i3, #tf_i4, #tf_i5", { opacity: 0 }, 0);
      tl.set("#tf_no", { opacity: 0 }, MT[0]);
      MT.forEach((t, i) => {
        tl.set("#tf_i" + (i + 1), { opacity: 1 }, t);
        if (i < 4) tl.set("#tf_i" + (i + 1), { opacity: 0 }, MT[i + 1]);
        tl.fromTo("#tf_i" + (i + 1), { scale: 1.3 }, { scale: 1, duration: 0.15, ease: "power2.out", immediateRender: false }, t);
      });
      // the push that works shakes the frame
      tl.fromTo("#b_winw", { x: 0, y: 0 }, { x: 16, y: -12, duration: 0.05, yoyo: true, repeat: 3, ease: "power1.inOut", immediateRender: false }, {{PUM_WIN}});
      // powers: two cards and VS
      const PA = {{POW_A}};
      tl.from("#pow .dim", { opacity: 0, duration: 0.15 }, PA);
      tl.from("#pc1", { x: -700, rotation: -30, duration: 0.3, ease: "back.out(1.4)" }, PA + 0.02);
      tl.from("#pc2", { x: 700, rotation: 30, duration: 0.3, ease: "back.out(1.4)" }, @80);
      tl.from("#vs", { scale: 0, duration: 0.25, ease: "back.out(3)" }, @81);
      tl.fromTo("#pc1, #pc2", { y: 0 }, { y: -14, duration: 0.25, yoyo: true, repeat: 1, ease: "power1.inOut", immediateRender: false }, @85);
      // captions
      function cap(sel, a, b, words) {
        tl.set(sel, { visibility: "visible", opacity: 1 }, a);
        tl.fromTo(sel, { scale: 0.85 }, { scale: 1, duration: 0.12, ease: "back.out(3)" }, a);
        words.forEach(([i, t]) => tl.set("#w" + i, { className: "w on" }, t));
        tl.to(sel, { opacity: 0, duration: 0.08 }, b - 0.08);
        tl.set(sel, { opacity: 0, visibility: "hidden" }, b);
      }
      {{CAPJS}}
      tl.set({}, {}, {{DUR}});
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""

if __name__ == "__main__":
    main()
