"""Convert Blender PNG frames to WebP for the site: 1000px and 600px sets (parallel)."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parent.parent
SETS = [(state, size, suffix) for state in ("neutral", "acted") for size, suffix in ((1000, ""), (600, "-600"))]


def convert(job):
    png, size, out = job
    im = Image.open(png).convert("RGBA")
    if im.width != size:
        im = im.resize((size, size), Image.LANCZOS)
    dst = Path(out) / (Path(png).stem + ".webp")
    im.save(dst, "WEBP", quality=72, method=4, alpha_quality=50)
    return dst.stat().st_size


if __name__ == "__main__":
    jobs, groups = [], {}
    for state, size, suffix in SETS:
        out = root / "site" / "assets" / "case" / f"{state}{suffix}"
        out.mkdir(parents=True, exist_ok=True)
        for png in sorted((root / "blender" / "render" / state).glob("*.png")):
            groups.setdefault(f"{state}{suffix}", []).append(len(jobs))
            jobs.append((str(png), size, str(out)))
    with ProcessPoolExecutor() as pool:
        sizes = list(pool.map(convert, jobs, chunksize=4))
    for name, idx in groups.items():
        print(f"{name}: {len(idx)} frames, avg {sum(sizes[i] for i in idx) / len(idx) / 1024:.0f} KB")
