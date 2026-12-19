"""Record a guided scroll through the concept page as an MP4.

Uses Chrome (for H.264 hero footage) and a full-resolution screenshot loop, so frames are captured
at device pixels with their real timestamps, then assembled into a constant 30 fps video.

usage: python tools/record_scroll.py desktop|phone
"""
import asyncio
import base64
import shutil
import subprocess
import sys
import time
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent
MODE = sys.argv[1] if len(sys.argv) > 1 else "desktop"
VIEW = {
    "desktop": dict(viewport={"width": 1440, "height": 810}, device_scale_factor=4 / 3),
    "phone": dict(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True),
}[MODE]
FRAMES = ROOT / "review" / "recording" / f"frames-{MODE}"
OUT = ROOT / "deliverables" / f"nash-healthcare-concept-{MODE}.mp4"

SCROLL_JS = """
window.glide = (y, ms) => new Promise((done) => {
  const y0 = scrollY, t0 = performance.now();
  const ease = (t) => (t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
  const tick = (now) => {
    const t = Math.min(1, (now - t0) / ms);
    scrollTo(0, y0 + (y - y0) * ease(t));
    t < 1 ? requestAnimationFrame(tick) : done();
  };
  requestAnimationFrame(tick);
});
window.centerOf = (sel, i = 0) => {
  const el = document.querySelectorAll(sel)[i], r = el.getBoundingClientRect();
  return Math.round(scrollY + r.top + r.height / 2 - innerHeight / 2);
};
window.topOf = (sel) => Math.round(scrollY + document.querySelector(sel).getBoundingClientRect().top);
true;
"""


async def main():
    shutil.rmtree(FRAMES, ignore_errors=True)
    FRAMES.mkdir(parents=True)
    OUT.parent.mkdir(exist_ok=True)
    srv = subprocess.Popen([sys.executable, "-m", "http.server", "8768", "--directory", str(ROOT / "site")],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    frames = []
    end_ts = 0.0
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(channel="chrome")
            ctx = await browser.new_context(**VIEW)
            page = await ctx.new_page()
            await page.goto("http://localhost:8768/index.html")
            await page.wait_for_timeout(2500)  # fonts, first case frame, hero footage
            await page.evaluate(SCROLL_JS)
            playing = await page.evaluate("document.querySelector('.hero').classList.contains('has-video')")
            print("hero footage playing:", playing)

            cdp = await ctx.new_cdp_session(page)
            # The DevTools screencast only delivers CSS-pixel frames, so capture full device-pixel
            # screenshots in a loop instead (fast in headless Chrome), each with its real time.
            recording = True

            async def capture():
                while recording:
                    path = FRAMES / f"{len(frames):05d}.jpg"
                    await page.screenshot(path=str(path), type="jpeg", quality=92, scale="device", animations="allow", caret="initial")
                    frames.append((path, time.time()))

            grabber = asyncio.ensure_future(capture())

            async def hold(ms):
                await page.wait_for_timeout(ms)

            async def glide(expr, ms):
                y = await page.evaluate(expr)
                await page.evaluate(f"glide({y}, {ms})")

            await hold(3500)                                   # hero, footage looping
            await glide("topOf('#custody')", 1800)             # into the custody chain
            await hold(1800)
            for i, dwell in enumerate((2200, 2000, 2000, 2600, 3400, 2400)):
                await glide(f"centerOf('.step', {i})", 1500 if i else 1700)
                await hold(dwell)
            await glide("topOf('.made')", 1800)
            await hold(3200)

            end_ts = time.time()
            recording = False
            await grabber
            await page.wait_for_timeout(300)
            await browser.close()
    finally:
        srv.terminate()

    # concat list with each frame's real duration, then resample to a constant 30 fps
    lst = FRAMES / "list.txt"
    lines = []
    for (path, t), nxt in zip(frames, frames[1:] + [(None, end_ts)]):
        lines += [f"file '{path.name}'", f"duration {max(nxt[1] - t, 1 / 120):.4f}"]
    lines.append(f"file '{frames[-1][0].name}'")
    lst.write_text("\n".join(lines), encoding="utf-8")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-vf", "fps=30,format=yuv420p,scale=trunc(iw/2)*2:trunc(ih/2)*2",
                    "-c:v", "libx264", "-crf", "18", "-preset", "slow", "-movflags", "+faststart", str(OUT)],
                   check=True)
    dur = frames[-1][1] - frames[0][1]
    print(f"{OUT.name}: {len(frames)} captured frames over {dur:.1f}s ({len(frames) / dur:.0f} fps captured), "
          f"{OUT.stat().st_size / 1e6:.1f} MB")


asyncio.run(main())
