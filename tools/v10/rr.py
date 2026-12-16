"""rr.py html dur audio a_start out.mp4 cover_t -> renders page render(t) to mp4 with audio, saves cover png"""
import asyncio, subprocess, sys
from playwright.async_api import async_playwright
html,dur,audio,a0,out,ct=sys.argv[1],float(sys.argv[2]),sys.argv[3],float(sys.argv[4]),sys.argv[5],float(sys.argv[6]); FPS=30
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--allow-file-access-from-files']); pg=await b.new_page(viewport={'width':1080,'height':1920})
    await pg.goto('file://'+html); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(800)
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',out+'.v.mp4'],stdin=subprocess.PIPE)
    for i in range(int(round(dur*FPS))):
      await pg.evaluate(f'render({i/FPS})'); ff.stdin.write(await pg.screenshot(type='jpeg',quality=93))
    ff.stdin.close(); ff.wait()
    await pg.evaluate(f'render({ct})'); await pg.screenshot(path=out+'.cover.jpg',type='jpeg',quality=90)
    await b.close()
  subprocess.run(['ffmpeg','-y','-loglevel','error','-i',out+'.v.mp4','-ss',str(a0),'-t',str(dur),'-i',audio,'-filter_complex',f'[1:a]afade=t=in:d=0.03,afade=t=out:st={dur-0.8}:d=0.8,loudnorm=I=-14:TP=-1[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],check=True)
asyncio.run(m())
