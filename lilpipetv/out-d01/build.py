#!/usr/bin/env python3
"""Build index.html for OUT! Día 1 from words.json and the edit plan below.

    python3 build.py

media/aroll.mp4 is the voice cut (car takes with the pauses removed + the WhatsApp line),
made in ffmpeg; this composition puts the screen clips, the OUT! card, the counter and the
captions on top. Times are seconds on the aroll timeline (piece boundaries from ffprobe).
"""

import html
import json
from pathlib import Path

HERE = Path(__file__).parent
DUR = 80.27
WORDS = json.loads((HERE / "words.json").read_text(encoding="utf-8"))

# B-roll over the car: (id, src, start, end, media_start, object-position)
BROLL = [
    ("b_codigo", "codigo.mp4", 7.03, 9.03, 0.0, "center"),
    ("b_prompt", "pantalla_celular.mp4", 15.30, 26.07, 14.0, "center 60%"),
    ("b_studio", "studio_vacio.mp4", 54.10, 57.10, 0.5, "center"),
    ("b_pedido", "pantalla_celular.mp4", 57.10, 62.37, 50.0, "center 6%"),
    ("b_plataforma", "plataforma.mp4", 62.37, 68.37, 0.0, "center"),
    ("b_reaccion", "reaccion.mp4", 68.37, 71.00, 0.6, "center 30%"),
]
# punch-ins on the car at the jump cuts: (time, scale)
ZOOM = [(0, 1.0), (5.27, 1.12), (9.03, 1.0), (12.03, 1.12), (40.33, 1.0), (43.10, 1.1), (48.60, 1.0),
        (71.00, 1.12), (73.50, 1.0), (76.00, 1.12), (78.27, 1.0)]
CARD = (26.07, 40.33)  # OUT! explained
DATES = (40.33, 48.60)
MONEY = (48.60, 54.10)
TITLE = (0.0, 5.27)
END = (75.50, DUR)


# caption phrases start at these word indices (natural breaks in what Pipe says)
STARTS = {14, 18, 25, 30, 32, 36, 40, 42, 46, 50, 52, 55, 58, 62, 66, 71, 75, 76, 78, 82, 85, 88, 92, 96, 99, 102, 104,
          108, 111, 116, 118, 121, 126, 130, 134, 137, 140, 145, 149, 153, 156, 159, 162, 165, 169, 171, 174, 177,
          181, 186, 188, 191, 193, 196, 199, 201, 203, 206, 210, 212, 215}


def groups(words, max_words=4, gap=0.35):
    out, cur = [], []
    for i, w in enumerate(words):
        if cur and (i in STARTS or len(cur) >= max_words or w["start"] - cur[-1]["end"] > gap):
            out.append(cur)
            cur = []
        cur.append({**w, "i": i})
    if cur:
        out.append(cur)
    return out


def main():
    gs = [g for g in groups(WORDS) if g[-1]["end"] > TITLE[1]]
    cap_html, cap_js = [], []
    for k, g in enumerate(gs):
        a = max(g[0]["start"] - 0.05, TITLE[1] + 0.05) if k == 0 else g[0]["start"] - 0.05
        nxt = gs[k + 1][0]["start"] - 0.05 if k + 1 < len(gs) else DUR - 0.05
        b = min(max(g[-1]["end"] + 0.25, a + 0.5), nxt)
        spans = "".join(f'<span class="w" id="w{w["i"]}">{html.escape(w["text"].upper())}</span> ' for w in g)
        cap_html.append(f'<div class="cg" id="cg{k}">{spans.strip()}</div>')
        cap_js.append(f'cap("#cg{k}",{a:.2f},{b:.2f},[{",".join(f"[{w["i"]},{w["start"]:.2f}]" for w in g)}]);')

    broll = "\n".join(
        f'<div class="br" id="{i}w"><video class="clip" id="{i}" src="media/{s}" muted playsinline '
        f'data-start="{a}" data-duration="{b - a:.2f}" data-media-start="{m}" data-track-index="1" '
        f'style="object-position:{p}"></video></div>'
        for i, s, a, b, m, p in BROLL
    )
    zoom_js = "".join(f'tl.set("#carw",{{scale:{s}}},{t});' for t, s in ZOOM)

    hexes = []
    # flat island of 19 hexes (radius 2 axial grid)
    for q in range(-2, 3):
        for r in range(-2, 3):
            if abs(q + r) <= 2:
                x = 540 + 150 * q * 0.75 * 1.155
                y = 830 + 150 * (r + q / 2)
                hexes.append((q, r, x, y))
    hex_html = "".join(
        f'<div class="hx" id="hx{n}" style="left:{x - 75:.0f}px;top:{y - 65:.0f}px"></div>' for n, (q, r, x, y) in enumerate(hexes)
    )
    outer = [n for n, (q, r, _, _) in enumerate(hexes) if max(abs(q), abs(r), abs(q + r)) == 2]
    colors = ["#ff4d4d", "#ffb020", "#ffe14d", "#4dd36b", "#38c6ff", "#5d7bff", "#c45dff", "#ff6fc8"]
    seats = [0, 2, 5, 7, 11, 13, 16, 18]  # hexes the 8 players start on
    players = "".join(
        f'<div class="pl" id="pl{k}" style="left:{hexes[s][2] - 34:.0f}px;top:{hexes[s][3] - 80:.0f}px;background:{c}"></div>'
        for k, (s, c) in enumerate(zip(seats, colors))
    )

    page = TEMPLATE
    for key, val in {
        "{{DUR}}": f"{DUR}",
        "{{BROLL}}": broll,
        "{{CAPS}}": "\n".join(cap_html),
        "{{CAPJS}}": "\n".join(cap_js),
        "{{ZOOMJS}}": zoom_js,
        "{{HEX}}": hex_html,
        "{{PLAYERS}}": players,
        "{{OUTER}}": json.dumps(outer),
        "{{CROWN}}": f"left:{hexes[seats[4]][2] - 55:.0f}px;top:{hexes[seats[4]][3] - 185:.0f}px",
        "{{CARD_A}}": f"{CARD[0]}",
        "{{CARD_D}}": f"{CARD[1] - CARD[0]:.2f}",
        "{{DATES_A}}": f"{DATES[0]}",
        "{{DATES_D}}": f"{DATES[1] - DATES[0]:.2f}",
        "{{MONEY_A}}": f"{MONEY[0]}",
        "{{MONEY_D}}": f"{MONEY[1] - MONEY[0]:.2f}",
        "{{TITLE_D}}": f"{TITLE[1]:.2f}",
        "{{END_A}}": f"{END[0]}",
        "{{END_D}}": f"{END[1] - END[0]:.2f}",
    }.items():
        page = page.replace(key, val)
    (HERE / "index.html").write_text(page, encoding="utf-8")
    print(f"index.html: {len(gs)} caption groups, {len(BROLL)} b-roll clips, {DUR} s")


TEMPLATE = """<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <!-- OUT! Día 1 (TikTok). Generated by build.py: edit build.py, not this file. -->
    <script src="lib/gsap.min.js"></script>
    <style>
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: #111; }
      #root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #111; font-family: "Archivo Black", sans-serif; }
      .full { position: absolute; inset: 0; width: 1080px; height: 1920px; }
      #carw { position: absolute; inset: 0; transform-origin: 540px 700px; }
      #carw video, .br video { width: 1080px; height: 1920px; object-fit: cover; display: block; }
      .br { position: absolute; inset: 0; z-index: 2; }
      /* counter, always on, inside the top safe line (108 px) */
      #counter { position: absolute; left: 0; right: 0; top: 130px; z-index: 20; text-align: center; }
      #counter .pill { display: inline-block; padding: 14px 30px; border-radius: 40px; background: rgba(0,0,0,.72);
        color: #fff; font-size: 40px; letter-spacing: 1px; white-space: nowrap; }
      #counter .money { color: #7dff8a; }
      #counter .neg { color: #ff5a5a; }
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
      /* OUT! card */
      #card { z-index: 10; }
      #card .sky { position: absolute; inset: 0; background: linear-gradient(#5fb8ff, #bfe6ff 60%, #e8f6ff); }
      #card .logo { position: absolute; left: 0; right: 0; top: 230px; text-align: center; font-size: 230px; color: #fff;
        text-shadow: 0 10px 0 #1b3a6b, 0 0 30px rgba(0,0,0,.25); }
      #isle { position: absolute; inset: 0; }
      .hx { position: absolute; width: 150px; height: 130px; background: #8fe3ff;
        clip-path: polygon(25% 0, 75% 0, 100% 50%, 75% 100%, 25% 100%, 0 50%); }
      .hx:nth-child(2n) { background: #f2fbff; }
      .pl { position: absolute; width: 68px; height: 96px; border-radius: 22px; border: 6px solid #1b1b1b; }
      #arrow { position: absolute; left: 0; top: 0; width: 210px; height: 34px; background: #ff3b3b; border-radius: 10px;
        transform-origin: 0 50%; opacity: 0; }
      #crown { position: absolute; width: 110px; height: 80px; background: #ffd23f; opacity: 0;
        clip-path: polygon(0 100%, 0 20%, 25% 55%, 50% 0, 75% 55%, 100% 20%, 100% 100%); }
      #card .sub { position: absolute; left: 0; right: 0; top: 1480px; text-align: center; font-size: 54px; color: #1b3a6b; opacity: 0; }
      /* dates and money */
      .tag { position: absolute; left: 90px; right: 90px; z-index: 12; text-align: center; padding: 26px 20px;
        border-radius: 28px; background: #fff; color: #111; font-size: 60px; box-shadow: 0 14px 0 rgba(0,0,0,.35); opacity: 0; }
      .tag small { display: block; font-family: Inter, sans-serif; font-weight: 900; font-size: 34px; color: #666; letter-spacing: 2px; }
      #t_launch { top: 250px; }
      #t_goal { top: 430px; background: #ffd23f; }
      #m_zero, #m_neg { position: absolute; left: 0; right: 0; top: 860px; z-index: 12; text-align: center; font-size: 220px;
        color: #7dff8a; text-shadow: 0 10px 0 #000; opacity: 0; }
      #m_neg { color: #ff5a5a; }
      #m_note { position: absolute; left: 0; right: 0; top: 1110px; z-index: 12; text-align: center; font-family: Inter, sans-serif;
        font-weight: 900; font-size: 46px; color: #fff; text-shadow: 0 4px 0 #000; opacity: 0; }
      #m_strike { position: absolute; left: 380px; top: 980px; width: 320px; height: 22px; background: #ff5a5a; z-index: 13;
        transform-origin: 0 50%; }
      #endc { position: absolute; left: 0; right: 0; top: 300px; z-index: 22; text-align: center; }
      #endc .e { display: inline-block; padding: 18px 34px; border-radius: 24px; background: #ffd23f; color: #111; font-size: 58px; opacity: 0; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{{DUR}}" data-width="1080" data-height="1920">
      <div id="carw">
        <video class="clip" id="aroll" src="media/aroll.mp4" playsinline data-has-audio="true" data-volume="1"
          data-start="0" data-duration="{{DUR}}" data-track-index="0"></video>
      </div>
{{BROLL}}
      <div class="clip full" id="card" data-start="{{CARD_A}}" data-duration="{{CARD_D}}" data-track-index="2">
        <div class="sky"></div>
        <div class="logo" id="logo">OUT!</div>
        <div id="isle">{{HEX}}{{PLAYERS}}<div id="arrow"></div><div id="crown" style="{{CROWN}}"></div></div>
        <div class="sub" id="sub">EL ÚLTIMO EN PIE GANA</div>
      </div>
      <div class="clip full" id="dates" data-start="{{DATES_A}}" data-duration="{{DATES_D}}" data-track-index="3">
        <div class="tag" id="t_launch"><small>SALE EL</small>SÁBADO 2 DE ENERO</div>
        <div class="tag" id="t_goal"><small>META ANTES DEL 31 DE MARZO</small>$1.000</div>
      </div>
      <div class="clip full" id="money" data-start="{{MONEY_A}}" data-duration="{{MONEY_D}}" data-track-index="3">
        <div id="m_zero">$0</div><div id="m_strike"></div><div id="m_neg">-$20</div>
        <div id="m_note">SUSCRIPCIÓN DE CLAUDE</div>
      </div>
      <div class="clip" id="title" data-start="0.1" data-duration="{{TITLE_D}}" data-track-index="6">
        <div class="d" id="t1">DÍA 1</div>
        <div class="l" id="t2">CREANDO UN JUEGO EN ROBLOX CON IA</div>
        <div class="l m" id="t3">HASTA GANAR $1.000</div>
      </div>
      <div class="clip" id="endc" data-start="{{END_A}}" data-duration="{{END_D}}" data-track-index="6">
        <div class="e" id="e1">MAÑANA, DÍA 2: EL EMPUJÓN</div>
      </div>
      <div id="counter" class="clip" data-start="0" data-duration="{{DUR}}" data-track-index="4">
        <div class="pill">DÍA 1 · <span class="money" id="cnt0">$0</span><span class="neg" id="cnt1" style="display:none">-$20</span> / $1.000 · SALE EN 25 DÍAS</div>
      </div>
      <div id="caps" class="clip" data-start="0" data-duration="{{DUR}}" data-track-index="5" data-track-kind="captions">
{{CAPS}}
      </div>
    </div>
    <script>
      const tl = gsap.timeline({ paused: true });
      // car punch-ins at the jump cuts
      {{ZOOMJS}}
      // title, word by word with the voice
      tl.from("#t1", { scale: 0.4, opacity: 0, duration: 0.35, ease: "back.out(2)" }, 0.12);
      tl.from("#t2", { y: 40, opacity: 0, duration: 0.3, ease: "power2.out" }, 0.5);
      tl.from("#t3", { y: 40, opacity: 0, duration: 0.3, ease: "power2.out" }, 3.72);
      tl.to("#title > div", { opacity: 0, duration: 0.15 }, {{TITLE_D}} - 0.2);
      // b-roll: quick push-in so the phone footage never sits still
      document.querySelectorAll(".br").forEach((el) => {
        const v = el.querySelector("video");
        const a = +v.dataset.start, d = +v.dataset.duration;
        tl.fromTo(el, { scale: 1.0 }, { scale: 1.08, duration: d, ease: "none" }, a);
      });
      // OUT! card
      const A = {{CARD_A}}, outer = {{OUTER}};
      tl.from("#card .sky", { opacity: 0, duration: 0.25 }, A);
      tl.from("#isle", { y: 500, opacity: 0, duration: 0.6, ease: "power3.out" }, A + 0.1);
      tl.to("#isle", { y: -14, duration: 1.4, ease: "sine.inOut", yoyo: true, repeat: 9 }, A + 0.7);
      tl.from("#logo", { scale: 3, opacity: 0, duration: 0.35, ease: "back.out(1.6)" }, 28.6);
      tl.from(".pl", { y: -260, opacity: 0, duration: 0.35, stagger: 0.07, ease: "bounce.out" }, 29.2);
      outer.slice(0, 6).forEach((n, i) => tl.to("#hx" + n, { y: 900, rotation: (i % 2 ? 25 : -25), opacity: 0, duration: 0.9, ease: "power2.in" }, 32.2 + i * 0.18));
      // the push: arrow charges, then players fly off one by one
      tl.set("#arrow", { x: 420, y: 905, rotation: 0 }, 33.6);
      tl.fromTo("#arrow", { opacity: 1, scaleX: 0.2 }, { opacity: 1, scaleX: 1, duration: 0.5, ease: "power1.in", immediateRender: false }, 33.64);
      tl.to("#arrow", { opacity: 0, duration: 0.1 }, 34.2);
      [[1, 34.2], [3, 35.0], [5, 35.7], [0, 36.5], [6, 36.9], [7, 37.3], [2, 37.7]].forEach(([k, t], i) =>
        tl.to("#pl" + k, { x: (i % 2 ? 1 : -1) * 700, y: 500, rotation: (i % 2 ? 1 : -1) * 220, duration: 0.7, ease: "power2.in" }, t));
      tl.to("#pl4", { scale: 1.35, duration: 0.3, ease: "back.out(2)" }, 38.4);
      tl.fromTo("#crown", { opacity: 0, y: -200 }, { opacity: 1, y: 0, duration: 0.4, ease: "bounce.out" }, 39.6);
      tl.to("#sub", { opacity: 1, duration: 0.3 }, 38.4);
      // dates
      tl.fromTo("#t_launch", { opacity: 0, y: -60 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }, 41.3);
      tl.fromTo("#t_goal", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }, 45.2);
      tl.to("#t_goal", { scale: 1.08, duration: 0.2, yoyo: true, repeat: 1 }, 47.3);
      tl.to("#dates .tag", { opacity: 0, duration: 0.15 }, {{DATES_A}} + {{DATES_D}} - 0.2);
      // money: $0, struck, -$20
      tl.fromTo("#m_zero", { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }, 49.0);
      tl.fromTo("#m_strike", { scaleX: 0 }, { scaleX: 1, duration: 0.25, ease: "power2.out", immediateRender: true }, 50.75);
      tl.to(["#m_zero", "#m_strike"], { opacity: 0, duration: 0.15 }, 51.05);
      tl.fromTo("#m_neg", { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }, 51.15);
      tl.fromTo("#m_note", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 52.6);
      tl.to("#money > div", { opacity: 0, duration: 0.15 }, {{MONEY_A}} + {{MONEY_D}} - 0.2);
      tl.set("#cnt0", { display: "none" }, 51.17);
      tl.set("#cnt1", { display: "inline" }, 51.17);
      tl.fromTo("#counter .pill", { scale: 1 }, { scale: 1.12, duration: 0.15, yoyo: true, repeat: 1 }, 51.17);
      // end card
      tl.fromTo("#e1", { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }, {{END_A}});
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
