import asyncio, sys, math, os
from playwright.async_api import async_playwright
MODE=sys.argv[1]; SITE=sys.argv[2]; DUR=float(sys.argv[3]); FPS=30
def ease(x): x=max(0,min(1,x)); return 0.5-0.5*math.cos(math.pi*x)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--allow-file-access-from-files"])
        ctx=await b.new_context(viewport={'width':1440,'height':900}) if MODE=='desktop' else await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2)
        pg=await ctx.new_page(); await pg.goto('file://'+SITE)
        await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(800)
        mx=await pg.evaluate('maxScroll()'); out=f'frames_{MODE}'; os.makedirs(out,exist_ok=True)
        for i in range(int(DUR*FPS)):
            t=i/FPS; y=mx*ease((t-2.0)/(DUR-2.6))
            await pg.evaluate(f'render({t},{y})')
            await pg.screenshot(path=f'{out}/f{i:04d}.jpg',type='jpeg',quality=90)
        await b.close(); print(MODE,'maxScroll',mx)
asyncio.run(main())
