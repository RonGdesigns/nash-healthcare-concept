"""Render review: desktop and phone screenshots of the hero and custody steps."""
import asyncio, sys, subprocess, time
from pathlib import Path
from playwright.async_api import async_playwright
root = Path(__file__).resolve().parent.parent
out = root / "review" / (sys.argv[1] if len(sys.argv) > 1 else "pass1")
out.mkdir(parents=True, exist_ok=True)
srv = subprocess.Popen([sys.executable, "-m", "http.server", "8765", "--directory", str(root / "site")], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.5)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, w, h, s, rm in (("desk", 1440, 900, 1, "no-preference"), ("mob", 390, 844, 2, "no-preference"), ("desk-rm", 1440, 900, 1, "reduce")):
            pg = await b.new_page(viewport={"width": w, "height": h}, device_scale_factor=s, reduced_motion=rm)
            errs = []
            pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            await pg.goto("http://localhost:8765/index.html", wait_until="load"); await pg.wait_for_timeout(2500)
            await pg.screenshot(path=str(out / f"{name}-hero.png"))
            steps = await pg.evaluate("[...document.querySelectorAll('.step')].map(s => s.getBoundingClientRect().top + scrollY + s.offsetHeight/2)")
            for i, y in enumerate(steps):
                await pg.evaluate(f"window.scrollTo(0, {y} - innerHeight/2)")
                await pg.wait_for_timeout(120 if i == 4 else 1200)
                await pg.screenshot(path=str(out / f"{name}-step{i+1}.png"))
                if i == 4:
                    await pg.wait_for_timeout(1100)
                    await pg.screenshot(path=str(out / f"{name}-step5-settled.png"))
            await pg.evaluate("window.scrollTo(0, document.body.scrollHeight)"); await pg.wait_for_timeout(800)
            await pg.screenshot(path=str(out / f"{name}-made.png"))
            sw = await pg.evaluate("document.documentElement.scrollWidth")
            print(name, "scrollWidth", sw, "errors:", [e for e in errs if "404" not in e][:5], "404s:", sum("404" in e for e in errs))
        await b.close()
try:
    asyncio.run(main())
finally:
    srv.terminate()
