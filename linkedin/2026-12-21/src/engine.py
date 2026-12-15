"""Shared renderer for the Dec 21-25 LinkedIn week. render(slides, prefix) -> PNGs (+ PDF)."""
import asyncio, json, os
from playwright.async_api import async_playwright
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
FONT = 'file:///home/claude/ace-media-posts/node_modules/@fontsource-variable/manrope/files/manrope-latin-wght-normal.woff2'

CSS = """
@font-face{font-family:Manrope;src:url(%s) format('woff2');font-weight:200 800}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;font-family:Manrope;position:relative;-webkit-font-smoothing:antialiased}
.a{position:absolute}
.meta{position:absolute;font-size:18px;font-weight:600;letter-spacing:.18em;text-transform:uppercase}
em{font-style:normal;background:linear-gradient(90deg,#6B86FF,#22D3EE);-webkit-background-clip:text;background-clip:text;color:transparent}
.hl{background:#3F5AFF;color:#fff;padding:0 .16em;border-radius:.12em}
.ul{text-decoration:underline;text-decoration-color:#3F5AFF;text-decoration-thickness:.08em;text-underline-offset:.12em}
.bl{color:#5B78FF}
svg text{font-family:Manrope}
/* blueprint light */
.bp{background:#F3F4F8;color:#0B1026}
.bp em{background:linear-gradient(90deg,#3F5AFF,#0EA5E9);-webkit-background-clip:text;background-clip:text;color:transparent}
.bp .bl{color:#3F5AFF}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(11,16,38,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(11,16,38,.06) 1px,transparent 1px);background-size:54px 54px}
.bp h2{position:absolute;left:64px;right:64px;font-size:66px;font-weight:800;letter-spacing:-.045em;line-height:1.02}
.bp p{position:absolute;left:64px;width:860px;font-size:27px;line-height:1.45;color:#4A5170;font-weight:500}
.lab{position:absolute;font-size:19px;line-height:1.32;font-weight:600;letter-spacing:.02em}
.lab b{color:#3F5AFF;letter-spacing:.06em;font-weight:800}
.part{position:absolute;left:64px;font-size:18px;font-weight:800;letter-spacing:.2em;color:#3F5AFF}
/* editorial dark */
.ed{background:#04060D;color:#fff}
.glow{position:absolute;left:-15%%;right:-15%%;bottom:-460px;height:800px;background:radial-gradient(closest-side,#3F5AFF 0%%,rgba(63,90,255,.55) 40%%,rgba(107,63,216,.22) 70%%,transparent 100%%);filter:blur(34px)}
.shot{position:absolute;border-radius:18px;overflow:hidden;border:1px solid rgba(255,255,255,.14);box-shadow:0 30px 80px rgba(0,0,0,.55)}
.shot img{position:absolute;display:block}
.chip{position:absolute;font-size:16px;font-weight:800;letter-spacing:.18em;padding:9px 14px;border-radius:8px;z-index:3}
""" % FONT

def page(body, cls):
    return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{cls}">{body}</body></html>'

async def _render(slides, prefix, pdf):
    os.makedirs(OUT, exist_ok=True)
    pngs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for i, (cls, body) in enumerate(slides, 1):
            f = os.path.join(HERE, f'_tmp_{prefix}.html')
            open(f, 'w').write(page(body, cls))
            await pg.goto('file://' + f); await pg.evaluate('document.fonts.ready')
            await pg.wait_for_timeout(400)
            out = os.path.join(OUT, f'{prefix}-{i:02d}.png'); await pg.screenshot(path=out); pngs.append(out)
            os.remove(f)
        await b.close()
    if pdf:
        ims = [Image.open(x).convert('RGB') for x in pngs]
        ims[0].save(os.path.join(OUT, pdf), save_all=True, append_images=ims[1:], resolution=150)
    return pngs

def render(slides, prefix, pdf=None):
    return asyncio.run(_render(slides, prefix, pdf))
