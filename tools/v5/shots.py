import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--allow-file-access-from-files"])
        for name in ['before','after']:
            pg=await b.new_page(viewport={'width':1440,'height':900})
            await pg.goto(f'file:///home/claude/build/v5/{name}.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'{name}_full.png',full_page=True)
        pg=await b.new_page(viewport={'width':600,'height':1300})
        await pg.goto('file:///home/claude/build/v5/cards.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
        for k in range(6):
            await pg.evaluate(f'show({k})'); await pg.screenshot(path=f'card{k}.png')
        await b.close()
asyncio.run(main())
