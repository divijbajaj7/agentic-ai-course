"""Pull clean, un-branded images out of the Outskill-branded source deck.

Every logo-baked slide in the source layers a full-bleed 1920x1080 screenshot
(Outskill logo burned into the pixels) on top of the clean source asset. The
screenshot is identifiable purely by geometry, so we skip it and keep what's
underneath. The source pptx is only ever read.
"""

import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

from PIL import Image

P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "Engineering MM - Session 1 - v3.pptx"
OUT = Path(__file__).resolve().parent / "assets"

# The Outskill wordmark and dot-mark, placed as ordinary pictures.
LOGOS = {"image39.png", "image65.png", "image9.png", "image41.png", "image88.png"}

# Full-bleed logo-baked screenshot: offset (-45000, -27575), ext 9234002 x 5198649.
FULLBLEED_EXT = (9234002, 5198649)

# slide number -> {source media name: output name}
WANTED = {
    33: {"__auto__": "job_ai_agents_only.png"},   # Firecrawl "AI agents only" posting
    34: {"image70.png": "billboard_artisan.png"},  # SF billboard photo
    36: {"image74.png": "swebench.png"},           # coding-agent landscape
    6: {"__auto__": "divij_slide_raw.png"},       # cropped down to the headshot below
    # agentic-pattern diagrams (clean art underneath the logo-baked screenshot)
    47: {"image91.png": "pattern_basic.png"},
    49: {"image94.png": "pattern_router.png"},
    51: {"image97.png": "pattern_toolcalling.png"},
    53: {"image100.png": "pattern_multiagent.png"},
    55: {"image103.png": "pattern_autonomous.png"},
}

# output name -> (source, fractional crop box) for assets that only exist logo-baked.
CROPS = {
    "divij_portrait.png": ("divij_slide_raw.png", (0.1556, 0.2253, 0.4222, 0.7708)),
}


def pictures_on(z, slide_no):
    """Yield (media_name, ext_cx, ext_cy) for every picture on a slide, in z-order."""
    rels = dict(
        re.findall(
            r'Id="([^"]+)"[^>]*Target="\.\./media/([^"]+)"',
            z.read(f"ppt/slides/_rels/slide{slide_no}.xml.rels").decode(),
        )
    )
    root = ET.fromstring(z.read(f"ppt/slides/slide{slide_no}.xml"))
    for pic in root.iter(P + "pic"):
        blip = pic.find(f"{P}blipFill/{A}blip")
        if blip is None:
            continue
        name = rels.get(blip.get(R + "embed"))
        xfrm = pic.find(f"{P}spPr/{A}xfrm")
        if name is None or xfrm is None:
            continue
        ext = xfrm.find(A + "ext")
        yield name, int(ext.get("cx")), int(ext.get("cy"))


def is_clean(name, cx, cy):
    if name in LOGOS:
        return False
    return (cx, cy) != FULLBLEED_EXT


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    z = zipfile.ZipFile(SRC)
    written = []

    for slide_no, mapping in WANTED.items():
        pics = [p for p in pictures_on(z, slide_no) if is_clean(*p)]
        if not pics:
            print(f"  !! slide {slide_no}: no clean picture found")
            continue
        auto = mapping.get("__auto__")
        for name, cx, cy in pics:
            if name in mapping:
                out_name = mapping[name]
            elif auto:
                # largest clean picture wins the auto slot
                biggest = max(pics, key=lambda p: p[1] * p[2])[0]
                if name != biggest:
                    continue
                out_name = auto
            else:
                continue
            dest = OUT / out_name
            dest.write_bytes(z.read(f"ppt/media/{name}"))
            written.append((out_name, name, dest.stat().st_size))

    for out_name, (raw, box) in CROPS.items():
        src = OUT / raw
        if not src.exists():
            print(f"  !! {out_name}: {raw} missing, skipped")
            continue
        im = Image.open(src)
        w, h = im.size
        px = (int(box[0] * w), int(box[1] * h), int(box[2] * w), int(box[3] * h))
        dest = OUT / out_name
        im.crop(px).save(dest)
        src.unlink()  # the raw slide still carries the old branding; don't ship it
        written.append((out_name, f"{raw} (cropped)", dest.stat().st_size))

    for out_name, src_name, size in written:
        print(f"  {out_name:<28} <- {src_name:<16} {size / 1024:>8.0f} KB")
    print(f"\n{len(written)} assets -> {OUT}")


if __name__ == "__main__":
    main()
