import asyncio, json, sys
from playwright.async_api import async_playwright
A='''<div class="glow"></div>
<img src="logo.png" style="position:absolute;left:72px;top:64px;height:38px">
<div class="meta" style="right:72px;top:72px;color:#8EA0FF">2026</div>
<h1>Websites<br>that book<br><em>calls.</em></h1>
<p>Most coaching websites look fine and convert nothing. We design the ones that fill your calendar.</p>
<div class="meta" style="left:72px;bottom:64px;color:#C9D0F0">Web design studio for coaches &amp; consultants</div>
<div class="meta" style="right:72px;bottom:64px;color:#C9D0F0">Services →</div>'''
B='''<div class="grid"></div>
<div class="meta" style="left:64px;top:60px;letter-spacing:.18em;font-size:20px">A — ANATOMY</div>
<div class="meta" style="right:64px;top:60px;letter-spacing:.18em;font-size:20px">01</div>
<svg width="1080" height="1350" style="position:absolute;inset:0" fill="none" stroke="#0B1026">
 <circle cx="540" cy="560" r="400" stroke-opacity=".12" stroke-width="2"/>
 <line x1="540" y1="120" x2="540" y2="1000" stroke-opacity=".12" stroke-width="2"/>
 <line x1="100" y1="560" x2="980" y2="560" stroke-opacity=".12" stroke-width="2"/>
 <rect x="330" y="200" width="420" height="760" rx="46" stroke-width="4" fill="#fff"/>
 <rect x="370" y="250" width="160" height="22" rx="6" fill="#0B1026" stroke="none"/>
 <rect x="660" y="248" width="50" height="26" rx="13" stroke-width="3"/>
 <rect x="370" y="330" width="340" height="40" rx="8" fill="#0B1026" stroke="none"/>
 <rect x="370" y="382" width="250" height="40" rx="8" fill="#0B1026" stroke="none"/>
 <rect x="370" y="446" width="300" height="14" rx="7" fill="#0B1026" fill-opacity=".35" stroke="none"/>
 <rect x="370" y="470" width="220" height="14" rx="7" fill="#0B1026" fill-opacity=".35" stroke="none"/>
 <rect x="370" y="520" width="200" height="60" rx="30" fill="#3F5AFF" stroke="none"/>
 <rect x="370" y="620" width="340" height="190" rx="18" stroke-width="3" stroke-dasharray="10 8"/>
 <line x1="370" y1="620" x2="710" y2="810" stroke-opacity=".3" stroke-width="2"/><line x1="710" y1="620" x2="370" y2="810" stroke-opacity=".3" stroke-width="2"/>
 <circle cx="398" cy="866" r="22" fill="#0B1026" fill-opacity=".18" stroke="none"/><circle cx="438" cy="866" r="22" fill="#0B1026" fill-opacity=".28" stroke="none"/><circle cx="478" cy="866" r="22" fill="#0B1026" fill-opacity=".38" stroke="none"/>
 <rect x="516" y="856" width="180" height="20" rx="10" fill="#0B1026" fill-opacity=".35" stroke="none"/>
 <!-- callouts -->
 <g stroke="#3F5AFF" stroke-width="2.5"><line x1="716" y1="350" x2="830" y2="350"/><circle cx="716" cy="350" r="6" fill="#3F5AFF"/>
 <line x1="576" y1="550" x2="830" y2="550"/><circle cx="576" cy="550" r="6" fill="#3F5AFF"/>
 <line x1="364" y1="715" x2="250" y2="715"/><circle cx="364" cy="715" r="6" fill="#3F5AFF"/>
 <line x1="364" y1="866" x2="250" y2="866"/><circle cx="364" cy="866" r="6" fill="#3F5AFF"/>
 <line x1="364" y1="400" x2="250" y2="400"/><circle cx="364" cy="400" r="6" fill="#3F5AFF"/></g>
</svg>
<div class="meta" style="left:840px;top:334px;width:200px;font-size:19px;line-height:1.3"><b style="color:#3F5AFF">WHO + OUTCOME</b><br>6–8 words</div>
<div class="meta" style="left:840px;top:534px;width:200px;font-size:19px;line-height:1.3"><b style="color:#3F5AFF">ONE BUTTON</b><br>"Book a call"</div>
<div class="meta" style="left:60px;top:384px;width:180px;font-size:19px;line-height:1.3;text-align:right"><b style="color:#3F5AFF">FIRST SCREEN</b><br>no scrolling</div>
<div class="meta" style="left:60px;top:699px;width:180px;font-size:19px;line-height:1.3;text-align:right"><b style="color:#3F5AFF">REAL PHOTO</b><br>you, not stock</div>
<div class="meta" style="left:60px;top:850px;width:180px;font-size:19px;line-height:1.3;text-align:right"><b style="color:#3F5AFF">PROOF</b><br>above the fold</div>
<div style="position:absolute;left:64px;right:64px;top:1060px;font-size:68px;font-weight:800;letter-spacing:-.04em;line-height:1.02">The anatomy of a homepage that <em style="background:linear-gradient(90deg,#3F5AFF,#0EA5E9);-webkit-background-clip:text;background-clip:text;color:transparent">books calls.</em></div>
<div class="meta" style="left:64px;bottom:50px;font-size:18px;letter-spacing:.18em">ACE MEDIA</div>
<div class="meta" style="right:64px;bottom:50px;font-size:18px;letter-spacing:.18em">SAVE THIS →</div>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--allow-file-access-from-files"])
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for n,(h,c) in {'sample_editorial':(A,'ed'),'sample_blueprint':(B,'bp')}.items():
            await pg.goto('file:///home/claude/build/style/editorial.html'); await pg.evaluate('document.fonts.ready')
            await pg.evaluate(f'setup({json.dumps(h)},"{c}")'); await pg.wait_for_timeout(300); await pg.screenshot(path=n+'.png')
        await b.close()
asyncio.run(main())
