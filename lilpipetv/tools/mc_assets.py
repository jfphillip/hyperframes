#!/usr/bin/env python3
"""Fetch the Minecraft textures a LilPipeTv project uses, from the user's own game version.

The textures come from the official client jar of the version the user plays
(26.4-snapshot-8, from the version JSON they shared). Mojang's EULA does not allow
redistributing them, so they live only in each project's ``assets/mc/`` (gitignored)
and in a local cache outside the repo. Containers are wiped between sessions: run
this before rendering any project that shows real Minecraft.

    python3 tools/mc_assets.py mama            # copy the textures mama needs
    python3 tools/mc_assets.py mama --all      # copy the whole known set
    python3 tools/mc_assets.py --check mama    # report which referenced files are missing

The jar is downloaded once to ~/.cache/lilpipetv/client.jar and verified by sha1.
"""

import argparse
import hashlib
import os
import re
import sys
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # lilpipetv/
JAR_URL = (
    "https://piston-data.mojang.com/v1/objects/"
    "20d822c927fd9b3246f72b5af93b1e4f8e410d74/client.jar"
)
JAR_SHA1 = "20d822c927fd9b3246f72b5af93b1e4f8e410d74"
JAR_SIZE = 42514822
CACHE = Path(os.environ.get("LILPIPETV_CACHE", Path.home() / ".cache" / "lilpipetv"))
T = "assets/minecraft/textures/"

# local path under assets/mc/  ->  path inside the jar
BLOCKS = """grass_block_top grass_block_side grass_block_side_overlay dirt stone cobblestone
oak_log oak_log_top oak_leaves oak_planks diamond_block lava_still deepslate
deepslate_diamond_ore coal_ore iron_ore gravel polished_blackstone_bricks polished_blackstone
gold_block red_wool white_wool barrel_side barrel_top dirt_path_side dirt_path_top iron_bars
spruce_planks stone_bricks""".split()
MANIFEST = {f"block/{b}.png": f"{T}block/{b}.png" for b in BLOCKS}
MANIFEST.update({f"block/destroy_stage_{i}.png": f"{T}block/destroy_stage_{i}.png" for i in range(10)})
MANIFEST.update({f"particle/explosion_{i}.png": f"{T}particle/explosion_{i}.png" for i in range(16)})
MANIFEST.update(
    {f"item/{n}.png": f"{T}item/{n}.png" for n in "diamond paper gold_ingot diamond_pickaxe iron_pickaxe".split()}
)
MANIFEST.update(
    {f"skins/{n}.png": f"{T}entity/player/wide/{n}.png" for n in "alex ari kai noor steve efe makena sunny zuri".split()}
)
MANIFEST.update(
    {
        "entity/creeper.png": f"{T}entity/creeper/creeper.png",
        "gui/hotbar.png": f"{T}gui/sprites/hud/hotbar.png",
        "gui/hotbar_selection.png": f"{T}gui/sprites/hud/hotbar_selection.png",
        "gui/crosshair.png": f"{T}gui/sprites/hud/crosshair.png",
        "gui/food_full.png": f"{T}gui/sprites/hud/food_full.png",
        "gui/experience_bar_background.png": f"{T}gui/sprites/hud/experience_bar_background.png",
        "gui/heart_full.png": f"{T}gui/sprites/hud/heart/full.png",
        "gui/heart_half.png": f"{T}gui/sprites/hud/heart/half.png",
        "gui/heart_container.png": f"{T}gui/sprites/hud/heart/container.png",
        "gui/ping_1.png": f"{T}gui/sprites/icon/ping_1.png",
        "gui/ping_5.png": f"{T}gui/sprites/icon/ping_5.png",
        "gui/ping_unknown.png": f"{T}gui/sprites/icon/ping_unknown.png",
        "gui/button.png": f"{T}gui/sprites/widget/button.png",
        "gui/button_highlighted.png": f"{T}gui/sprites/widget/button_highlighted.png",
        "gui/menu_background.png": f"{T}gui/menu_background.png",
        "gui/generic_54.png": f"{T}gui/container/generic_54.png",
        "gui/advancement.png": f"{T}gui/sprites/toast/advancement.png",
        "gui/ascii.png": f"{T}font/ascii.png",
        "gui/accented.png": f"{T}font/accented.png",
        "env/sun.png": f"{T}environment/celestial/sun.png",
        "env/clouds.png": f"{T}environment/clouds.png",
    }
)

# lib/mc.js blockMaterials() loads these by name from the directory it is given
MATERIAL_BLOCKS = """grass_block_top grass_block_side dirt stone cobblestone oak_log oak_log_top
oak_leaves oak_planks diamond_block lava_still""".split()

REF = re.compile(r"assets/mc/([A-Za-z0-9_./${}-]+?\.png)")


def sha1(path):
    h = hashlib.sha1()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def ensure_jar():
    jar = CACHE / "client.jar"
    if jar.exists() and jar.stat().st_size == JAR_SIZE and sha1(jar) == JAR_SHA1:
        return jar
    CACHE.mkdir(parents=True, exist_ok=True)
    tmp = jar.with_suffix(".part")
    print(f"downloading client jar ({JAR_SIZE // 1_000_000} MB) ...", file=sys.stderr)
    for attempt in range(4):
        try:
            urllib.request.urlretrieve(JAR_URL, tmp)
            break
        except OSError as e:  # network hiccup: retry with backoff
            print(f"  attempt {attempt + 1} failed: {e}", file=sys.stderr)
            if attempt == 3:
                raise
            import time

            time.sleep(5 * 2**attempt)
    got = sha1(tmp)
    if got != JAR_SHA1:
        tmp.unlink()
        sys.exit(f"sha1 mismatch: expected {JAR_SHA1}, got {got}")
    tmp.replace(jar)
    return jar


def expand(ref):
    """Turn a template reference like block/destroy_stage_${i}.png into manifest keys."""
    if "$" not in ref:
        return [ref]
    prefix = ref.split("$", 1)[0]
    return [k for k in MANIFEST if k.startswith(prefix)]


def referenced(project):
    refs = set()
    for f in list(project.glob("*.html")) + list(project.glob("lib/*.js")):
        for m in REF.finditer(f.read_text(encoding="utf-8", errors="ignore")):
            refs.update(expand(m.group(1)))
        if "blockMaterials(" in f.read_text(encoding="utf-8", errors="ignore"):
            refs.update(f"block/{b}.png" for b in MATERIAL_BLOCKS)
    return sorted(refs)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("project", help="project folder name under lilpipetv/ (or a path)")
    ap.add_argument("--all", action="store_true", help="copy every known texture, not only referenced ones")
    ap.add_argument("--check", action="store_true", help="only report missing files; download nothing")
    a = ap.parse_args()
    project = (Path(a.project) if Path(a.project).is_dir() else ROOT / a.project).resolve()
    if not project.is_dir():
        sys.exit(f"no project at {project}")
    wanted = sorted(MANIFEST) if a.all else referenced(project)
    if any(w.startswith("gui/") for w in wanted) and not a.all:
        # fontmap.js reads gui/ascii.png and gui/accented.png by name, not by literal path
        wanted = sorted(set(wanted) | {"gui/ascii.png", "gui/accented.png"})
    unknown = [w for w in wanted if w not in MANIFEST]
    dest = project / "assets" / "mc"
    missing = [w for w in wanted if not (dest / w).exists()]
    if a.check:
        print(f"{project.name}: {len(wanted)} referenced, {len(missing)} missing, {len(unknown)} not in manifest")
        for w in unknown:
            print("  NOT IN MANIFEST:", w)
        for w in missing:
            print("  missing:", w)
        sys.exit(1 if missing or unknown else 0)
    if not missing:
        print(f"{project.name}: all {len(wanted)} textures present")
        return
    jar = ensure_jar()
    copied = 0
    with zipfile.ZipFile(jar) as z:
        names = set(z.namelist())
        for w in missing:
            src = MANIFEST.get(w)
            if not src or src not in names:
                print("  not found in jar:", w, file=sys.stderr)
                continue
            out = dest / w
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(z.read(src))
            copied += 1
    print(f"{project.name}: copied {copied} of {len(missing)} missing textures into {dest}")


if __name__ == "__main__":
    main()
