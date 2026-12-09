"""Render the premium site (desktop or mobile) as an animated frame sequence + the old sites as static long images.
usage: frames.py desktop|mobile  -> writes frames_<mode>/f%04d.jpg for the 'after' animation timeline"""
import asyncio, sys, math, os
from playwright.async_api import async_playwright

MODE = sys.argv[1]
FPS = 30
# timeline of the AFTER site (seconds since reveal): hold hero while text animates, then glide down
DUR = float(sys.argv[2]) if len(sys.argv) > 2 else 9.5
def ease(x): x = max(0, min(1, x)); return 0.5 - 0.5 * math.cos(math.pi * x)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--allow-file-access-from-files"])
        if MODE == 'desktop':
            ctx = await b.new_context(viewport={'width': 1440, 'height': 900})
        else:
            ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        pg = await ctx.new_page()
        await pg.goto('file:///home/claude/build/v7/site.html')
        await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(800)
        mx = await pg.evaluate('maxScroll()')
        out = f'frames_{MODE}'; os.makedirs(out, exist_ok=True)
        for i in range(int(DUR * FPS)):
            t = i / FPS
            y = mx * ease((t - 2.0) / (DUR - 2.6))
            await pg.evaluate(f'render({t},{y})')
            await pg.screenshot(path=f'{out}/f{i:04d}.jpg', type='jpeg', quality=90)
        # before sites
        if MODE == 'desktop':
            p2 = await b.new_page(viewport={'width': 1440, 'height': 900})
            await p2.goto('file:///home/claude/build/v5/before.html'); await p2.wait_for_timeout(300)
            await p2.screenshot(path='before_desktop.png', full_page=True)
        else:
            p2 = await b.new_page(viewport={'width': 1000, 'height': 2164})
            await p2.goto('file:///home/claude/build/v6/before_m.html'); await p2.wait_for_timeout(300)
            await p2.screenshot(path='before_mobile.png')
        await b.close()
        print(MODE, 'maxScroll', mx)
asyncio.run(main())
