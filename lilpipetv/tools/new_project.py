#!/usr/bin/env python3
"""Scaffold a new LilPipeTv short from the shared library.

    python3 tools/new_project.py cavar-abajo --title "Nunca caves<br />hacia abajo" --duration 45

Creates lilpipetv/<name>/ with:
  index.html          the bright Minecraft base template (library/reusable-templates/short-mc)
  lib/                a copy of library/engine (three, gsap, mc.js, fontmap.js, post/)
  brief.md            the INVESTIGAR + PLANIFICAR sheet of the production cycle
  hyperframes.json, package.json, meta.json
and learning/project-reviews/<name>.md, the review record the cycle fills in.
Then it fetches the Minecraft textures (tools/mc_assets.py) unless --no-assets.
"""

import argparse
import datetime as dt
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIB = ROOT / "library"
HF_VERSION = "0.8.220"  # the CLI version the existing projects pin


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("name", help="folder name, kebab-case")
    ap.add_argument("--title", default="Título del short")
    ap.add_argument("--duration", type=float, default=30)
    ap.add_argument("--format", default="cine", help="cine | pov | explicacion (goes into the review record)")
    ap.add_argument("--no-assets", action="store_true", help="skip downloading Minecraft textures")
    ap.add_argument("--root", default=str(ROOT), help="lilpipetv folder (tests point this elsewhere)")
    a = ap.parse_args()

    root = Path(a.root)
    dest = root / a.name
    if dest.exists():
        sys.exit(f"{dest} already exists")
    if a.duration > 60:
        print("warning: the channel's Shorts are capped at 60 s by the user's rule", file=sys.stderr)
    today = dt.date.today().isoformat()

    dest.mkdir(parents=True)
    shutil.copytree(LIB / "engine", dest / "lib")
    (dest / "assets").mkdir()
    dur = f"{a.duration:g}"
    html = (LIB / "reusable-templates" / "short-mc" / "index.html").read_text(encoding="utf-8")
    (dest / "index.html").write_text(html.replace("{{DURATION}}", dur).replace("{{CAPDUR}}", f"{max(0.5, min(3.0, a.duration - 1)):g}").replace("{{TITLE}}", a.title), encoding="utf-8")
    brief = (LIB / "reusable-templates" / "brief.md").read_text(encoding="utf-8")
    (dest / "brief.md").write_text(brief.replace("{{NAME}}", a.name).replace("{{DATE}}", today), encoding="utf-8")
    (dest / "hyperframes.json").write_text(
        json.dumps(
            {
                "$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
                "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
                "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"},
                "media": {"autoProxy": True},
            },
            indent=2,
        )
        + "\n"
    )
    scripts = {k: f"npx --yes hyperframes@{HF_VERSION} {k if k != 'dev' else 'preview'}" for k in ("dev", "check", "render")}
    (dest / "package.json").write_text(
        json.dumps({"name": a.name, "private": True, "type": "module", "scripts": scripts}, indent=2) + "\n"
    )
    (dest / "meta.json").write_text(
        json.dumps({"id": a.name, "name": a.name, "createdAt": dt.datetime.now(dt.timezone.utc).isoformat()}, indent=2)
        + "\n"
    )

    review = root / "learning" / "project-reviews" / f"{a.name}.md"
    review.parent.mkdir(parents=True, exist_ok=True)
    if not review.exists():
        tpl = (LIB / "reusable-templates" / "project-review.md").read_text(encoding="utf-8")
        review.write_text(
            tpl.replace("{{NAME}}", a.name).replace("{{DATE}}", today).replace("{{FORMAT}}", a.format),
            encoding="utf-8",
        )

    print(f"created {dest}")
    print(f"review record: {review}")
    if not a.no_assets:
        subprocess.run([sys.executable, str(ROOT / "tools" / "mc_assets.py"), str(dest), "--all"], check=False)


if __name__ == "__main__":
    main()
