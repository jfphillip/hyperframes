#!/usr/bin/env python3
"""Convert an iPhone HDR (HLG) take to SDR with the color the iPhone shows: no extra filters.

    python3 tools/hdr_to_sdr.py IMG_7798.mov out-d01d/media/IMG_7798.mp4            # room takes (default: iphone)
    python3 tools/hdr_to_sdr.py IMG_7770.mov out-d01c/media/billete.mp4 --curve hable  # bright close highlights

Pipe's rule (knowledge/user-preferences/look-brillante.md): his skin and objects keep the color he sees on the iPhone.
- Without a tone map the HLG file looks grey and dull ("opaco", 2026-12-11).
- `tonemap=mobius:desat=0`, npl=203, on the $20 bill takes: too bright, orange skin, washed-out bill (2026-12-12).
  `hable`, npl=100, fixed that take.
- `hable`, npl=100, on a room take (IMG_7798): "otra vez estás poniendo el color opaco, usa el color normal del
  iPhone" (2026-12-19). Hable flattens the mid-tones: grey walls, dull skin.
- The takes carry Dolby Vision 8.4 metadata (the iPhone's own per-scene mapping). Rendered with it (libplacebo,
  apply_dolbyvision) the room take comes out bright, with white walls, close to `iphone` below; libplacebo itself
  is not usable here (software Vulkan draws stripes). `iphone` = BT.2408 reference white (203 nits) to SDR white,
  mobius roll-off with its default highlight desaturation.
Files that are already SDR (an iPhone export) are only re-encoded: that is already the iPhone's color.
"""

import json
import subprocess
import sys

CURVES = {"iphone": (203, "mobius"), "hable": (100, "hable")}


def vf_hdr(curve):
    npl, tm = CURVES[curve]
    return (
        f"zscale=t=linear:npl={npl},format=gbrpf32le,zscale=p=bt709,tonemap=tonemap={tm},"
        "zscale=t=bt709:m=bt709:r=tv:d=error_diffusion,format=yuv420p,scale=1080:1920,setsar=1"
    )
VF_SDR = "scale=1080:1920,setsar=1,format=yuv420p"


def is_hdr(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=color_transfer", "-of", "json", path],
        capture_output=True, text=True, check=True,
    ).stdout
    trc = json.loads(out)["streams"][0].get("color_transfer", "")
    return trc in ("arib-std-b67", "smpte2084")


def main():
    args = sys.argv[1:]
    curve = "iphone"
    if "--curve" in args:
        k = args.index("--curve")
        curve = args[k + 1]
        del args[k : k + 2]
    if len(args) != 2 or curve not in CURVES:
        sys.exit(__doc__)
    src, dst = args
    hdr = is_hdr(src)
    vf = vf_hdr(curve) if hdr else VF_SDR
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", src, "-map", "0:v:0", "-map", "0:a:0?", "-vf", vf,
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
         "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-r", "30", "-c:a", "aac", "-b:a", "192k", dst],
        check=True,
    )
    print(f"{dst}: {f'HDR tone-mapped ({curve})' if hdr else 'SDR re-encoded'}")


if __name__ == "__main__":
    main()
