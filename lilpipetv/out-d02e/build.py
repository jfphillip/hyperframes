#!/usr/bin/env python3
"""Build index.html for OUT! Día 2 "empujón ×1, ×10, ×100" (out-d02e): escalation, three small payoffs.

    python3 make_voice.py && python3 make_clips.py <uploads>   # once: voice, cuts.json, game clips
    python3 sfx.py && python3 build.py

Plan and script Pipe forwarded on 2026-12-19 (serie-out/dia-02-v2-escalada.md). One take (IMG_7878, Pipe's own
iPhone SDR export: its color untouched) cut to its spoken runs at 1.1x; every event is tied to a spoken word
with W(i) or @i. Real footage only: Pipe's Studio recordings of 2026-12-18 (media/g_*.mp4, make_clips.py) and his
two reactions (IMG_7905, IMG_7879, through tools/hdr_to_sdr.py). Style of out-d01d v5: full-screen game, one top
text at a time on a dark card, captions without what the top text already says.
"""

import html
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
WORDS = json.loads((HERE / "words.json").read_text(encoding="utf-8"))
CUTS = json.loads((HERE / "cuts.json").read_text(encoding="utf-8"))
VOICE = round(CUTS[-1][2], 3)
DUR = VOICE  # ends on his voice


def W(i):
    return WORDS[i]["start"]


ID0 = W(13) - 0.05  # "Esto es día 2…": Pipe on camera
X1 = W(27) - 0.05  # "El empujón normal funciona bastante bien"
FACE2 = W(33) - 0.05  # "pero quería hacer algo mucho más divertido": back to him
CODE = W(40) - 0.05  # "Así que multipliqué": half a second of the multiplier in the code
X10 = CODE + 0.5
REAC10 = W(47) - 0.05  # "¡Nada mal!"
X100 = W(49) - 0.05  # "Pero quise multiplicarla por 100…"
GONE = W(54)  # "¿Pero qué hice?": the x100 ¡¡KABOOM!! from behind
BACK = W(62) - 0.05  # "¿Lo dejamos así o modificamos el empujón?": his face asks, ¿LO DEJAMOS ASÍ? on top
PUM1 = X1 + 1.55  # ¡PUM! in g_x1 (raw 28.5)
X10_MS = 0.0
PUM10 = X10 + 1.0 - X10_MS  # ¡¡KABOOM!! in g_x10 (raw 23.10, clip from 22.10)
X100A_MS = round(2.93 - (GONE - X100), 2)  # g_x100a: its ¡¡KABOOM!! (raw 6.43, clip from 3.50) lands on GONE
X100B = GONE + 1.0  # one second of Codex flying off, then the side take repeats it
PUM_B = X100B + 0.27  # ¡¡KABOOM!! ¡AAAAAAH! in g_x100b (raw 13.07, clip from 12.80)
REAC100 = PUM_B + 1.2  # Codex gone into the sky, then his hands on his head

# b-roll over the take: (id, src, start, end, media_start, object-position)
BROLL = [
    ("b_hook", "g_hook.mp4", 0.0, W(7) - 0.05, 0.0, "center"),  # "¿Qué pasa si multiplico por cien…": the x100 from the side charging, cut before the result
    ("b_face", "g_face.mp4", W(7) - 0.05, ID0, 0.0, "center"),  # "…la fuerza de un empujón en Roblox?": face to face, "Empújame si te atreves"
    ("b_x1", "g_x1.mp4", X1, FACE2, 0.0, "center"),  # x1: ¡PUM!, a few hexagons
    ("b_code", "g_code.mp4", CODE, X10, 0.0, "center"),  # FUERZA * MULTIPLICADOR
    ("b_x10", "g_x10.mp4", X10, REAC10, X10_MS, "center"),  # x10: ¡¡KABOOM!!, pushed off the island
    ("b_reac10", "reac10.mp4", REAC10, X100, 0.6, "center 30%"),  # "¡Nada mal!": his face
    ("b_x100a", "g_x100a.mp4", X100, X100B, X100A_MS, "center"),  # "Pero quise multiplicarla por 100…": from behind, push-in, ¡¡KABOOM!!, Codex flies off far
    ("b_x100b", "g_x100b.mp4", X100B, REAC100, 0.0, "center"),  # the same push again from the side (Pipe: both takes, repeating)
    ("b_reac100", "reac100.mp4", REAC100, BACK, 9.3, "center 30%"),  # hands on his head
]
BADGE = (ID0, X1)  # "día 2… hasta ganar mil dólares": nothing else on top

# on-screen text on top: one element at a time, 3 s or more each (Pipe's rule)
TOP = [
    ("t_hook", 0.0, ID0),  # EMPUJÓN ×100, from frame 0
    ("t_x1", X1, CODE - 0.05),  # FUERZA ×1
    ("t_x10", CODE - 0.05, X100),  # FUERZA ×10, a hair early to stay 3 s
    ("t_x100", X100, GONE + 0.2),  # FUERZA ×100; off once Codex flies, he goes up through where the card sits
    ("t_q", REAC100 - 0.15, VOICE),  # ¿LO DEJAMOS ASÍ? to the end, over his reaction and his face asking
]
NEG = {54, 55, 56}  # "¿Pero qué hice?": big
POS = {47, 48}  # "¡Nada mal!"
# no captions where the top text already says the same: "su fuerza por 10", "multiplicarla por 100"
HIDE = set(range(43, 47)) | set(range(51, 54)) | set(range(62, 65))  # and "¿Lo dejamos así", which the top says


def groups(words, max_words=4, gap=0.3):
    out, cur = [], []
    for w in words:
        if cur and (cur[-1]["text"][-1] in ".,!?:…" or len(cur) >= max_words or w["start"] - cur[-1]["end"] > gap):
            out.append(cur)
            cur = []
        cur.append(w)
    if cur:
        out.append(cur)
    return out


def main():
    gs = groups([{**w, "i": k} for k, w in enumerate(WORDS) if k not in HIDE])
    cap_html, cap_js = [], []
    for k, g in enumerate(gs):
        a = max(g[0]["start"] - 0.05, 0.0)
        nxt = gs[k + 1][0]["start"] - 0.05 if k + 1 < len(gs) else VOICE
        b = min(max(g[-1]["end"] + 0.25, a + 0.5), nxt)
        ids = {w["i"] for w in g}
        tone = " neg" if ids & NEG else " pos" if ids & POS else ""
        spans = "".join(f'<span class="w" id="w{w["i"]}">{html.escape(w["text"].upper().rstrip(".,:…"))}</span> ' for w in g)
        cap_html.append(f'<div class="cg{tone}" id="cg{k}">{spans.strip()}</div>')
        cap_js.append(f'cap("#cg{k}",{a:.2f},{b:.2f},[{",".join(f"[{w["i"]},{w["start"]:.2f}]" for w in g)}]);')

    broll = "\n".join(
        f'<div class="br" id="{i}w"><video class="clip" id="{i}" src="media/{s}" muted playsinline '
        f'data-start="{a:.2f}" data-duration="{b - a:.2f}" data-media-start="{m}" data-track-index="1" '
        f'style="object-position:{p}"></video></div>'
        for i, s, a, b, m, p in BROLL
    )
    top_html = {
        "t_hook": '<div class="big">EMPUJÓN<br /><span class="red">×100</span></div>',
        "t_x1": '<div class="big">FUERZA <span class="hash" id="k1">×1</span></div>',
        "t_x10": '<div class="big">FUERZA <span class="hash" id="k10">×10</span></div>',
        "t_x100": '<div class="big">FUERZA <span class="red" id="k100">×100</span></div>',
        "t_q": '<div class="big">¿LO DEJAMOS<br /><span class="hash">ASÍ?</span></div>',
    }
    tops = "\n".join(
        f'<div class="clip top" id="{i}" data-start="{a:.2f}" data-duration="{b - a:.2f}" data-track-index="{8 + k % 2}"><div class="card">{top_html[i]}</div></div>'
        for k, (i, a, b) in enumerate(TOP)
    )
    page = TEMPLATE
    for key, val in {
        "{{DUR}}": f"{DUR}",
        "{{VOICE}}": f"{VOICE}",
        "{{BROLL}}": broll,
        "{{TOPS}}": tops,
        "{{CAPS}}": "\n".join(cap_html),
        "{{CAPJS}}": "\n".join(cap_js),
        "{{GONE}}": f"{GONE:.2f}",
        "{{PUM1}}": f"{PUM1:.2f}",
        "{{PUM10}}": f"{PUM10:.2f}",
        "{{PUM_B}}": f"{PUM_B:.2f}",
        "{{X100}}": f"{X100:.2f}",
        "{{BADGE_A}}": f"{BADGE[0]:.2f}",
        "{{BADGE_B}}": f"{BADGE[1]:.2f}",
        "{{BADGE_D}}": f"{BADGE[1] - BADGE[0]:.2f}",
    }.items():
        page = page.replace(key, val)
    page = re.sub(r"@(\d+)", lambda m: f"{W(int(m.group(1))):.2f}", page)
    assert "{{" not in page, re.findall(r"\{\{\w+\}\}", page)
    (HERE / "index.html").write_text(page, encoding="utf-8")
    print(f"index.html: {len(gs)} caption groups, {len(BROLL)} b-roll clips, {DUR} s")


TEMPLATE = """<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <!-- OUT! Día 2 "empujón ×1, ×10, ×100" (TikTok). Generated by build.py: edit build.py, not this file. -->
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
      /* white flash where Codex disappears */
      #flash { z-index: 19; background: #fff; opacity: 0; }
      /* series counter */
      #badge { position: absolute; left: 60px; top: 130px; z-index: 22; padding: 14px 28px; border-radius: 20px;
        background: rgba(0,0,0,.72); color: #fff; font-size: 46px; opacity: 0; }
      #badge span { color: #3dff6e; }
      /* ERROR and ¡FUNCIONA! stamps over the game */
      .stamp { position: absolute; left: 0; right: 0; top: 760px; z-index: 20; text-align: center; font-size: 170px; color: #ff3b3b;
        transform: rotate(-8deg); opacity: 0;
        text-shadow: 0 0 10px #000, 0 8px 0 #000, 0 -5px 0 #000, 5px 0 0 #000, -5px 0 0 #000, 0 14px 30px rgba(0,0,0,.6); }
      .stamp.green { color: #3dff6e; font-size: 140px; top: 640px; }
      /* top text: white, green for money and wins, red for problems; black outline so it reads on anything */
      .top { position: absolute; left: 0; right: 0; top: 150px; z-index: 21; text-align: center; opacity: 0; }
      .top .big { font-size: 104px; line-height: 1.02; color: #fff; letter-spacing: -1px;
        text-shadow: 0 0 8px #000, 0 6px 0 #000, 0 -4px 0 #000, 4px 0 0 #000, -4px 0 0 #000, 0 10px 24px rgba(0,0,0,.6); }
      .top .lab { font-size: 58px; color: #fff; margin-top: 10px;
        text-shadow: 0 0 6px #000, 0 4px 0 #000, 0 -3px 0 #000, 3px 0 0 #000, -3px 0 0 #000; }
      .top .green { color: #3dff6e; }
      .top .red { color: #ff3b3b; }
      .top .hash { color: #ffd23f; }
      .top .big span { display: inline-block; }
      /* v4: the game fills the screen, so its own bubbles and ¡PUM! float up under the top text: a dark card keeps it readable */
      .top .card { display: inline-block; padding: 16px 40px 22px; border-radius: 30px; background: rgba(8, 16, 30, 0.8);
        box-shadow: 0 10px 30px rgba(0,0,0,.35); }
      /* captions: one group visible at a time */
      #caps { position: absolute; left: 0; right: 0; top: 1220px; height: 220px; z-index: 30; }
      .cg { position: absolute; left: 70px; right: 70px; top: 0; text-align: center; font-size: 78px; line-height: 1.05;
        color: #fff; opacity: 0; visibility: hidden;
        text-shadow: 0 0 6px #000, 0 4px 0 #000, 0 -3px 0 #000, 3px 0 0 #000, -3px 0 0 #000, 0 8px 18px rgba(0,0,0,.6); }
      .cg .w { display: inline-block; }
      .cg .w.on { color: #ffd23f; }
      .cg.neg, .cg.neg .w.on { color: #ff3b3b; font-size: 96px; }
      .cg.pos, .cg.pos .w.on { color: #3dff6e; font-size: 110px; }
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
      <div class="clip full" id="flash" data-start="{{GONE}}" data-duration="0.3" data-track-index="15"></div>
      <div class="clip" id="badge" data-start="{{BADGE_A}}" data-duration="{{BADGE_D}}" data-track-index="10">DÍA 02 · OUT! · <span>$0</span> / $1.000</div>
{{TOPS}}
      <div id="caps" class="clip" data-start="0" data-duration="{{VOICE}}" data-track-index="5" data-track-kind="captions">
{{CAPS}}
      </div>
    </div>
    <script>
      const tl = gsap.timeline({ paused: true });
      // "pero quería hacer algo mucho más divertido": punch-in on his face
      tl.fromTo("#carw", { scale: 1.0 }, { scale: 1.15, duration: 0.18, ease: "power3.out", immediateRender: false }, @33 - 0.05);
      // b-roll: slow push-in so nothing sits still
      document.querySelectorAll(".br").forEach((el) => {
        const v = el.querySelector("video");
        const a = +v.dataset.start, d = +v.dataset.duration;
        if (el.id !== "b_x100aw") tl.fromTo(el, { scale: 1.0 }, { scale: 1.06, duration: d, ease: "none" }, a);
      });
      // x100: push in on the two of them while it charges, snap back out on the ¡¡KABOOM!! so the flight is in frame
      tl.fromTo("#b_x100aw", { scale: 1.0 }, { scale: 1.2, duration: {{GONE}} - {{X100}}, ease: "power1.in" }, {{X100}});
      tl.to("#b_x100aw", { scale: 1.0, duration: 0.2, ease: "power3.out" }, {{GONE}});
      // Codex disappears: white flash
      tl.fromTo("#flash", { opacity: 0.9 }, { opacity: 0, duration: 0.3, ease: "power2.out" }, {{GONE}});
      // every push shakes the frame
      [["#b_x1w", {{PUM1}}, 8], ["#b_x10w", {{PUM10}}, 16], ["#b_x100aw", {{GONE}}, 30], ["#b_x100bw", {{PUM_B}}, 24]].forEach(([sel, t, k]) => {
        tl.fromTo(sel, { x: 0, y: 0 }, { x: k, y: -k * 0.7, duration: 0.05, yoyo: true, repeat: 5, ease: "power1.inOut", immediateRender: false }, t);
      });
      // top texts pop in and out
      document.querySelectorAll(".top").forEach((el) => {
        const a = +el.dataset.start, d = +el.dataset.duration;
        if (a === 0) tl.set(el, { opacity: 1 }, 0);
        else tl.fromTo(el, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.2, ease: "back.out(2)" }, a);
        tl.to(el, { opacity: 0, duration: 0.12 }, a + d - 0.12);
      });
      // the multiplier punches on the push
      [["#k1", {{PUM1}}], ["#k10", {{PUM10}}], ["#k100", {{GONE}}]].forEach(([sel, t]) => {
        tl.fromTo(sel, { scale: 1 }, { scale: 1.35, duration: 0.12, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, t);
      });
      // series counter, small, while nothing else is on top
      tl.fromTo("#badge", { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.2, ease: "back.out(2)" }, {{BADGE_A}});
      tl.to("#badge", { opacity: 0, duration: 0.15 }, {{BADGE_B}} - 0.15);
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
