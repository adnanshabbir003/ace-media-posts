"""render.py cfg.json out.mp4 [check times comma] -- renders reel.html with config, muxes audio."""
import asyncio, json, sys, subprocess
from playwright.async_api import async_playwright
cfg = json.load(open(sys.argv[1])); out = sys.argv[2]
chk = [float(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
FPS = 30
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto('file:///home/claude/w2/eng/reel.html'); await pg.evaluate('document.fonts.ready')
        await pg.evaluate(f'setup({json.dumps(cfg)})'); await pg.wait_for_timeout(1200)
        if chk:
            for t in chk:
                await pg.evaluate(f'render({t})'); await pg.screenshot(path=f'{out}_{t:.2f}.jpg', type='jpeg', quality=85)
            await b.close(); return
        dur = cfg['dur']; n = int(round(dur * FPS)); vid = out + '.v.mp4'
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                               '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', vid], stdin=subprocess.PIPE)
        for i in range(n):
            await pg.evaluate(f'render({i / FPS})')
            ff.stdin.write(await pg.screenshot(type='jpeg', quality=93))
        ff.stdin.close(); ff.wait(); await b.close()
        a = cfg['audio']; s = cfg.get('a_start', 0)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vid, '-ss', str(s), '-t', str(dur), '-i', a,
                        '-filter_complex', f'[1:a]afade=t=in:d=0.03,afade=t=out:st={dur - 0.8}:d=0.8,loudnorm=I=-14:TP=-1[a]',
                        '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], check=True)
asyncio.run(main())
