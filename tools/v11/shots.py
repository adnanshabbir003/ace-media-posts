import asyncio, math, os, sys
from playwright.async_api import async_playwright
W='/home/claude/w3/'
def ease(x): x=max(0,min(1,x)); return 0.5-0.5*math.cos(math.pi*x)
async def frames(b, site, mode, dur, out, start=1.6):
    ctx=await b.new_context(viewport={'width':1440,'height':900}) if mode=='d' else await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2)
    pg=await ctx.new_page(); await pg.goto('file://'+W+'site/'+site); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(800)
    mx=await pg.evaluate('maxScroll()'); os.makedirs(W+out,exist_ok=True)
    for i in range(int(dur*30)):
        t=i/30; y=mx*0.85*ease((t-start)/(dur-start-0.4))
        await pg.evaluate(f'render({t},{y})'); await pg.screenshot(path=f'{W}{out}/f{i:04d}.jpg',type='jpeg',quality=88)
    await pg.evaluate(f'render(3,0)'); await pg.screenshot(path=f'{W}shots/{out}_still.jpg',type='jpeg',quality=90)
    await ctx.close()
async def still(b, site, mode, out, full=False):
    ctx=await b.new_context(viewport={'width':1440,'height':900}) if mode=='d' else await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2)
    pg=await ctx.new_page(); await pg.goto('file://'+W+'site/'+site); await pg.wait_for_timeout(500)
    await pg.screenshot(path=W+'shots/'+out,type='jpeg',quality=90,full_page=full); await ctx.close()
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--allow-file-access-from-files"])
        what=sys.argv[1]
        if what=='stills':
            await still(b,'before_pod.html','d','before_pod.jpg',True)
            await still(b,'before_cons.html','m','before_cons.jpg')
            for s,mo,o in [('podcast.html','d','pod_d'),('podcast.html','m','pod_m'),('consult.html','d','cons_d'),('consult.html','m','cons_m')]:
                ctx=await b.new_context(viewport={'width':1440,'height':900}) if mo=='d' else await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2)
                pg=await ctx.new_page(); await pg.goto('file://'+W+'site/'+s); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(600)
                await pg.evaluate('render(3,0)'); await pg.screenshot(path=W+'shots/'+o+'.jpg',type='jpeg',quality=90); await ctx.close()
        else:
            site,mode,dur,out=sys.argv[2],sys.argv[3],float(sys.argv[4]),sys.argv[5]
            await frames(b,site,mode,dur,out)
        await b.close()
asyncio.run(m())
