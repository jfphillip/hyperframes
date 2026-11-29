"""Tests for the LilPipeTv production system.

Run from lilpipetv/:  python3 -m unittest discover -s tools/tests
No network: channel.py is tested on synthetic snapshots; review.py on videos made with ffmpeg.
"""

import contextlib
import hashlib
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent
ROOT = TOOLS.parent
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(ROOT / "library" / "sound-design"))

import audit  # noqa: E402
import channel  # noqa: E402
import critique  # noqa: E402
import kb  # noqa: E402
import mc_assets  # noqa: E402
import review  # noqa: E402
import sfxlib  # noqa: E402

HAS_FFMPEG = shutil.which("ffmpeg") is not None


def quiet(fn, *args):
    """Run fn, swallow its stdout and SystemExit; return the exit code."""
    with contextlib.redirect_stdout(io.StringIO()):
        try:
            fn(*args)
        except SystemExit as e:
            return e.code or 0
    return 0


class Memory(unittest.TestCase):
    def test_repo_memory_is_valid(self):
        errors, _ = kb.validate(kb.entries())
        self.assertEqual(errors, [])

    def test_index_is_current(self):
        self.assertTrue(kb.index_matches((ROOT / "INDEX.md").read_text(encoding="utf-8"), kb.build_index(kb.entries())))

    def test_search_recovers_user_preferences(self):
        q = kb.tokens("se ve oscuro")
        ranked = sorted(((kb.score(e, kb.tokens("oscuro")), e) for e in kb.entries()), key=lambda x: -x[0])
        self.assertEqual(ranked[0][1]["meta"]["id"], "look-brillante")
        self.assertTrue(q)
        voice = max(kb.entries(), key=lambda e: kb.score(e, kb.tokens("voz heygen")))
        self.assertEqual(voice["meta"]["id"], "voz-pipe")

    def test_validator_catches_bad_entries(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "knowledge" / "x" / "bad.md"
            p.parent.mkdir(parents=True)
            p.write_text(
                "---\nid: bad\ntitle: t\ntype: opinion\nconfidence: altisima\nupdated: 2026-13-01\ntags: [a]\n---\nbody\n",
                encoding="utf-8",
            )
            q = Path(d) / "knowledge" / "x" / "fact.md"
            q.write_text(
                "---\nid: fact\ntitle: t\ntype: hecho\nconfidence: alta\nsource: s\ncontext: c\nevidence: Pendiente\n"
                "limitations: l\nresults: r\nupdated: 2026-11-01\ntags: [a]\nsummary: s\n---\n",
                encoding="utf-8",
            )
            errors, _ = kb.validate(kb.entries(Path(d)))
            text = "\n".join(errors)
            for needle in ("missing 'source'", "type 'opinion'", "confidence 'altisima'", "not YYYY-MM-DD", "needs evidence"):
                self.assertIn(needle, text)

    def test_front_matter_parsing(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "e.md"
            p.write_text('---\nid: e\ntitle: "Con: dos puntos"\ntags: [a, b]\n---\n# body\n', encoding="utf-8")
            meta, body = kb.parse(p)
            self.assertEqual(meta["title"], "Con: dos puntos")
            self.assertEqual(meta["tags"], ["a", "b"])
            self.assertTrue(body.startswith("# body"))


class Critique(unittest.TestCase):
    def _fill(self, score=18, evidence="t=1.2 s en frame-1s.png se ve el conflicto"):
        return {
            n: {c: {"score": score, "evidence": evidence, "fix": "" if score >= 16 else "arreglo"} for c in spec["criteria"]}
            for n, spec in critique.RUBRIC["critics"].items()
        }

    def _run(self, data, with_gates=None):
        with tempfile.TemporaryDirectory() as d:
            old = critique.ROOT
            critique.ROOT = Path(d)
            try:
                if with_gates is not None:
                    rv = Path(d) / data["project"] / "review"
                    rv.mkdir(parents=True)
                    (rv / "review.json").write_text(json.dumps({"gates": with_gates}))
                f = Path(d) / "c.json"
                f.write_text(json.dumps(data, ensure_ascii=False))
                code = quiet(critique.score, str(f))
                return code, f.with_suffix(".md").read_text(encoding="utf-8")
            finally:
                critique.ROOT = old

    def test_good_scores_with_passing_gates_deliver(self):
        code, md = self._run({"project": "p", "round": 1, "critics": self._fill()}, with_gates=[{"gate": "x", "ok": True, "level": "fail"}])
        self.assertEqual(code, 0)
        self.assertIn("ENTREGAR", md)

    def test_no_review_json_blocks_delivery(self):
        code, md = self._run({"project": "p", "round": 1, "critics": self._fill()})
        self.assertEqual(code, 1)
        self.assertIn("MEJORAR", md)

    def test_predictions_are_rejected(self):
        code, md = self._run(
            {"project": "p", "round": 1, "critics": self._fill(evidence="seguro que se hará viral con 2 millones")},
            with_gates=[],
        )
        self.assertIn("prediction", md)
        self.assertEqual(code, 1)

    def test_low_scores_at_last_round_say_rethink(self):
        code, md = self._run({"project": "p", "round": 3, "critics": self._fill(score=10)}, with_gates=[])
        self.assertIn("REPENSAR", md)


class Channel(unittest.TestCase):
    def test_outliers_are_relative_to_median(self):
        snap = {"videos": [{"id": str(i), "title": str(i), "views": v} for i, v in enumerate([100, 200, 300, 400, 3000])]}
        s = channel.stats(snap)
        self.assertEqual(s["median"], 300)
        self.assertEqual(snap["videos"][-1]["x_median"], 10.0)


class Sound(unittest.TestCase):
    def test_every_effect_renders_and_is_deterministic(self):
        def render():
            names = sfxlib.catalog()
            sfxlib.start(len(names) * 1.2 + 1)
            for i, n in enumerate(names):
                fn = getattr(sfxlib, n)
                fn(*sfxlib._demo_args(fn, i * 1.2))
            return hashlib.md5(sfxlib.out.tobytes()).hexdigest(), names

        h1, names = render()
        h2, _ = render()
        self.assertGreaterEqual(len(names), 40)
        self.assertEqual(h1, h2)


class Assets(unittest.TestCase):
    def test_manifest_covers_every_project_reference(self):
        for p in ROOT.iterdir():
            if (p / "index.html").exists():
                unknown = [r for r in mc_assets.referenced(p) if r not in mc_assets.MANIFEST]
                self.assertEqual(unknown, [], p.name)

    def test_textures_are_not_tracked(self):
        out = subprocess.run(["git", "ls-files", "lilpipetv"], cwd=ROOT.parent, capture_output=True, text=True).stdout
        self.assertNotIn("/assets/mc/", out)


class Scaffold(unittest.TestCase):
    def test_new_project_fills_every_placeholder(self):
        with tempfile.TemporaryDirectory() as d:
            subprocess.run(
                [sys.executable, str(TOOLS / "new_project.py"), "demo", "--duration", "8", "--no-assets", "--root", d],
                check=True,
                capture_output=True,
            )
            proj = Path(d) / "demo"
            for f in ("index.html", "brief.md", "hyperframes.json", "package.json", "meta.json", "lib/mc.js", "lib/post/OutputPass.js"):
                self.assertTrue((proj / f).exists(), f)
            html = (proj / "index.html").read_text(encoding="utf-8")
            self.assertNotIn("{{", html)
            self.assertIn('data-duration="8"', html)
            self.assertIn("NoToneMapping", html)
            meta, _ = kb.parse(Path(d) / "learning" / "project-reviews" / "demo.md")
            self.assertEqual(meta["type"], "registro")


@unittest.skipUnless(HAS_FFMPEG, "ffmpeg not installed")
class Review(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        d = Path(cls.tmp.name)
        cls.bright = d / "bright.mp4"
        cls.dark = d / "dark.mp4"
        src = ["-f", "lavfi", "-i", "color=c=0x8fc0f0:s=1080x1920:d=3:r=30,drawbox=x=300:y=700:w=480:h=520:c=0x4a8a30:t=fill"]
        aud = ["-f", "lavfi", "-i", "sine=f=440:d=3"]
        enc = ["-af", "loudnorm=I=-14:TP=-1.5", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest"]
        subprocess.run(["ffmpeg", "-y", "-v", "error", *src, *aud, *enc, str(cls.bright)], check=True)
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-i", str(cls.bright), "-vf", "vignette=PI/3.2,eq=gamma=0.8", "-c:a", "copy", str(cls.dark)],
            check=True,
        )

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def gates(self, video):
        r = review.review(video, Path(self.tmp.name) / (video.stem + "-rev"))
        return r, {g["gate"]: g for g in r["gates"]}

    def test_bright_video_passes(self):
        r, g = self.gates(self.bright)
        self.assertEqual(r["verdict"], "PASA", r["gates"])
        self.assertTrue(g["edge_center_ratio_min"]["ok"])
        self.assertTrue((Path(self.tmp.name) / "bright-rev" / "frame-0s.png").exists())

    def test_vignette_is_flagged(self):
        _, g = self.gates(self.dark)
        self.assertFalse(g["edge_center_ratio_min"]["ok"])


class SystemAudit(unittest.TestCase):
    def test_audit_has_no_errors(self):
        self.assertEqual(quiet(audit.main, []), 0)


if __name__ == "__main__":
    unittest.main()
