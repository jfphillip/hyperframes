#!/usr/bin/env python3
"""Build index.html for OUT! Día 2 from words.json and the edit plan below.

    python3 sfx.py && python3 build.py

media/aroll.mp4 is the voice cut (car take with the pauses removed), made in ffmpeg. This
composition puts the screen clips, the island card, the OUT! card, the attempt counter, the
captions and the sound effects on top. Every event is tied to a spoken word with W(i).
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
TAIL = 0.0  # Pipe: the video ends with his voice
DUR = round(VOICE + TAIL, 3)

# play clip: Codex launches (¡PUM!) at 11.0 s of d02_play.mp4; "Volví. Y estoy MUY enojado" from 16.3 s
PUM = 11.0


def W(i):
    """Start of word i on the aroll timeline."""
    return WORDS[i]["start"]


PLAY_A = W(107) - 0.05  # "lo hizo perfectamente"
# B-roll over the car: (id, src, start, end, media_start, object-position)
BROLL = [
    ("b_codigo", "d02_codigo.mp4", W(46) - 0.05, W(56) - 0.05, 12.0, "center"),  # "yo no sé programar… lo escribe Claude"
    ("b_prompt", "d02_prompt.mp4", W(69) - 0.05, W(86) - 0.05, 45.0, "center"),  # the request
    ("b_codex", "d02_codigo.mp4", W(86) - 0.05, W(96) - 0.05, 18.5, "center"),  # "créame un muñeco de pruebas" (local codex)
    ("b_walk", "d02_walk.mp4", 0.0, W(14) - 0.05, 0, "center"),  # opening: the character walks up to Codex (stops before the first push)
    ("b_intento1", "d02_intento1.mp4", W(96) - 0.05, W(102) - 0.05, 5.8, "center"),  # attempt 1: falls, no island
    ("b_studio", "d02_studio_codigo.mp4", W(102) - 0.05, W(107) - 0.05, 0.3, "center"),  # "y después de varios intentos"
    ("b_play", "d02_play.mp4", PLAY_A, VOICE, round(PUM - (W(115) - PLAY_A), 2), "center"),  # works; flies on "volando"
]
TITLE = (0.0, W(14) - 0.05)
ISLE = (W(23) - 0.05, W(37) - 0.05)  # "faltan 23 días… todavía no tengo la mecánica de empujar"
OUTC = (W(56) - 0.05, W(69) - 0.05)  # "y en mi juego OUT! gana el último…"
ZOOM = [(c[1], 1.12 if k % 2 else 1.0) for k, c in enumerate(CUTS)]


def groups(words, max_words=4, gap=0.3):
    out, cur = [], []
    for i, w in enumerate(words):
        if cur and (cur[-1]["text"][-1] in ".,!?" or len(cur) >= max_words or w["start"] - cur[-1]["end"] > gap):
            out.append(cur)
            cur = []
        cur.append({**w, "i": i})
    if cur:
        out.append(cur)
    return out


def island():
    hexes = []
    for q in range(-2, 3):
        for r in range(-2, 3):
            if abs(q + r) <= 2:
                hexes.append((q, r, 540 + 150 * q * 0.75 * 1.155, 900 + 150 * (r + q / 2)))
    return hexes


def hex_svg(hexes):
    """One SVG for the whole island (polygons, not clip-path divs: many clip-paths make the capture go black)."""
    polys = []
    for n, (_, _, x, y) in enumerate(hexes):
        pts = " ".join(f"{x + dx:.0f},{y + dy:.0f}" for dx, dy in [(-37.5, -65), (37.5, -65), (75, 0), (37.5, 65), (-37.5, 65), (-75, 0)])
        polys.append(f'<polygon points="{pts}" fill="{"#f2fbff" if n % 2 else "#8fe3ff"}" />')
    return f'<svg class="hexes" width="1080" height="1920" viewBox="0 0 1080 1920">{"".join(polys)}</svg>'


OUT_T0 = OUTC[0] + 0.5  # first push, right after the logo lands
OUT_STEP = 0.18  # one player out every 0.18 s
OUT_ORDER = [(1, -1), (6, 1), (3, -1), (0, 1), (5, -1), (2, 1), (7, -1)]  # (player, direction it flies)


def island25():
    """OUT! card island in 2.5D: squashed hex tops with a darker side, drawn back to front.

    Returns the SVG, the tile centres and the order index of each tile (one <g> per tile so it can fall).
    """
    s, k, depth = 102, 0.6, 44
    h = s * math.sqrt(3) / 2
    tiles = []
    for q in range(-2, 3):
        for r in range(-2, 3):
            if abs(q + r) <= 2:
                x = 540 + s * 1.5 * q
                y = 880 + (s * math.sqrt(3) * (r + q / 2)) * k
                tiles.append((q, r, x, y))
    tiles.sort(key=lambda t: (t[3], t[2]))
    d = 0.93  # gap between tiles
    top = [(s * d, 0), (s * d / 2, h * d * k), (-s * d / 2, h * d * k), (-s * d, 0), (-s * d / 2, -h * d * k), (s * d / 2, -h * d * k)]
    side = top[:4] + [(-s * d, depth), (-s * d / 2, h * d * k + depth), (s * d / 2, h * d * k + depth), (s * d, depth)]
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
    svg = f'<svg class="hexes" width="1080" height="1920" viewBox="0 0 1080 1920">{"".join(gs)}</svg>'
    return svg, tiles


def main():
    gs = [g for g in groups(WORDS) if g[-1]["end"] > TITLE[1]]
    cap_html, cap_js = [], []
    for k, g in enumerate(gs):
        a = max(g[0]["start"] - 0.05, TITLE[1] + 0.05) if k == 0 else g[0]["start"] - 0.05
        nxt = gs[k + 1][0]["start"] - 0.05 if k + 1 < len(gs) else VOICE - 0.05
        b = min(max(g[-1]["end"] + 0.25, a + 0.5), nxt)
        spans = "".join(f'<span class="w" id="w{w["i"]}">{html.escape(w["text"].upper().rstrip(".,"))}</span> ' for w in g)
        cap_html.append(f'<div class="cg" id="cg{k}">{spans.strip()}</div>')
        cap_js.append(f'cap("#cg{k}",{a:.2f},{b:.2f},[{",".join(f"[{w["i"]},{w["start"]:.2f}]" for w in g)}]);')

    broll = "\n".join(
        f'<div class="br" id="{i}w"><video class="clip" id="{i}" src="media/{s}" muted playsinline '
        f'data-start="{a:.2f}" data-duration="{b - a:.2f}" data-media-start="{m}" data-track-index="1" '
        f'style="object-position:{p}"></video></div>'
        for i, s, a, b, m, p in BROLL
    )
    zoom_js = "".join(f'tl.set("#carw",{{scale:{s}}},{t});' for t, s in ZOOM)

    hexes = island()
    hex_html = hex_svg(hexes)
    colors = ["#ff4d4d", "#ffb020", "#ffe14d", "#4dd36b", "#38c6ff", "#5d7bff", "#c45dff", "#ff6fc8"]
    seats = [0, 2, 5, 7, 11, 13, 16, 18]
    players = "".join(
        f'<div class="pl" style="left:{hexes[s][2] - 34:.0f}px;top:{hexes[s][3] - 80:.0f}px;background:{c}"></div>' for s, c in zip(seats, colors)
    )
    # OUT! card in 2.5D: 8 players, 7 pushed off fast (tile turns red and falls), the one in the centre wins
    ohex, otiles = island25()
    centre = next(n for n, t in enumerate(otiles) if t[0] == 0 and t[1] == 0)
    ring = {(-2, 0), (2, -2), (0, -2), (-1, 2), (2, 0), (-2, 2), (1, 1)}
    oseats = [n for n, t in enumerate(otiles) if (t[0], t[1]) in ring]
    oseats = oseats[:4] + [centre] + oseats[4:]  # player 4 (centre) wins
    oplayers = "".join(
        f'<div class="shd" id="os{k}" style="left:{otiles[n][2] - 40:.0f}px;top:{otiles[n][3] - 14:.0f}px"></div>'
        f'<div class="p3" id="op{k}" style="left:{otiles[n][2] - 33:.0f}px;top:{otiles[n][3] - 96:.0f}px;z-index:{int(otiles[n][3])};'
        f'background:linear-gradient(90deg,{c} 0%,{c} 55%,rgba(0,0,0,.28) 100%),{c}"><i></i></div>'
        f'<div class="burst" id="ob{k}" style="left:{otiles[n][2] - 90:.0f}px;top:{otiles[n][3] - 140:.0f}px"></div>'
        for k, (n, c) in enumerate(zip(oseats, colors))
    )
    tile_of = {k: n for k, n in enumerate(oseats)}
    ring_order = sorted(range(len(otiles)), key=lambda n: math.hypot(otiles[n][2] - 540, (otiles[n][3] - 880) / 0.6))
    out_js = [f'tl.from("#h{n}", {{ y: -520, opacity: 0, duration: 0.32, ease: "back.out(1.4)" }}, OA + {0.02 + i * 0.016:.3f});' for i, n in enumerate(ring_order)]
    out_js.append('tl.from("#outc .p3, #outc .shd", { y: -420, opacity: 0, duration: 0.28, ease: "back.out(1.6)", stagger: 0.02 }, OA + 0.2);')
    for i, (k, dx) in enumerate(OUT_ORDER):
        t = OUT_T0 + i * OUT_STEP
        n = tile_of[k]
        out_js += [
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
    out_js.append(f'tl.to("#h{cn} .hot", {{ fill: "#ffd23f", opacity: 0.9, duration: 0.15 }}, @62);')

    page = TEMPLATE
    for key, val in {
        "{{DUR}}": f"{DUR}",
        "{{VOICE}}": f"{VOICE}",
        "{{TAIL}}": f"{TAIL}",
        "{{BROLL}}": broll,
        "{{CAPS}}": "\n".join(cap_html),
        "{{CAPJS}}": "\n".join(cap_js),
        "{{ZOOMJS}}": zoom_js,
        "{{HEX}}": hex_html,
        "{{PLAYERS}}": players,
        "{{OHEX}}": ohex,
        "{{OPLAYERS}}": oplayers,
        "{{OUTJS}}": "\n      ".join(out_js),
        "{{CROWN}}": f"left:{otiles[tile_of[4]][2] - 55:.0f}px;top:{otiles[tile_of[4]][3] - 200:.0f}px",
        "{{TITLE_D}}": f"{TITLE[1]:.2f}",
        "{{ISLE_A}}": f"{ISLE[0]:.2f}",
        "{{ISLE_D}}": f"{ISLE[1] - ISLE[0]:.2f}",
        "{{OUT_A}}": f"{OUTC[0]:.2f}",
        "{{OUT_D}}": f"{OUTC[1] - OUTC[0]:.2f}",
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
    <!-- OUT! Día 2 (TikTok). Generated by build.py: edit build.py, not this file. -->
    <script src="lib/gsap.min.js"></script>
    <style>
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: #111; }
      #root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #111; font-family: "Archivo Black", sans-serif; }
      .full { position: absolute; inset: 0; width: 1080px; height: 1920px; }
      #carw { position: absolute; inset: 0; transform-origin: 540px 700px; }
      #carw video, .br video { width: 1080px; height: 1920px; object-fit: cover; display: block; }
      .br { position: absolute; inset: 0; z-index: 2; }
      #isle1 { transform-origin: 540px 900px; }
      #att { position: absolute; left: 0; right: 0; top: 150px; opacity: 0; z-index: 21; text-align: center; }
      #att .box { display: inline-block; padding: 12px 34px; border-radius: 22px; background: #ffd23f; color: #111;
        font-size: 56px; box-shadow: 0 8px 0 rgba(0,0,0,.4); }
      #att .n { display: inline-block; min-width: 40px; }
      #att .ok, #att .no { display: none; margin-left: 14px; }
      #att .ok { color: #0c8a2a; }
      #att .no { color: #d62020; }
      #ask { position: absolute; left: 0; right: 0; top: 150px; z-index: 21; text-align: center; opacity: 0; }
      #ask span { display: inline-block; padding: 18px 36px; border-radius: 26px; background: #fff; color: #111; font-size: 64px;
        box-shadow: 0 12px 0 rgba(0,0,0,.35); }
      /* captions: one group visible at a time, ~650 px from the bottom */
      #caps { position: absolute; left: 0; right: 0; top: 1200px; height: 220px; z-index: 30; }
      .cg { position: absolute; left: 70px; right: 70px; top: 0; text-align: center; font-size: 80px; line-height: 1.05;
        color: #fff; opacity: 0; visibility: hidden;
        text-shadow: 0 0 6px #000, 0 4px 0 #000, 0 -3px 0 #000, 3px 0 0 #000, -3px 0 0 #000, 0 8px 18px rgba(0,0,0,.6); }
      .cg .w { display: inline-block; }
      .cg .w.on { color: #ffd23f; }
      /* title */
      #title { position: absolute; left: 0; right: 0; top: 1040px; z-index: 25; text-align: center; color: #fff;
        text-shadow: 0 6px 0 #000, 0 0 10px #000; }
      #title .d { font-size: 190px; line-height: .95; color: #ffd23f; }
      #title .l { font-size: 64px; line-height: 1.1; padding: 0 60px; }
      #title .m { color: #7dff8a; }
      /* island cards */
      .card { z-index: 10; }
      .card .sky { position: absolute; inset: 0; background: linear-gradient(#5fb8ff, #bfe6ff 60%, #e8f6ff); }
      .isle { position: absolute; inset: 0; }
      .hexes { position: absolute; left: 0; top: 0; }
      .pl { position: absolute; width: 68px; height: 96px; border-radius: 22px; border: 6px solid #1b1b1b; }
      #days { position: absolute; left: 0; right: 0; top: 380px; text-align: center; opacity: 0; }
      #days span { display: inline-block; padding: 20px 40px; border-radius: 28px; background: #fff; color: #111; font-size: 76px;
        box-shadow: 0 12px 0 rgba(0,0,0,.3); }
      #btn { position: absolute; left: 330px; width: 420px; top: 1500px; height: 130px; border-radius: 30px; background: #8a8a8a;
        border: 8px solid #3a3a3a; color: #e6e6e6; font-size: 76px; text-align: center; line-height: 112px; opacity: 0; }
      #btnx { position: absolute; left: 300px; top: 1555px; width: 480px; height: 22px; background: #ff3b3b; border-radius: 11px;
        transform-origin: 0 50%; }
      #outc .logo { position: absolute; left: 0; right: 0; top: 240px; text-align: center; font-size: 250px; color: #fff;
        transform: rotate(-4deg);
        text-shadow: 0 3px 0 #c9d8e6, 0 6px 0 #9fb4c4, 0 9px 0 #7f97ab, 0 12px 0 #5f7a92, 0 15px 0 #45607a, 0 18px 0 #2d4863,
          0 22px 0 #1b3a6b, 0 30px 30px rgba(0,0,0,.35); }
      #ostage { position: absolute; inset: 0; transform-origin: 540px 880px; }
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
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{{DUR}}" data-width="1080" data-height="1920">
      <div id="carw">
        <video class="clip" id="aroll" src="media/aroll.mp4" playsinline data-has-audio="true" data-volume="1"
          data-start="0" data-duration="{{VOICE}}" data-track-index="0"></video>
      </div>
      <audio class="clip" id="sfx" src="media/sfx.wav" data-start="0" data-duration="{{DUR}}" data-volume="0.35" data-track-index="7"></audio>
{{BROLL}}
      <div class="clip full card" id="islec" data-start="{{ISLE_A}}" data-duration="{{ISLE_D}}" data-track-index="2">
        <div class="sky"></div>
        <div class="isle" id="isle1">{{HEX}}{{PLAYERS}}</div>
        <div id="days"><span>FALTAN 23 DÍAS</span></div>
        <div id="btn">EMPUJAR</div>
        <div id="btnx"></div>
      </div>
      <div class="clip full card" id="outc" data-start="{{OUT_A}}" data-duration="{{OUT_D}}" data-track-index="2">
        <div class="sky"></div>
        <div id="ostage">{{OHEX}}{{OPLAYERS}}<div id="crown" style="{{CROWN}}"></div></div>
        <div class="logo" id="ologo">OUT!</div>
      </div>
      <div class="clip" id="title" data-start="0.1" data-duration="{{TITLE_D}}" data-track-index="6">
        <div class="d" id="t1">DÍA 2</div>
        <div class="l" id="t2">CREANDO UN JUEGO EN ROBLOX CON IA</div>
        <div class="l m" id="t3">HASTA GANAR $1.000</div>
      </div>
      <div class="clip" id="ask" data-start="0" data-duration="{{DUR}}" data-track-index="8"><span>¿CUÁNTOS INTENTOS?</span></div>
      <div class="clip" id="att" data-start="0" data-duration="{{VOICE}}" data-track-index="9">
        <div class="box">INTENTO <span class="n" id="an">0</span><span class="no" id="ano">✗</span><span class="ok" id="aok">✓</span></div>
      </div>
      <div id="caps" class="clip" data-start="0" data-duration="{{VOICE}}" data-track-index="5" data-track-kind="captions">
{{CAPS}}
      </div>
    </div>
    <script>
      const tl = gsap.timeline({ paused: true });
      // car punch-ins at the jump cuts
      {{ZOOMJS}}
      // title over the first frame (Codex standing, nobody pushed yet)
      tl.from("#t1", { scale: 0.4, opacity: 0, duration: 0.35, ease: "back.out(2)" }, 0.12);
      tl.from("#t2", { y: 40, opacity: 0, duration: 0.3, ease: "power2.out" }, 0.5);
      tl.from("#t3", { y: 40, opacity: 0, duration: 0.3, ease: "power2.out" }, 0.5);
      tl.to("#title > div", { opacity: 0, duration: 0.15 }, {{TITLE_D}} - 0.2);
      // the question: on screen from frame 0, back when he asks it, 3 s or more each time
      tl.set("#ask", { opacity: 1 }, 0);
      tl.to("#ask", { opacity: 0, duration: 0.15 }, @14 - 0.2);
      tl.fromTo("#ask", { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)", immediateRender: false }, @37);
      tl.to("#ask", { opacity: 0, duration: 0.15 }, @37 + 3.15);  // on screen 3 s or more
      // b-roll: slow push-in so screen footage never sits still
      document.querySelectorAll(".br").forEach((el) => {
        const v = el.querySelector("video");
        const a = +v.dataset.start, d = +v.dataset.duration;
        tl.fromTo(el, { scale: 1.0 }, { scale: 1.06, duration: d, ease: "none" }, a);
      });
      // island card: 8 players, nobody can push yet
      const IA = {{ISLE_A}};
      tl.from("#islec .sky", { opacity: 0, duration: 0.2 }, IA);
      tl.from("#isle1", { y: 500, opacity: 0, duration: 0.5, ease: "power3.out" }, IA + 0.05);
      // slow camera push so the island never sits still while he talks
      tl.fromTo("#isle1", { scale: 1 }, { scale: 1.1, duration: @37 - IA - 0.6, ease: "none", immediateRender: false }, IA + 0.55);
      tl.fromTo("#days", { opacity: 0, y: -60 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }, @24);
      tl.fromTo("#btn", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }, IA + 0.6);
      tl.fromTo("#btnx", { scaleX: 0 }, { scaleX: 1, duration: 0.25, ease: "power2.out" }, @36);
      // OUT! card: logo, players pushed off, the last one is crowned
      const OA = {{OUT_A}};
      tl.from("#outc .sky", { opacity: 0, duration: 0.2 }, OA);
      tl.fromTo("#ostage", { scale: 1 }, { scale: 1.08, duration: {{OUT_D}}, ease: "none" }, OA);
      {{OUTJS}}
      // logo slams in and shakes the camera
      tl.fromTo("#ologo", { scale: 3.2, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.2, ease: "power3.in" }, OA + 0.1);
      tl.fromTo("#outc", { y: 22 }, { y: 0, duration: 0.25, ease: "elastic.out(1, 0.3)", immediateRender: false }, OA + 0.3);
      // the last one standing: grows, then the crown drops
      tl.fromTo("#op4", { scale: 1 }, { scale: 1.45, duration: 0.35, ease: "back.out(3)", immediateRender: false }, @62);
      tl.fromTo("#crown", { opacity: 0, y: -260 }, { opacity: 1, y: -40, duration: 0.45, ease: "bounce.out", immediateRender: false }, @66);
      // attempt counter, only from the first attempt: 1 ✗ → 2, 3, 4 → 5 ✓
      tl.set("#att", { opacity: 1 }, @96);
      const bump = (t) => tl.fromTo("#att .box", { scale: 1.3 }, { scale: 1, duration: 0.2, ease: "back.out(3)" }, t);
      [[1, @96], [2, @103], [3, @105], [4, @106], [5, @107]].forEach(([n, t]) => { tl.set("#an", { textContent: String(n) }, t); bump(t); });
      tl.set("#ano", { display: "inline" }, @99);
      tl.set("#ano", { display: "none" }, @103);
      tl.set("#aok", { display: "inline" }, @107);
      tl.to("#att .box", { backgroundColor: "#7dff8a", duration: 0.15 }, @107);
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
