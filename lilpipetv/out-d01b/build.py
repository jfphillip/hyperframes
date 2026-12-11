#!/usr/bin/env python3
"""Build index.html for OUT! Día 1, versión 2 (gancho primero) from words.json and the edit plan below.

    python3 sfx.py && python3 build.py

media/aroll.mp4 is the voice cut (the new take, last version of each line, pauses removed), made in
ffmpeg from the iPhone HDR file converted to SDR with a tone map (no color filters). The screen clips
are the Day 1 recordings. Every event is tied to a spoken word with W(i).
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
TAIL = 0.0  # the video ends with his voice
DUR = round(VOICE + TAIL, 3)



def W(i):
    """Start of word i on the aroll timeline."""
    return WORDS[i]["start"]


# B-roll over the take: (id, src, start, end, media_start, object-position)
BROLL = [
    ("b_studio", "studio_vacio.mp4", 0.0, W(24) - 0.05, 0.0, "center"),  # hook: Roblox Studio, nothing made yet
    ("b_claude", "pantalla_celular.mp4", W(32) - 0.05, W(38) - 0.05, 14.0, "center"),  # "la IA se llama Claude"
    ("b_studio2", "studio_vacio.mp4", W(63) - 0.05, W(72) - 0.05, 6.0, "center"),  # "abrí Roblox Studio por primera vez"
    ("b_pedido", "pantalla_celular.mp4", W(72) - 0.05, W(84) - 0.05, 45.5, "center 6%"),  # the request being typed
    ("b_codigo", "codigo.mp4", W(84) - 0.05, W(87) - 0.05, 0.0, "center"),  # "le di Play…" and the pause
    ("b_reaccion", "reaccion.mp4", W(87) - 0.05, W(89) - 0.05, round(1.4 - (W(88) - W(87) + 0.05), 2), "center 30%"),  # mouth opens on "funcionó"
    ("b_plataforma", "plataforma.mp4", W(89) - 0.05, VOICE, 0.0, "center"),  # "no es mucho… en toda mi vida"
]
HOOK = (0.0, W(16) - 0.05)  # "LE PAGUÉ $20 A UNA IA" on top, 5 s
OUTC = (W(38) - 0.05, W(52) - 0.05)  # "y el juego se llama OUT!, sale el 2 de enero y antes del"
MONEY = (W(52) - 0.05, W(63) - 0.05)  # "31 de marzo tengo que generar mil dólares con este juego"
ZOOM = [(c[1], 1.08 if k % 2 else 1.0) for k, c in enumerate(CUTS)]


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


OUT_T0 = OUTC[0] + 0.6  # first push, right after the logo lands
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
    gs = groups(WORDS)
    cap_html, cap_js = [], []
    for k, g in enumerate(gs):
        a = max(g[0]["start"] - 0.05, 0.0)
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

    colors = ["#ff4d4d", "#ffb020", "#ffe14d", "#4dd36b", "#38c6ff", "#5d7bff", "#c45dff", "#ff6fc8"]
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
    win = OUT_T0 + len(OUT_ORDER) * OUT_STEP + 0.1
    out_js.append(f'tl.to("#h{cn} .hot", {{ fill: "#ffd23f", opacity: 0.9, duration: 0.15 }}, {win:.2f});')
    out_js.append(f'tl.fromTo("#op4", {{ scale: 1 }}, {{ scale: 1.45, duration: 0.35, ease: "back.out(3)", immediateRender: false }}, {win:.2f});')
    out_js.append(f'tl.fromTo("#crown", {{ opacity: 0, y: -260 }}, {{ opacity: 1, y: -40, duration: 0.45, ease: "bounce.out", immediateRender: false }}, {win + 0.4:.2f});')

    coins = "".join(f'<div class="coin" style="left:{60 + (k * 137) % 900}px;top:0px"></div>' for k in range(12))

    page = TEMPLATE
    for key, val in {
        "{{DUR}}": f"{DUR}",
        "{{VOICE}}": f"{VOICE}",
        "{{TAIL}}": f"{TAIL}",
        "{{BROLL}}": broll,
        "{{CAPS}}": "\n".join(cap_html),
        "{{CAPJS}}": "\n".join(cap_js),
        "{{ZOOMJS}}": zoom_js,
        "{{OHEX}}": ohex,
        "{{OPLAYERS}}": oplayers,
        "{{OUTJS}}": "\n      ".join(out_js),
        "{{COINS}}": coins,
        "{{CROWN}}": f"left:{otiles[tile_of[4]][2] - 55:.0f}px;top:{otiles[tile_of[4]][3] - 200:.0f}px",
        "{{HOOK_D}}": f"{HOOK[1]:.2f}",
        "{{MONEY_A}}": f"{MONEY[0]:.2f}",
        "{{MONEY_D}}": f"{MONEY[1] - MONEY[0]:.2f}",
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
    <!-- OUT! Día 1, versión 2 (TikTok). Generated by build.py: edit build.py, not this file. -->
    <script src="lib/gsap.min.js"></script>
    <style>
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: #111; }
      #root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #111; font-family: "Archivo Black", sans-serif; }
      .full { position: absolute; inset: 0; width: 1080px; height: 1920px; }
      #carw { position: absolute; inset: 0; transform-origin: 540px 700px; }
      #carw video, .br video { width: 1080px; height: 1920px; object-fit: cover; display: block; }
      .br { position: absolute; inset: 0; z-index: 2; }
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
      /* island cards */
      .card { z-index: 10; }
      .card .sky { position: absolute; inset: 0; background: linear-gradient(#5fb8ff, #bfe6ff 60%, #e8f6ff); }
      .hexes { position: absolute; left: 0; top: 0; }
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
      /* money card */
      #money .sky { background: linear-gradient(#0b5a2e, #0f7a3d 55%, #169a4c); }
      #mbig { position: absolute; left: 0; right: 0; top: 560px; text-align: center; font-size: 260px; color: #ffd23f;
        transform: rotate(-3deg);
        text-shadow: 0 4px 0 #e0b020, 0 8px 0 #c4951a, 0 12px 0 #a77b14, 0 16px 0 #8a620e, 0 20px 0 #6e4b09, 0 28px 30px rgba(0,0,0,.35); }
      #mdate { position: absolute; left: 0; right: 0; top: 900px; text-align: center; }
      #mdate span { display: inline-block; padding: 18px 36px; border-radius: 26px; background: #fff; color: #111; font-size: 60px;
        box-shadow: 0 12px 0 rgba(0,0,0,.3); }
      .coin { position: absolute; width: 90px; height: 90px; border-radius: 50%; background: #ffd23f; box-shadow: inset -10px -10px 0 #e0b020, inset 8px 8px 0 #fff3a0;
        border: 6px solid #8a620e; }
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
      <div class="clip full card" id="outc" data-start="{{OUT_A}}" data-duration="{{OUT_D}}" data-track-index="2">
        <div class="sky"></div>
        <div id="ostage">{{OHEX}}{{OPLAYERS}}<div id="crown" style="{{CROWN}}"></div></div>
        <div class="logo" id="ologo">OUT!</div>
      </div>
      <div class="clip full card" id="money" data-start="{{MONEY_A}}" data-duration="{{MONEY_D}}" data-track-index="2">
        <div class="sky"></div>
        {{COINS}}
        <div id="mbig">$<span id="mnum">0</span></div>
        <div id="mdate"><span>ANTES DEL 31 DE MARZO</span></div>
      </div>
      <div class="clip" id="ask" data-start="0" data-duration="{{HOOK_D}}" data-track-index="8"><span>LE PAGUÉ $20 A UNA IA</span></div>
      <div id="caps" class="clip" data-start="0" data-duration="{{VOICE}}" data-track-index="5" data-track-kind="captions">
{{CAPS}}
      </div>
    </div>
    <script>
      const tl = gsap.timeline({ paused: true });
      // car punch-ins at the jump cuts
      {{ZOOMJS}}
      // the hook on top from frame 0, 5 s
      tl.fromTo("#ask", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2)" }, 0);
      tl.fromTo("#ask span", { scale: 1 }, { scale: 1.12, duration: 0.12, yoyo: true, repeat: 1, ease: "power2.out" }, @10);
      tl.to("#ask", { opacity: 0, duration: 0.15 }, {{HOOK_D}} - 0.15);
      // b-roll: slow push-in so screen footage never sits still
      document.querySelectorAll(".br").forEach((el) => {
        const v = el.querySelector("video");
        const a = +v.dataset.start, d = +v.dataset.duration;
        tl.fromTo(el, { scale: 1.0 }, { scale: 1.06, duration: d, ease: "none" }, a);
      });
      // OUT! card: logo, players pushed off, the last one is crowned
      const OA = {{OUT_A}};
      tl.from("#outc .sky", { opacity: 0, duration: 0.2 }, OA);
      tl.fromTo("#ostage", { scale: 1 }, { scale: 1.08, duration: {{OUT_D}}, ease: "none" }, OA);
      {{OUTJS}}
      // logo slams in and shakes the camera
      tl.fromTo("#ologo", { scale: 3.2, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.2, ease: "power3.in" }, OA + 0.1);
      tl.fromTo("#outc", { y: 22 }, { y: 0, duration: 0.25, ease: "elastic.out(1, 0.3)", immediateRender: false }, OA + 0.3);
      // while the request is typed on the phone, captions drop onto the keyboard so they don't cover the text
      tl.set("#caps", { y: 150 }, @72 - 0.05);
      tl.set("#caps", { y: 0 }, @84 - 0.05);
      // money card: $0 → $1.000 counting up, coins rain, the deadline under it
      const MA = {{MONEY_A}};
      tl.from("#money .sky", { opacity: 0, duration: 0.15 }, MA);
      tl.fromTo("#mbig", { scale: 0.3, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2)" }, MA + 0.05);
      const cnt = { v: 0 };
      tl.to(cnt, { v: 1000, duration: 1.2, ease: "power2.out", onUpdate: () => {
        const n = Math.round(cnt.v); document.getElementById("mnum").textContent = n >= 1000 ? "1.000" : String(n); } }, MA + 0.1);
      tl.fromTo("#mbig", { scale: 1 }, { scale: 1.12, duration: 0.15, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, MA + 1.3);
      tl.fromTo("#mdate", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.25, ease: "back.out(2)" }, @52);
      document.querySelectorAll("#money .coin").forEach((c, i) => {
        tl.fromTo(c, { y: -300, rotation: 0 }, { y: 2300, rotation: 360 * (i % 2 ? 1 : -1), duration: 1.6, ease: "power1.in" }, MA + 0.1 + i * 0.09);
      });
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
