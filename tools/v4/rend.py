"""Render an HTML reel with render(t) to MP4 frames. Usage: rend.py page.html out.mp4 duration | rend.py page.html --stills t1,t2,..."""
import sys, subprocess, asyncio
from playwright.async_api import async_playwright

async def main():
    page_path = sys.argv[1]
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.goto("file:///home/claude/build/v4/" + page_path)
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(600)
        if sys.argv[2] == "--stills":
            for ts in sys.argv[3].split(","):
                await pg.evaluate(f"render({ts})")
                await pg.screenshot(path=f"still_{page_path[:-5]}_{ts}.png")
        else:
            out, dur = sys.argv[2], float(sys.argv[3])
            ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg", "-i", "-",
                                   "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30", out], stdin=subprocess.PIPE)
            for f in range(int(round(dur * 30))):
                await pg.evaluate(f"render({f/30})")
                ff.stdin.write(await pg.screenshot(type="jpeg", quality=92))
            ff.stdin.close(); ff.wait()
        await b.close()

asyncio.run(main())
