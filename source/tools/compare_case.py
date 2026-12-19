# Side-by-side of case renders composited on the page's ink (#01051E). Usage: compare_case.py out.png a.png b.png ...
import sys
from PIL import Image
out, paths = sys.argv[1], sys.argv[2:]
ims = []
for p in paths:
    im = Image.open(p).convert("RGBA").resize((700, 700))
    bg = Image.new("RGBA", im.size, (1, 5, 30, 255)); bg.alpha_composite(im); ims.append(bg)
sheet = Image.new("RGB", (700 * len(ims), 700))
for i, im in enumerate(ims): sheet.paste(im.convert("RGB"), (700 * i, 0))
sheet.save(out)
