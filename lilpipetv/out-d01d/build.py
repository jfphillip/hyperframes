#!/usr/bin/env python3
"""Build index.html for OUT! Día 1 "destruir amistades" (out-d01d): the game is the hero, not the money.

    python3 make_voice.py   # once: media/aroll.mp4, cuts.json (then words.json from the transcript)
    python3 sfx.py && python3 build.py

Script and storyboard from the plan Pipe forwarded on 2026-12-13 (serie-out/dia-01-v4-amistades.md). One take
(IMG_7798, natural color through tools/hdr_to_sdr.py) cut to its spoken runs at 1.1x. Every event is tied to a
spoken word with W(i) or @i. Real footage only: the Day 2 recordings of OUT!, the raw Studio recording, the bill,
the computer, the AI on the phone and Pipe's reactions. The style (captions, top texts, replay, counter) is the
one of out-d01c.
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


PUM_HOOK = 0.37  # Codex launched in media/hook_pum.mp4
FAIL = (W(44) - 0.05, W(52))  # "para que me ayudara. Y después de varios intentos": three failed attempts (v3: less AI and code)
WIN = W(53) + 0.05  # "¡mira esto!": the push that works (d02_play 11.08)
REPLAY = (WIN + 0.5, WIN + 0.5 + 0.9)  # close slow shot of that push (raw Studio recording, media/replay2.mp4)
END_PUSH = W(72) + 0.05  # "empujarías": Codex is back "MUY enojado" and gets pushed (d02_play 20.10)
GOAL = REPLAY[1] + 0.85  # after the celebration: one continuous clip to the end

# b-roll over the take: (id, src, start, end, media_start, object-position)
BROLL = [
    ("b_hook", "hook_pum.mp4", 0.0, 0.95, 0.0, "center"),  # frame 0: a friend flies into the void
    ("b_walk", "d02_walk.mp4", W(7) - 0.05, W(11) - 0.05, 2.0, "center"),  # "la idea es sencilla": Codex shows up
    ("b_push", "d02_play.mp4", W(11) - 0.05, W(14) - 0.05, round(3.9 - 0.15, 2), "center"),  # "empuja": ¡MI NARIZ! ¡PUM!
    ("b_fly", "replay.mp4", W(14) - 0.05, W(14) - 0.05 + 0.86, 0.0, "center"),  # "al vacío": close, slow
    ("b_last", "d02_play.mp4", W(14) + 0.81, W(22) - 0.05, 12.0, "center"),  # "sé el último en sobrevivir": alone on the island
    ("b_proto", "plataforma.mp4", W(22) - 0.05, W(27) - 0.05, 1.0, "center 60%"),  # "todo lo haré en Roblox": Studio
    ("b_compu", "compu.mp4", W(27) - 0.05, W(31) - 0.3, 4.0, "center 40%"),  # "el problema es que"
    ("b_code", "d02_codigo.mp4", W(31) - 0.3, W(33) - 0.04, 10.0, "center"),  # half a second of code
    ("b_billete", "billete.mp4", W(34) - 0.05, W(41) + 0.1, 1.0, "center 35%"),  # "le pagué 20 dólares"
    ("b_ia", "pantalla_celular.mp4", W(41) + 0.1, W(44) - 0.05, 14.0, "center 10%"),  # "inteligencia artificial"
    ("b_f1", "d02_intento1.mp4", FAIL[0], FAIL[0] + (FAIL[1] - FAIL[0]) / 3, 5.6, "center"),  # falls through: no island
    ("b_f2", "d02_intento1.mp4", FAIL[0] + (FAIL[1] - FAIL[0]) / 3, FAIL[0] + 2 * (FAIL[1] - FAIL[0]) / 3, 12.8, "center"),
    ("b_f3", "d02_intento1.mp4", FAIL[0] + 2 * (FAIL[1] - FAIL[0]) / 3, FAIL[1], 14.3, "center"),
    ("b_frus", "reacciones.mp4", FAIL[1], WIN - 0.3, 0.3, "center 30%"),  # hands on his head
    ("b_win", "d02_play.mp4", WIN - 0.3, REPLAY[0], round(11.08 - 0.3, 2), "center"),  # "¡mira esto!": PUM
    ("b_replay", "replay2.mp4", REPLAY[0], REPLAY[1], 0.0, "center"),
    ("b_yay", "reacciones.mp4", REPLAY[1], GOAL, 4.4, "center 30%"),  # celebrates
    ("b_goal", "d02_play.mp4", GOAL, VOICE, round(20.10 - (END_PUSH - GOAL), 2), "center"),  # Codex comes back angry, PUM on "empujarías"
]
# Day 2 game clips: the game is the sharp band y 260-1660 with blurred bands above and below. They fill the whole
# phone screen (Pipe, 14-12-2026: "no me gustan las franjas", the dark bars of v3 cut the image): scale 1920/1400
# and per clip the source x the crop starts at (the player stands on the left; EMPUJAR's right end, under TikTok's
# buttons anyway, is out). DROP would push the game down past the top text, but it shows a thin blurred band: the
# top text sits on a dark card instead.
FILL = 1920 / 1400
DROP = 0
GAME = {"b_hook": 0, "b_walk": 0, "b_push": 60, "b_last": 60, "b_f1": 60, "b_f2": 60, "b_f3": 60, "b_win": 60, "b_goal": 60}


def origin(x0):
    """transform-origin that makes source (x0, 260 - DROP / FILL) land on the screen's top-left corner"""
    y0 = 260 - DROP / FILL
    return f"{FILL * x0 / (FILL - 1):.1f}px {FILL * y0 / (FILL - 1):.1f}px"


REPLAYS = ["b_fly", "b_replay"]  # close shots, 1080x1436: also full screen (cover), no letterbox
NOSE = W(33) - 0.04  # "programar": punch-in on his face
BADGE = (W(22) - 0.05, W(34) - 0.05)  # "todo lo haré en Roblox. El problema es que no sé programar": nothing else on top
ZOOM = [(0.0, 1.0), (NOSE, 1.0), (W(34) - 0.05, 1.0)]

# on-screen text on top: one element at a time, 3 s or more each (Pipe's rule)
TOP = [
    ("t_dest", 0.0, W(11) - 0.05),  # DESTRUYE AMISTADES, from frame 0
    ("t_rules", W(11) - 0.05, W(22) - 0.05),  # EMPUJA / AL VACÍO / SOBREVIVE, each word lights up as he says it
    ("t_inv", W(34) - 0.05, FAIL[0]),  # LE PAGUÉ $20 A UNA IA
    ("t_goal", W(54) + 0.25, W(64)),  # META: $1.000 · ANTES DEL 31 DE MARZO
    ("t_q", W(64), END_PUSH + 0.05),  # ¿A QUIÉN EMPUJARÍAS? leaves before the game's own ¡PUM! flies up through it (v3)
]
NEG = {31, 32, 33}  # "no sé programar"
POS = {53, 54}  # "¡mira esto!"
# no captions where the top text already says the same (v3: one thing to read at a time)
HIDE = set(range(11, 22)) | set(range(36, 44)) | set(range(69, 74))  # the rules, "le pagué 20 dólares a una IA", the closing question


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
        f'<div class="br{" gb" if i in GAME else ""}" id="{i}w"><video class="clip" id="{i}" src="media/{s}" muted playsinline '
        f'data-start="{a:.2f}" data-duration="{b - a:.2f}" data-media-start="{m}" data-track-index="1" '
        f'style="object-position:{p}"></video></div>'
        for i, s, a, b, m, p in BROLL
    )
    letterbox = ""  # v4: no letterbox, the close shots fill the screen
    gamecss = "\n".join(f"      #{i} {{ transform: scale({FILL:.4f}); transform-origin: {origin(x)}; }}" for i, x in GAME.items())
    arrow = (
        '<svg width="120" height="78" viewBox="0 0 110 70"><path d="M8 35 H78 M58 12 L84 35 L58 58" fill="none" stroke="#000" stroke-width="22" '
        'stroke-linecap="round" stroke-linejoin="round"/><path d="M8 35 H78 M58 12 L84 35 L58 58" fill="none" stroke="#3dff6e" stroke-width="11" '
        'stroke-linecap="round" stroke-linejoin="round"/></svg>'
    )
    top_html = {
        "t_dest": '<div class="big">DESTRUYE<br /><span class="red">AMISTADES</span></div>',
        "t_rules": '<div class="big rules"><span id="r1">EMPUJA</span><br /><span id="r2">AL VACÍO</span><br /><span id="r3">SOBREVIVE</span></div>',
        "t_inv": '<div class="big">LE PAGUÉ <span class="green">$20</span><br />A UNA IA</div>',
        "t_goal": f'<div class="big">META: <span class="green" id="tg_k">$1.000</span></div><div class="lab" id="tg_date">ANTES DEL 31 DE MARZO</div>',
        "t_q": '<div class="big">¿A QUIÉN<br /><span class="hash">EMPUJARÍAS?</span></div>',
    }
    tops = "\n".join(
        f'<div class="clip top" id="{i}" data-start="{a:.2f}" data-duration="{b - a:.2f}" data-track-index="{8 + k % 2}"><div class="card">{top_html[i]}</div></div>'
        for k, (i, a, b) in enumerate(TOP)
    )
    zoom_js = "".join(f'tl.set("#carw",{{scale:{s}}},{t:.2f});' for t, s in ZOOM)
    fb = [x for x in BROLL if x[0] in ("b_f1", "b_f2", "b_f3")]
    t_inv_end = next(b for i, a, b in TOP if i == "t_inv")
    stamps = "\n".join(  # the first one waits for the top text to leave
        f'<div class="clip stamp red" id="st_{i}" data-start="{max(a + 0.04, t_inv_end):.2f}" data-duration="{b - max(a + 0.04, t_inv_end):.2f}" data-track-index="{13 + k % 2}" data-layout-allow-occlusion>ERROR</div>'  # over the game on purpose
        for k, (i, s, a, b, m, p) in enumerate(fb)
    )
    page = TEMPLATE
    for key, val in {
        "{{DUR}}": f"{DUR}",
        "{{VOICE}}": f"{VOICE}",
        "{{BROLL}}": broll,
        "{{LETTERBOX}}": letterbox,
        "{{GAMECSS}}": gamecss,
        "{{STAMPS}}": stamps,
        "{{TOPS}}": tops,
        "{{CAPS}}": "\n".join(cap_html),
        "{{CAPJS}}": "\n".join(cap_js),
        "{{ZOOMJS}}": zoom_js,
        "{{NOSE}}": f"{NOSE:.2f}",
        "{{PUM_HOOK}}": f"{PUM_HOOK:.2f}",
        "{{WIN}}": f"{WIN:.2f}",
        "{{END_PUSH}}": f"{END_PUSH:.2f}",
        "{{OK_A}}": f"{WIN:.2f}",
        "{{OK_D}}": f"{W(54) + 0.25 - WIN:.2f}",  # gone when META comes in
        "{{BADGE_A}}": f"{BADGE[0]:.2f}",
        "{{BADGE_B}}": f"{BADGE[1]:.2f}",
        "{{BADGE_D}}": f"{BADGE[1] - BADGE[0]:.2f}",
        "{{REPCSS}}": ", ".join(f"#{g}" for g in REPLAYS),
        "{{ARROW}}": arrow,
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
    <!-- OUT! Día 1 "destruir amistades" (TikTok). Generated by build.py: edit build.py, not this file. -->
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
      /* the Day 2 game clips fill the screen past their blurred bands (v4) */
{{GAMECSS}}
      #b_flyw, #b_replayw { z-index: 4; }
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
      .rules span { opacity: 0.35; }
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
{{LETTERBOX}}
{{STAMPS}}
      <div class="clip stamp green" id="st_ok" data-start="{{OK_A}}" data-duration="{{OK_D}}" data-track-index="15">¡FUNCIONA!</div>
      <div class="clip" id="badge" data-start="{{BADGE_A}}" data-duration="{{BADGE_D}}" data-track-index="10">DÍA 01 · <span>$0</span> / $1.000</div>
{{TOPS}}
      <div id="caps" class="clip" data-start="0" data-duration="{{VOICE}}" data-track-index="5" data-track-kind="captions">
{{CAPS}}
      </div>
    </div>
    <script>
      const tl = gsap.timeline({ paused: true });
      {{ZOOMJS}}
      // "programar": fast punch-in on his face
      tl.fromTo("#carw", { scale: 1.0 }, { scale: 1.22, duration: 0.18, ease: "power3.out", immediateRender: false }, {{NOSE}});
      // over the $20 bill the captions drop below it so the bill stays visible
      tl.set("#caps", { y: 200 }, @34 - 0.05);
      tl.set("#caps", { y: 0 }, @41 + 0.1);
      // b-roll: slow push-in so nothing sits still
      document.querySelectorAll(".br").forEach((el) => {
        const v = el.querySelector("video");
        const a = +v.dataset.start, d = +v.dataset.duration;
        tl.fromTo(el, { scale: 1.0 }, { scale: 1.06, duration: d, ease: "none" }, a);
      });
      // every push shakes the frame
      [["#b_hookw", {{PUM_HOOK}}], ["#b_pushw", @11 + 0.1], ["#b_winw", {{WIN}}], ["#b_goalw", {{END_PUSH}}]].forEach(([sel, t]) => {
        tl.fromTo(sel, { x: 0, y: 0 }, { x: 14, y: -10, duration: 0.05, yoyo: true, repeat: 3, ease: "power1.inOut", immediateRender: false }, t);
      });
      // top texts pop in and out
      document.querySelectorAll(".top").forEach((el) => {
        const a = +el.dataset.start, d = +el.dataset.duration;
        if (a === 0) tl.set(el, { opacity: 1 }, 0);
        else tl.fromTo(el, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.2, ease: "back.out(2)" }, a);
        tl.to(el, { opacity: 0, duration: 0.12 }, a + d - 0.12);
      });
      // the three rules light up as he says them
      [["#r1", @11], ["#r2", @14], ["#r3", @21]].forEach(([sel, t]) => {
        tl.to(sel, { opacity: 1, duration: 0.05 }, t);
        tl.fromTo(sel, { scale: 1.3 }, { scale: 1, duration: 0.18, ease: "back.out(3)", immediateRender: false }, t);
      });
      // money and date pulse on their words
      tl.fromTo("#tg_k", { scale: 1 }, { scale: 1.25, duration: 0.15, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, @59);
      // stamps
      document.querySelectorAll(".stamp").forEach((el) => {
        const a = +el.dataset.start, d = +el.dataset.duration;
        tl.fromTo(el, { opacity: 0, scale: 2.2 }, { opacity: 1, scale: 1, duration: 0.14, ease: "power3.in" }, a);
        tl.to(el, { opacity: 0, duration: 0.1 }, a + d - 0.1);
      });
      // series counter, small, while nothing else is on top
      tl.fromTo("#badge", { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.2, ease: "back.out(2)" }, {{BADGE_A}});
      tl.to("#badge", { opacity: 0, duration: 0.15 }, {{BADGE_B}} - 0.15);
      // close slow shots drift in
      document.querySelectorAll("{{REPCSS}}").forEach((v) => {
        tl.fromTo(v, { scale: 1.0 }, { scale: 1.12, duration: +v.dataset.duration, ease: "none" }, +v.dataset.start);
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
