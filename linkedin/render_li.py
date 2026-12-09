import asyncio, json, sys
from playwright.async_api import async_playwright
from PIL import Image
DECKS={
'li-5-second-website-test':[
 '<span class="tag">The 5-second test</span><h1>Your website has <em>5 seconds</em> to answer 5 questions.</h1><p>Miss one, and a ready-to-buy client leaves for a competitor who answered it.</p>',
 '<div class="n">1</div><h2>Who is this <em>for?</em></h2><p>"Coach for women leaving corporate" beats "Helping you live your best life".</p><div class="box"><b>Check:</b> can a stranger name your ideal client from your first screen?</div>',
 '<div class="n">2</div><h2>What do I <em>get?</em></h2><p>Say the outcome, not the method. Results first, process later.</p><div class="box"><b>Check:</b> is your headline about them, or about you?</div>',
 '<div class="n">3</div><h2>Why <em>you?</em></h2><p>Real proof near the top: faces, numbers, logos, a story. Not "passionate, dedicated, experienced".</p><div class="box"><b>Check:</b> is there proof above the fold?</div>',
 '<div class="n">4</div><h2>Does it feel <em>premium?</em></h2><p>Clients judge your price by your design. Dated fonts and stock photos say <span class="ul">cheap</span> before you do.</p><div class="box"><b>Check:</b> would you pay your top price after 5 seconds here?</div>',
 '<div class="n">5</div><h2>What do I do <em>next?</em></h2><p>One clear button: "Book a call". Not five links, a pop-up and a PDF.</p><div class="box"><b>Check:</b> can someone book you in two clicks on a phone?</div>',
 '<h1>Score <span class="bl">5/5?</span><br><em>Great.</em></h1><p>Less than that and your website is costing you clients every week.</p><p>Comment <span class="hl">AUDIT</span> and we\'ll check your homepage against these 5, free.</p><span class="pill">Ace Media · Websites that book calls</span>',
],
'li-7-things-cheap-website':[
 '<span class="tag">Be honest</span><h1>7 things that make a website look <span class="ul">cheap.</span></h1><p>Your clients notice them in seconds. Most owners never do.</p>',
 '<div class="n">1</div><h2><span class="hl">Stock photos</span></h2><p>The same smiling handshake is on 10,000 other sites. Real photos of you and your work build trust instantly.</p>',
 '<div class="n">2</div><h2>Too many <em>fonts</em></h2><p>Three or four typefaces fighting each other. Premium brands use one or two, consistently.</p>',
 '<div class="n">3</div><h2>Walls of <em>text</em></h2><p>Nobody reads paragraphs on a homepage. Short lines, clear headings, lots of space.</p>',
 '<div class="n">4</div><h2><span class="hl">Pop-ups</span> on arrival</h2><p>Asking for an email before someone knows who you are feels desperate.</p>',
 '<div class="n">5</div><h2>Five <em>competing</em> buttons</h2><p>"Book", "Shop", "Subscribe", "Download", "Follow". Pick one. Make it obvious.</p>',
 '<div class="n">6</div><h2>Broken on <em>mobile</em></h2><p>Tiny text and pinch-to-zoom. Most visitors are on a phone, and they leave fast.</p>',
 '<div class="n">7</div><h2>Slow to <em>load</em></h2><p>Every extra second loses visitors. Heavy images and cheap hosting are the usual cause.</p>',
 '<h1>Found <span class="bl">2 or more?</span></h1><p>Your website is underselling you.</p><p>Comment <span class="hl">AUDIT</span> and we\'ll tell you which ones your site has, free.</p><span class="pill">Ace Media · Websites that book calls</span>',
],
}
SINGLE={'li-salesperson':'<span class="tag">Hot take</span><h1 style="font-size:104px">Your website isn\'t a <span class="ul">brochure.</span><br><br>It\'s your best <em>salesperson.</em></h1><p>And it works 24/7, for free, if you let it.</p>'}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--allow-file-access-from-files"])
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        async def shot(h,pgn,last,path,hide=False):
            await pg.goto('file://'+__import__('os').path.abspath('doc.html')+''); await pg.evaluate('document.fonts.ready')
            await pg.evaluate(f'setup({json.dumps(h)},"{pgn}",{str(last).lower()})')
            if hide: await pg.add_style_tag(content='#sw{display:none}')
            await pg.wait_for_timeout(200); await pg.screenshot(path=path)
        for name,S in DECKS.items():
            files=[]
            for i,h in enumerate(S):
                f=f'{name}-{i+1}.png'; await shot(h,f'{i+1}/{len(S)}',i==len(S)-1,f); files.append(f)
            ims=[Image.open(f).convert('RGB') for f in files]
            ims[0].save(f'{name}.pdf',save_all=True,append_images=ims[1:],resolution=150)
        for name,h in SINGLE.items(): await shot(h,'',True,f'{name}.png',hide=True)
        await b.close()
asyncio.run(main())
