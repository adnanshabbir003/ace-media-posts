import asyncio
from playwright.async_api import async_playwright
F='file:///home/claude/ace-media-posts/node_modules/@fontsource-variable/manrope/files/manrope-latin-wght-normal.woff2'
T=[('MON 21','mon-booking-page-01.png','PDF · 9 slides','Blueprint · booking page anatomy',0),
('TUE 22','src/shots/tue.jpg','Video · 14 s','4 experts, 4 sites, 0 templates',1),
('WED 23','wed-museum-01.png','Poster','Opinion · "it\'s a museum"',0),
('THU 24','thu-dated-to-booked-01.png','PDF · 8 slides','Teardown · dated to booked',0),
('FRI 25','src/shots/fri.jpg','Video · 14 s','Fix these 3 before 2027',1)]
tiles=''.join(f'''<div class="t"><div class="d">{d}<span>6:00 PM PKT</span></div>
<div class="im" style="background-image:url({f});background-position:center {'38%' if v else 'top'}">{'<div class="pl">▶</div>' if v else ''}</div>
<div class="f">{fm}</div><div class="s">{s}</div></div>''' for d,f,fm,s,v in T)
H=f'''<html><head><style>@font-face{{font-family:M;src:url({F})}}*{{margin:0;box-sizing:border-box}}
body{{width:2200px;height:880px;background:#04060D;font-family:M;color:#fff;padding:70px 80px;position:relative;overflow:hidden}}
.g{{position:absolute;left:-10%;right:-10%;bottom:-520px;height:760px;background:radial-gradient(closest-side,rgba(63,90,255,.55),transparent);filter:blur(30px)}}
h1{{font-size:46px;font-weight:700;letter-spacing:-.03em}} h1 b{{background:linear-gradient(90deg,#6B86FF,#22D3EE);-webkit-background-clip:text;color:transparent}}
.sub{{color:#8E97BA;font-size:22px;margin-top:10px;font-weight:500}}
.row{{display:flex;gap:34px;margin-top:50px;position:relative}}
.t{{width:381px}} .d{{font-size:22px;font-weight:800;letter-spacing:.14em;display:flex;justify-content:space-between;margin-bottom:16px}} .d span{{color:#8EA0FF;font-weight:600;letter-spacing:.06em}}
.im{{width:381px;height:476px;border-radius:16px;background-size:cover;border:1px solid rgba(255,255,255,.14);position:relative}}
.pl{{position:absolute;right:16px;top:16px;width:52px;height:52px;border-radius:26px;background:#3F5AFF;display:flex;align-items:center;justify-content:center;font-size:20px}}
.f{{margin-top:18px;font-size:20px;font-weight:800;color:#5B78FF;letter-spacing:.06em;text-transform:uppercase}} .s{{margin-top:6px;font-size:22px;color:#C9D0F0;font-weight:500}}
</style></head><body><div class="g"></div><h1>LinkedIn · Ace Media page · week of Dec 21 · <b>5 drafts</b></h1>
<div class="sub">4 different looks this week: light blueprint, cinematic poster, real-screen teardown, motion. All concept work is labelled as concept.</div>
<div class="row">{tiles}</div></body></html>'''
open('/home/claude/ace-media-posts/linkedin/2026-12-21/_sheet.html','w').write(H)
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--allow-file-access-from-files"]);pg=await b.new_page(viewport={'width':2200,'height':880})
    await pg.goto('file:///home/claude/ace-media-posts/linkedin/2026-12-21/_sheet.html');await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(500)
    await pg.screenshot(path='/home/claude/ace-media-posts/linkedin/2026-12-21/contact-sheet.png');await b.close()
asyncio.run(m())
import os;os.remove('/home/claude/ace-media-posts/linkedin/2026-12-21/_sheet.html')
