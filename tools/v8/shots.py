import asyncio, json, urllib.parse
from playwright.async_api import async_playwright
C=[dict(id='northline',brand='NORTHLINE',kicker='Leadership coaching for founders',l1='Lead with',l2='clarity.',sub='One-to-one coaching for founders who want to make bigger decisions with a calmer mind.',img='c1.jpg',ac='#F2B880',cta='Book a discovery call →'),
 dict(id='atlas',brand='ATLAS',kicker='Strategy consulting · B2B',l1='Strategy that',l2='ships.',sub='We help scaling teams turn a messy roadmap into a plan the whole company can run.',img='c2.jpg',ac='#9CC3FF',cta='Book a strategy call →',pos='center 60%'),
 dict(id='mara',brand='MARA',kicker='Keynote speaker & creator',l1='Own the',l2='room.',sub='Keynotes and workshops on confident communication for teams that present for a living.',img='c3.jpg',ac='#C9B8FF',cta='Check availability →'),
 dict(id='pagebound',brand='PAGEBOUND',kicker='Book coaching for experts',l1='Write the',l2='book.',sub='A 16-week coaching program that takes your expertise from notes to a finished manuscript.',img='c4.jpg',ac='#B9DBB0',cta='Apply for a spot →',pos='center 35%')]
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--allow-file-access-from-files"])
    for mode in ('d','m'):
      ctx=await b.new_context(viewport={'width':1440,'height':900}) if mode=='d' else await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2)
      pg=await ctx.new_page()
      for c in C:
        await pg.goto('file:///home/claude/w2/site/coach.html#'+urllib.parse.quote(json.dumps(c))); await pg.reload()
        await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
        await pg.evaluate('render(3,0)'); await pg.screenshot(path=f'/home/claude/w2/shots/{c["id"]}_{mode}.jpg',type='jpeg',quality=92)
    await b.close()
asyncio.run(m())
