#!/usr/bin/env python3
"""Convert an iPhone HDR (HLG) take to SDR with its real colors: no brightening, no color filters.

    python3 tools/hdr_to_sdr.py IMG_7770.mov out-d01c/media/billete.mp4

Pipe's rule (knowledge/user-preferences/look-brillante.md): his skin and objects keep the color he sees.
- Without a tone map the HLG file looks grey and dull ("opaco", 2026-12-11).
- With `tonemap=mobius:desat=0` and npl=203 it looked too bright, orange skin, washed-out $20 bill (2026-12-12).
- This recipe (npl=100, hable, default highlight desaturation) keeps skin natural and the bill green and white.
Files that are already SDR are copied through a plain re-encode.
"""

import json
import subprocess
import sys

VF_HDR = (
    "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable,"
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
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, dst = sys.argv[1], sys.argv[2]
    vf = VF_HDR if is_hdr(src) else VF_SDR
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", src, "-map", "0:v:0", "-map", "0:a:0?", "-vf", vf,
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
         "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-r", "30", "-c:a", "aac", "-b:a", "192k", dst],
        check=True,
    )
    print(f"{dst}: {'HDR tone-mapped (hable, npl=100)' if vf == VF_HDR else 'SDR re-encoded'}")


if __name__ == "__main__":
    main()
