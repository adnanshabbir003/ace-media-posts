import asyncio, subprocess
from playwright.async_api import async_playwright
END=13.05; ED=1.95; FPS=30
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--allow-file-access-from-files']); pg=await b.new_page(viewport={'width':1080,'height':1920})
    await pg.goto('file:///home/claude/w2/fit/fit.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(600)
    await pg.evaluate("render(4.0);document.getElementById('hook').style.display='none'"); await pg.screenshot(path='before.jpg',type='jpeg',quality=85)
    await pg.evaluate("render(11.2);document.getElementById('chip').style.opacity=0"); await pg.screenshot(path='after.jpg',type='jpeg',quality=85)
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','v.mp4'],stdin=subprocess.PIPE)
    for i in range(int(round(END*FPS))):
      await pg.evaluate(f'render({i/FPS})'); ff.stdin.write(await pg.screenshot(type='jpeg',quality=93))
    await pg.goto('file:///home/claude/w2/fit/endfit.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
    for i in range(int(round(ED*FPS))):
      await pg.evaluate(f'render({i/FPS})'); ff.stdin.write(await pg.screenshot(type='jpeg',quality=93))
    await pg.evaluate('render(1.6)'); await pg.screenshot(path='cover.jpg',type='jpeg',quality=90)
    ff.stdin.close(); ff.wait(); await b.close()
asyncio.run(m())
