#!/usr/bin/env python3
"""Build index.html for OUT! Día 2 from words.json and the edit plan below.

    python3 sfx.py && python3 build.py

media/aroll.mp4 is the voice cut (car take with the pauses removed), made in ffmpeg. This
composition puts the screen clips, the island card, the OUT! card, the attempt counter, the
captions and the sound effects on top. Every event is tied to a spoken word with W(i).
"""

import html
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
WORDS = json.loads((HERE / "words.json").read_text(encoding="utf-8"))
CUTS = json.loads((HERE / "cuts.json").read_text(encoding="utf-8"))  # [label, start, end, src_in, src_out] per piece
VOICE = round(CUTS[-1][2], 3)
TAIL = 2.6  # Codex comes back angry + "5 INTENTOS", no voice
DUR = round(VOICE + TAIL, 3)

# play clip: Codex launches (¡PUM!) at 11.0 s of d02_play.mp4; "Volví. Y estoy MUY enojado" from 16.3 s
PUM = 11.0
VOLVI = 16.3


def W(i):
    """Start of word i on the aroll timeline."""
    return WORDS[i]["start"]


PLAY_A = W(107) - 0.05  # "lo hizo perfectamente"
# B-roll over the car: (id, src, start, end, media_start, object-position)
BROLL = [
    ("b_codigo", "d02_codigo.mp4", W(46) - 0.05, W(56) - 0.05, 12.0, "center"),  # "yo no sé programar… lo escribe Claude"
    ("b_prompt", "d02_prompt.mp4", W(69) - 0.05, W(86) - 0.05, 45.0, "center"),  # the request
    ("b_codex", "d02_codigo.mp4", W(86) - 0.05, W(95) - 0.05, 18.5, "center"),  # "créame un muñeco de pruebas" (local codex)
    ("b_intento1", "d02_intento1.mp4", W(96) - 0.05, W(102) - 0.05, 5.8, "center"),  # attempt 1: falls, no island
    ("b_studio", "d02_studio_codigo.mp4", W(102) - 0.05, W(107) - 0.05, 0.3, "center"),  # "y después de varios intentos"
    ("b_play", "d02_play.mp4", PLAY_A, VOICE, round(PUM - (W(115) - PLAY_A), 2), "center"),  # works; flies on "volando"
    ("b_volvi", "d02_play.mp4", VOICE, DUR, VOLVI, "center"),  # tail: Codex comes back angry
]
TITLE = (0.0, W(14) - 0.05)
ISLE = (W(23) - 0.05, W(37) - 0.05)  # "faltan 23 días… todavía no tengo la mecánica de empujar"
OUTC = (W(56) - 0.05, W(69) - 0.05)  # "y en mi juego OUT! gana el último…"
CODEX = (W(95) - 0.05, W(96) - 0.05)  # "Codex": zoom on its name tag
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
    # OUT! card: smaller island, players pushed off one by one, the last one gets the crown
    ohex = hex_svg(hexes)
    oplayers = "".join(
        f'<div class="pl" id="op{k}" style="left:{hexes[s][2] - 34:.0f}px;top:{hexes[s][3] - 80:.0f}px;background:{c}"></div>'
        for k, (s, c) in enumerate(zip(seats, colors))
    )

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
        "{{CROWN}}": f"left:{hexes[seats[4]][2] - 55:.0f}px;top:{hexes[seats[4]][3] - 185:.0f}px",
        "{{TITLE_D}}": f"{TITLE[1]:.2f}",
        "{{ISLE_A}}": f"{ISLE[0]:.2f}",
        "{{ISLE_D}}": f"{ISLE[1] - ISLE[0]:.2f}",
        "{{OUT_A}}": f"{OUTC[0]:.2f}",
        "{{OUT_D}}": f"{OUTC[1] - OUTC[0]:.2f}",
        "{{CODEX_A}}": f"{CODEX[0]:.2f}",
        "{{CODEX_D}}": f"{CODEX[1] - CODEX[0]:.2f}",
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
      #f0, #codex { z-index: 3; overflow: hidden; }
      #f0 img, #codex img { width: 1080px; height: 1920px; object-fit: cover; display: block; }
      #f0 img { transform-origin: 300px 900px; }
      #isle1 { transform-origin: 540px 900px; }
      #codex img { transform-origin: 90px 820px; }
      /* counter and attempt marker, inside the top safe line (108 px) */
      #counter { position: absolute; left: 0; right: 0; top: 130px; z-index: 20; text-align: center; }
      #counter .pill { display: inline-block; padding: 14px 30px; border-radius: 40px; background: rgba(0,0,0,.72);
        color: #fff; font-size: 40px; letter-spacing: 1px; white-space: nowrap; }
      #counter .neg { color: #ff5a5a; }
      #att { position: absolute; left: 0; right: 0; top: 232px; z-index: 21; text-align: center; }
      #att .box { display: inline-block; padding: 12px 34px; border-radius: 22px; background: #ffd23f; color: #111;
        font-size: 56px; box-shadow: 0 8px 0 rgba(0,0,0,.4); }
      #att .n { display: inline-block; min-width: 40px; }
      #att .ok, #att .no { display: none; margin-left: 14px; }
      #att .ok { color: #0c8a2a; }
      #att .no { color: #d62020; }
      #ask { position: absolute; left: 0; right: 0; top: 350px; z-index: 21; text-align: center; opacity: 0; }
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
      #outc .logo { position: absolute; left: 0; right: 0; top: 300px; text-align: center; font-size: 230px; color: #fff;
        text-shadow: 0 10px 0 #1b3a6b, 0 0 30px rgba(0,0,0,.25); }
      #crown { position: absolute; width: 110px; height: 80px; background: #ffd23f;
        clip-path: polygon(0 100%, 0 20%, 25% 55%, 50% 0, 75% 55%, 100% 20%, 100% 100%); }
      /* ending */
      #fin { position: absolute; left: 0; right: 0; top: 1150px; z-index: 22; text-align: center; }
      #fin .big { display: inline-block; padding: 22px 44px; border-radius: 30px; background: #ffd23f; color: #111; font-size: 120px;
        box-shadow: 0 14px 0 rgba(0,0,0,.4); }
      #fin .next { display: inline-block; margin-top: 34px; padding: 16px 30px; border-radius: 22px; background: rgba(0,0,0,.78);
        color: #fff; font-size: 50px; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{{DUR}}" data-width="1080" data-height="1920">
      <div id="carw">
        <video class="clip" id="aroll" src="media/aroll.mp4" playsinline data-has-audio="true" data-volume="1"
          data-start="0" data-duration="{{VOICE}}" data-track-index="0"></video>
      </div>
      <audio class="clip" id="sfx" src="media/sfx.wav" data-start="0" data-duration="{{DUR}}" data-volume="0.35" data-track-index="7"></audio>
      <div class="clip full" id="f0" data-start="0" data-duration="{{TITLE_D}}" data-track-index="1"><img src="media/d02_frame0.jpg" alt="" /></div>
{{BROLL}}
      <div class="clip full" id="codex" data-start="{{CODEX_A}}" data-duration="{{CODEX_D}}" data-track-index="2"><img src="media/d02_codex.jpg" alt="" /></div>
      <div class="clip full card" id="islec" data-start="{{ISLE_A}}" data-duration="{{ISLE_D}}" data-track-index="2">
        <div class="sky"></div>
        <div class="isle" id="isle1">{{HEX}}{{PLAYERS}}</div>
        <div id="days"><span>FALTAN 23 DÍAS</span></div>
        <div id="btn">EMPUJAR</div>
        <div id="btnx"></div>
      </div>
      <div class="clip full card" id="outc" data-start="{{OUT_A}}" data-duration="{{OUT_D}}" data-track-index="2">
        <div class="sky"></div>
        <div class="logo" id="ologo">OUT!</div>
        <div class="isle" id="isle2">{{OHEX}}{{OPLAYERS}}<div id="crown" style="{{CROWN}}"></div></div>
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
      <div class="clip" id="fin" data-start="{{VOICE}}" data-duration="{{TAIL}}" data-track-index="6">
        <div class="big" id="fbig">5 INTENTOS</div><br />
        <div class="next" id="fnext">MAÑANA, DÍA 3: OTRA MECÁNICA CLAVE</div>
      </div>
      <div id="counter" class="clip" data-start="0" data-duration="{{DUR}}" data-track-index="4">
        <div class="pill">DÍA 2 · <span class="neg">-$20</span> / $1.000 · SALE EN 23 DÍAS</div>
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
      // slow camera push on the opening game frame (a still frame for 4.7 s reads as frozen)
      tl.fromTo("#f0 img", { scale: 1 }, { scale: 1.14, duration: {{TITLE_D}}, ease: "none" }, 0);
      tl.from("#t1", { scale: 0.4, opacity: 0, duration: 0.35, ease: "back.out(2)" }, 0.12);
      tl.from("#t2", { y: 40, opacity: 0, duration: 0.3, ease: "power2.out" }, 0.5);
      tl.from("#t3", { y: 40, opacity: 0, duration: 0.3, ease: "power2.out" }, @10);
      tl.to("#title > div", { opacity: 0, duration: 0.15 }, {{TITLE_D}} - 0.2);
      // the question: on screen from frame 0, back big when he asks it, off once the counter runs
      tl.set("#ask", { opacity: 1 }, 0);
      tl.to("#ask", { opacity: 0, duration: 0.15 }, @14 - 0.2);
      tl.fromTo("#ask", { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)", immediateRender: false }, @37);
      tl.to("#ask", { opacity: 0, duration: 0.15 }, @46 - 0.2);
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
      tl.fromTo("#btn", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }, @34);
      tl.fromTo("#btnx", { scaleX: 0 }, { scaleX: 1, duration: 0.25, ease: "power2.out" }, @36);
      // OUT! card: logo, players pushed off, the last one is crowned
      const OA = {{OUT_A}};
      tl.from("#outc .sky", { opacity: 0, duration: 0.2 }, OA);
      tl.from("#isle2", { y: 500, opacity: 0, duration: 0.45, ease: "power3.out" }, OA + 0.05);
      tl.from("#ologo", { scale: 3, opacity: 0, duration: 0.35, ease: "back.out(1.6)" }, @59);
      [1, 3, 5, 0, 6, 7, 2].forEach((k, i) =>
        tl.to("#op" + k, { x: (i % 2 ? 1 : -1) * 700, y: 500, rotation: (i % 2 ? 1 : -1) * 220, duration: 0.6, ease: "power2.in" }, @60 + i * 0.22));
      tl.to("#op4", { scale: 1.35, duration: 0.3, ease: "back.out(2)" }, @62);
      tl.fromTo("#crown", { opacity: 0, y: -200 }, { opacity: 1, y: 0, duration: 0.4, ease: "bounce.out" }, @66);
      // "Codex": zoom into its name tag
      tl.fromTo("#codex img", { scale: 1 }, { scale: 1.7, duration: {{CODEX_D}}, ease: "power2.out" }, {{CODEX_A}});
      // attempt counter: 0 → 1 ✗ → 2, 3, 4 → 5 ✓
      const bump = (t) => tl.fromTo("#att .box", { scale: 1.3 }, { scale: 1, duration: 0.2, ease: "back.out(3)" }, t);
      [[1, @96], [2, @103], [3, @105], [4, @106], [5, @107]].forEach(([n, t]) => { tl.set("#an", { textContent: String(n) }, t); bump(t); });
      tl.set("#ano", { display: "inline" }, @99);
      tl.set("#ano", { display: "none" }, @103);
      tl.set("#aok", { display: "inline" }, @107);
      tl.to("#att .box", { backgroundColor: "#7dff8a", duration: 0.15 }, @107);
      // ending: the answer, then tomorrow
      tl.fromTo("#fbig", { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, {{VOICE}});
      tl.fromTo("#fnext", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.3, ease: "power2.out" }, {{VOICE}} + 0.6);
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
