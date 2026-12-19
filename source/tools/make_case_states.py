# Builds docs/onepager/case-states.jpg: the case in both states on the page's ink,
# cropped to the shared alpha bounding box. Usage: python tools/make_case_states.py [frame]
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
frame = sys.argv[1] if len(sys.argv) > 1 else "026"
ims = [Image.open(ROOT / f"blender/render/{s}/{frame}.png").convert("RGBA") for s in ("neutral", "acted")]
box = None
for im in ims:
    b = im.getchannel("A").point(lambda a: 255 if a > 20 else 0).getbbox()
    box = b if box is None else (min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3]))
pad = 30
box = (max(0, box[0] - pad), max(0, box[1] - pad), box[2] + pad, box[3] + pad)
tiles = []
for im in ims:
    bg = Image.new("RGBA", im.size, (1, 5, 30, 255)); bg.alpha_composite(im); tiles.append(bg.crop(box))
w, h = tiles[0].size
sheet = Image.new("RGB", (w * 2, h), (1, 5, 30))
for i, t in enumerate(tiles): sheet.paste(t.convert("RGB"), (w * i, 0))
sheet = sheet.resize((850, round(850 * h / (w * 2))), Image.LANCZOS)
sheet.save(ROOT / "docs/onepager/case-states.jpg", quality=90)
print("case-states.jpg", sheet.size)
